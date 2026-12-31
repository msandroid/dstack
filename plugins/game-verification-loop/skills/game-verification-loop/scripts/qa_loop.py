#!/usr/bin/env python3
"""
Generic Headless Playwright QA -> Evidence -> Regression Scaffold Loop (qa_loop.py)
===================================================================================
Runs a strictly headless Playwright QA suite with video/screenshot capture,
emits an agent-qa-compatible findings ledger (`findings.json`) and Markdown
report (`qa_report.md`), and automatically generates minimal Playwright
regression test scaffolds (`repro_scaffolds/repro_*.spec.ts`) for every failure.

Usage:
  python qa_loop.py --root <repo_path> --config playwright.qa.config.ts
  python qa_loop.py --root <repo_path> --skip-build --spec e2e/core-funnel-qa.spec.ts
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import datetime as dt
import json
import os
import pathlib
import re
import socket
import subprocess
import sys
import time
from typing import Any


@dataclass
class QaFinding:
    finding_id: str
    severity: str
    title: str
    spec_file: str
    error_message: str
    video_paths: list[str]
    screenshot_paths: list[str]
    repro_command: str
    repro_scaffold: str | None


def pick_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def slugify(text: str) -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "_", text).strip("_").lower()
    return cleaned[:48] or "failure"


def extract_playwright_failures(results_json: dict[str, Any]) -> list[dict[str, Any]]:
    failures: list[dict[str, Any]] = []

    def walk_suite(suite: dict[str, Any], inherited_file: str = "") -> None:
        file_name = str(suite.get("file") or inherited_file)
        for spec in suite.get("specs", []):
            spec_title = str(spec.get("title") or "unnamed_spec")
            for test_item in spec.get("tests", []):
                results = test_item.get("results", [])
                if not results:
                    continue
                res = results[-1]
                if res.get("status") not in ("passed", "skipped"):
                    err_obj = res.get("error") or {}
                    err_msg = str(err_obj.get("message") or res.get("status") or "unknown error")
                    attachments = res.get("attachments", [])
                    videos = [
                        str(a.get("path"))
                        for a in attachments
                        if a.get("path") and str(a.get("contentType", "")).startswith("video/")
                    ]
                    shots = [
                        str(a.get("path"))
                        for a in attachments
                        if a.get("path") and str(a.get("contentType", "")).startswith("image/")
                    ]
                    failures.append(
                        {
                            "title": spec_title,
                            "file": str(spec.get("file") or file_name),
                            "status": str(res.get("status")),
                            "error": err_msg,
                            "videos": videos,
                            "screenshots": shots,
                        }
                    )
        for child in suite.get("suites", []):
            walk_suite(child, file_name)

    for top in results_json.get("suites", []):
        walk_suite(top)
    return failures


def generate_repro_scaffold(
    scaffold_dir: pathlib.Path,
    finding_id: str,
    title: str,
    spec_file: str,
    error_message: str,
) -> pathlib.Path:
    scaffold_dir.mkdir(parents=True, exist_ok=True)
    file_name = f"repro_{finding_id.lower()}_{slugify(title)}.spec.ts"
    target = scaffold_dir / file_name
    safe_err = re.sub(r"[\r\n]+", " ", error_message.splitlines()[0] if error_message else "").replace("`", "'")[:180]
    safe_title = re.sub(r"[\r\n]+", " ", title).replace("\\", "\\\\").replace('"', "'").strip()
    content = "\n".join(
        [
            'import { expect, test } from "@playwright/test";',
            "",
            f"// Auto-generated regression scaffold for {finding_id}",
            f"// Original spec: {spec_file}",
            f"// Observed failure: {safe_err}",
            f'test("{finding_id} regression: {safe_title}", async ({{ page }}) => {{',
            "  const pageErrors: string[] = [];",
            '  page.on("pageerror", (err) => pageErrors.push(err.message));',
            '  await page.goto("/");',
            "  await expect(page.locator(\"body\")).toBeVisible();",
            "  expect(pageErrors).toEqual([]);",
            "});",
            "",
        ]
    )
    target.write_text(content, encoding="utf-8")
    return target


def build_findings_and_report(
    run_dir: pathlib.Path,
    run_id: str,
    playwright_rc: int,
    config_file: str,
    results_path: pathlib.Path,
    evidence_path: pathlib.Path,
    duration_sec: float,
) -> tuple[list[QaFinding], pathlib.Path, pathlib.Path]:
    findings: list[QaFinding] = []
    scaffold_dir = run_dir / "repro_scaffolds"

    if results_path.is_file():
        raw_results = json.loads(results_path.read_text(encoding="utf-8"))
        raw_failures = extract_playwright_failures(raw_results)
        for idx, fail in enumerate(raw_failures, start=1):
            fid = f"QA-{idx:03d}"
            spec_rel = fail["file"]
            repro_cmd = f"npx playwright test -c {config_file} {spec_rel}"
            scaffold_path = generate_repro_scaffold(
                scaffold_dir=scaffold_dir,
                finding_id=fid,
                title=fail["title"],
                spec_file=spec_rel,
                error_message=fail["error"],
            )
            findings.append(
                QaFinding(
                    finding_id=fid,
                    severity="high",
                    title=fail["title"],
                    spec_file=spec_rel,
                    error_message=fail["error"][:1000],
                    video_paths=fail["videos"],
                    screenshot_paths=fail["screenshots"],
                    repro_command=repro_cmd,
                    repro_scaffold=str(scaffold_path),
                )
            )
    elif playwright_rc != 0:
        findings.append(
            QaFinding(
                finding_id="QA-001",
                severity="critical",
                title="Playwright QA runner exited without JSON results",
                spec_file=config_file,
                error_message=f"playwright exit code={playwright_rc}, results json missing",
                video_paths=[],
                screenshot_paths=[],
                repro_command=f"npx playwright test -c {config_file}",
                repro_scaffold=None,
            )
        )

    all_videos = sorted(str(p) for p in run_dir.rglob("*.webm"))
    all_shots = sorted(str(p) for p in run_dir.rglob("*.png"))
    funnel_evidence = (
        json.loads(evidence_path.read_text(encoding="utf-8")) if evidence_path.is_file() else None
    )

    findings_payload = {
        "run_id": run_id,
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "passed": playwright_rc == 0 and len(findings) == 0,
        "duration_sec": round(duration_sec, 2),
        "video_count": len(all_videos),
        "screenshot_count": len(all_shots),
        "videos": all_videos,
        "screenshots": all_shots,
        "funnel_evidence": funnel_evidence,
        "findings": [asdict(f) for f in findings],
    }

    findings_path = run_dir / "findings.json"
    findings_path.write_text(json.dumps(findings_payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    md_lines = [
        f"# Headless QA Verification Report ({run_id})",
        "",
        f"- Status: {'PASS (0 findings)' if findings_payload['passed'] else f'FAIL ({len(findings)} finding(s))'}",
        f"- Duration: {duration_sec:.2f}s",
        f"- Recorded videos (.webm): {len(all_videos)}",
        f"- Screenshots (.png): {len(all_shots)}",
        "",
    ]

    if funnel_evidence and isinstance(funnel_evidence.get("steps"), list):
        md_lines.extend(
            [
                "## Core Funnel UX Telemetry",
                "",
                "| Step | Visible Buttons | Overflow X (px) | Safe Zone Coverage | Copy Violations |",
                "|---|---:|---:|---:|---:|",
            ]
        )
        for st in funnel_evidence["steps"]:
            md_lines.append(
                f"| `{st.get('step', '')}` | {st.get('visibleButtonCount', '-')} | "
                f"{st.get('pageOverflowX', '-')} | {st.get('safeZoneCoveragePct', '-')}% | "
                f"{len(st.get('mixedEnglishViolations', []))} |"
            )
        md_lines.append("")

    if findings:
        md_lines.extend(["## Findings & Improvement Loop Next Steps", ""])
        for f in findings:
            md_lines.extend(
                [
                    f"### {f.finding_id}: {f.title} ({f.severity})",
                    f"- Spec: `{f.spec_file}`",
                    f"- Repro command: `{f.repro_command}`",
                    f"- Regression scaffold: `{f.repro_scaffold}`",
                    f"- Error summary: `{f.error_message.splitlines()[0] if f.error_message else ''}`",
                    "",
                ]
            )
        md_lines.extend(
            [
                "### Improvement Cycle",
                "1. Inspect recorded video, screenshots, and `findings.json` to fix the root cause.",
                "2. Promote the scaffold from `repro_scaffolds/` into `e2e/`.",
                "3. Re-run `qa_loop.py` until 0 findings remain.",
                "",
            ]
        )
    else:
        md_lines.extend(["## Verdict", "All headless QA checks passed with video and screenshot evidence.", ""])

    report_md_path = run_dir / "qa_report.md"
    report_md_path.write_text("\n".join(md_lines), encoding="utf-8")
    return findings, findings_path, report_md_path


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generic headless Playwright QA & improvement loop runner")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path.cwd(), help="Target repository root")
    parser.add_argument("--config", default="playwright.qa.config.ts", help="Playwright QA config relative to root")
    parser.add_argument("--out-dir", type=pathlib.Path, default=None, help="Output base directory (default: <root>/artifacts/qa-loop)")
    parser.add_argument("--build-script", default="build", help="npm script to run before QA unless --skip-build")
    parser.add_argument("--skip-build", action="store_true", help="Skip production build step")
    parser.add_argument("--spec", default=None, help="Optional single spec file to execute")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    base_out = args.out_dir.resolve() if args.out_dir else (root / "artifacts" / "qa-loop")
    run_id = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
    run_dir = base_out / run_id
    shots_dir = run_dir / "screenshots"
    results_path = run_dir / "playwright_results.json"
    evidence_path = run_dir / "e2e_evidence.json"
    run_dir.mkdir(parents=True, exist_ok=True)

    npm_bin = "npm.cmd" if os.name == "nt" else "npm"
    npx_bin = "npx.cmd" if os.name == "nt" else "npx"

    if not args.skip_build:
        print(f"[INFO] Running npm run {args.build_script} before headless QA...")
        b_proc = subprocess.run([npm_bin, "run", args.build_script], cwd=str(root), check=False)
        if b_proc.returncode != 0:
            print("[ERROR] Build failed before QA loop could start.", file=sys.stderr)
            return 1

    port = pick_free_port()
    env = os.environ.copy()
    env["PLAYWRIGHT_PORT"] = str(port)
    env["QA_LOOP_OUT_DIR"] = str(run_dir)
    env["QA_LOOP_SHOTS_DIR"] = str(shots_dir)
    env["QA_LOOP_EVIDENCE_PATH"] = str(evidence_path)

    pw_cmd = [npx_bin, "playwright", "test", "-c", args.config]
    if args.spec:
        pw_cmd.append(args.spec)

    print(f"[INFO] Running headless Playwright QA (port={port}, out={run_dir})...")
    t0 = time.perf_counter()
    pw_proc = subprocess.run(pw_cmd, cwd=str(root), env=env, check=False)
    duration = time.perf_counter() - t0

    findings, findings_path, report_md_path = build_findings_and_report(
        run_dir=run_dir,
        run_id=run_id,
        playwright_rc=pw_proc.returncode,
        config_file=args.config,
        results_path=results_path,
        evidence_path=evidence_path,
        duration_sec=duration,
    )

    if findings or pw_proc.returncode != 0:
        print(
            f"[ERROR] QA loop detected {len(findings)} finding(s). "
            f"Report: {report_md_path} / Findings: {findings_path}",
            file=sys.stderr,
        )
        return 1

    print(f"[DONE] QA loop PASS in {duration:.2f}s. Report: {report_md_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
