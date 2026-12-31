#!/usr/bin/env python3
"""
Generic Lean Test Quality & Implementation-Coupling Auditor (check_test_quality.py)
===================================================================================
Mechanically enforces Lean behavioral testing discipline across any TS/JS/Playwright
game repository without project-specific hardcoding.

Checks:
  1. Hard ban on snapshot tests (toMatchSnapshot / toMatchInlineSnapshot)
  2. Hard ban on skipped or focused tests (skip / only / xit / xdescribe)
  3. Hard ban on tautology assertions (expect(true).toBe(true)) and zero-assertion files
  4. File-level ceiling on module mocks (vi.mock / jest.mock)
  5. Monotonic ratchet ceilings on implementation-coupling patterns
     (renderToStaticMarkup, innerHTML/outerHTML, spyOn, CSS regex assertions)
  6. Optional Property-Based Testing (fast-check) file & @pbt-domain tag coverage

Usage:
  python check_test_quality.py --root <repo_path>
  python check_test_quality.py --root <repo_path> --policy specs/test_quality_policy.json --report
  python check_test_quality.py --root <repo_path> --json
  python check_test_quality.py --root <repo_path> --prune
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import pathlib
import re
import sys
from typing import Any

SNAPSHOT_RE = re.compile(r"\b(?:toMatchSnapshot|toMatchInlineSnapshot)\s*\(")
SKIP_OR_ONLY_RE = re.compile(
    r"\b(?:(?:test|it|describe)\.(?:"
    + "skip"
    + "|"
    + "only"
    + "|"
    + "fixme"
    + "|"
    + "todo"
    + r")|x"
    + "it"
    + r"|x"
    + "describe"
    + r")\s*\("
)
TAUTOLOGY_RE = re.compile(
    r"expect\(\s*(?:true|false|1|0)\s*\)\.(?:toBe|toEqual)\(\s*(?:true|false|1|0)\s*\)"
)
MODULE_MOCK_RE = re.compile(r"\b(?:vi|jest)\.mock\s*\(")
RENDER_MARKUP_RE = re.compile(r"\brenderToStaticMarkup\s*\(")
DOM_HTML_RE = re.compile(r"\.(?:innerHTML|outerHTML)\b")
SPY_ON_RE = re.compile(r"\b(?:vi|jest)\.spyOn\s*\(")
CSS_CLASS_ASSERT_RE = re.compile(r"toMatch\(\s*/[^/\n]*(?:class=|style=|rgb\(|px)[^/\n]*/")
TEST_CASE_RE = re.compile(r"\b(?:it|test)(?:\.(?:each|concurrent|sequential|fails))?\s*\(")
ASSERTION_RE = re.compile(r"\b(?:expect|fc\.assert|assert(?:\.\w+)?)\s*\(")
FC_IMPORT_RE = re.compile(r"""from\s+["']fast-check["']""")
DOMAIN_TAG_RE = re.compile(r"@pbt-domain\s+([a-z0-9_-]+)")


@dataclass
class FileAudit:
    path: str
    lines: int
    test_cases: int
    assertions: int
    has_fast_check: bool
    pbt_domains: list[str]
    module_mocks: int
    render_to_static_markup: int
    dom_html_checks: int
    spy_on_calls: int
    css_class_assertions: int
    advisories: list[str]


def collect_test_files(root: pathlib.Path, globs: list[str]) -> list[pathlib.Path]:
    found: dict[str, pathlib.Path] = {}
    for pattern in globs:
        for path in sorted(root.glob(pattern)):
            if not path.is_file():
                continue
            if any(part in ("node_modules", "dist", ".cache", "artifacts") for part in path.parts):
                continue
            rel = path.relative_to(root).as_posix()
            found[rel] = path
    return [found[k] for k in sorted(found)]


REGEX_PREFIX_KEYWORDS = frozenset(
    {"return", "case", "throw", "in", "of", "typeof", "void", "delete", "yield", "await", "new", "else", "do"}
)
REGEX_PREFIX_CHARS = frozenset("=(,[{:;!?&|+-*%^~<>")


def _can_start_regex_literal(out_chars: list[str]) -> bool:
    idx = len(out_chars) - 1
    while idx >= 0 and out_chars[idx] in " \t\r\n":
        idx -= 1
    if idx < 0:
        return True
    ch = out_chars[idx]
    if ch in REGEX_PREFIX_CHARS:
        return True
    if ch.isalnum() or ch in "_$":
        end = idx + 1
        while idx >= 0 and (out_chars[idx].isalnum() or out_chars[idx] in "_$"):
            idx -= 1
        word = "".join(out_chars[idx + 1 : end])
        return word in REGEX_PREFIX_KEYWORDS
    return False


def strip_comments_preserving_lines(text: str) -> str:
    """Remove // and /* */ comments while preserving line numbers, strings, and regex literals."""
    out_chars: list[str] = []
    i = 0
    n = len(text)
    in_single = False
    in_double = False
    in_template = False
    in_regex = False
    in_regex_class = False
    while i < n:
        ch = text[i]
        nxt = text[i + 1] if i + 1 < n else ""
        if in_single:
            out_chars.append(ch)
            if ch == "\\" and i + 1 < n:
                out_chars.append(nxt)
                i += 2
                continue
            if ch == "'":
                in_single = False
            i += 1
            continue
        if in_double:
            out_chars.append(ch)
            if ch == "\\" and i + 1 < n:
                out_chars.append(nxt)
                i += 2
                continue
            if ch == '"':
                in_double = False
            i += 1
            continue
        if in_template:
            out_chars.append(ch)
            if ch == "\\" and i + 1 < n:
                out_chars.append(nxt)
                i += 2
                continue
            if ch == "`":
                in_template = False
            i += 1
            continue
        if in_regex:
            out_chars.append(ch)
            if ch == "\\" and i + 1 < n:
                out_chars.append(nxt)
                i += 2
                continue
            if ch == "\n":
                in_regex = False
                in_regex_class = False
            elif ch == "[" and not in_regex_class:
                in_regex_class = True
            elif ch == "]" and in_regex_class:
                in_regex_class = False
            elif ch == "/" and not in_regex_class:
                in_regex = False
            i += 1
            continue

        if ch == "/" and nxt == "/":
            while i < n and text[i] != "\n":
                i += 1
            continue
        if ch == "/" and nxt == "*":
            i += 2
            while i < n:
                if text[i] == "*" and i + 1 < n and text[i + 1] == "/":
                    i += 2
                    break
                if text[i] == "\n":
                    out_chars.append("\n")
                i += 1
            continue

        if ch == "'":
            in_single = True
        elif ch == '"':
            in_double = True
        elif ch == "`":
            in_template = True
        elif ch == "/" and nxt not in ("/", "*") and _can_start_regex_literal(out_chars):
            in_regex = True
            in_regex_class = False
        out_chars.append(ch)
        i += 1
    return "".join(out_chars)


def audit_repository(
    root: pathlib.Path,
    policy: dict[str, Any],
    require_pbt: bool = True,
) -> tuple[list[str], list[FileAudit], dict[str, int]]:
    errors: list[str] = []
    file_audits: list[FileAudit] = []

    hard_ban = policy.get("hard_ban_rules", {})
    ratchet = policy.get("ratchet_ceilings", {})
    advisory_cfg = policy.get("size_advisory", {})
    warn_lines = int(advisory_cfg.get("warn_file_lines", 1200))
    warn_cases = int(advisory_cfg.get("warn_test_cases_per_file", 80))

    totals = {
        "render_to_static_markup_calls": 0,
        "dom_html_string_checks": 0,
        "spy_on_calls": 0,
        "css_class_assertions": 0,
    }
    pbt_file_count = 0
    found_domains: set[str] = set()

    files = collect_test_files(root, list(policy.get("test_globs", [])))
    if not files:
        errors.append("[TEST_QUALITY] No test files matched policy test_globs.")
        return errors, file_audits, totals

    for path in files:
        rel = path.relative_to(root).as_posix()
        raw_text = path.read_text(encoding="utf-8", errors="replace")
        code_text = strip_comments_preserving_lines(raw_text)
        lines = raw_text.splitlines()
        code_lines = code_text.splitlines()

        if hard_ban.get("snapshots", True):
            for lineno, line in enumerate(code_lines, start=1):
                if SNAPSHOT_RE.search(line):
                    errors.append(
                        f"[SNAPSHOT_BANNED] {rel}:{lineno} uses snapshot assertions. "
                        "Replace with explicit behavioral invariant assertions."
                    )

        if hard_ban.get("skipped_or_only_tests", True):
            for lineno, line in enumerate(code_lines, start=1):
                if SKIP_OR_ONLY_RE.search(line):
                    errors.append(
                        f"[SKIP_OR_ONLY] {rel}:{lineno} contains a skipped or focused test. "
                        "Fix the implementation or test condition instead of disabling coverage."
                    )

        if hard_ban.get("tautology_assertions", True):
            for lineno, line in enumerate(code_lines, start=1):
                if TAUTOLOGY_RE.search(line):
                    errors.append(
                        f"[TAUTOLOGY] {rel}:{lineno} contains a constant tautology assertion. "
                        "Assert real computed outputs or state transitions."
                    )

        test_cases = len(TEST_CASE_RE.findall(code_text))
        assertions = len(ASSERTION_RE.findall(code_text))
        if hard_ban.get("zero_assertion_tests", True) and test_cases > 0 and assertions == 0:
            errors.append(
                f"[ZERO_ASSERTION] {rel} declares {test_cases} test case(s) with 0 assertions."
            )

        module_mocks = len(MODULE_MOCK_RE.findall(code_text))
        max_mocks = int(hard_ban.get("max_module_mocks_per_file", 0))
        if module_mocks > max_mocks:
            errors.append(
                f"[EXCESSIVE_MOCK] {rel} has {module_mocks} module mock(s) (max {max_mocks}). "
                "Prefer real domain functions or thin dependency injection."
            )

        render_markup = len(RENDER_MARKUP_RE.findall(code_text))
        dom_html = len(DOM_HTML_RE.findall(code_text))
        spy_on = len(SPY_ON_RE.findall(code_text))
        css_assert = len(CSS_CLASS_ASSERT_RE.findall(code_text))

        totals["render_to_static_markup_calls"] += render_markup
        totals["dom_html_string_checks"] += dom_html
        totals["spy_on_calls"] += spy_on
        totals["css_class_assertions"] += css_assert

        has_fc = bool(FC_IMPORT_RE.search(code_text))
        domains = sorted(set(DOMAIN_TAG_RE.findall(raw_text)))
        if has_fc:
            pbt_file_count += 1
            found_domains.update(domains)

        advisories: list[str] = []
        if len(lines) > warn_lines:
            advisories.append(
                f"Large test file ({len(lines)} lines > advisory {warn_lines}): consider splitting by domain."
            )
        if test_cases > warn_cases:
            advisories.append(
                f"High case count ({test_cases} > advisory {warn_cases}): consider folding cases into fast-check properties."
            )

        file_audits.append(
            FileAudit(
                path=rel,
                lines=len(lines),
                test_cases=test_cases,
                assertions=assertions,
                has_fast_check=has_fc,
                pbt_domains=domains,
                module_mocks=module_mocks,
                render_to_static_markup=render_markup,
                dom_html_checks=dom_html,
                spy_on_calls=spy_on,
                css_class_assertions=css_assert,
                advisories=advisories,
            )
        )

    for metric, actual in totals.items():
        ceiling = int(ratchet.get(metric, 0))
        if actual > ceiling:
            errors.append(
                f"[COUPLING_RATCHET] {metric}={actual} exceeds ceiling {ceiling}. "
                "Verify observable behavior or use real E2E tests instead of DOM/spy coupling."
            )

    if require_pbt:
        pbt_req = policy.get("pbt_requirements", {})
        min_pbt = int(pbt_req.get("min_pbt_files", 0))
        if pbt_file_count < min_pbt:
            errors.append(
                f"[PBT_MISSING] Found {pbt_file_count} fast-check test file(s); policy requires >= {min_pbt}."
            )
        for domain in pbt_req.get("required_domains", []):
            if domain not in found_domains:
                errors.append(
                    f"[PBT_DOMAIN_MISSING] Missing required '@pbt-domain {domain}' tag in fast-check tests."
                )

    return errors, file_audits, totals


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lean behavioral test quality and coupling auditor")
    parser.add_argument("--root", type=pathlib.Path, default=pathlib.Path.cwd(), help="Target repository root")
    parser.add_argument(
        "--policy",
        type=pathlib.Path,
        default=None,
        help="Path to test_quality_policy.json (default: <root>/specs/test_quality_policy.json)",
    )
    parser.add_argument("--report", action="store_true", help="Print per-file breakdown and advisories")
    parser.add_argument("--json", action="store_true", help="Emit JSON summary")
    parser.add_argument("--prune", action="store_true", help="Tighten ratchet ceilings down to measured totals")
    parser.add_argument("--allow-no-pbt", action="store_true", help="Skip required PBT file/domain checks")
    args = parser.parse_args(argv)

    root = args.root.resolve()
    policy_path = args.policy.resolve() if args.policy else (root / "specs" / "test_quality_policy.json")
    if not policy_path.is_file():
        print(f"[ERROR] Policy file not found: {policy_path}", file=sys.stderr)
        return 1

    policy = json.loads(policy_path.read_text(encoding="utf-8"))
    errors, audits, totals = audit_repository(root, policy, require_pbt=not args.allow_no_pbt)

    if args.prune and not errors:
        changed = False
        ratchet = policy.setdefault("ratchet_ceilings", {})
        for k, actual in totals.items():
            if int(ratchet.get(k, 0)) > actual:
                ratchet[k] = actual
                changed = True
        if changed:
            policy_path.write_text(json.dumps(policy, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"[DONE] Tightened ratchet ceilings in {policy_path}")

    total_tests = sum(a.test_cases for a in audits)
    total_lines = sum(a.lines for a in audits)
    advisories = [(a.path, msg) for a in audits for msg in a.advisories]

    if args.json:
        payload = {
            "passed": len(errors) == 0,
            "files_audited": len(audits),
            "total_test_cases": total_tests,
            "total_lines": total_lines,
            "coupling_totals": totals,
            "errors": errors,
            "advisories": [{"file": f, "message": m} for f, m in advisories],
            "files": [asdict(a) for a in audits],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0 if not errors else 1

    if args.report:
        print(f"[INFO] Test quality report: {len(audits)} files / {total_tests} cases / {total_lines} lines")
        for a in audits:
            pbt_tag = f" [PBT: {','.join(a.pbt_domains)}]" if a.has_fast_check else ""
            print(f"  - {a.path}: {a.lines} lines, {a.test_cases} cases, {a.assertions} assertions{pbt_tag}")
            for adv in a.advisories:
                print(f"      [ADVISORY] {adv}")

    if errors:
        print(f"[ERROR] Lean test quality violations ({len(errors)}):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"[OK] Lean test quality gate passed: {len(audits)} files / {total_tests} cases / "
        f"0 coupling violations / {len(advisories)} advisory(s)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
