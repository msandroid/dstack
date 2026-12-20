# AIModelAsset.Summary

*Structure* — <https://developer.apple.com/documentation/coreai/aimodelasset/summary>

A summary of a model’s structure and statistics.

```swift
struct Summary
```

### Overview

Obtain a summary by calling [summary(includingStatistics:)](https://developer.apple.com/documentation/coreai/aimodelasset/summary(includingstatistics:)). The summary describes the model’s functions, storage types, compute types, and operation distribution.

## Inspecting precision information

- [computeTypes](https://developer.apple.com/documentation/coreai/aimodelasset/summary/computetypes) — The unique compute type names the model uses.
- [storageTypes](https://developer.apple.com/documentation/coreai/aimodelasset/summary/storagetypes) — The unique scalar storage types and their element counts.

## Reviewing operation distribution

- [operationDistribution](https://developer.apple.com/documentation/coreai/aimodelasset/summary/operationdistribution) — The distribution of operations in the model, each with a count.

## Inspecting functions

- [functions](https://developer.apple.com/documentation/coreai/aimodelasset/summary/functions) — The functions in the model’s program.

## Supporting types

- [AIModelAsset.Summary.OperationCount](https://developer.apple.com/documentation/coreai/aimodelasset/summary/operationcount) — A model operation and the number of times it occurs.
- [AIModelAsset.Summary.StorageType](https://developer.apple.com/documentation/coreai/aimodelasset/summary/storagetype) — A scalar storage type and the number of elements that use it.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Supporting types

- [AIModelAsset.FunctionDescriptor](https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor) — A description of a function in the model’s program.
- [AIModelAsset.Metadata](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct) — The metadata for a model asset, including author, license, and custom key-value pairs.
- [AIModelAsset.ValueDescriptor](https://developer.apple.com/documentation/coreai/aimodelasset/valuedescriptor) — A description of a function’s input or output value.
