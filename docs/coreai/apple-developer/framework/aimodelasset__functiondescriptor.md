# AIModelAsset.FunctionDescriptor

*Structure* — <https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor>

A description of a function in the model’s program.

```swift
struct FunctionDescriptor
```

## Inspecting function details

- [name](https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor/name) — The function’s symbol name.
- [inputs](https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor/inputs) — The descriptions of the function’s inputs.
- [outputs](https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor/outputs) — The descriptions of the function’s outputs.

## Instance Properties

- [states](https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor/states) — The descriptions of the function’s states.

## Conforms To

- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Hashable](https://developer.apple.com/documentation/swift/hashable) — A type that can be hashed into a `Hasher` to produce an integer hash value.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Supporting types

- [AIModelAsset.Metadata](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct) — The metadata for a model asset, including author, license, and custom key-value pairs.
- [AIModelAsset.Summary](https://developer.apple.com/documentation/coreai/aimodelasset/summary) — A summary of a model’s structure and statistics.
- [AIModelAsset.ValueDescriptor](https://developer.apple.com/documentation/coreai/aimodelasset/valuedescriptor) — A description of a function’s input or output value.
