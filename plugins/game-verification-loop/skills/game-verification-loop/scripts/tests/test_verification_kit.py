"""Self-tests for the generic game-verification-loop kit scripts."""
from __future__ import annotations

import json
import pathlib
import sys
import tempfile
import unittest

SCRIPTS_DIR = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS_DIR))

import check_test_quality as ctq  # noqa: E402
import qa_loop  # noqa: E402
import run_verify_loop as rvl  # noqa: E402


class VerificationKitTests(unittest.TestCase):
    def test_check_test_quality_passes_clean_pbt_suite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            tf = root / "src" / "__tests__" / "invariants.test.ts"
            tf.parent.mkdir(parents=True, exist_ok=True)
            tf.write_text(
                "\n".join(
                    [
                        'import * as fc from "fast-check";',
                        'import { expect, it } from "vitest";',
                        "// @pbt-domain save_roundtrip",
                        'it("preserves integer identity", () => {',
                        "  fc.assert(fc.property(fc.integer(), (n) => n === n));",
                        "  expect(1 + 1).toBe(2);",
                        "});",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            policy = {
                "test_globs": ["src/**/*.test.ts"],
                "hard_ban_rules": {
                    "snapshots": True,
                    "skipped_or_only_tests": True,
                    "tautology_assertions": True,
                    "zero_assertion_tests": True,
                    "max_module_mocks_per_file": 0,
                },
                "ratchet_ceilings": {
                    "render_to_static_markup_calls": 0,
                    "dom_html_string_checks": 0,
                    "spy_on_calls": 0,
                    "css_class_assertions": 0,
                },
                "pbt_requirements": {
                    "min_pbt_files": 1,
                    "required_domains": ["save_roundtrip"],
                },
            }
            errors, audits, _ = ctq.audit_repository(root, policy)
            self.assertEqual(errors, [])
            self.assertEqual(len(audits), 1)

    def test_check_test_quality_blocks_antipatterns(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            tf = root / "src" / "__tests__" / "bad.test.ts"
            tf.parent.mkdir(parents=True, exist_ok=True)
            skip_stmt = "it." + "skip" + '("x", () => {});'
            tf.write_text(
                "\n".join(
                    [
                        'import { expect, it, vi } from "vitest";',
                        'vi.mock("../engine");',
                        'it("bad", () => {',
                        "  expect({}).toMatchSnapshot();",
                        "  expect(true).toBe(true);",
                        "});",
                        skip_stmt,
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            policy = {
                "test_globs": ["src/**/*.test.ts"],
                "hard_ban_rules": {
                    "snapshots": True,
                    "skipped_or_only_tests": True,
                    "tautology_assertions": True,
                    "zero_assertion_tests": True,
                    "max_module_mocks_per_file": 0,
                },
                "ratchet_ceilings": {},
            }
            errors, _, _ = ctq.audit_repository(root, policy, require_pbt=False)
            joined = "\n".join(errors)
            self.assertIn("[SNAPSHOT_BANNED]", joined)
            self.assertIn("[SKIP_OR_ONLY]", joined)
            self.assertIn("[TAUTOLOGY]", joined)
            self.assertIn("[EXCESSIVE_MOCK]", joined)

    def test_run_verify_loop_executes_config_tier_and_writes_telemetry(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            cfg = {
                "tiers": {
                    "fast": [
                        {
                            "name": "Fast-Static",
                            "parallel": True,
                            "checks": [
                                {"name": "step_a", "cmd": ["{python}", "-c", "print('a')"]},
                                {"name": "step_b", "cmd": ["{python}", "-c", "print('b')"]},
                            ],
                        }
                    ]
                }
            }
            cfg_path = root / ".verify-loop.json"
            cfg_path.write_text(json.dumps(cfg), encoding="utf-8")
            rc = rvl.main(["--root", str(root), "--tier", "fast"])
            self.assertEqual(rc, 0)
            report_path = root / ".cache" / "verify" / "last_fast.json"
            self.assertTrue(report_path.is_file())
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertTrue(report["passed"])
            self.assertEqual([c["name"] for c in report["checks"]], ["step_a", "step_b"])

    def test_qa_loop_generates_findings_and_repro_scaffold_on_failure(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            run_dir = pathlib.Path(tmp)
            results_path = run_dir / "playwright_results.json"
            evidence_path = run_dir / "e2e_evidence.json"
            results_path.write_text(
                json.dumps(
                    {
                        "suites": [
                            {
                                "file": "core-funnel-qa.spec.ts",
                                "specs": [
                                    {
                                        "title": "Core funnel reload persistence",
                                        "tests": [
                                            {
                                                "results": [
                                                    {
                                                        "status": "failed",
                                                        "error": {"message": "Resume button missing"},
                                                        "attachments": [
                                                            {"contentType": "video/webm", "path": "run.webm"}
                                                        ],
                                                    }
                                                ]
                                            }
                                        ],
                                    }
                                ],
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )
            findings, findings_path, report_path = qa_loop.build_findings_and_report(
                run_dir=run_dir,
                run_id="kit_test",
                playwright_rc=1,
                config_file="playwright.qa.config.ts",
                results_path=results_path,
                evidence_path=evidence_path,
                duration_sec=1.5,
            )
            self.assertEqual(len(findings), 1)
            self.assertTrue(findings_path.is_file())
            self.assertTrue(report_path.is_file())
            self.assertTrue(pathlib.Path(findings[0].repro_scaffold or "").is_file())


if __name__ == "__main__":
    unittest.main()
