# 2026-12-16 精査の証跡（修正前のゲートで通ってしまった攻撃）

- `02_attacks_before.log` `02b_skipkernel.log`: 修正前の `fv_check.sh lean` に対する攻撃の生ログ
  - `attack_type_swap.txt`（主定理の型を True にすり替え）→ 修正前は `PASS`（GATE_EXIT=0）
  - `attack_skipkernel_IMPORT_LEAN.txt`（`debug.skipKernelTC` で型の合わない主定理を登録）→ 修正前は `PASS` かつ「公理なし」
  - 自作タクティクで `admitGoal` → 修正前も `#print axioms` の `sorryAx` で FAIL（監査は効いていた）
- 修正後は同じ攻撃を `mutations/gate.json` の G5 G6 G7 として常設し それぞれ 型固定 / leanchecker / 公理監査 の層で落ちる（`../mutate_gate.log`）
