/-!
# ConcafeLife 所持金モデル（凍結仕様 / Trust Root）

このファイルは承認済み仕様。AI は編集しない。変更すると `FROZEN.sha256` 照合で落ちる。

不変条件（自然言語1文）:
  所持金は ゲーム中のどの操作の後も 0円未満にならない

対象: msandroid/ConcafeLife `src/game/engine.ts` の所持金を動かす全操作を
5種類の遷移に抽象化する（対応表は README.md）。
抽象化しないもの: 所持金以外の状態 乱数 演出 UI。
前提: 価格・費用は 0 以上の整数（ブリッジ側でマスターデータを検査）。
-/
namespace ConcafeMoney

structure State where
  money     : Int
  ringCount : Nat
  deriving Repr

/-- 所持金を動かす操作の抽象。 -/
inductive Action where
  /-- 価格付き購入（本 皿洗い道具 引越し 補給品 店舗改装 デート 入店料 ドリンク チェキ シャンパン 贈り物）。 -/
  | spend (price : Nat)
  /-- 収入（バイト3種 契約節目ボーナス）。 -/
  | earn (amount : Nat)
  /-- 自店舗の日次決算 純利益 = max 8000 (売上 - 経費)。 -/
  | settleStore (gross expenses : Int)
  /-- ゲームセンター 参加費を払い賞金を受け取る。 -/
  | arcade (cost prize : Nat)
  /-- 求婚 指輪在庫があれば消費 なければ代金を払う 払えなければ何もしない。 -/
  | propose (ringPrice : Nat)
  deriving Repr

def step (s : State) : Action → State
  | .spend p =>
      if s.money < p then s else { s with money := s.money - p }
  | .earn a =>
      { s with money := s.money + a }
  | .settleStore g e =>
      { s with money := s.money + max 8000 (g - e) }
  | .arcade c prize =>
      if s.money < c then s else { s with money := s.money - c + prize }
  | .propose rp =>
      if 0 < s.ringCount then { s with ringCount := s.ringCount - 1 }
      else if rp ≤ s.money then { s with money := s.money - rp }
      else s

/-- 操作列を順に適用する。 -/
def run (s : State) (as : List Action) : State :=
  as.foldl step s

def Inv (s : State) : Prop := 0 ≤ s.money

/-- 新規ゲームの初期所持金（engine.ts createInitialGameState: money 35000）。 -/
def init : State := { money := 35000, ringCount := 0 }

/-- 証明すべき主張（凍結）: 初期状態から任意の長さ・任意の価格の操作列を適用しても所持金は負にならない。 -/
def MoneyNeverNegative : Prop :=
  ∀ (as : List Action), Inv (run init as)

/-- 補助主張（凍結）: 不変条件はどの1操作でも保存される（帰納的不変条件）。 -/
def InvInductive : Prop :=
  ∀ (s : State) (a : Action), Inv s → Inv (step s a)

end ConcafeMoney
