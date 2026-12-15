import Game
-- fv_check.sh がこの出力を読み 標準3公理以外（sorryAx ofReduceBool 独自 axiom）があれば失敗にする
#print axioms Game.integrity
-- 型固定: 監査する定理が凍結した主張そのものを証明していること（#print axioms する定理ごとに1行必須）
example : Game.Integrity := Game.integrity
