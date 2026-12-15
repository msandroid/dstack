import Game.Spec
/-! # 証明（AI が編集してよい）。主張は Spec.lean の定義をそのまま使う。 -/
namespace Game

theorem inv_step (s : State) (a : Action) (h : Inv s) : Inv (step s a) := by
  unfold Inv at *
  cases a with
  | damage n => simp only [step]; omega
  | heal n   => simp only [step]; omega

theorem run_inv (s : State) (as : List Action) (h : Inv s) : Inv (run s as) := by
  induction as generalizing s with
  | nil => simpa [run] using h
  | cons a as ih => exact ih (step s a) (inv_step s a h)

theorem integrity : Integrity := fun as => run_inv init as (by unfold Inv init; decide)

end Game
