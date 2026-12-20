# AIModel

*Structure* — <https://developer.apple.com/documentation/coreai/aimodel>

A specialized model for running inference on a device.

```swift
struct AIModel
```

### Overview

An `AIModel` represents a specialized `.aimodel` asset, optimized for the current device’s hardware. You create one by loading the asset from disk:

```swift
let model = try await AIModel(contentsOf: modelURL)
```

Use [functionDescriptor(for:)](https://developer.apple.com/documentation/coreai/aimodel/functiondescriptor(for:)) to inspect a function’s inputs and outputs, then load an [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) to run inference.

> **Note:** The model instance is lightweight and doesn’t own weights or intermediate buffers. Those resources belong to the functions you load from it.

## Creating a model

- [init(contentsOf:options:)](https://developer.apple.com/documentation/coreai/aimodel/init(contentsof:options:)) — Creates an [AIModel](https://developer.apple.com/documentation/coreai/aimodel) from a `.aimodel`or `.aimodelc` file.
- [init(resolvingBookmark:)](https://developer.apple.com/documentation/coreai/aimodel/init(resolvingbookmark:)) — Create an `AIModel`  by resolving bookmark data pointing to its specialized asset in a cache

## Loading inference functions

- [loadFunction(named:)](https://developer.apple.com/documentation/coreai/aimodel/loadfunction(named:))
- [functionDescriptor(for:)](https://developer.apple.com/documentation/coreai/aimodel/functiondescriptor(for:)) — Returns a descriptor for the specified function.
- [functionNames](https://developer.apple.com/documentation/coreai/aimodel/functionnames) — The names of the inference functions in this model.

## Specializing a model

- [specialize(contentsOf:options:cache:cachePolicy:)](https://developer.apple.com/documentation/coreai/aimodel/specialize(contentsof:options:cache:cachepolicy:)) — Specializes a model for the current device.

## Inspecting a model

- [bookmarkData](https://developer.apple.com/documentation/coreai/aimodel/bookmarkdata) — Create a bookmark for this AIModel’s cached specialized asset entry as serialized data.
- [deviceArchitectureName](https://developer.apple.com/documentation/coreai/aimodel/devicearchitecturename) — The Core AI architecture name of the current device.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Essentials

- [Integrating on-device AI models in your app with Core AI](https://developer.apple.com/documentation/coreai/integrating-on-device-ai-models-in-your-app-with-core-ai) — Power your app’s intelligent features with an on-device AI model.
- [AIModelAsset](https://developer.apple.com/documentation/coreai/aimodelasset) — An unspecialized source model asset.
