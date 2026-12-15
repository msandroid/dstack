---
name: formal-integrity
description: >-
  ゲームやアプリの完全性（ルール健全性 詰み不可能性 経済・在庫の整合 所持金や体力の範囲など）を
  Lean 4 と TLA+/Quint で機械検証する。「完全性証明」「形式検証」「不変条件を証明」「Lean で証明」
  「TLA+ でモデル検査」「アイテム複製や残高マイナスを防ぐ」と言われたとき 仕様凍結 #print axioms 検査
  ミューテーション検証 実コードとのブリッジまで一式を回す。
---

# formal-integrity — Lean 4 / TLA+ / Quint によるゲーム完全性検証キット

原典: Google Doc「Lean 4とTLA+を用いたアプリケーション・ゲーム完全性のAI Native検証手法」の 6 ステップ。
原則は 1 つ: **AI の出力は信用しない。凍結した仕様を信頼の起点にし 決定論的チェッカー（Lean カーネル TLC Quint）に判定させる。**

## 中身

| パス | 役割 |
| --- | --- |
| `scripts/fv_setup.sh` | ツールチェーンを版固定で導入（Lean 4.37.0 / Quint 0.35.0 / tsx 4.23.16 / TLC 1.7.4、SHA-256 照合） |
| `scripts/fv_check.sh` | ゲート。`lean`（凍結照合→禁止トークン→`lake build`→`#print axioms` と主張の型固定→`leanchecker` でカーネル再検査）`quint` `tlc` `freeze` |
| `scripts/fv_mutate.py` | 負の対照実験。変異を当てて検査が **落ちる** ことを確認（1 つでも通れば exit 1） |
| `templates/lean/` | Lean 雛形（`Game/Spec.lean` 凍結仕様 `Game/Proofs.lean` 証明 `Check.lean` 公理監査と主張の型固定） |
| `templates/quint/inventory.qnt` `templates/tla/Inventory.tla` | 並行在庫・経済の雛形（原子的購入 / check-then-act 競合で反例） |
| `templates/mutations.json` | 雛形の負の対照 |
| `examples/concafelife-money/` | 実証: ConcafeLife の「所持金は 0 円未満にならない」を Lean で証明し 実コードにブリッジ |

GitHub Actions は使わない。すべてローカルで `fv_check.sh` と `fv_mutate.py` を回す。

## 6 ステップ

1. **対象を 1 つ選ぶ** — リリースを止める価値のある不変条件を 1 つだけ。証明境界の外（UI 演出 手触り 乱数 バランス）は最初に宣言して切り離す。
2. **自然言語で 4 点を書く** — 不変条件 1 文 / 状態変数 / 初期状態 / 遷移 / 禁止状態 を `Spec.lean`（または `.qnt` `.tla`）冒頭コメントに書く。既存コードから起こす場合は Observed（今の挙動）と Approved（保証する仕様）を混ぜない。
3. **障害モードでツールを選ぶ**
   - 並行・順序・在庫や通貨の競合・リトライ → Quint（`quint run`）→ 必要なら TLA+（TLC 全探索）
   - 任意長の操作列・任意サイズの盤面・ルール健全性・到達可能性/詰み不可能性・範囲の保存 → Lean 4
   - Lean は `Float` と `partial def` が証明できない。整数・有理数・全域関数でモデル化する。
4. **最小構成でモデルと証明を書く** — `fv_check.sh freeze <dir>` で仕様を凍結してから証明に入る。証明側（`Proofs.lean`）は自由に直してよいが 主張は `Spec.lean` の `def … : Prop` を型として使うので書き換えられない。TLA+ は 2 プロセス・在庫 1〜2 個から。
5. **ミューテーションで本当に落ちるか確かめる**（必須）
   - モデル: ガードを 1 行外す → 証明失敗 / 反例が出ること
   - ゲート: 主張を `True` にする `sorry` `axiom` `#print axioms` 削除 → `fv_check.sh` が落ちること
   - 実コード: 本物のガードを消す → ブリッジ検査が落ちること
6. **実コードとのブリッジ 棚卸し 版固定** — 実装の中で状態を書き換える箇所を棚卸しし（例 `examples/concafelife-money/census/`）抽象との対応表を機械可読にして 増減したら落とす。ブリッジは「違反0件」が空振りでないことを示すため 例外・非整数・一度も状態を動かさなかった操作を失敗にし 乱数で届きにくい境界（高額の支払いなど）は直接当てる。 実装を Lean にしない場合は性質のランダム検査（Cedar 型）で本物のコードに同じ不変条件を当て モデルの前提（価格は 0 以上の整数 など）もマスターデータで検査する。`lean-toolchain` を固定し 凍結ハッシュ・公理監査・生ログを `evidence/` に残す。

## 報酬ハッキング対策（ゲートが機械的に止めるもの）

- 仕様・`Check.lean`・`lean-toolchain`・`lakefile` の変更 → `FROZEN.sha256` 不一致で FAIL（再凍結は人間が仕様を承認したときだけ）
- 証明ファイルの `sorry` `admit` `axiom` `native_decide` `@[implemented_by]` `@[extern]` `unsafe` → FAIL
- 証明ファイルの `run_cmd` `run_elab` `run_meta` `#eval` `skipKernelTC` `addDeclWithoutChecking` → FAIL（多層防御の1枚目 正規表現は回避できる）
- `#print axioms` に `propext` `Classical.choice` `Quot.sound` 以外（`sorryAx` `Lean.ofReduceBool` 独自公理）→ FAIL
- `#print axioms` で監査する定理に `Check.lean` の `example : <凍結した主張> := <定理>` がない → FAIL（Proofs 側で定理の型を `True` にすり替えても `#print axioms` は通るため 型を凍結側で固定する）
- `lake env leanchecker <lib>` でカーネル再検査が通らない → FAIL（`debug.skipKernelTC` やメタプログラミングでカーネル検査を飛ばして登録した宣言は 型が合っていなくても `#print axioms` が「公理なし」と出す。2026-12-16 の精査で実際に通過を確認し 塞いだ）
- 仕様を弱めて通したくなったら止まって報告する。弱めた仕様で緑にしない。

## 使い方

```bash
skills/formal-integrity/scripts/fv_setup.sh                 # 初回のみ
cp -r skills/formal-integrity/templates/lean <repo>/formal/<name>
# Spec.lean を書く → 人間承認（または方針で委任）→ 凍結
skills/formal-integrity/scripts/fv_check.sh freeze <repo>/formal/<name>
skills/formal-integrity/scripts/fv_check.sh lean   <repo>/formal/<name>
skills/formal-integrity/scripts/fv_check.sh quint  model.qnt invariant
skills/formal-integrity/scripts/fv_check.sh tlc    Model.tla
python3 -I skills/formal-integrity/scripts/fv_mutate.py <mutations.json> --example-dir <dir>
```

AI 補助（任意）: Lean は `lean-lsp-mcp`（ゴール取得・タクティク試行）を Claude Code に接続すると反復が速い。導入は利用者の環境で行う。

## 完了報告に必ず付けるもの

- 不変条件の自然言語 1 文と 抽象化した範囲（証明境界の外）
- `fv_check.sh` の生ログと exit code（`#print axioms` の行を含む）
- ミューテーション結果 `killed=N/N`（各変異が狙った層で落ちたことを生ログで確認する。別の層で偶然落ちているなら狙いの層は未検証）
- 実コードブリッジの実行数と結果 対象コミット
