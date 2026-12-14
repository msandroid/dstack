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

### liquid-glass-ui

- `skills/liquid-glass-ui/SKILL.md` — 機能レイヤー限定の設計ルール、バリアント選定、ワークフロー
- `skills/liquid-glass-ui/references/apple-native-patterns.md` — SwiftUI / UIKit / AppKit
- `skills/liquid-glass-ui/references/web-cross-platform-patterns.md` — Web 3エンジン対応、Expo、Tauri/Electron、Flutter
- `skills/liquid-glass-ui/references/figma-tokens-and-qa.md` — Figma 光学トークンと実機 QA
- `skills/liquid-glass-ui/scripts/generate_displacement_map.py` — SVG `feDisplacementMap` 用変位マップ生成

### 調査ドキュメント

- `docs/liquid-glass-ui-components-research.md` — Liquid Glass UI コンポーネント包括調査

## Web 用 SVG 屈折マップの生成例

```bash
python3 skills/liquid-glass-ui/scripts/generate_displacement_map.py \
  --width 240 --height 52 --radius 26 --bezel 14 --profile squircle --format svg
```

## License note

`white-label-app` スキルは Ever Gauzy の商用ライセンスを付与しません。AGPL-3.0 CE 義務は別途ライセンスがない限り適用されます。
