# Liquid Glassを適用したUIコンポーネントの包括的調査

**調査時点:** 2026年12月  
**目的:** Apple が導入した Liquid Glass マテリアルを起点に、ネイティブ・クロスプラットフォーム・Web における UI コンポーネント適用の実態、設計制約、品質ゲートを整理する。

---

## 1. はじめに

### 1.1 適用の基本ルール

| ルール | 内容 |
|--------|------|
| **機能レイヤーのみ** | ガラスは **装飾と奥行きのための層** に限り、読み取り・入力・意味を持つコンテンツは **不透明または十分なスクリムの上** に置く。 |
| **Glass-on-Glass 禁止** | ガラス面の上にさらにガラスを重ねない。コントラスト崩壊・合成コスト増・審査・a11y リスク。 |
| **クローン＋前面分離（Web）** | 屈折は背景クローンに `filter: url(#refract)`、ボタン・入力は **未フィルタの前面** に分離。 |

### 1.2 エコシステムの成熟度（2026年12月時点）

| 領域 | 状態 |
|------|------|
| **Apple ネイティブ** | SwiftUI / UIKit / AppKit で第一級 API。iOS 27 でマテリアル・ティントの継続的調整。 |
| **Expo** | `expo-glass-effect` + native tabs により **OS ガラスに近い** タブ／シェル。素の JS `View` タブバーは OS Liquid Glass を受けない。 |
| **Xcode 27** | **`UIDesignRequiresCompatibility` が無視される** 挙動 — 互換フラグ頼みの延期は前提にできない。 |
| **Flutter** | **分岐:** iOS/macOS ネイティブ UX は `cupertino_native_better`（プラットフォームビュー）、横断 WCAG は **Impeller SDF 屈折** または `cupertino_ui` 系。混在最小化。 |
| **Web** | **SVG `feDisplacementMap` + 背景クローン + `filter: url()`** が全エンジン向け既定。`-apple-visual-effect` は一般 Web / 審査対象アプリでは不可。 |

### 1.3 読みやすさとバッテリー（確認済み範囲の言及）

- **NN/g** は Liquid Glass 系 UI で **可読性の失敗パターン**（背景との分離不足、過度の透明）を指摘している。
- **iOS 27** ではマテリアル刷新が継続。
- **MacRumors** 等の Clear vs Tinted のバッテリー比較では **差が 1pt 程度** という報告がある。**未確認の社内ラボベンチマークは本稿では主張しない。**

---

## 2. 光学構造とデザイン原則

### 2.1 Optical structure vs Glassmorphism

| 観点 | Glassmorphism（旧来） | Liquid Glass（光学構造） |
|------|----------------------|---------------------------|
| 屈折 | ぼかし＋半透明が中心 | **スネルの法則に基づく変位**（空気 1.0 → ガラス 1.5） |
| 縁 | 単一の白ボーダー | **リニアドッジ鏡面＋リニアバーン** の内側リム |
| 実装 | `backdrop-filter` のみ多い | ネイティブガラス / SVG 変位 / SDF / NSGlassEffectView |
| リスク | コントラスト不足 | **テキストオン背景** で NN/g 型の失敗が再発しやすい |

### 2.2 Hierarchy / Harmony / Consistency

- **Hierarchy:** ガラスは **1 画面あたり ≤4 層**（パフォーマンス予算）。主要 CTA はガラスに埋めない。
- **Harmony:** Frost・Depth・Refraction・Light・Dispersion・Splay を **キットプリセット** に揃える。
- **Consistency:** Regular / Clear / Identity のバリアントを **変数モード**（ライト／ダーク／ Increased Contrast／Reduced Transparency／ティント極端）で固定。

### 2.3 バリアント概要

| バリアント | 用途 |
|------------|------|
| **Regular** | 標準コントロール（Frost 6 前後が大半） |
| **Clear** | 明るいメディア上。低 Frost、Light 強め、暗スクリム ~35% |
| **Identity** | ブランドティント。Fully Tinted モードでコントラスト再検証必須 |

### 2.4 タイムライン

| 時期 | 出来事 |
|------|--------|
| **WWDC 2025** | Liquid Glass の設計言語と API 公開 |
| **iOS 26 ベータ** | タブバー・ツールバー・シートでのガラス展開、開発者フィードバック |
| **iOS 27** | **連続ティントスライダー**、マテリアル微調整 |
| **Xcode 27** | **`UIDesignRequiresCompatibility` キー無視** — 互換モード前提の設計見直し |
| **2026-04-28 以降** | **App Store: Xcode 26 でビルド** 要件（ネイティブアプリ） |

---

## 3. Apple ネイティブコンポーネント

### 3.1 コンポーネントと API・落とし穴

| コンポーネント | SwiftUI | UIKit | AppKit | 落とし穴・注意 |
|----------------|---------|-------|--------|----------------|
| **Tab bar** | ガラスタブ API 系 | `UITabBar` システムマテリアル | — | カスタム JS 相当の全面自前は OS ガラスと不一致 |
| **Toolbar** | `.toolbarBackground` 等 | `UINavigationBar` / `UIToolbar` | `NSToolbar` | 非アクティブウィンドウでコントラスト低下（Mac） |
| **Scroll edge** | スクロールエッジ効果 | `UIScrollEdgeEffect` 系 | 同様のエッジ処理 | エッジとガラス境界の二重ぼかし |
| **Buttons** | ガラスボタンスタイル | `UIButton.Configuration` | `NSButton` | **Glass-on-Glass** ボタン上のさらにガラス |
| **Transient controls** | 一時的ノブ（Frost 0, Depth 7） | スライダー／ピッカー近傍 | — | 長時間表示で疲労 |
| **Sheets** | シート背景ガラス | `UISheetPresentationController` | `NSWindow` シート | 背面コンテンツが動画のとき Clear _variant とスクリム |
| **Custom glass** | `GlassEffectContainer` | — | `NSGlassEffectView` | **`.identity`** での一貫 ID、`contentView` 階層 |
| **Shapes** | `ConcentricRectangle` 等 | — | — | ベゼル半径と屈折マップ半径の一致 |
| **Icons / Widgets** | SF Symbols レンダリング | アイコンコンポーネント | — | アイコン **≥ 3.0 : 1**、テキスト **≥ 4.5 : 1** |

### 3.2 審査・ビルド要件

- **2026年4月28日** 以降、App Store 提出は **Xcode 26 でビルド** したバイナリが要件。
- 本番で **`unstable_` 私有 API** や未公開 `-apple-visual-effect` 相当に依存しない。

---

## 4. Figma ガラスパラメータ分析

**データソース:** Apple iOS / iPadOS 27 UI kit 解析（**約 1268 レイヤー**）

### 4.1 2 フレーム構造

1. **アンダーレイ:** Fill + Shadow  
2. **ガラスフレーム:** Fill **0%**、Glass Effect、内側影（Linear Burn 暗部 + Linear Dodge 鏡面）

### 4.2 制約

- ガラスフレームに **100% 不透明 Fill 禁止**
- **Background Blur と Glass の併用禁止**（Frost で代替）
- **1 箇所 1 ガラス層**
- **feDisplacementMap は Figma からエクスポート不可** → Web は `generate_displacement_map.py` と参照 MD を併用

### 4.3 Designed for Humans 安全域（Web / シェーダ向け）

| パラメータ | 安全レンジ |
|------------|------------|
| Frost | 10–25 |
| Depth | ≤ 20 |
| Refraction | 0.50–0.70 |
| Light | 0.20–0.30 |
| Dispersion | ≤ 0.15 |
| Splay | 0.20 |

### 4.4 キット頻出プリセット（再掲）

| 用途 | Frost | Depth | Refraction | Light | Dispersion | Splay |
|------|-------|-------|------------|-------|------------|-------|
| 標準コントロール | 6 | 30 | 0.70 | 0.25 | 0.20 | 0.20 |
| 大面 | 16 | 30 | 0.70 | 0.25 | 0.20 | 0.20 |
| Clear | 0–4 | 30 | 0.70 | 0.40 | 0.20 | 0.20 |
| 一時ノブ | 0 | 7 | 0.80 | 0.25–0.35 | 0.20 | 0.20 |

---

## 5. クロスプラットフォーム実装マップ

| プラットフォーム | 推奨経路 | 注意 |
|------------------|----------|------|
| **RN / Expo** | `expo-router` native-tabs + `expo-glass-effect` | JS View タブは不可。Reduce Transparency。`@callstack/liquid-glass` の `interactive` は `key` リマウント |
| **Flutter 公式／シェーダ** | Impeller SDF 屈折、`cupertino_ui` | トークン固定。Android はガラス代替 |
| **Flutter ネイティブブリッジ** | `cupertino_native_better` | プラットフォームビューコスト。旧 OS は Cupertino/Material |
| **Electron** | electron-liquid-glass 等 | **Electron 30+** 最新マイナー。私有 API 禁止 |
| **Tauri** | liquid-glass-rs / tauri-plugin-liquid-glass-api | **macOS 26+**、`NSGlassEffectView`。Win Mica/Acrylic、Linux 不透明 |
| **Qt** |  Acrylic/Mica 相当は限定的 | Liquid Glass 光学そのものではない |
| **Android サードパーティ** | ぼかし＋スクイムの擬似ガラス | OS 統一 Liquid Glass なし。WCAG 優先 |

---

## 6. Web アーキテクチャ比較

| 方式 | 対象エンジン | 用途 | 落とし穴 |
|------|--------------|------|----------|
| **`backdrop-filter: url()`** | Chromium のみ（段階的） | 軽量な背面屈折 | Safari は **blur と url 混在で宣言ごと破棄** |
| **`filter: url(#refract)` + 背景クローン** | Chrome / Safari / Firefox | **既定の全ブラウザ屈折** | クローン同期・DPR スケール |
| **WebGL2 / WebGPU** | 動画・ヒーロー | ライブオーバーレイ | 一般フォーム・DOM ボタンには不向き |
| **CSS 疑似ガラス + a11y** | 全般 | `prefers-reduced-transparency` | 光学屈折なし |

### Safari 宣言破棄問題（要約）

`backdrop-filter` に **`url(#svgFilter)` と `blur()` を同一宣言で混ぜると WebKit は宣言全体を捨てる。**  
対策: 屈折は **`filter: url()`**（クローン層）。Chromium のみ `backdrop-filter:url()` を使う場合は **先に通常の blur フォールバックを書き**、SSR 安全な Chromium クラスでのみ上書き。

**SVG:** `primitiveUnits="userSpaceOnUse"`、`feFuncA` alpha=1 固定、`devicePixelRatio` でスケール。

**パッケージ（バージョン固定推奨）:** `@samasante/liquid-glass`（React 18+、video/canvas は WebGL フォールバック）、liquidglass.dev（Web Components、ゼロ依存）。

---

## 7. UX・アクセシビリティ・パフォーマンス

### 7.1 NN/g 型の失敗パターン

- 背景とラベルの **分離不足**（特に Clear + 写真・動画）
- **テキストオンテキスト** スクロール背後での可読性崩壊
- 装飾のための **過剰ガラス層**（ヒエラルキー喪失）

### 7.2 コントラスト測定例（文献・調査値）

| 条件 | コントラスト比 | 判定 |
|------|----------------|------|
| `.secondary` ラベル on ガラス | **約 2.3 : 1** | 不適（本文基準 4.5 : 1） |
| **Tinted** モード | **約 11.6–15 : 1** | 余裕あり（設計次第） |

### 7.3 パフォーマンス予算

| 項目 | 上限 |
|------|------|
| ガラス層 / 画面 | ≤ 4 |
| ぼかし | モバイル ≤ 40px、デスクトップ ≤ 60px |
| 鏡面振幅 | ≤ 6px |
| テキスト | ≥ 4.5 : 1 |
| アイコン | ≥ 3.0 : 1 |

### 7.4 採用トレンド（例）

- **2026年9月** 頃 **WhatsApp** など主要アプリの iOS 27 向けマテリアル追随が報じられている（シェル・タブのガラス化）。

### 7.5 実務採用チェックリスト

- [ ] 機能 UI はガラス **の上**（前面層）に置いたか  
- [ ] Glass-on-Glass を避けたか  
- [ ] Reduced Transparency / Reduced Motion のフォールバック  
- [ ] Dynamic Type 最大級でのレイアウト  
- [ ] 実機で Light / Dark / Increased Contrast / ティント極端  
- [ ] Web は 3 エンジン + `filter:url()` パス  
- [ ] Figma トークンと `generate_displacement_map.py` の半径・ベゼル一致  
- [ ] デスクトップ **非アクティブウィンドウ** のコントラスト  
- [ ] App Store: **Xcode 26 ビルド** 要件（2026-04-28〜）  

---

## 8. まとめ

Liquid Glass は **光学層（屈折・フロスト・リム）** と **意味を持つコンテンツ層** の分離が成立して初めて製品品質になる。Apple ネイティブと Expo native glass が最も OS と一致し、Web は **SVG 変位 + クローン + `filter: url()`** を全エンジン既定とする。Flutter は **ネイティブブリッジ** と **Impeller 統一** の二択を混ぜない。Figma の 2 フレームルールと iOS 27 キット由来の数値プリセットが、実装トークンと QA マトリクスの共通言語になる。