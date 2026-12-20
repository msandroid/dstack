# summary(includingStatistics:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/aimodelasset/summary(includingstatistics:)>

Returns the model summary.

```swift
func summary(includingStatistics: Bool) throws -> AIModelAsset.Summary?
```

## Parameters

- `includingStatistics`: A Boolean value that indicates whether to read detailed model statistics. If `false`, the summary contains only version information and function signatures. Including model statistics is considerably slower for large models.

### Return Value

The model summary, or `nil` if no program bytecode exists.

## Inspecting an asset

- [metadata](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.property) — The author-provided metadata for the model asset.
- [url](https://developer.apple.com/documentation/coreai/aimodelasset/url) — The file URL of the model asset bundle on disk.
