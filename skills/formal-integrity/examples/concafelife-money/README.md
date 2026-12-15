# 実証: ConcafeLife 所持金不変条件

**不変条件（1文）: 所持金は ゲーム中のどの操作の後も 0円未満にならない**

対象: msandroid/ConcafeLife `src/game/engine.ts`（検証時のコミットは `evidence/meta.txt`）

## 層

| 層 | ファイル | 保証 |
| --- | --- | --- |
| 無界の形式証明（Lean 4） | `lean/ConcafeMoney/Spec.lean`（凍結）`Proofs.lean` | 任意長・任意価格の操作列で所持金 ≥ 0（帰納的不変条件） |
| ゲート | `../../scripts/fv_check.sh lean lean` | 凍結照合 禁止トークン ビルド 標準3公理のみ |
| 実コードブリッジ | `bridge/money_bridge.mts` | 本物の engine.ts を 300 本 × 200 手ランダム実行し所持金 ≥ 0 / 価格マスターが 0 以上の整数 |
| 負の対照 | `mutations/*.json` | モデル 4 件 ゲート 4 件 実コード 4 件 すべて検出 |

## Lean モデルと engine.ts の対応

| Lean `Action` | engine.ts の関数 |
| --- | --- |
| `spend price`（残高 < 価格なら何もしない） | buyBook upgradeDishTool moveHome buyStoreSupply completeDateOuting startConcafeSession orderShopOption giveGiftToHeroine |
| `earn amount` | completeDishShift completeConstructionShift completeCashierShift applyContractMilestone |
| `settleStore gross expenses`（純利益 = max 8000 (売上 − 経費)） | settleDailyStoreBusiness（advancePregnancies から呼ばれる） |
| `arcade cost prize` | recordArcadeGame |
| `propose ringPrice`（指輪在庫→消費 / なければ払えるときだけ払う） | proposeToHeroine giveGiftToHeroine（指輪） |

証明境界の外: 所持金以外の状態 乱数 演出 UI。前提（価格・費用は 0 以上の整数）はブリッジがマスターデータで検査する。
Lean モデルは抽象なので 新しく所持金を動かす関数を engine.ts に足したら この対応表とブリッジの操作一覧に足すこと。

## 実行

```bash
../../scripts/fv_setup.sh
CONCAFE_ROOT=/path/to/ConcafeLife ./run_all.sh   # 生ログは evidence/
```
