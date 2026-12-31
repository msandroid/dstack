# dstack

AIエージェント向けの UI・デザインシステム開発スキル＆リサーチスタック。

## Install

Cursor ではこのリポジトリを private plugin / skill pack として追加するか、`skills/` を Agent Store / プロジェクトの `.cursor/skills/` へコピーしてください。

## Skills

| Skill | Use when |
| --- | --- |
| [`white-label-app`](skills/white-label-app/SKILL.md) | Renaming product/company, swapping logos/meta, disabling demo mode, scrubbing upstream brand surfaces, writing resale docs |
| [`liquid-glass-ui`](skills/liquid-glass-ui/SKILL.md) | Liquid Glass 設計・実装・移行・監査（Apple HIG、Web/Expo/Flutter、Figma トークン） |
| [`kanji-only-reply`](skills/kanji-only-reply/SKILL.md) | ユーザーへの返信方法のルール（要点のみ、漢字・英数字・記号のみ、句読点なし） |
| [`formal-integrity`](skills/formal-integrity/SKILL.md) | ゲーム・アプリの完全性を Lean 4 / TLA+ / Quint で機械検証（仕様凍結 公理監査 ミューテーション 実コードブリッジ） |
| [`sota-pipeline-scout`](skills/sota-pipeline-scout/SKILL.md) | 生成AI制作の「どの手法を組むのが今いちばん良いか」をエージェントが自分で探して 同条件の試作で検証する（例 生成動画→3D プロップ） |
| [`x-article-to-google-docs`](skills/x-article-to-google-docs/SKILL.md) | X (Twitter) Article / 長文ポストを見出し・リスト・出典リンク・画像付き Google Doc に変換するとき |
| [`grok-build-mobile-testing`](skills/grok-build-mobile-testing/SKILL.md) | Grok Build の macOS Cloud Agents（Mac VM）と Linux 入れ子仮想化 Android エミュレーターによるアプリ自動テスト構築・トラブルシュート |
| [`create-verification-skill`](skills/create-verification-skill/SKILL.md) | 対象リポジトリをユーザー視点で起動・操作・証跡保存するプロジェクト固有の検証スキル（`verify-<app>`）と Feature Map を生成・実機証明するとき |
| [`maintain-verification-skill`](skills/maintain-verification-skill/SKILL.md) | 既存の検証スキルと Feature Map を定期監査し、並列ソース照合＋実機ライブ検証でドリフトを単一 PR で修正するとき |

### create-verification-skill / maintain-verification-skill

- `skills/create-verification-skill/SKILL.md` — リポジトリ調査 → `Launch` / `Doctor` / `Drive` / `Evidence` / `Cleanup` / `Helpers` 定義 → Feature Map 生成 → 実機通し証明（クリーンアップ後の証跡残存確認）
- `skills/create-verification-skill/references/feature-map-example/` — 4 見出し契約（`Sub-features` / `How to get to it (user POV)` / `Driving it with <harness>` / `Gotchas`）の公式サンプル（`README.md`, `create-note.md`, `search.md`）
- `skills/maintain-verification-skill/SKILL.md` — 並列読み取り専用 Source Wave → 3 不変条件を守る直列 Live Pass → ドリフト/ハーネス/製品不具合の分類と単一 PR 化

### grok-build-mobile-testing

- `skills/grok-build-mobile-testing/SKILL.md` — 実行環境選定 → `.cursor/environment.json` 構成 → Simulator/Emulator テストコマンド → Computer Use 検証プロンプト・トラブルシュート

### x-article-to-google-docs

- `skills/x-article-to-google-docs/SKILL.md` — 取得（ブラウザ優先）→ 画像収集 → Docs 構成 → 画像を後ろから挿入

### liquid-glass-ui

- `skills/liquid-glass-ui/SKILL.md` — 機能レイヤー限定の設計ルール、バリアント選定、ワークフロー
- `skills/liquid-glass-ui/references/apple-native-patterns.md` — SwiftUI / UIKit / AppKit
- `skills/liquid-glass-ui/references/web-cross-platform-patterns.md` — Web 3エンジン対応、Expo、Tauri/Electron、Flutter
- `skills/liquid-glass-ui/references/figma-tokens-and-qa.md` — Figma 光学トークンと実機 QA
- `skills/liquid-glass-ui/scripts/generate_displacement_map.py` — SVG `feDisplacementMap` 用変位マップ生成

### formal-integrity

- `skills/formal-integrity/SKILL.md` — 6 ステップと報酬ハッキング対策ゲート
- `skills/formal-integrity/scripts/` — `fv_setup.sh`（版固定導入）`fv_check.sh`（ゲート）`fv_mutate.py`（負の対照）
- `skills/formal-integrity/templates/` — Lean / Quint / TLA+ 雛形
- `skills/formal-integrity/examples/concafelife-money/` — ConcafeLife 所持金不変条件の実証（証明 ブリッジ 生ログ）

### 調査ドキュメント

- `docs/liquid-glass-ui-components-research.md` — Liquid Glass UI コンポーネント包括調査
- [`docs/coreai/`](docs/coreai/README.md) — Apple Core AI 開発者ドキュメント集（Apple 公式 framework ドキュメント、WWDC26 セッション、`coreai-torch` / `coreai-optimization` / `coreai-models`、再取得スクリプト `docs/coreai/_tools/refresh.sh`）

## Web 用 SVG 屈折マップの生成例

```bash
python3 skills/liquid-glass-ui/scripts/generate_displacement_map.py \
  --width 240 --height 52 --radius 26 --bezel 14 --profile squircle --format svg
```

## License note

`white-label-app` スキルは Ever Gauzy の商用ライセンスを付与しません。AGPL-3.0 CE 義務は別途ライセンスがない限り適用されます。
