/-!
# 凍結仕様（Trust Root）雛形 — AI はここを編集しない

手順（SKILL.md ステップ2）を日本語で先に埋める:
  不変条件（1文）: <例: 体力は 0 以上 最大値以下に保たれる>
  状態変数: <hp maxHp>
  初期状態: <hp = maxHp = 100>
  遷移: <damage heal>
  禁止状態: <hp < 0 または hp > maxHp>
抽象化しないもの（証明境界の外）: <演出 UI 乱数 …>
前提: <ダメージ量・回復量は自然数 …>

承認後 `fv_check.sh freeze <dir>` で凍結する。以後の変更は人間の再承認が必要。
注意: Float と partial def は証明できない。整数・有理数・全域関数で書く。
-/
namespace Game

structure State where
  hp    : Int
  maxHp : Int
  deriving Repr

inductive Action where
  | damage (n : Nat)
  | heal (n : Nat)
  deriving Repr

def step (s : State) : Action → State
  | .damage n => { s with hp := max 0 (s.hp - n) }
  | .heal n   => { s with hp := min s.maxHp (s.hp + n) }

def run (s : State) (as : List Action) : State := as.foldl step s

def Inv (s : State) : Prop := 0 ≤ s.hp ∧ s.hp ≤ s.maxHp

def init : State := { hp := 100, maxHp := 100 }

/-- 主張（凍結）。 -/
def Integrity : Prop := ∀ (as : List Action), Inv (run init as)

end Game
