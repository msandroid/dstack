/**
 * Generic 4-Domain Game Property-Based Testing Starter (fast-check v5+)
 * Replace the sample pure functions below with imports from your game engine.
 *
 * @pbt-domain save_roundtrip
 * @pbt-domain economy_progression
 * @pbt-domain probability_formulas
 * @pbt-domain state_machine
 */
import * as fc from "fast-check";
import { describe, expect, it } from "vitest";

const PBT_RUNS = (() => {
  const raw = Number(process.env.PBT_RUNS || "250");
  return Number.isFinite(raw) && raw >= 50 ? Math.floor(raw) : 250;
})();

interface SampleGameState {
  day: number;
  funds: number;
  totalEarned: number;
  phase: "active" | "endless";
  sceneId: string;
}

const VALID_SCENES = ["title", "hub", "shop", "stage"] as const;

function serializeState(state: SampleGameState): string {
  return JSON.stringify(state);
}

function deserializeState(raw: string): SampleGameState {
  try {
    const parsed = JSON.parse(raw) as Partial<SampleGameState>;
    const funds =
      typeof parsed.funds === "number" && Number.isFinite(parsed.funds) && parsed.funds >= 0
        ? Math.floor(parsed.funds)
        : 0;
    const totalEarned =
      typeof parsed.totalEarned === "number" &&
      Number.isFinite(parsed.totalEarned) &&
      parsed.totalEarned >= funds
        ? Math.floor(parsed.totalEarned)
        : funds;
    const day =
      typeof parsed.day === "number" && Number.isInteger(parsed.day) && parsed.day >= 1
        ? parsed.day
        : 1;
    const sceneId =
      typeof parsed.sceneId === "string" &&
      (VALID_SCENES as readonly string[]).includes(parsed.sceneId)
        ? parsed.sceneId
        : "hub";
    return {
      day,
      funds,
      totalEarned,
      phase: parsed.phase === "endless" ? "endless" : "active",
      sceneId
    };
  } catch {
    return { day: 1, funds: 0, totalEarned: 0, phase: "active", sceneId: "hub" };
  }
}

function applyTransaction(state: SampleGameState, earn: number, spend: number): SampleGameState {
  const safeEarn = Math.max(0, Math.floor(earn));
  const safeSpend = Math.max(0, Math.floor(spend));
  const withEarn = state.funds + safeEarn;
  const nextFunds = withEarn >= safeSpend ? withEarn - safeSpend : withEarn;
  return {
    ...state,
    funds: nextFunds,
    totalEarned: state.totalEarned + safeEarn
  };
}

function computeRatePct(basePct: number, bonusPct: number, guaranteed: boolean): number {
  if (guaranteed) return 100;
  return Math.max(0, Math.min(99, Math.round(basePct + bonusPct)));
}

describe("Game Property Invariants (Template)", () => {
  it("save_roundtrip: valid states round-trip cleanly and malformed JSON never throws", () => {
    fc.assert(
      fc.property(
        fc.record({
          day: fc.integer({ min: 1, max: 999 }),
          funds: fc.integer({ min: 0, max: 10_000_000 }),
          extraEarned: fc.integer({ min: 0, max: 10_000_000 }),
          phase: fc.constantFrom("active" as const, "endless" as const),
          sceneId: fc.constantFrom(...VALID_SCENES)
        }),
        ({ day, funds, extraEarned, phase, sceneId }) => {
          const state: SampleGameState = {
            day,
            funds,
            totalEarned: funds + extraEarned,
            phase,
            sceneId
          };
          const restored = deserializeState(serializeState(state));
          expect(restored).toEqual(state);
        }
      ),
      { numRuns: PBT_RUNS }
    );

    fc.assert(
      fc.property(fc.string({ maxLength: 120 }), (corrupt) => {
        const restored = deserializeState(corrupt);
        expect(restored.day).toBeGreaterThanOrEqual(1);
        expect(restored.funds).toBeGreaterThanOrEqual(0);
        expect(VALID_SCENES).toContain(restored.sceneId);
      }),
      { numRuns: PBT_RUNS }
    );
  });

  it("economy_progression: funds stay non-negative and totalEarned is monotonic", () => {
    fc.assert(
      fc.property(
        fc.integer({ min: 0, max: 1_000_000 }),
        fc.array(
          fc.record({
            earn: fc.integer({ min: 0, max: 200_000 }),
            spend: fc.integer({ min: 0, max: 500_000 })
          }),
          { minLength: 1, maxLength: 15 }
        ),
        (startFunds, txs) => {
          let state: SampleGameState = {
            day: 1,
            funds: startFunds,
            totalEarned: startFunds,
            phase: "active",
            sceneId: "hub"
          };
          for (const tx of txs) {
            const prevEarned = state.totalEarned;
            state = applyTransaction(state, tx.earn, tx.spend);
            expect(state.funds).toBeGreaterThanOrEqual(0);
            expect(state.totalEarned).toBeGreaterThanOrEqual(prevEarned);
          }
        }
      ),
      { numRuns: PBT_RUNS }
    );
  });

  it("probability_formulas: rates are bounded, monotonic in bonuses, and guaranteed=100", () => {
    fc.assert(
      fc.property(
        fc.integer({ min: 0, max: 80 }),
        fc.integer({ min: 0, max: 40 }),
        fc.integer({ min: 0, max: 40 }),
        (base, b1, b2) => {
          const low = Math.min(b1, b2);
          const high = Math.max(b1, b2);
          const rLow = computeRatePct(base, low, false);
          const rHigh = computeRatePct(base, high, false);
          expect(rLow).toBeGreaterThanOrEqual(0);
          expect(rHigh).toBeLessThanOrEqual(99);
          expect(rLow).toBeLessThanOrEqual(rHigh);
          expect(computeRatePct(base, low, true)).toBe(100);
        }
      ),
      { numRuns: PBT_RUNS }
    );
  });

  it("state_machine: arbitrary scene transitions always stay within valid scenes", () => {
    fc.assert(
      fc.property(
        fc.array(fc.constantFrom(...VALID_SCENES), { minLength: 1, maxLength: 20 }),
        (targets) => {
          let current: string = "title";
          for (const next of targets) {
            current = next;
            expect(VALID_SCENES).toContain(current);
          }
        }
      ),
      { numRuns: PBT_RUNS }
    );
  });
});
