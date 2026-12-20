# AssetError.Kind

*Enumeration* — <https://developer.apple.com/documentation/coreai/asseterror/kind-swift.enum>

The reasons an asset operation can fail.

```swift
enum Kind
```

## Types of errors

- [AssetError.Kind.corruptedMetadata](https://developer.apple.com/documentation/coreai/asseterror/kind-swift.enum/corruptedmetadata) — An error that indicates the asset metadata is corrupted.
- [AssetError.Kind.duplicateName](https://developer.apple.com/documentation/coreai/asseterror/kind-swift.enum/duplicatename) — An error that indicates a component with that name already exists in the asset.
- [AssetError.Kind.invalidFeatureType(_:)](https://developer.apple.com/documentation/coreai/asseterror/kind-swift.enum/invalidfeaturetype(_:)) — An error that indicates the feature type is invalid.
- [AssetError.Kind.invalidName](https://developer.apple.com/documentation/coreai/asseterror/kind-swift.enum/invalidname) — An error that indicates the component name is invalid.
- [AssetError.Kind.unsupportedVersion(_:)](https://developer.apple.com/documentation/coreai/asseterror/kind-swift.enum/unsupportedversion(_:)) — An error that indicates the asset version is unsupported.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.
