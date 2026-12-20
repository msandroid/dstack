# init(contentsOf:options:)

*Initializer* — <https://developer.apple.com/documentation/coreai/aimodel/init(contentsof:options:)>

Creates an [AIModel](https://developer.apple.com/documentation/coreai/aimodel) from a `.aimodel`or `.aimodelc` file.

```swift
init(contentsOf modelURL: URL, options: SpecializationOptions = .default) async throws
```

## Parameters

- `modelURL`: The URL of a `.aimodel` or `.aimodelc` file.
- `options`: Options for the specialization process.

### Discussion

This initializer specializes the model if needed, caching the result for future calls.

Specializing the model can take a significant amount of time depending on model size and the compute unit types it targets. This initializer always uses the [default](https://developer.apple.com/documentation/coreai/aimodelcache/default) cache.

> **Throws:** If specializing or loading the model fails.

## Creating a model

- [init(resolvingBookmark:)](https://developer.apple.com/documentation/coreai/aimodel/init(resolvingbookmark:)) — Create an `AIModel`  by resolving bookmark data pointing to its specialized asset in a cache
