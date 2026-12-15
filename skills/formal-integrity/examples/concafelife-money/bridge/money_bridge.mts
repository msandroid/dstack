/**
 * 実コードとのブリッジ（差分ではなく性質のランダム検査 / Cedar 型の第2層）
 *
 * Lean で証明した不変条件「所持金は 0 円未満にならない」を
 * ConcafeLife の本物の engine.ts に対してランダム操作列で検査する。
 * 併せて Lean モデルの前提（価格・費用は 0 以上の整数）をマスターデータで検査する。
 *
 * 実行: CONCAFE_ROOT=/path/to/ConcafeLife npx tsx money_bridge.mts [runs] [steps] [seed]
 * 終了コード: 0=違反なし 1=違反あり 2=実行エラー
 */
import { pathToFileURL } from "node:url";
import path from "node:path";

const root = process.env.CONCAFE_ROOT;
if (!root) { console.error("CONCAFE_ROOT が未設定"); process.exit(2); }
const imp = (p: string) => import(pathToFileURL(path.join(root, p)).href);

const runs = Number(process.argv[2] ?? 300);
const steps = Number(process.argv[3] ?? 200);
let seed = Number(process.argv[4] ?? 20261215) >>> 0;
const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 2 ** 32; };
const ri = (n: number) => Math.floor(rnd() * n);
const pick = <T,>(xs: readonly T[]): T => xs[ri(xs.length)];

const E = await imp("src/game/engine.ts");
const L = await imp("src/data/lifeContent.ts");
const S = await imp("src/data/shopsAndCast.ts");
const D = await imp("src/data/dateCourses.ts");
const ED = await imp("src/data/editionConfig.ts");

// ---- 前提検査: 価格・費用は 0 以上の整数 ----
const priceIssues: string[] = [];
const chk = (label: string, v: unknown) => {
  if (typeof v !== "number" || !Number.isInteger(v) || v < 0) priceIssues.push(`${label}=${String(v)}`);
};
for (const b of L.BOOKS) chk(`book:${b.id}.price`, b.price);
for (const t of L.DISH_TOOLS) chk(`dishTool:${t.level}.price`, t.price);
for (const h of L.HOME_TIERS) chk(`home:${h.tier}.price`, h.price);
for (const g of L.GIFTS) chk(`gift:${g.id}.price`, g.price);
for (const [k, v] of Object.entries(L.SUPPLY_PRICES)) chk(`supply:${k}`, v);
for (const s of S.SHOPS) for (const f of ["entryFee", "drinkFee", "chekiFee", "champagneFee"]) chk(`shop:${s.id}.${f}`, s[f]);
for (const c of D.DATE_COURSES) chk(`date:${c.id}.costYen`, c.costYen);
chk("MARRIAGE_RING_PRICE", E.MARRIAGE_RING_PRICE);
console.log(`[precondition] price fields checked, issues=${priceIssues.length}`);
for (const i of priceIssues) console.log(`  PRICE_ISSUE ${i}`);

// ---- 操作: 所持金を動かす exported 関数を全部ランダムに呼ぶ ----
const heroIds: string[] = S.HEROINES.map((h: { id: string }) => h.id);
const actions: Array<[string, (s: any) => any]> = [
  ["buyBook", (s) => E.buyBook(s, pick(L.BOOKS).id)],
  ["upgradeDishTool", (s) => E.upgradeDishTool(s, pick(L.DISH_TOOLS).level)],
  ["moveHome", (s) => E.moveHome(s, pick(L.HOME_TIERS).tier)],
  ["buyStoreSupply", (s) => E.buyStoreSupply(s, pick(["staminaDrink", "ovulationBoost", "upgradeStore"] as const))],
  ["completeDishShift", (s) => E.completeDishShift(s, ri(60), ri(30), ri(5)).nextState],
  ["completeConstructionShift", (s) => E.completeConstructionShift(s, ri(40), ri(20), ri(5)).nextState],
  ["completeCashierShift", (s) => E.completeCashierShift(s, ri(40), ri(20), ri(5)).nextState],
  ["recordArcadeGame", (s) => E.recordArcadeGame(s, pick(heroIds), ri(20000))],
  ["completeDateOuting", (s) => E.completeDateOuting(s, pick(heroIds), pick(D.DATE_COURSES).id, ri(3) as 0 | 1 | 2, pick(["to_night", "companion_shop", "direct_takeout"] as const)).nextState],
  ["startConcafeSession", (s) => { const h = pick(S.HEROINES) as { id: string; shopId: string }; return E.startConcafeSession(s, h.shopId, h.id); }],
  ["orderShopOption", (s) => E.orderShopOption(s, pick(["drink", "cheki", "champagne", "redraw"] as const))],
  ["giveGiftToHeroine", (s) => E.giveGiftToHeroine(s, pick(L.GIFTS).id, pick(heroIds))],
  ["proposeToHeroine", (s) => E.proposeToHeroine(s, pick(heroIds))],
  ["advancePregnancies", (s) => E.advancePregnancies(s)],
  ["restAtHome", (s) => E.restAtHome(s)],
  ["endConcafeSession", (s) => E.endConcafeSession(s)],
  ["toggleCastStoreShift", (s) => E.toggleCastStoreShift(s, pick(heroIds))],
  ["selectStoreMenu", (s) => E.selectStoreMenu(s, pick(L.CAFE_MENUS).id)],
];

let violations = 0, errors = 0, total = 0, minMoney = Infinity, nonInteger = 0;
const firstViolation: string[] = [];
for (let r = 0; r < runs; r++) {
  ED.setTrialEditionForTest(r % 4 === 0);
  let s = E.createInitialGameState("bridge", 1000 + r);
  // 境界を突くため 所持金を 0〜ランダムな小さい値から始める回を混ぜる（0 以上なら不変条件の前提を満たす）
  if (r % 2 === 1) s = { ...s, money: ri(3) === 0 ? 0 : ri(400000) };
  const trace: string[] = [];
  for (let k = 0; k < steps; k++) {
    const [name, f] = pick(actions);
    const before = s.money;
    let next;
    try { next = f(s); } catch (e) { errors++; continue; }
    total++;
    trace.push(`${name}: ${before} -> ${next.money}`);
    if (!Number.isInteger(next.money)) nonInteger++;
    if (!(Number.isFinite(next.money) && next.money >= 0)) {
      violations++;
      if (firstViolation.length === 0) firstViolation.push(`run=${r} step=${k}`, ...trace.slice(-6));
      break;
    }
    minMoney = Math.min(minMoney, next.money);
    s = next;
  }
}
ED.setTrialEditionForTest(null);
console.log(`[bridge] runs=${runs} steps/run=${steps} transitions=${total} thrown=${errors} minMoney=${minMoney} nonIntegerMoney=${nonInteger}`);
if (violations > 0) {
  console.log(`[bridge] VIOLATION money<0 count=${violations}`);
  for (const l of firstViolation) console.log(`  ${l}`);
}
process.exit(violations > 0 || priceIssues.length > 0 ? 1 : 0);
