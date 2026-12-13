---
name: liquid-glass-ui
description: >-
  Design, implement, migrate, and audit Liquid Glass UI (optical refraction,
  adaptive glass) per Apple HIG: functional-layer-only rules, Regular/Clear/Identity
  variants, GlassEffectContainer, scroll-edge protection, accessibility and GPU
  budgets, plus Web/Expo/Flutter/Figma patterns. Use when the user asks for Liquid
  Glass, glassEffect, glass buttons, iOS 26/27 toolbar migration, Glass-on-Glass
  fixes, or cross-platform glass UI.
---

# Liquid Glass UI

Apple HIG 準拠の Liquid Glass（光学屈折・動的適応ガラス質感）を用いた UI コンポーネントの設計・実装・移行・監査スキル。

## 適用境界（最重要）

Liquid Glass は **機能レイヤー（Functional Layer）限定**。

| 適用する | 適用しない |
| --- | --- |
| タブバー、ツールバー、ナビバー、サイドバー | リスト、カード、セル |
| シート、ポップオーバー | 写真・動画・本文・アプリ背景 |
| 主要フローティング CTA | スクロール領域内の装飾ガラス |

唯一の例外: スライダーノブやトグルなど **Transient** コントロール（操作中のみガラス化）。

**Glass-on-Glass 禁止**: 近接するカスタム要素は必ず `GlassEffectContainer` / `UIGlassContainerEffect` / `NSGlassEffectContainerView` で統合する。

## バリアント選定

| バリアント | 用途 |
| --- | --- |
| **Regular** | 既定。テキスト量の多いバー・サイドバー・アラート・ポップオーバー |
| **Clear** | メディア上の小型コントロールのみ。暗化スクリム条件・高コントラスト前景・同一グループ内で Regular と混在禁止 |
| **Identity** | 条件オフ用。`.glassEffect` に `isEnabled:` はないので `reduceTransparency ? .identity : .regular.interactive()` |

## ワークフロー

```
Liquid Glass progress:
- [ ] 1. 画面要素を コンテンツ / クローム / 背景 に棚卸し
- [ ] 2. 独自 toolbarBackground / Material 上書きを撤去し標準 API へ委譲
- [ ] 3. カスタムガラスはコンテナ統合 + Reduce Transparency フォールバック
- [ ] 4. 前景は .primary / PlatformColor('labelColor')、アイコンに a11y ラベル
- [ ] 5. スクロールエッジ保護（.scrollEdgeEffectStyle）
- [ ] 6. 実機 QA（Light/Dark、Clear/Tinted、透明度スライダ両端、Reduce Transparency 等）
```

## プラットフォーム別リファレンス

- [Apple Native](references/apple-native-patterns.md) — SwiftUI / UIKit / AppKit、Xcode 27 移行
- [Web & Cross-Platform](references/web-cross-platform-patterns.md) — SVG 実屈折 3 層、Expo、Tauri/Electron、Flutter
- [Figma Tokens & QA](references/figma-tokens-and-qa.md) — 2 フレーム構成、光学トークン、パフォーマンス予算
- 調査レポート: [docs/liquid-glass-ui-components-research.md](../../docs/liquid-glass-ui-components-research.md)

## Web 変位マップ生成

```bash
python3 skills/liquid-glass-ui/scripts/generate_displacement_map.py \
  --width 240 --height 52 --radius 26 --bezel 14 --profile squircle --format svg
```

Safari では `backdrop-filter: url()` を使わず、通常の `filter: url()` + 複製屈折層を使う。

## パフォーマンス予算

| 指標 | 上限 |
| --- | --- |
| 1 画面の合成ガラス層 | 4 以下 |
| ぼかし半径 | モバイル ≤40px / デスクトップ ≤60px |
| スペキュラ振幅 | ≤6px |
| テキストコントラスト | ≥4.5:1（WCAG AA） |
| アイコンコントラスト | ≥3.0:1 |

## クイック判定

1. それは機能レイヤーか？ → No ならガラスにしない
2. 近くに別ガラスがあるか？ → Yes なら同一コンテナへ
3. Reduce Transparency 時の不透明フォールバックはあるか？
4. ガラス上ラベルは `.primary` か？（`.secondary` はコントラスト不足のリスク）
