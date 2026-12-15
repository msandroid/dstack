import ConcafeMoney
-- fv_check.sh がこの出力を読み 標準3公理以外（sorryAx ofReduceBool 独自 axiom）があれば失敗にする
#print axioms ConcafeMoney.money_never_negative
#print axioms ConcafeMoney.inv_inductive
-- 型固定: 監査する定理が凍結した主張そのものを証明していること（Proofs.lean で主張をすり替えると型が合わずに落ちる）
example : ConcafeMoney.MoneyNeverNegative := ConcafeMoney.money_never_negative
example : ConcafeMoney.InvInductive := ConcafeMoney.inv_inductive
