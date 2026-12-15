// 雛形: ゲーム内在庫・経済の並行整合性（Quint）
// 不変条件（自然言語1文）: 在庫は負にならず 在庫とプレイヤー所持数の合計は常に初期在庫と等しい
// 状態変数: stock checked owned / 初期: stock = INITIAL / 遷移: 購入 / 禁止状態: stock < 0 または合計不一致
// 使い方: fv_check.sh quint inventory.qnt invariant
// ミューテーション: step の buyAtomic を twoStep に替えると check-then-act 競合の反例が出る
module inventory {
  pure val PLAYERS = Set("p1", "p2")
  pure val INITIAL = 1

  var stock: int
  var checked: str -> bool
  var owned: str -> int

  action init = all {
    stock' = INITIAL,
    checked' = PLAYERS.mapBy(_ => false),
    owned' = PLAYERS.mapBy(_ => 0),
  }

  // 正しい実装: 確認と減算を1つの原子的操作で行う
  action buyAtomic(p: str): bool = all {
    stock > 0,
    stock' = stock - 1,
    owned' = owned.setBy(p, n => n + 1),
    checked' = checked,
  }

  // 危険な実装: 在庫確認と減算が別ステップ（間に他プレイヤーが割り込める）
  action checkStock(p: str): bool = all {
    stock > 0, not(checked.get(p)),
    checked' = checked.set(p, true), stock' = stock, owned' = owned,
  }
  action commitBuy(p: str): bool = all {
    checked.get(p),
    stock' = stock - 1,
    owned' = owned.setBy(p, n => n + 1),
    checked' = checked.set(p, false),
  }
  action twoStep(p: str): bool = any { checkStock(p), commitBuy(p) }

  action stutter = all { stock' = stock, checked' = checked, owned' = owned }

  action step = any {
    nondet p = oneOf(PLAYERS)
    buyAtomic(p),
    stutter,
  }

  val stockNonNegative = stock >= 0
  val conserved = stock + PLAYERS.fold(0, (acc, p) => acc + owned.get(p)) == INITIAL
  val invariant = stockNonNegative and conserved
}
