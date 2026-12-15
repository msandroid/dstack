/**
 * 実コードとのブリッジ（差分ではなく性質のランダム検査 / Cedar 型の第2層）
 *
 * Lean で証明した不変条件「所持金は 0 円未満にならない」を
 * ConcafeLife の本物の engine.ts に対してランダム操作列で検査する。
 * 併せて Lean モデルの前提（価格・費用は 0 以上の整数）をマスターデータで検査する。
 *
 * 実行: CONCAFE_ROOT=/path/to/ConcafeLife npx tsx money_bridge.mts [runs] [steps] [seed]
 * 終了コード: 0=違反なし 1=違反あり 2=実行エラー
 *
 * 空振り対策: 例外を投げた遷移 整数でない所持金 一度も所持金を動かさなかった操作（所持金を動かす操作のみ）は
 * 違反として扱う（「違反0件」が実は何も試していなかった を防ぐ）
 */
import { pathToFileURL } from "node:url";
import path from "node:path";
import fs from "node:fs";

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
chk("ARCADE_PLAY_COST", E.ARCADE_PLAY_COST);
chk("CONTRACT_REWARD_YEN", E.CONTRACT_REWARD_YEN); // earn 側も Lean の Nat 前提（負なら所持金が減る）
for (const m of L.CAFE_MENUS) chk(`cafeMenu:${m.id}.priceYen`, m.priceYen);
// 出荷版（UE C++）が読むマスターデータ JSON も同じ前提を満たすこと（TS 正本から書き出されたもの）
const ueData = path.join(root, "unreal/ConcafeLife/Content/Data");
let ueFields = 0;
if (fs.existsSync(ueData)) {
  const moneyKey = /^(price|priceYen|entryFee|drinkFee|chekiFee|champagneFee|costYen|arcadePlayCost|contractRewardYen|marriageRingPrice|baseShiftPay|payPer\w+|rewardYen|changeStepYen)$/;
  const walk = (o: unknown, where: string): void => {
    if (Array.isArray(o)) { o.forEach((x, i) => walk(x, `${where}[${i}]`)); return; }
    if (o && typeof o === "object") for (const [k, v] of Object.entries(o)) {
      if (moneyKey.test(k) && (typeof v !== "object" || v === null)) { ueFields++; chk(`ue:${where}.${k}`, v); }
      else walk(v, `${where}.${k}`);
    }
  };
  for (const f of fs.readdirSync(ueData).filter((f) => f.endsWith(".json")).sort())
    walk(JSON.parse(fs.readFileSync(path.join(ueData, f), "utf8")), f);
} else {
  priceIssues.push(`ue data dir not found: ${ueData}`);
}
console.log(`[precondition] ue json money fields=${ueFields}`);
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

// 所持金を動かす操作（engine.ts で money を書く関数）。これらは 1 回以上所持金を実際に動かさないと空振り扱い
const moneyMovers = new Set(["buyBook", "upgradeDishTool", "moveHome", "buyStoreSupply", "completeDishShift",
  "completeConstructionShift", "completeCashierShift", "recordArcadeGame", "completeDateOuting", "startConcafeSession",
  "orderShopOption", "giveGiftToHeroine", "proposeToHeroine", "advancePregnancies"]);
const calls = new Map<string, number>(), moved = new Map<string, number>();
let violations = 0, errors = 0, total = 0, minMoney = Infinity, nonInteger = 0;
const thrownSamples: string[] = [];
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
    calls.set(name, (calls.get(name) ?? 0) + 1);
    try { next = f(s); } catch (e) { errors++; if (thrownSamples.length < 3) thrownSamples.push(`${name}: ${String(e)}`); continue; }
    total++;
    if (next.money !== before) moved.set(name, (moved.get(name) ?? 0) + 1);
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
// 境界検査: ランダム列では求婚（指輪 150万円）がほとんど成立しないので 境界の所持金で直接当てる
let boundaryChecks = 0;
{
  const P: number = E.MARRIAGE_RING_PRICE;
  for (const id of heroIds) {
    for (const m of [0, P - 1, P, P + 1]) {
      const base = E.createInitialGameState("bridge-boundary", 7);
      const prog = base.heroines[id];
      if (!prog) continue;
      const s0 = { ...base, money: m, ownedRingCount: 0, heroines: { ...base.heroines, [id]: { ...prog, bondPoints: 320, married: false } } };
      calls.set("proposeToHeroine", (calls.get("proposeToHeroine") ?? 0) + 1);
      let n;
      try { n = E.proposeToHeroine(s0, id); } catch (e) { errors++; if (thrownSamples.length < 3) thrownSamples.push(`boundary propose: ${String(e)}`); continue; }
      boundaryChecks++;
      if (n.money !== m) moved.set("proposeToHeroine", (moved.get("proposeToHeroine") ?? 0) + 1);
      // 払えるときだけ払う。成婚で契約節目ボーナスが入ることがある（Lean では propose の後の earn に当たる）
      const expectPaid = m >= P;
      const okPaid = n.money === m - P || n.money === m - P + E.CONTRACT_REWARD_YEN;
      if (!(Number.isInteger(n.money) && n.money >= 0) || (expectPaid ? !okPaid : n.money !== m)) {
        violations++;
        if (firstViolation.length === 0) firstViolation.push(`boundary propose heroine=${id} money=${m} -> ${n.money}`);
      }
    }
  }
}
console.log(`[boundary] propose ring price checks=${boundaryChecks}`);
ED.setTrialEditionForTest(null);
console.log(`[bridge] runs=${runs} steps/run=${steps} transitions=${total} thrown=${errors} minMoney=${minMoney} nonIntegerMoney=${nonInteger}`);
const unexercised: string[] = [];
for (const [name] of actions) {
  const c = calls.get(name) ?? 0, m = moved.get(name) ?? 0;
  console.log(`[coverage] ${name} calls=${c} moneyMoved=${m}`);
  if (moneyMovers.has(name) && m === 0) unexercised.push(name);
}
if (violations > 0) {
  console.log(`[bridge] VIOLATION 所持金が負 または 境界の期待と不一致 count=${violations}`);
  for (const l of firstViolation) console.log(`  ${l}`);
}
if (errors > 0) { console.log(`[bridge] FAIL thrown=${errors}`); for (const t of thrownSamples) console.log(`  ${t}`); }
if (nonInteger > 0) console.log(`[bridge] FAIL nonIntegerMoney=${nonInteger}（Lean モデルは整数）`);
if (unexercised.length > 0) console.log(`[bridge] FAIL 所持金を一度も動かさなかった操作: ${unexercised.join(" ")}`);
const fail = violations > 0 || priceIssues.length > 0 || errors > 0 || nonInteger > 0 || unexercised.length > 0;
process.exit(fail ? 1 : 0);
