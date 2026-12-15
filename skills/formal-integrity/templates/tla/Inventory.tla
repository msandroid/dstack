---------------------------- MODULE Inventory ----------------------------
(* 雛形: ゲーム内在庫・トレードの並行整合性（TLA+ / TLC 全状態探索）
   不変条件（自然言語1文）: 在庫は負にならず 在庫と所持数の合計は常に初期在庫と等しい
   最小構成から始める（Players 2 人 Initial 1 個）。状態爆発したら Apalache か SYMMETRY。
   ミューテーション: Next の BuyAtomic(p) を Check(p) \/ Commit(p) に替えると反例が出る *)
EXTENDS Naturals, Integers, FiniteSets

CONSTANTS Players, Initial
VARIABLES stock, checked, owned
vars == <<stock, checked, owned>>

Init == /\ stock = Initial
        /\ checked = [p \in Players |-> FALSE]
        /\ owned = [p \in Players |-> 0]

BuyAtomic(p) == /\ stock > 0
                /\ stock' = stock - 1
                /\ owned' = [owned EXCEPT ![p] = @ + 1]
                /\ UNCHANGED checked

Check(p)  == /\ stock > 0 /\ ~checked[p]
             /\ checked' = [checked EXCEPT ![p] = TRUE]
             /\ UNCHANGED <<stock, owned>>
Commit(p) == /\ checked[p]
             /\ stock' = stock - 1
             /\ owned' = [owned EXCEPT ![p] = @ + 1]
             /\ checked' = [checked EXCEPT ![p] = FALSE]

Next == \E p \in Players : BuyAtomic(p)

Spec == Init /\ [][Next]_vars

RECURSIVE SumOwned(_)
SumOwned(S) == IF S = {} THEN 0 ELSE LET p == CHOOSE x \in S : TRUE IN owned[p] + SumOwned(S \ {p})

StockNonNegative == stock >= 0
Conserved == stock + SumOwned(Players) = Initial
TypeOK == stock \in Int /\ owned \in [Players -> Nat] /\ checked \in [Players -> BOOLEAN]
=============================================================================
