# Game Verification Loop スペルブック（定型文・プロンプト集）

`game-verification-loop` プラグインおよび 5 層検証・改善ループ（Lean / Fast / PBT / Formal 差分 / ヘッドレス録画 QA）を、任意のゲームリポジトリで呼び出すためのコピペ用プロンプト集です。`<>` 内だけ書き換えて使用してください。

> **もう一つのスペルブックとの使い分け**:
> - **本スペルブック (`game-verification-loop`)**: 静的検査・テスト品質ラチェット・高速ゲート (`verify:fast` / `verify:deep`)・`fast-check` PBT・形式検証差分・録画 QA の「5層テスト基盤」を構築・運用するとき。
> - **`docs/verification-spellbook.md` (`create-verification-skill` / `maintain-verification-skill`)**: リポジトリ固有のユーザー視点操作スキル (`verify-<app>`) と Feature Map を生成し、機能追加ごとの実機操作証跡取得や定期ドリフト保守を回すとき。

---

## 1. 初回導入（5 層検証環境が未導入のリポジトリ向け）

### 1-A. 要件を詰めながら導入する（安全・推奨）

```text
game-verification-loop プラグイン（および専門エージェント game-verification-architect）を使って、このリポジトリに 5 層の検証・改善ループを導入してください。
最初に既存のテスト・Lint・CI・フック・形式検証を棚卸しし、車輪の再発明を避けて不足ギャップだけを埋める構成にしてください。
他作品のコード・定数・文言は持ち込まず、このリポジトリの AGENTS.md と正本仕様に従ってください。
設計上の判断が必要な箇所は /grill-me で 1 問ずつ確認してから実装へ進んでください。
```

### 1-B. お任せ一括導入（専用 worktree ＋ PR 作成まで）

```text
game-verification-loop スキルに従い、このリポジトリへ以下 5 層を既存基盤と重複しない形で統合実装してください。
1. Lean: check_test_quality.py ＋ 振る舞い駆動テスト規約（スナップショット・スキップ・過剰モック禁止）
2. Fast: Oxlint ＋ ESLint(--cache) ＋ incremental tsc ＋ 並列 verify:fast（10秒以内目標）と verify:deep
3. PBT: fast-check で重要ドメイン（セーブ往復・経済/進行・確率計算・状態遷移）の不変条件テスト
4. Formal: 既存オラクル／共有ゴールデンでのクロスエンジン整合チェック（該当する場合）
5. QA Loop: ヘッドレス Playwright 録画 QA（qa:loop）と失敗時の最小回帰テスト雛形自動生成
既定ブランチは直接触らず専用 worktree で作業し、全ゲート通過後に PR を作成してください（マージは行わないこと）。
```

---

## 2. 日常の開発・バグ修正（毎ターン高速ループ）

### 2-A. 機能実装・不具合修正（Red -> Green -> `verify:fast`）

```text
game-verification-loop の規約に従い、<機能名または不具合内容> を修正・実装してください。
- 最初に外側の振る舞いだけで失敗を再現する最小テスト（数値・状態遷移なら fast-check プロパティ）を書くこと
- スナップショット・過剰モック・テストのスキップや弱体化は禁止
- 修正ごとに npm run verify:fast を回し、10秒以内の緑化を確認してから完了報告すること
```

### 2-B. テストの肥大化・遅延を直す（Lean 剪定 ＆ Fast 高速化）

```text
game-verification-loop を使って、このリポジトリのテストスイートと静的検査を監査・高速化してください。
1. check_test_quality.py --report で実装密結合・過剰モック・肥大テストを可視化
2. 脆いテストを振る舞い駆動テストまたは Playwright E2E へ置き換え、--prune でラチェット上限を引き締める
3. Oxlint・ESLint キャッシュ・tsc incremental・CI 並列化の効果を改修前後の実測秒数で報告すること
```

---

## 3. バグ探索・自動改善ループ（深掘り検証）

### 3-A. `fast-check` で隠れたエッジケースを掘る

```text
<対象モジュール名（例: src/game/engine.ts）> に対して、game-verification-loop の Layer 3 に従い fast-check プロパティテストを追加・強化してください。
- 境界値・破損入力・任意操作列での不変条件（非負・有限整数・単調性・往復一致・未定義状態ゼロ）を定義すること
- まず 2,000 反復以上で実行し、反例が見つかった場合は原因を修正したうえで固定回帰テストとしても残すこと
```

### 3-B. ヘッドレス録画 QA -> 自動修正 -> 再検証の閉ループ

```text
npm run qa:loop を完全ヘッドレス（ウィンドウ非表示・フォーカス奪取禁止）で実行してください。
不具合または UX 違反（セーフゾーン被覆率・同時ボタン数・横はみ出し・英語混在・コンソール例外）が見つかった場合は、
1. 生成された動画（.webm）・スクショ・findings.json を確認して原因を特定・修正
2. repro_scaffolds/ の最小回帰テスト雛形を e2e/ へ昇格
3. npm run qa:loop を再実行して不具合 0 件（PASS）になるまでループを完了させること
```

### 3-C. クロスエンジン差分 ＆ Lean 4 / TLA+ 形式検証

```text
game-verification-loop の Layer 4 に従い、仕様正本（TS）と本番ランタイム（UE C++ 等）および形式オラクルの差分検証を実行してください。
- 共有ゴールデンフィクスチャの鮮度と Lean 4 オラクル・TLA+ TLC 検査（npm run verify:formal-oracle）を確認
- ネイティブ側の差分テスト（例: scripts/ue_verify.ps1 -Tests <SuiteName>）をオフスクリーンで実行
- 乖離があれば正本仕様に合わせて修正し、全一致を確認してから報告すること
```

---

## 4. PR 提出前・出荷前ゲート／長時間放置用

### 4-A. PR 作成前の最終フル検証

```text
PR 作成前の最終ゲートとして、以下をすべて実行して実測結果（所要時間・件数・Exit code）を報告してください。
1. npm run verify:deep（高反復 PBT・ビルド・形式差分・E2E・Stage D 敵対的 Diff 監査）
2. 必要ならネイティブ側テストと npm run qa:loop
3. 正本ドキュメント（CODEBASE_MAP.md / TASKS.md 等）の同期と npm run check:docs
全件 Exit code 0 を確認したら作業ブランチをプッシュし、PR を作成してください（マージは人間確認後）。
```

### 4-B. 夜間・自律徹底改善（`/goal` 併用）

```text
/goal
game-verification-loop に従い、<対象範囲（例: 主要ゲームループ〜セーブ復元）> の隠れた不具合・境界バグ・UI崩れを徹底的に潰してください。
完了条件:
- fast-check 2,000 反復で反例 0 件
- npm run verify:deep 全項目 PASS（Stage D 違反 0 件）
- npm run qa:loop で録画証跡付き 0 findings
- 発見したすべての不具合に最小回帰テストを追加し、PR を作成して止まること
```

---

## 5. コマンド早見表（導入済みリポジトリ共通）

| タイミング | コマンド | 目的・目安 |
| --- | --- | --- |
| 変更ごと（毎ターン） | `npm run verify:fast` | Oxlint・cached ESLint・incremental tsc・テスト品質・高速 Vitest/PBT（数秒〜10秒） |
| テスト品質の内訳確認 | `npm run check:test-quality:report` | 実装密結合・過剰モック・肥大ファイル・PBT カバレッジ診断 |
| PBT だけ深掘り実行 | `npm run test:pbt:deep` | `fast-check` 2,000 反復で不変条件を集中探索 |
| 形式検証・差分チェック | `npm run verify:formal-oracle` | 共有フィクスチャ鮮度・Lean 4 オラクル差分・TLA+ TLC モデル検査 |
| ヘッドレス録画 QA ループ | `npm run qa:loop` | 動画・スクショ・UX 4 軸計測・`findings.json`・失敗時回帰雛形生成 |
| PR 作成前フルゲート | `npm run verify:deep` | 全層＋高反復 PBT＋ビルド＋形式検証＋E2E＋Stage D 差分監査 |
