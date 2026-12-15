# 実証: ConcafeLife 所持金不変条件

**不変条件（1文）: 所持金は ゲーム中のどの操作の後も 0円未満にならない**

対象: msandroid/ConcafeLife `src/game/engine.ts`（Web 参照版）と 出荷版 UE C++ `unreal/.../Game/ConcafeRules.cpp`（検証時のコミットは `evidence/meta.txt`）

## 層

| 層 | ファイル | 保証 |
| --- | --- | --- |
| 無界の形式証明（Lean 4） | `lean/ConcafeMoney/Spec.lean`（凍結）`Proofs.lean` | 任意長・任意価格の操作列で所持金 ≥ 0（帰納的不変条件） |
| ゲート | `../../scripts/fv_check.sh lean lean` | 凍結照合 禁止トークン ビルド 標準3公理のみ |
| 実コードブリッジ | `bridge/money_bridge.mts` | 本物の engine.ts を 300 本 × 200 手ランダム実行し所持金 ≥ 0 / 価格マスターが 0 以上の整数 |
| 棚卸し（ずれ検出） | `census/money_census.py` `census/census.json` | engine.ts と ConcafeRules.cpp で所持金を書き換える箇所が 対応表（下）と一致すること。関数が増えたら落ちる |
| 負の対照 | `mutations/*.json` | モデル 4 件 ゲート 7 件 実コード 5 件 棚卸し 2 件 すべて検出 |

## Lean モデルと実装の対応（機械可読版は `census/census.json`）

C++ 側は同名の PascalCase 関数（BuyBook など）が 1 対 1 に対応する。

| Lean `Action` | engine.ts の関数 |
| --- | --- |
| `spend price`（残高 < 価格なら何もしない） | buyBook upgradeDishTool moveHome buyStoreSupply completeDateOuting startConcafeSession orderShopOption giveGiftToHeroine |
| `earn amount` | completeDishShift completeConstructionShift completeCashierShift applyContractMilestone |
| `settleStore gross expenses`（純利益 = max 8000 (売上 − 経費)） | settleDailyStoreBusiness（advancePregnancies から呼ばれる） |
| `arcade cost prize` | recordArcadeGame |
| `propose ringPrice`（指輪在庫→消費 / なければ払えるときだけ払う） | proposeToHeroine giveGiftToHeroine（指輪） |

`restAtHome` `endConcafeSession` は `advancePregnancies` 経由で `settleStore` と `earn`（契約節目）を起こす。求婚の成立は `propose` の直後に `earn`（契約節目ボーナス）が続くことがある。

証明境界の外: 所持金以外の状態 乱数 演出 UI。前提（価格・費用・収入は 0 以上の整数）はブリッジが TS のマスターデータと UE が読む `Content/Data/*.json` の両方で検査する。

### どこまで保証しているか（2026-12-16 精査）

- Lean の定理が保証するのは「抽象モデルで 初期 35000 円から任意の操作列」まで。実装との一致は形式証明ではなく 棚卸し（書き換え箇所の一致）＋ブリッジ（TS 実装へのランダム検査と求婚の境界検査）で担保している。
- 出荷版の UE C++ は棚卸しで書き換え箇所の対応だけを機械的に見ている。C++ の残高確認そのものは UE の `ConcafeMonkeyTests`（`Money >= 0` を毎手検査）が担う。ブリッジは C++ を実行しない。
- セーブの取り込み（UE `ConcafeStateJson.cpp` の `money` 読み込み）は負の値を弾かない。改ざん・破損したセーブから始めると初期状態の前提が崩れる（範囲外 対策は ConcafeLife 側の課題）。
- Lean の `Int` は上限がない。C++ は `int64` JS は `number`（2^53 まで整数が正確）。ゲーム内の金額では到達しないので範囲外として扱う。

### ずれたとき

`census` が落ちたら 1) 新しい書き換えが Lean のどの Action に当たるか決める（当たらなければ仕様の変更＝人間承認と再凍結）2) この対応表とブリッジの操作一覧を直す 3) `census/census.json` を更新する。

## 実行

```bash
../../scripts/fv_setup.sh
CONCAFE_ROOT=/path/to/ConcafeLife ./run_all.sh   # 生ログは evidence/
```
