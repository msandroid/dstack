# InferenceValue.Descriptor

*Enumeration* — <https://developer.apple.com/documentation/coreai/inferencevalue/descriptor>

A description of the type and shape of an inference value.

```swift
enum Descriptor
```

### Overview

You obtain descriptors from [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) to inspect what kind of value a function expects for each input or output.

## Defining value descriptors

- [InferenceValue.Descriptor.image(_:)](https://developer.apple.com/documentation/coreai/inferencevalue/descriptor/image(_:))
- [InferenceValue.Descriptor.ndArray(_:)](https://developer.apple.com/documentation/coreai/inferencevalue/descriptor/ndarray(_:))

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Describing values

- [InferenceValue.Kind](https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.enum) — The type of data an inference value contains.
