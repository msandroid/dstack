---
name: game-verification-loop
description: >-
  Game-agnostic 5-layer agent verification and improvement loop architecture
  (Lean behavioral test quality audit + /tdd rules, Fast Oxlint + cached ESLint +
  incremental tsc + 3-tier speed budget, fast-check Property-Based Testing,
  Lean 4 x TLA+ formal differential oracle + cross-engine golden parity,
  and Headless Playwright / agent-qa video QA -> automatic regression scaffold loop).
  Use whenever setting up, auditing, accelerating, or improving automated testing,
  QA, or agent verification loops in ANY game repository while maintaining strict
  project isolation.
---

# Universal Game Verification & Improvement Loop (`game-verification-loop`)

Applies the 5-layer agent verification loop (Lean, Fast, Property Testing, Formal Verification,
and Computer-Use Headless QA) to **any** game project without cross-repo code or asset leakage.

## Bundled Scripts & Templates

All scripts accept `--root <path>` so they can run directly from the plugin directory against any
target repository, or be copied into `<repo>/scripts/verify/`.

| Path | Role |
| --- | --- |
| `SPELLBOOK.md` | Copy-paste prompt spellbook for onboarding, daily fast loops, PBT exploration, headless QA loops, and pre-PR gates |
| `scripts/check_test_quality.py` | Layer 1: Lean test quality & coupling ratchet gate (blocks snapshots, skips, tautologies, zero-assertion tests, module mock-fests; checks required PBT domains) |
| `scripts/run_verify_loop.py` | Layer 2: Config-driven 3-tier parallel verification runner (`--tier fast` / `--tier deep`) with cache creation and JSON timing telemetry |
| `scripts/qa_loop.py` | Layer 5: Headless Playwright video QA -> `agent-qa`-compatible `findings.json` + Markdown report + automatic regression test scaffold generator |
| `scripts/tests/test_verification_kit.py` | Self-tests verifying all three generic scripts on isolated temp fixtures |
| `templates/test_quality_policy.json` | Default Lean test quality & coupling ratchet policy |
| `templates/.oxlintrc.json` | Fail-fast Rust Oxlint configuration for TypeScript/JS game repos |
| `templates/tdd-verification.md` | Agent behavioral testing rule (`/tdd` discipline) |
| `templates/verify_loop.config.json` | Declarative fast/deep tier configuration for `run_verify_loop.py` |
| `templates/property_invariants.template.test.ts` | `fast-check` v5 4-domain game invariant PBT starter |
| `templates/playwright.qa.config.template.ts` | Strictly headless Playwright QA config (`video: "on"`, `screenshot: "on"`, JSON reporter) |
| `templates/ci.verification-loop.yml` | Parallel GitHub Actions CI workflow with `.cache/eslint` + `.cache/tsc` caching and failure artifact upload |

## Strict Project Isolation Rule

- Never copy game-specific casts, economy constants, UI strings, assets, or engine bindings
  between repositories.
- First inventory existing scripts, tests, CI workflows, and hooks in the target repo so you extend
  existing guardrails rather than duplicating them.

## Implementation Workflow (5 Layers)

### Layer 1: Lean (Behavioral Test Quality & Pruning)
Agents mimic existing test patterns. Prevent brittle snapshot sprawl and mock-fests mechanically:
1. Copy `templates/test_quality_policy.json` to `<repo>/specs/test_quality_policy.json` and tune
   `test_globs`, `ratchet_ceilings` (set to current measured baseline, never inflated), and
   `pbt_requirements.required_domains`.
2. Copy `templates/tdd-verification.md` to `<repo>/.claude/rules/tdd-verification.md` (or `.cursor/rules/`).
3. Run the auditor:
   ```bash
   python scripts/check_test_quality.py --root <repo> --report
   ```
   Use `--prune` after removing legacy implementation-coupled tests to permanently tighten ceilings.

### Layer 2: Fast (Sub-10s Per-Turn Feedback & 3-Tier Speed Budget)
Split verification into three explicit tiers so agents stay in flow every turn:
1. Install `oxlint` and `fast-check`:
   ```bash
   npm install --save-dev oxlint fast-check
   ```
2. Copy `templates/.oxlintrc.json` to `<repo>/.oxlintrc.json` and configure `package.json`:
   - `lint:oxlint`: `oxlint -c .oxlintrc.json src e2e` (~15-50ms fail-fast)
   - `lint:eslint`: `eslint --cache --cache-location .cache/eslint/.eslintcache "src/**/*.{ts,tsx}"`
   - `lint`: `npm run lint:oxlint && npm run lint:eslint`
   - `typecheck`: `tsc --noEmit --incremental --tsBuildInfoFile .cache/tsc/tsconfig.tsbuildinfo`
   - Add `.cache/` and `artifacts/qa-loop/` to `.gitignore`, and exclude `artifacts/**` + `.cache/**`
     in `vite.config.ts` `test.exclude` so Vitest never picks up generated Playwright scaffolds.
3. Copy `templates/verify_loop.config.json` to `<repo>/.verify-loop.json` and wire:
   - **Tier 1 (`verify:fast` — target 3-10s warm)**: Parallel static phase (hygiene, test quality,
     docs/UI checks, Oxlint) -> parallel compile/test phase (cached ESLint, incremental `tsc`,
     Vitest with fast PBT budget `PBT_RUNS=250`).
   - **Tier 2 (`verify:deep` — pre-PR / pre-release)**: Full `verify:fast` + high-iteration PBT
     (`PBT_RUNS=2000+`) + production build + script tests + formal differential oracle + headless
     E2E + adversarial diff audit + optional native engine build/tests.
   - **CI & Hooks**: Adapt `templates/ci.verification-loop.yml` for parallel jobs with
     `.cache/eslint` and `.cache/tsc` caching, and hook fast static checks into `.githooks/pre-commit`
     and agent Stop hooks (with 2-strike deduplication).

### Layer 3: Property-Based Testing (`fast-check`)
Adapt `templates/property_invariants.template.test.ts` (`import * as fc from "fast-check"` in v5+)
and verify 4 core game invariant domains across 250 (fast) / 2,000+ (deep) generated inputs:
1. **`save_roundtrip`**: Arbitrary valid game states survive save -> load without `NaN` or data loss;
   arbitrary corrupted/malformed JSON never crashes load and yields a bounded valid state.
2. **`economy_progression`**: Arbitrary action sequences keep currency non-negative and finite,
   cumulative earnings monotonically non-decreasing, and milestone rewards idempotent.
3. **`probability_formulas`**: Rates remain bounded integers,
   guaranteed-win flags strictly return 100%, and bonuses are monotonically non-decreasing.
4. **`state_machine`**: Arbitrary action sequences never transition to an
   unknown scene/state or leave bounded gauges out of range or `NaN`.

### Layer 4: Formal Verification & Cross-Engine Differential Parity
When a formal oracle (e.g., Lean 4 `game_formal_oracle` + TLA+ TLC models, or the `formal-integrity`
skill in `dstack`) is available:
1. Stream deterministic + randomized JSONL queries (`economy`, `probability`, `progression`,
   `catalog_fsm`, `submission`) to the oracle (1,000+ cases in < 1s) and assert 0 mismatches.
2. Run TLA+ TLC model checking on state-transition / save-durability / release-seal models.
3. For dual-runtime games (e.g., TypeScript spec engine + UE/C++, Unity/C#, Godot, or Rust runtime),
   export a deterministic shared golden JSON fixture from the spec runtime and assert 100% exact
   parity in the native runtime's automated test suite. Register the generator script in any
   derived-file diff guard so fixtures are regenerated rather than hand-edited.

### Layer 5: Headless Exploratory QA -> Improvement Closed Loop (`qa:loop`)
Always run browsers and game engines **strictly headless / offscreen** (Playwright `headless: true`,
Unreal `-RenderOffscreen -unattended`, never stealing user desktop focus):
1. Copy `templates/playwright.qa.config.template.ts` to `<repo>/playwright.qa.config.ts` and author
   a core player funnel E2E spec (title -> new game -> core loop -> save persistence across reload)
   capturing `console.error`, uncaught `pageerror`, screenshots, and UX invariants (overflow, button
   count, safe-zone occlusion, UI copy cleanliness).
2. Run the closed QA loop:
   ```bash
   python scripts/qa_loop.py --root <repo> --config playwright.qa.config.ts
   ```
3. On any failure, inspect the generated video (`.webm`), screenshots (`.png`), `findings.json`
   (compatible with `agent-qa` MCP evidence ledgers), `qa_report.md`, and auto-generated minimal
   regression scaffold in `repro_scaffolds/`. Fix the root cause, promote the regression test into
   `e2e/`, and re-run `qa_loop.py` until 0 findings remain.

## Verification Checklist Before Marking Complete
- [ ] `verify:fast` runs warm in <= 10s with 0 errors.
- [ ] `check_test_quality.py` passes with 0 snapshot/mock/skip/tautology violations and all PBT domains present.
- [ ] `fast-check` passes both fast (`250`) and deep (`2000+`) run budgets.
- [ ] Formal differential oracle + TLA+ TLC + cross-engine native test pass with 0 mismatches (when applicable).
- [ ] `qa_loop.py` completes headlessly with video/screenshot evidence and 0 findings.
- [ ] Repository SSOT docs (`CODEBASE_MAP.md`, `TASKS.md`, etc.) are synchronized.

## Companion Skills (User-POV Verification)
- For repository-specific user-POV drive harnesses (`verify-<app>`) and Feature Maps, pair this 5-layer gate kit with `create-verification-skill` / `maintain-verification-skill` and `docs/verification-spellbook.md` in `msandroid/dstack`.
