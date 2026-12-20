# AIModelAsset

*Structure* — <https://developer.apple.com/documentation/coreai/aimodelasset>

An unspecialized source model asset.

```swift
struct AIModelAsset
```

### Overview

Use a model asset to inspect a model’s structure and metadata without specializing it for a specific device. This lets you query model information without performing specialization, which is an expensive operation. You create a model asset by providing the URL of an `.aimodel` bundle on disk:

```swift
let asset = try AIModelAsset(contentsOf: modelURL)
guard let summary = try asset.summary(includingStatistics: true) else { return }
```

Unlike [AIModel](https://developer.apple.com/documentation/coreai/aimodel), a model asset can’t perform inference. Instead, use it to query model information such as function signatures, input and output descriptions, compute and storage types, and author-provided metadata.

## Loading an asset

- [init(contentsOf:)](https://developer.apple.com/documentation/coreai/aimodelasset/init(contentsof:)) — Creates a model asset from the contents of the specified URL.
- [isValid(at:)](https://developer.apple.com/documentation/coreai/aimodelasset/isvalid(at:)) — Returns a Boolean value that indicates whether the URL contains a valid model asset.

## Inspecting an asset

- [metadata](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.property) — The author-provided metadata for the model asset.
- [summary(includingStatistics:)](https://developer.apple.com/documentation/coreai/aimodelasset/summary(includingstatistics:)) — Returns the model summary.
- [url](https://developer.apple.com/documentation/coreai/aimodelasset/url) — The file URL of the model asset bundle on disk.

## Modifying an asset

- [updateMetadata(_:)](https://developer.apple.com/documentation/coreai/aimodelasset/updatemetadata(_:)) — Updates the asset metadata.
- [removeDerivedArtifacts()](https://developer.apple.com/documentation/coreai/aimodelasset/removederivedartifacts()) — Removes all derived artifacts for the model’s program.

## Supporting types

- [AIModelAsset.FunctionDescriptor](https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor) — A description of a function in the model’s program.
- [AIModelAsset.Metadata](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct) — The metadata for a model asset, including author, license, and custom key-value pairs.
- [AIModelAsset.Summary](https://developer.apple.com/documentation/coreai/aimodelasset/summary) — A summary of a model’s structure and statistics.
- [AIModelAsset.ValueDescriptor](https://developer.apple.com/documentation/coreai/aimodelasset/valuedescriptor) — A description of a function’s input or output value.

## Essentials

- [Integrating on-device AI models in your app with Core AI](https://developer.apple.com/documentation/coreai/integrating-on-device-ai-models-in-your-app-with-core-ai) — Power your app’s intelligent features with an on-device AI model.
- [AIModel](https://developer.apple.com/documentation/coreai/aimodel) — A specialized model for running inference on a device.
