# NDArrayDescriptor

*Structure* — <https://developer.apple.com/documentation/coreai/ndarraydescriptor>

A description of an array’s shape, scalar type, and memory layout expectations.

```swift
struct NDArrayDescriptor
```

### Overview

You obtain an `NDArrayDescriptor` from an [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) by querying the descriptor of a specific input or output:

```swift
let valueDescriptor = functionDescriptor.inputDescriptor(of: "x")!
guard case .ndArray(let ndArrayDescriptor) = valueDescriptor else { ... }
```

The descriptor contains the expectations for an array value that you provide to an [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction). Most expectations are strict: for example, if the descriptor specifies [scalarType](https://developer.apple.com/documentation/coreai/ndarraydescriptor/scalartype) as `.float32`, the array you provide must use `.float32`.

## Inspecting descriptor properties

- [shape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/shape) — The length of each dimension of the array.
- [scalarType](https://developer.apple.com/documentation/coreai/ndarraydescriptor/scalartype) — The scalar type of the array.
- [rank](https://developer.apple.com/documentation/coreai/ndarraydescriptor/rank) — The number of dimensions in the array.
- [hasDynamicShape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/hasdynamicshape) — A Boolean value that indicates whether the shape has any dynamic dimensions.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarraydescriptor/interleavelayout) — Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.

## Computing layout

- [minimumByteCount](https://developer.apple.com/documentation/coreai/ndarraydescriptor/minimumbytecount) — The minimum number of bytes needed for storage with this descriptor’s shape and preferred strides.
- [preferredStrides](https://developer.apple.com/documentation/coreai/ndarraydescriptor/preferredstrides) — The strides that avoid data layout transformations during inference.

## Resolving dynamic shapes

- [resolvingDynamicDimensions(_:)](https://developer.apple.com/documentation/coreai/ndarraydescriptor/resolvingdynamicdimensions(_:)) — Returns a new descriptor with all dynamic dimensions replaced by concrete values.

## Conforms To

- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Multidimensional arrays

- [Accessing multidimensional array data](https://developer.apple.com/documentation/coreai/accessing-multidimensional-array-data) — Read and write model inputs and outputs through views that match your memory layout.
- [NDArray](https://developer.apple.com/documentation/coreai/ndarray) — A multidimensional array of scalar values used for model inference.
