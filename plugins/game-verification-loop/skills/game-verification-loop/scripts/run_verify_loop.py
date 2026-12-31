#!/usr/bin/env python3
"""
Generic 3-Tier Parallel Verification Loop Runner (run_verify_loop.py)
=====================================================================
Runs fast per-turn verification (`--tier fast`) and pre-PR deep verification
(`--tier deep`) driven by a repository's `.verify-loop.json` (or sensible
defaults auto-discovered from `package.json`), recording wall-clock telemetry
under `.cache/verify/last_<tier>.json`.

Usage:
  python run_verify_loop.py --root <repo_path> --tier fast
  python run_verify_loop.py --root <repo_path> --tier deep
  python run_verify_loop.py --root <repo_path> --config .verify-loop.json --tier deep
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
import json
import os
import pathlib
import socket
import subprocess
import sys
import time
from typing import Any, Sequence


@dataclass
class CheckSpec:
    name: str
    cmd: list[str]
    env_overrides: dict[str, str] | None = None
    timeout_sec: int = 300
    allocate_port_env: str | None = None


@dataclass
class CheckResult:
    name: str
    passed: bool
    returncode: int
    duration_sec: float
    stdout_tail: str
    stderr_tail: str


def npm_cmd() -> str:
    return "npm.cmd" if os.name == "nt" else "npm"


def pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def substitute_tokens(cmd: list[str], pbt_runs: int) -> list[str]:
    replacements = {
        "{python}": sys.executable,
        "{npm}": npm_cmd(),
        "{pbt_runs}": str(pbt_runs),
    }
    out: list[str] = []
    for token in cmd:
        val = token
        for k, v in replacements.items():
            val = val.replace(k, v)
        out.append(val)
    return out


def ensure_cache_dirs(root: pathlib.Path, extra_dirs: Sequence[str] = ()) -> None:
    dirs = [".cache/verify", ".cache/eslint", ".cache/tsc", *extra_dirs]
    for sub in dirs:
        (root / sub).mkdir(parents=True, exist_ok=True)


def run_single_check(spec: CheckSpec, cwd: pathlib.Path) -> CheckResult:
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    if spec.env_overrides:
        env.update(spec.env_overrides)
    if spec.allocate_port_env:
        env[spec.allocate_port_env] = str(pick_free_port())

    t0 = time.perf_counter()
    try:
        proc = subprocess.run(
            spec.cmd,
            cwd=str(cwd),
            env=env,
            text=True,
            encoding="utf-8",
            errors="replace",
            capture_output=True,
            timeout=spec.timeout_sec,
        )
        rc = proc.returncode
        out_tail = "\n".join(proc.stdout.splitlines()[-20:])
        err_tail = "\n".join(proc.stderr.splitlines()[-20:])
    except subprocess.TimeoutExpired as exc:
        rc = 124
        out_tail = str(exc.stdout or "")[-800:]
        err_tail = f"TIMEOUT after {spec.timeout_sec}s"
    except OSError as exc:
        rc = 127
        out_tail = ""
        err_tail = f"EXECUTION_ERROR: {exc}"
    dt = round(time.perf_counter() - t0, 3)
    return CheckResult(
        name=spec.name,
        passed=(rc == 0),
        returncode=rc,
        duration_sec=dt,
        stdout_tail=out_tail,
        stderr_tail=err_tail,
    )


def run_phase(
    phase_name: str,
    specs: Sequence[CheckSpec],
    cwd: pathlib.Path,
    parallel: bool = True,
) -> list[CheckResult]:
    results: list[CheckResult] = []
    if parallel and len(specs) > 1:
        order = {s.name: idx for idx, s in enumerate(specs)}
        with ThreadPoolExecutor(max_workers=min(4, len(specs))) as pool:
            futs = {pool.submit(run_single_check, s, cwd): s.name for s in specs}
            for fut in as_completed(futs):
                results.append(fut.result())
        results.sort(key=lambda r: order[r.name])
    else:
        for s in specs:
            results.append(run_single_check(s, cwd))

    for r in results:
        tag = "PASS" if r.passed else "FAIL"
        print(f"[{phase_name}] {r.name:<28} {tag:<4} ({r.duration_sec:.2f}s)")
        if not r.passed:
            if r.stderr_tail:
                print(f"  [stderr]\n{r.stderr_tail}", file=sys.stderr)
            if r.stdout_tail:
                print(f"  [stdout]\n{r.stdout_tail}", file=sys.stderr)
    return results


def load_phases_from_config(
    cfg: dict[str, Any],
    tier: str,
    pbt_runs: int,
) -> list[tuple[str, list[CheckSpec], bool]]:
    tier_cfg = cfg.get("tiers", {}).get(tier)
    if not isinstance(tier_cfg, list):
        raise ValueError(f"Tier '{tier}' not defined in config")
    phases: list[tuple[str, list[CheckSpec], bool]] = []
    for phase in tier_cfg:
        pname = str(phase["name"])
        parallel = bool(phase.get("parallel", False))
        specs: list[CheckSpec] = []
        for item in phase.get("checks", []):
            env_map: dict[str, str] | None = None
            if isinstance(item.get("env"), dict):
                env_map = {
                    str(k): str(v).replace("{pbt_runs}", str(pbt_runs))
                    for k, v in item["env"].items()
                }
            specs.append(
                CheckSpec(
                    name=str(item["name"]),
                    cmd=substitute_tokens([str(x) for x in item["cmd"]], pbt_runs=pbt_runs),
                    env_overrides=env_map,
                    timeout_sec=int(item.get("timeout_sec", 300)),
                    allocate_port_env=item.get("allocate_port_env"),
                )
            )
        if specs:
            phases.append((pname, specs, parallel))
    return phases


def discover_default_phases(
    root: pathlib.Path,
    tier: str,
    pbt_runs: int,
) -> list[tuple[str, list[CheckSpec], bool]]:
    pkg_path = root / "package.json"
    scripts: dict[str, str] = {}
    if pkg_path.is_file():
        scripts = json.loads(pkg_path.read_text(encoding="utf-8")).get("scripts", {})

    npm = npm_cmd()
    static_checks: list[CheckSpec] = []
    compile_checks: list[CheckSpec] = []

    if "check:test-quality" in scripts:
        static_checks.append(CheckSpec("check_test_quality", [npm, "run", "check:test-quality"]))
    if "lint:oxlint" in scripts:
        static_checks.append(CheckSpec("oxlint", [npm, "run", "lint:oxlint"]))
    if "lint:eslint" in scripts:
        compile_checks.append(CheckSpec("eslint_cached", [npm, "run", "lint:eslint"]))
    elif "lint" in scripts:
        compile_checks.append(CheckSpec("lint", [npm, "run", "lint"]))
    if "typecheck" in scripts:
        compile_checks.append(CheckSpec("typecheck", [npm, "run", "typecheck"]))
    if "test" in scripts:
        compile_checks.append(
            CheckSpec("unit_and_pbt", [npm, "test"], env_overrides={"PBT_RUNS": str(pbt_runs)})
        )

    phases: list[tuple[str, list[CheckSpec], bool]] = []
    if static_checks:
        phases.append(("Fast-Static", static_checks, True))
    if compile_checks:
        phases.append(("Fast-CompileTest", compile_checks, True))

    if tier == "deep":
        deep_checks: list[CheckSpec] = []
        if "build" in scripts:
            deep_checks.append(CheckSpec("build", [npm, "run", "build"], timeout_sec=240))
        if "verify:formal-oracle" in scripts:
            deep_checks.append(CheckSpec("formal_oracle", [npm, "run", "verify:formal-oracle"], timeout_sec=240))
        if "test:e2e" in scripts:
            deep_checks.append(
                CheckSpec(
                    "playwright_e2e",
                    [npm, "run", "test:e2e"],
                    timeout_sec=360,
                    allocate_port_env="PLAYWRIGHT_PORT",
                )
            )
        if deep_checks:
            phases.append(("Deep-Gates", deep_checks, False))
    return phases


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generic 3-tier game verification loop runner")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path.cwd(), help="Target repository root")
    parser.add_argument("--config", type=pathlib.Path, default=None, help="Optional .verify-loop.json path")
    parser.add_argument("--tier", choices=("fast", "deep"), default="fast")
    parser.add_argument("--pbt-runs", type=int, default=None, help="Override PBT iteration budget")
    parser.add_argument("--no-parallel", action="store_true", help="Disable parallel phase execution")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    cfg_path = args.config.resolve() if args.config else (root / ".verify-loop.json")
    pbt_runs = args.pbt_runs if args.pbt_runs is not None else (250 if args.tier == "fast" else 2000)

    if cfg_path.is_file():
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        ensure_cache_dirs(root, cfg.get("cache_dirs", []))
        phases = load_phases_from_config(cfg, tier=args.tier, pbt_runs=pbt_runs)
    else:
        ensure_cache_dirs(root)
        phases = discover_default_phases(root, tier=args.tier, pbt_runs=pbt_runs)

    if not phases:
        print(f"[ERROR] No checks configured or discovered for tier '{args.tier}' in {root}", file=sys.stderr)
        return 1

    t_start = time.perf_counter()
    all_results: list[CheckResult] = []
    overall_ok = True

    for phase_name, specs, allow_parallel in phases:
        results = run_phase(
            phase_name=phase_name,
            specs=specs,
            cwd=root,
            parallel=(allow_parallel and not args.no_parallel),
        )
        all_results.extend(results)
        if any(not r.passed for r in results):
            overall_ok = False
            if args.tier == "fast":
                break

    total_sec = round(time.perf_counter() - t_start, 3)
    report_dir = root / ".cache" / "verify"
    report_dir.mkdir(parents=True, exist_ok=True)
    report_path = report_dir / f"last_{args.tier}.json"
    report = {
        "tier": args.tier,
        "passed": overall_ok,
        "total_duration_sec": total_sec,
        "pbt_runs": pbt_runs,
        "checks": [asdict(r) for r in all_results],
    }
    report_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    passed_count = sum(1 for r in all_results if r.passed)
    tag = "[DONE]" if overall_ok else "[ERROR]"
    print(
        f"{tag} verify:{args.tier} {passed_count}/{len(all_results)} passed "
        f"in {total_sec:.2f}s (report: {report_path.relative_to(root).as_posix()})"
    )
    return 0 if overall_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
