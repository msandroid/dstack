# Core AI 開発者ドキュメント集

Apple **Core AI**（macOS / iOS 27+ のオンデバイス AI 推論フレームワーク）に関する一次資料をまとめたものです。エージェントや開発者がオフラインで参照できるように、Markdown に変換して収録しています。

- 取得日: 2026-12-20
- `apple/coreai-models` のコミット: `ba05a6d`（2026-12-19）
- 再取得: `docs/coreai/_tools/refresh.sh [path/to/coreai-models]`

## Core AI の全体像

| レイヤー | ツール | 役割 |
| --- | --- | --- |
| 作成・再構成 | PyTorch + `coreai-models` のプリミティブ | Neural Engine / GPU 向けのレイアウト（BC1S など）、KV キャッシュ、op の互換性 |
| 圧縮 | `coreai-opt`（`apple/coreai-optimization`） | 量子化（W8 / W4 / ブロック単位）、パレット化（k-means）、プルーニング、混合精度 |
| 変換 | `coreai-torch`（`TorchConverter`） | `torch.export` → `AIProgram` → `.aimodel`。composite op、カスタム lowering、Metal カーネル |
| AOT コンパイル | `xcrun coreai-build compile` | `.aimodel` からデバイスアーキテクチャごとの `.aimodelc` を生成し、端末上の特殊化時間を短縮 |
| 実行（Swift） | `CoreAI` framework | `AIModel` → `InferenceFunction` → `NDArray` / `CVPixelBuffer`。特殊化とキャッシュ（`AIModelCache`） |
| 実行（Python） | `coreai.runtime` | Mac 上の検証用 `AIModel.load` / `NDArray` |
| LLM 連携 | Foundation Models | Core AI の LLM を `LanguageModelSession(model:)` で、Apple のモデルと同じ API から使う |
| デバッグ | Xcode モデルビューア、Core AI Debugger、debug gauge、Instruments | 構造の確認、参照実行との差分、実行時プロファイル |

最小構成の流れは次のとおりです。

```python
# 変換（Python）
ep = torch.export.export(model, args=(example,)).run_decompositions(coreai_torch.get_decomp_table())
coreai_torch.TorchConverter().add_exported_program(ep, input_names=["x"], output_names=["y"]).to_coreai().save_asset("M.aimodel")
```

```swift
// 実行（Swift）
let model = try await AIModel(contentsOf: url)          // 初回はデバイス向けに特殊化してキャッシュ
let fn = try model.loadFunction(named: "main")!
var out = try await fn.run(inputs: ["x": input])
let y = out.remove("y")?.ndArray
```

## 押さえておくべき要点

- **特殊化（specialization）**: `AIModel(contentsOf:)` は初回にデバイス固有のコードを生成するため、大きなモデルでは時間がかかります。`AIModel.specialize(...)` で事前に実行するか、`AIModelCache.default.model(for:options:)` でキャッシュ済みか確認できます。キャッシュは OS 更新で必ず無効になります。
- **AOT コンパイル**: `coreai-build` は Apple Intelligence 対応端末（A17 Pro 以降、M1 以降、Vision Pro）向けのみ対応し、tvOS / watchOS は非対応です。`.aimodelc` はアーキテクチャごとに作られるので、`AIModel.deviceArchitectureName` に一致するものを配信します。
- **可変形状**: トークンを1つずつ伸ばす LLM のように形状が頻繁に変わる場合は、`SpecializationOptions.expectFrequentReshapes = true` を指定します。
- **計算ユニット**: 既定値はレイテンシが最小になる組み合わせです。`.cpuOnly` や `preferredComputeUnitKind` は計測してから使います。iOS 向け LLM では `--preferred-compute neural-engine` を付けないと GPU で動きます。
- **キャッシュの寿命**: 元の `.aimodel` を消したい場合は `.persistent` ポリシーと `bookmarkData` を使います。App Group で複数アプリ間でキャッシュを共有できます。
- **精度の確認**: PyTorch の参照出力と PSNR で比較します。目安は fp32 で 70 dB 超、fp16 で 50 dB 超、4bit パレット化で約 40 dB です。
- **既存レシピを先に確認**: 主要な OSS モデル（Gemma / Qwen / Mistral / Whisper / Parakeet / SAM3 / FLUX.2 / Wan / YOLO など）は `coreai-models/models/` にエクスポート手順があります。

## 収録内容

| ディレクトリ | 内容 | 出典 | ライセンス |
| --- | --- | --- | --- |
| [`apple-developer/framework/`](apple-developer/framework/README.md) | Core AI framework の記事 8 本と API シンボル（全 129 ページ） | [developer.apple.com/documentation/coreai](https://developer.apple.com/documentation/coreai) | © Apple Inc. |
| [`apple-developer/related/`](apple-developer/related/) | Foundation Models 連携、Evaluations、バックグラウンド推論の entitlement | developer.apple.com | © Apple Inc. |
| [`wwdc26/`](wwdc26/) | WWDC26 セッション 324 / 325 / 326 / 330 のチャプター、コード、トランスクリプト | [developer.apple.com/videos](https://developer.apple.com/videos/wwdc2026/) | © Apple Inc. |
| [`coreai-torch/`](coreai-torch/index.md) | 変換ツールのガイド、チュートリアル、API、FAQ、リリースノート | [apple.github.io/coreai-torch](https://apple.github.io/coreai-torch/main/) | BSD-3-Clause |
| [`coreai-optimization/`](coreai-optimization/index.md) | 量子化、パレット化、プルーニング、混合精度、デバッグ、チュートリアル | [apple.github.io/coreai-optimization](https://apple.github.io/coreai-optimization/) | BSD-3-Clause |
| [`coreai-models/`](coreai-models/README.md) | リポジトリの README / AGENTS.md、モデル別のエクスポート手順 40 件、公式エージェントスキル 4 件 | [github.com/apple/coreai-models](https://github.com/apple/coreai-models) | BSD-3-Clause |
| [`_tools/`](_tools/) | 再取得スクリプト（DocC JSON クローラーなど） | — | — |

## 目的別の読み方

| やりたいこと | 最初に読むもの |
| --- | --- |
| Core AI の概要をつかむ | [`wwdc26/324-meet-core-ai.md`](wwdc26/324-meet-core-ai.md) |
| アプリに `.aimodel` を組み込む | [Integrating on-device AI models](apple-developer/framework/integrating-on-device-ai-models-in-your-app-with-core-ai.md)、[`wwdc26/326`](wwdc26/326-integrate-on-device-ai-models-using-core-ai.md) |
| 読み込みの遅さやキャッシュを調整する | [Managing specialization and caching](apple-developer/framework/managing-model-specialization-and-caching.md)、[AOT compilation](apple-developer/framework/compiling-core-ai-models-ahead-of-time.md) |
| OSS の LLM / ASR / ビジョンモデルを使う | [`coreai-models/models/README.md`](coreai-models/models/README.md) とモデル別ファイル |
| LLM を Foundation Models の API で動かす | [Running a Core AI model in a Foundation Models session](apple-developer/related/running-a-core-ai-model-in-a-foundation-models-session.md) |
| 自作の PyTorch モデルを変換する | [`coreai-torch/getting-started_quickstart.md`](coreai-torch/getting-started_quickstart.md)、[`guides_conversion-workflows.md`](coreai-torch/guides_conversion-workflows.md) |
| Neural Engine / GPU 向けにモデルを作り直す | [`coreai-models/skills/model-authoring/`](coreai-models/skills/model-authoring/SKILL.md)、[`wwdc26/325`](wwdc26/325-dive-into-core-ai-model-authoring-and-optimization.md) |
| モデルを小さくする | [`coreai-optimization/index.md`](coreai-optimization/index.md)、[`coreai-models/skills/model-compression-exploration/`](coreai-models/skills/model-compression-exploration/SKILL.md) |
| カスタム Metal カーネルを入れる | [`coreai-torch/guides_custom-metal-kernels.md`](coreai-torch/guides_custom-metal-kernels.md)、[`wwdc26/330`](wwdc26/330-optimize-custom-ml-operations-with-metal-tensors.md) |
| 精度ずれや性能問題を調べる | [Inspecting, debugging, and profiling](apple-developer/framework/inspecting-debugging-and-profiling-core-ai-models.md)、[`coreai-torch/api_debugging.md`](coreai-torch/api_debugging.md) |

## 実運用でわかった注意点（VideoGemmaRust での統合から）

- 8 GB RAM の Mac では、Gemma 4 E4B が端末上の特殊化中に 6 GB を超えて強制終了されます（coreai-models #507）。E2B を使ってください。
- Core AI の Parakeet は v2（英語）と v3（欧州 25 言語）のみで、`SpeechRecognitionModel.transcribe` はタイムスタンプを返しません。日本語 ASR や単語単位のタイミングが必要な場合は、別のエンジン（whisper.cpp など）と組み合わせます。
- Gemma 4 や SAM3 は Hugging Face の gated モデルです。ライセンスに同意し、`hf auth login` を済ませてからエクスポートします。
- Rust など Swift 以外のアプリからは、`coreai-models` の CLI（`llm-runner --json-schema`、`video-segmenter --output-json`）か、小さな Swift ブリッジを子プロセスとして呼び出し、JSON をやり取りするのが簡単です。

## 著作権について

`apple-developer/` と `wwdc26/` は Apple Inc. の著作物で、参照用に原文のまま収録しています。各ファイルの先頭に元の URL があります。`coreai-torch/`、`coreai-optimization/`、`coreai-models/` は BSD-3-Clause で、各ディレクトリに `LICENSE` を同梱しています。
