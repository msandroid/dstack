# Apple Native Liquid Glass Patterns

SwiftUI / UIKit / AppKit における Liquid Glass の実装リファレンス。

## 基本方針

- カスタム描画を避け、システム標準コンポーネントを最大限活用する。
- Xcode 26 以降の SDK でビルドするだけで、ナビバー・タブバー・ツールバー・シート・標準コントロールの大半が自動的に Liquid Glass を獲得する。
- `.toolbarBackground` やカスタム `Material` / `NSVisualEffectView` で背景を上書きしていると、動的サンプリングやモーフィングが阻害されるため、移行時は独自背景の撤去が最初の作業になる。
- Xcode 27 / iOS 27 SDK では `UIDesignRequiresCompatibility` が無視される。計画的に標準コンポーネントへ移行する。

## タブバー・サイドバー

- 画面端からインセットされたカプセル型フローティングバー。スクロールダウンで縮小、逆スクロールで流体的に展開。
- 検索タブは右端に独立配置（`Tab(role: .search)`）。
- iPad ではサイドバーへ自動変換（`.tabViewStyle(.sidebarAdaptable)`）。
- サイドバー背面のコンテンツ切れ防止に `.backgroundExtensionEffect()` / `NSBackgroundExtensionView`。
- 最小化: `.tabBarMinimizeBehavior(.onScrollDown)` / `UITabBarController.tabBarMinimizeBehavior`。

## ツールバーの論理グループ化とスクロールエッジ保護

⚬ 同一ガラスピル内にアイコンとテキストを混在させない。
⚬ ツールバー内のSF Symbolsには circle 系ではなく外枠なしシンボルを使い、必ずアクセシビリティラベルを付与する。

```swift
struct ArticleDetailView: View {
    var body: some View {
        ScrollView {
            ArticleBodyContent()
        }
        // 背面に文字や高彩度画像が潜り込む際の可読性保護（.soft または .hard）
        .scrollEdgeEffectStyle(.soft, for: .top)
        .toolbar {
            ToolbarItemGroup(placement: .topBarTrailing) {
                Button("Bookmark", systemImage: "bookmark") { /* ... */ }
                Button("Share", systemImage: "square.and.arrow.up") { /* ... */ }
            }
            // グループ間に固定スペースを入れてガラスピルを分割
            ToolbarSpacer(.fixed)
            ToolbarItem(placement: .confirmationAction) {
                Button("Done") { /* ... */ }
            }
        }
    }
}
```

⚬ iOS 27以降では `toolbarMinimizationBehavior(_:for:)`、`ToolbarOverflowMenu`、`visibilityPriority(_:)` を併用して狭い幅でのオーバーフローを制御できる。

## ガラスボタンスタイル

⚬ `.buttonStyle(.glass)`: 副次フローティング操作用（半透明ガラス＋タッチ放射イルミネーション）。
⚬ `.buttonStyle(.glassProminent)`: 1画面につき1-2個までの最重要CTA専用（ティント強調）。

```swift
HStack(spacing: 12) {
    Button("Filter", systemImage: "line.3.horizontal.decrease") {
        openFilter()
    }
    .buttonStyle(.glass)

    Button("Start Session", systemImage: "play.fill") {
        startSession()
    }
    .buttonStyle(.glassProminent)
    .tint(.blue)
}
```

## カスタムガラスUI・コンテナ統合・流体モーフィング

近接するカスタム要素は必ず `GlassEffectContainer` で囲み、背面サンプリング領域を共有させる（Glass-on-Glass防止＋近接時の液滴融合）。条件切り替えには `.identity` を使う（`isEnabled:` 引数は存在しない）。

```swift
struct FloatingPlaybackControls: View {
    @Namespace private var glassNS
    @State private var isExpanded = false
    @Environment(\.accessibilityReduceTransparency) private var reduceTransparency

    var body: some View {
        GlassEffectContainer(spacing: 18) {
            HStack(spacing: 12) {
                Button {
                    withAnimation(.spring(duration: 0.35, bounce: 0.2)) {
                        isExpanded.toggle()
                    }
                } label: {
                    Image(systemName: isExpanded ? "xmark" : "waveform")
                        .font(.headline)
                        .foregroundStyle(.primary)
                        .frame(width: 44, height: 44)
                }
                .glassEffect(
                    reduceTransparency ? .identity : .regular.interactive(),
                    in: .circle
                )
                .glassEffectID("toggle", in: glassNS)

                if isExpanded {
                    HStack(spacing: 16) {
                        Button("Rewind", systemImage: "gobackward.15") { /* ... */ }
                        Button("Play", systemImage: "play.fill") { /* ... */ }
                        Button("Forward", systemImage: "goforward.15") { /* ... */ }
                    }
                    .labelStyle(.iconOnly)
                    .font(.headline)
                    .foregroundStyle(.primary)
                    .padding(.horizontal, 18)
                    .frame(height: 44)
                    .glassEffect(
                        reduceTransparency ? .identity : .regular.interactive(),
                        in: .capsule
                    )
                    .glassEffectID("transport", in: glassNS)
                }
            }
        }
        .background {
            if reduceTransparency {
                Capsule()
                    .fill(Color(.secondarySystemBackground))
            }
        }
    }
}
```

## 同心円角丸（Concentric Geometry）とシート遷移

```swift
struct ConcentricCardSheetExample: View {
    @Namespace private var transitionNS
    @State private var showSheet = false

    var body: some View {
        VStack {
            Button("Inspect") { showSheet = true }
                .buttonStyle(.glass)
                .matchedTransitionSource(id: "inspectSheet", in: transitionNS)
        }
        .containerShape(.rect(cornerRadius: 28))
        .sheet(isPresented: $showSheet) {
            InspectorSheetView()
                .presentationDetents([.medium, .large])
                .navigationTransition(.zoom(sourceID: "inspectSheet", in: transitionNS))
        }
    }
}
```

⚬ 子要素側では `ConcentricRectangle()` または `.rect(corners: .concentric)` を使用して親コンテナやデバイスベゼルの曲率と揃える。

## 2. UIKit パターン

⚬ カスタムガラスとコンテナ統合: `UIVisualEffectView(effect: UIGlassEffect())` を使い、複数要素を束ねる親には `UIVisualEffectView(effect: UIGlassContainerEffect())` を配置して、その `contentView` 内に各子ガラスビューを追加する。
⚬ ボタン: `UIButton.Configuration.glass()` および `UIButton.Configuration.prominentGlass()` を使用する。
⚬ バーボタン共有背景: 複数の `UIBarButtonItem` を1枚のガラスピルに統合する場合は `item.hidesSharedBackground = false` を確認する。
⚬ アクションシートのアンカー必須化: アクションシートは画面下端固定ではなく起動元コントロール近傍からインライン展開されるため、`alertController.popoverPresentationController?.sourceItem = senderBarButtonItem`（または `sourceView`）を必ず指定する。
⚬ スクロールエッジ: `UIScrollEdgeEffect` と `UIScrollEdgeElementContainerInteraction` でフローティング要素背面のスクロール境界を保護する。

## 3. AppKit パターン（macOS）

`NSGlassEffectView` は背面兄弟ビューとして置かず、必ず `contentView` プロパティに対象コンテンツを設定する（そうしないと Vibrancy 補正が機能しない）。

```swift
import AppKit

final class FloatingToolbarHostingView: NSView {
    private let containerGlass = NSGlassEffectContainerView()
    private let actionGlass = NSGlassEffectView()

    override init(frame frameRect: NSRect) {
        super.init(frame: frameRect)

        let label = NSTextField(labelWithString: "Export")
        label.font = .systemFont(ofSize: 13, weight: .semibold)
        label.textColor = .labelColor

        // 重要: subview追加ではなくcontentViewへ設定する
        actionGlass.contentView = label
        actionGlass.cornerRadius = 14

        containerGlass.translatesAutoresizingMaskIntoConstraints = false
        actionGlass.translatesAutoresizingMaskIntoConstraints = false

        addSubview(containerGlass)
        containerGlass.addSubview(actionGlass)

        NSLayoutConstraint.activate([
            containerGlass.leadingAnchor.constraint(equalTo: leadingAnchor),
            containerGlass.trailingAnchor.constraint(equalTo: trailingAnchor),
            containerGlass.topAnchor.constraint(equalTo: topAnchor),
            containerGlass.bottomAnchor.constraint(equalTo: bottomAnchor),
            actionGlass.leadingAnchor.constraint(equalTo: containerGlass.leadingAnchor, constant: 8),
            actionGlass.trailingAnchor.constraint(equalTo: containerGlass.trailingAnchor, constant: -8),
            actionGlass.topAnchor.constraint(equalTo: containerGlass.topAnchor, constant: 6),
            actionGlass.bottomAnchor.constraint(equalTo: containerGlass.bottomAnchor, constant: -6)
        ])
    }

    required init?(coder: NSCoder) { fatalError("init(coder:) has not been implemented") }
}
```

⚬ 高密度インスペクタ互換: 従来のコンパクトなコントロール寸法を維持する必要があるプロ向けツール画面では `view.prefersCompactControlSizeMetrics = true` を設定する。
⚬ サイドバー背面拡張: `NSSplitViewController` と `NSBackgroundExtensionView` を組み合わせてサイドバー背面のコンテンツ見切れを防ぐ。
⚬ 非アクティブウィンドウ挙動: macOSウィンドウが非キー（非アクティブ）状態になると `NSGlassEffectView` は自動的に不透明寄りの非アクティブ外観へ切り替わるため、アクティブ・非アクティブ双方で前景色（`NSColor.labelColor`）のコントラストを確認する。

## 4. アプリアイコン・ウィジェット

⚬ Icon Composer（`.icon`）: 元レイヤー画像に角丸マスク、ドロップシャドウ、スペキュラ光沢を焼き込まない。前景・中間・背景レイヤーを分離して読み込み、OS側レンダラに Light / Dark / Clear / Tinted および傾き反射を生成させる。
⚬ WidgetKit: `.widgetAccentedRenderingMode(_:)` でロック画面・ホーム画面のガラス・ティント表示に対応する。
