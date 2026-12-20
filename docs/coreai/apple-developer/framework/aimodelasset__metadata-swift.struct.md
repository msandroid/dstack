# AIModelAsset.Metadata

*Structure* — <https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct>

The metadata for a model asset, including author, license, and custom key-value pairs.

```swift
struct Metadata
```

### Overview

Access metadata through the [metadata](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.property) property. To modify metadata, use [updateMetadata(_:)](https://developer.apple.com/documentation/coreai/aimodelasset/updatemetadata(_:)), which writes changes back to disk.

In addition to the standard properties like [author](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/author) and [license](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/license), you can store custom key-value pairs using subscript syntax:

```swift
var asset = try AIModelAsset(contentsOf: modelURL)
try asset.updateMetadata { metadata in
  metadata.author = "Alice"
  metadata["iterations"] = 1000
  metadata["accuracy"] = 0.95
}
```

## Creating metadata

- [init()](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/init()) — Creates metadata with no values set.

## Reading model information

- [description](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/description) — A human-readable description of the model.
- [author](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/author) — The name of the model’s author.
- [license](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/license) — The license text for the model.
- [creationDate](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/creationdate) — The model’s creation date.

## Accessing creator-defined metadata

- [creatorDefinedMetadata](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/creatordefinedmetadata) — The custom key-value pairs defined by the model’s creator.
- [subscript(_:_:)](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/subscript(_:_:)-44ov4) — Accesses a custom metadata string value for the specified key.
- [subscript(_:_:)](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/subscript(_:_:)-50v52) — Accesses a custom metadata Boolean value for the specified key.
- [subscript(_:_:)](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/subscript(_:_:)-5o1kb) — Accesses a custom metadata array value for the specified key.
- [subscript(_:_:)](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/subscript(_:_:)-5se5j) — Accesses a custom metadata dictionary value for the specified key.
- [subscript(_:_:)](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/subscript(_:_:)-6bxrd) — Accesses a custom metadata number value for the specified key.
- [subscript(_:_:)](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/subscript(_:_:)-9hpy0) — Accesses a custom metadata integer value for the specified key.

## Defining value types

- [AIModelAsset.Metadata.CreatorDefinedValue](https://developer.apple.com/documentation/coreai/aimodelasset/metadata-swift.struct/creatordefinedvalue) — A custom metadata value.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Supporting types

- [AIModelAsset.FunctionDescriptor](https://developer.apple.com/documentation/coreai/aimodelasset/functiondescriptor) — A description of a function in the model’s program.
- [AIModelAsset.Summary](https://developer.apple.com/documentation/coreai/aimodelasset/summary) — A summary of a model’s structure and statistics.
- [AIModelAsset.ValueDescriptor](https://developer.apple.com/documentation/coreai/aimodelasset/valuedescriptor) — A description of a function’s input or output value.
