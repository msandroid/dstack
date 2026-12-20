# AssetError

*Structure* — <https://developer.apple.com/documentation/coreai/asseterror>

An error that occurs during model asset operations.

```swift
struct AssetError
```

## Inspecting error information

- [kind](https://developer.apple.com/documentation/coreai/asseterror/kind-swift.property) — The classification of the error.
- [debugMessage](https://developer.apple.com/documentation/coreai/asseterror/debugmessage) — An optional message with additional debugging context.
- [errorDescription](https://developer.apple.com/documentation/coreai/asseterror/errordescription) — A localized description of the error.

## Creating errors

- [init(kind:debugMessage:)](https://developer.apple.com/documentation/coreai/asseterror/init(kind:debugmessage:)) — Creates an asset error.

## Defining error types

- [AssetError.Kind](https://developer.apple.com/documentation/coreai/asseterror/kind-swift.enum) — The reasons an asset operation can fail.

## Conforms To

- [Error](https://developer.apple.com/documentation/swift/error) — A type representing an error value that can be thrown.
- [LocalizedError](https://developer.apple.com/documentation/foundation/localizederror) — A specialized error that provides localized messages describing the error and why it occurred.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.
