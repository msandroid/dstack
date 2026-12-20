# InferenceValue.Kind

*Enumeration* — <https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.enum>

The type of data an inference value contains.

```swift
enum Kind
```

## Defining value kinds

- [InferenceValue.Kind.image](https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.enum/image) — A pixel buffer image value.
- [InferenceValue.Kind.ndArray](https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.enum/ndarray) — A multidimensional array value.

## Conforms To

- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Hashable](https://developer.apple.com/documentation/swift/hashable) — A type that can be hashed into a `Hasher` to produce an integer hash value.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Describing values

- [InferenceValue.Descriptor](https://developer.apple.com/documentation/coreai/inferencevalue/descriptor) — A description of the type and shape of an inference value.
