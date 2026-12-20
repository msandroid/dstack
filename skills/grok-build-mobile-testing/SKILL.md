---
name: grok-build-mobile-testing
description: Design, configure, and troubleshoot automated iOS, macOS, and Android app testing workflows using Grok Build (formerly Cursor) macOS Cloud Agents (Mac VMs) and Linux nested-virtualization Android emulators. Generates .cursor/environment.json configs, xcodebuild/simctl and Gradle/ADB/emulator test commands, Computer Use verification prompts, and fallback plans for local Xcode MCP or Self-Hosted Mac workers. Use when the user asks to set up Grok Build mobile/macOS app testing, write .cursor/environment.json for iOS or Android, automate Simulator/Emulator UI checks with PR artifacts, or debug macOS VM and /dev/kvm emulator failures.
---

# grok-build-mobile-testing

Grok Build（旧Cursor）のmacOS Cloud Agents（Mac VM）とLinux入れ子の仮想化（Nested Virtualization）を用いて、iOS・iPadOS・watchOS・macOS・Androidアプリのビルド、自動テスト、Computer UseによるGUI検証、PRアーティファクト添付までを一貫して構築・トラブルシュートするスキルです。

## When to Use

- Grok BuildのmacOS VMやAndroidエミュレーターでモバイル/macOSアプリの自動テスト環境を構築したいとき
- iOS/macOSまたはAndroid向けの `.cursor/environment.json` とセットアップスクリプトを作成したいとき
- `xcodebuild` / `xcrun simctl` や Gradle / `emulator` / `adb` を使ったヘッドレス・署名なしテストコマンドを設計したいとき
- Cloud AgentにComputer UseでGUI操作とスクリーンショット・録画付きのPR検証を行わせるプロンプトを作成したいとき
- macOS Cloud Agentsのベータ制約（Privacy Mode、GitLab、ネットワーク制限など）に当たり、ローカルXcode MCPやSelf-Hosted Macワーカーへ切り替えるとき
- macOS VMのbash 3.2/BSDコマンド起因エラーやAndroid `/dev/kvm` 起動エラーを解決したいとき

## Steps

### 1. 実行環境を選定する

最初にユーザーの要件（対象OS、Gitホスト、セキュリティ要件、プラン）を確認し、最適な実行環境を1つ選びます。Cloud Agentsの利用にはPremium以上の有料プラン（Teams/Enterprise/旧有料プラン含む）が必要です。

- **macOS Cloud Agents（マネージドVM）**: iOS/iPadOS/watchOS/macOSのビルドとSimulatorテストの標準選択。Apple ID・コード署名不要。GitHub/Origin/Bitbucket Cloud、かつAllow all network access許可・Privacy Mode無効が条件です。
- **Linux Cloud Agents（入れ子の仮想化）**: Androidエミュレーター、Espresso、`connectedAndroidTest`、UI操作検証の標準選択。ユニットテストやlintのみなら入れ子の仮想化を無効のまま運用します（ホスト枯渇による起動失敗を防ぐため）。
- **ローカルXcode MCP連携**: Privacy Modeやネットワーク制限がある場合、またはローカルMacで高速に反復したい場合の代替手段。Xcode 26.3以降（`xcrun mcpbridge`内蔵）を起動し、`Settings > Intelligence > Model Context Protocol` で `Xcode Tools` を有効化します。
- **Self-Hosted Machines（Macワーカー）**: 自社Mac（Mac mini等）をチーム共有プール（例: `ios`プール）として運用したい場合の代替手段。`cursor-agent worker --computer-use start`（`grok worker`ではない）を使用します。

### 2. `.cursor/environment.json` と依存インストールを構成する

#### iOS / macOS（macOS Cloud Agents）

OSはApple silicon上のmacOS 26 Tahoe、既定Xcodeは27.2（26.6同梱、固定指定可能: `16.4`, `26.6`, `27.1`, `27.2`）です。リポジトリ直下に `.cursor/environment.json` を作成します。

```json
{
  "platform": "macos",
  "macos": { "xcode": "26.6" },
  "install": "pod install"
}
```

セットアップスクリプト作成時の必須ルール:

- `/bin/bash` は **bash 3.2** のため、`mapfile`、連想配列、`${var,,}`、`|&`（代わりに `2>&1 |`）は使わない
- 標準ツールはBSD版のため、`sed -i ''` のように空サフィックスを付ける（GNU版は `gsed`、`gdate` 等 `g` 接頭辞を使用）
- パッケージ導入は `sudo` なしの `brew install` を使用する（システム全体の `.pkg` 等のみパスワードなし `sudo` 可）
- `~/.zshrc` や `~/.zprofile` は読み込まれないため、必要な `PATH` や環境変数はスクリプト内で明示する
- `build`、`image`、`snapshot`、`shell: "powershell"` はmacOS環境で非対応のため記述しない
- 設定変更後は必ずCloud AgentsダッシュボードでフルBuildを実行し、成功後に新しいエージェントを起動する

#### Android（Linux Cloud Agents + 入れ子の仮想化）

エミュレーターを使う環境のみ、デフォルトブランチの `.cursor/environment.json` に `"virtualization": "nested"` を設定します。各スクリプトは独立したシェルで動くため、`ANDROID_HOME` は各ステップで明示します。

```json
{
  "virtualization": "nested",
  "baseInstall": "bash .cursor/install-android-sdk.sh",
  "install": "ANDROID_HOME=$HOME/android-sdk ./gradlew assembleDebug"
}
```

設定保存後にフルBuildを実行し、成功後に新しいエージェントを起動します（稼働中のエージェントには `/dev/kvm` が動的付与されません）。

### 3. ビルドとテストの実行コマンドを設計する

#### iOS Simulator（署名・Apple ID不要）

`CODE_SIGNING_ALLOWED=NO` を必ず付与します。watchOS/tvOS/visionOSランタイムが必要な場合は `xcodebuild -downloadPlatform <platform>` でApple IDなしに取得できます（数GB必要）。

```bash
xcrun simctl list devices available
xcrun simctl boot 'iPhone 17'

xcodebuild -workspace MyApp.xcworkspace -scheme MyApp \
  -destination 'platform=iOS Simulator,name=iPhone 17' \
  -derivedDataPath build CODE_SIGNING_ALLOWED=NO build test

xcrun simctl install booted build/Build/Products/Debug-iphonesimulator/MyApp.app
xcrun simctl launch booted com.example.MyApp
```

#### Android Emulator（KVMハードウェアアクセラレーション）

`/dev/kvm` は `sudo` なしで読み書き可能です。エミュレーター起動前にKVMとアクセラレーションを検証し、ブート完了を待機してからAPKをインストールします。

```bash
[ -r /dev/kvm ] && [ -w /dev/kvm ] && echo "KVM ready"

export ANDROID_HOME="$HOME/android-sdk"
export PATH="$ANDROID_HOME/emulator:$ANDROID_HOME/platform-tools:$PATH"
emulator -accel-check

ANDROID_HOME="$HOME/android-sdk" ./gradlew assembleDebug

emulator -avd pixel -no-window -gpu swiftshader_indirect -no-snapshot &
adb wait-for-device
until [ "$(adb shell getprop sys.boot_completed)" = 1 ]; do sleep 5; done
adb install app/build/outputs/apk/debug/app-debug.apk
```

### 4. エージェント向けの検証プロンプトとPR運用を設計する

エージェントへタスクを渡す際は、実装内容だけでなく検証手順と証跡要件を明示します。

- ビルド成功・自動テスト通過の確認コマンドを指定する
- Simulatorまたはエミュレーター上でアプリを起動し、Computer Useで対象の画面遷移・入力フローを操作させる
- 検証結果のスクリーンショット、録画動画、関連ログをPRアーティファクトとして添付するよう指示する
- 複数プラットフォームを同時検証する場合は、単一プロンプトからmacOS・Linuxエージェントを並列起動させる
- 実行中の画面確認や手動介入が必要な場合は **Remote Desktop Control** を使用する

### 5. 制約とエラーをトラブルシュートする

代表的なエラーと対処:

- **`macOS environments boot a fixed image and cannot set build, image, or snapshot`**: `.cursor/environment.json` とダッシュボード設定から `build`・`image`・`snapshot` を削除する
- **`macOS machines are not available for this account` / ネットワーク系エラー**: ユーザー・環境・チームの全レベルで **Allow all network access** が有効か確認する。Privacy Mode・CMEK・Dedicated deployment有効時はmacOS VM非対応のため、Linux環境・ローカルXcode MCP・Self-Hosted Macワーカーへ切り替える
- **開発サーバーや常駐プロセスが消えている**: VMは最大7日間稼働し、スリープ時にメモリとプロセス・ターミナルセッションが終了する。再起動するか `.cursor/environment.json` の `terminals` に起動コマンドを定義する
- **Androidで `/dev/kvm` が見えない / `emulator -accel-check` 失敗**: デフォルトブランチの `"virtualization": "nested"`、設定後のフルBuild成功、新規エージェント起動の3点を確認し、`ls -l /dev/kvm` で権限を点検する
- **Self-Hosted MacでComputer Useが動かない**: `Cursor Computer Use` ヘルパーアプリ（Bundle ID: `co.anysphere.cursor-computer-use`）に「アクセシビリティ」と「画面収録」権限を付与し、GUI自動ログインと画面維持を設定する（macOS 15以降は画面収録権限の定期再承認に注意）

## Gotchas

- **ベータ版macOS VMのセキュリティ制約**: HTTP secrets、GitLab/GHES、署名付きコミット必須リポジトリ、Privacy Mode、CMEK、ネットワーク許可/ブロックリストはすべて非対応です。導入前に必ずリポジトリとチームのポリシーを確認してください。
- **GitHubへのアーティファクト自動埋め込み（Post artifacts to GitHub）**: GitHub画像プロキシの仕様上、認証不要で閲覧できる長い推測困難な公開URLが使われます。機密画面を含む場合は有効化に注意してください。
- **Androidエミュレーターのコールドブート遅延**: 起動に数分かかることがあります。また `nested` 指定は対応ホストの空き待ちで失敗するリスクがあるため、通常テストと分離してください。
- **エビデンスの鮮度と実機限界**: Simulator/エミュレーターの成功は実機挙動・周辺機器・課金・リリース署名・ストア配信を保証しません。複数回の修正やスリープ復帰後は、PR添付の録画が最終コミットに対する結果かを人間が確認してください。
- **CI failure auto-fixの挙動**: Teams/Enterpriseで利用可能ですが、人間がpushした場合やベースブランチでも落ちている場合、10回試行済み時はスキップされます。PR単位で止める場合は `@cursor autofix off` とコメントします。
