import ConcafeMoney.Spec
/-!
# 証明（AI が編集してよいファイル）

主張は Spec.lean の `MoneyNeverNegative` / `InvInductive` をそのまま型に使う。
ここで主張を書き換えることはできない（型が一致しないとビルドが通らない）。
-/
namespace ConcafeMoney

theorem inv_inductive : InvInductive := by
  intro s a h
  unfold Inv at *
  cases a with
  | spend p =>
      simp only [step]
      split <;> (try dsimp only) <;> omega
  | earn a =>
      simp only [step]; (try dsimp only); omega
  | settleStore g e =>
      simp only [step]
      have : (8000 : Int) ≤ max 8000 (g - e) := Int.le_max_left _ _
      (try dsimp only); omega
  | arcade c prize =>
      simp only [step]
      split <;> (try dsimp only) <;> omega
  | propose rp =>
      simp only [step]
      split
      · exact h
      · split <;> (try dsimp only) <;> omega

theorem run_preserves (s : State) (as : List Action) (h : Inv s) : Inv (run s as) := by
  induction as generalizing s with
  | nil => simpa [run] using h
  | cons a as ih =>
      simp only [run, List.foldl_cons]
      exact ih (step s a) (inv_inductive s a h)

theorem init_inv : Inv init := by
  unfold Inv init; decide

/-- 主定理。 -/
theorem money_never_negative : MoneyNeverNegative :=
  fun as => run_preserves init as init_inv

end ConcafeMoney
