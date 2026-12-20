# NDArray

*Structure* — <https://developer.apple.com/documentation/coreai/ndarray>

A multidimensional array of scalar values used for model inference.

```swift
struct NDArray
```

### Overview

An `NDArray` stores data in a layout defined by its [shape](https://developer.apple.com/documentation/coreai/ndarray/shape), [scalarType](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.property), and [strides](https://developer.apple.com/documentation/coreai/ndarray/strides).

## Creating an array

- [init(shape:scalarType:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:)) — Creates an array with the specified shape and scalar type.
- [init(shape:scalarType:strides:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:)) — Creates an array with the specified shape, scalar type, and strides.
- [init(shape:scalarType:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:interleavelayout:)) — Initialize an NDArray with the provided shape, scalar type, strides, and interleaved dimension.
- [init(scalars:shape:)](https://developer.apple.com/documentation/coreai/ndarray/init(scalars:shape:)) — Initialize an ndArray with a copy of some sequence of scalars, stored in the ndArray in row-major order.
- [init(descriptor:)](https://developer.apple.com/documentation/coreai/ndarray/init(descriptor:)) — Creates an array with the shape and preferred strides from the specified descriptor.

## Inspecting an array

- [shape](https://developer.apple.com/documentation/coreai/ndarray/shape) — The length of each dimension of the array.
- [scalarType](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.property) — The scalar type of the array.
- [strides](https://developer.apple.com/documentation/coreai/ndarray/strides) — The distance, in elements, between consecutive values along each dimension.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/interleavelayout-swift.property) — Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.

## Accessing elements

- [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/view(as:)) — Returns a read-only, typed view of this array’s elements.
- [mutableView(as:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview(as:)) — Returns a mutable, typed view of this array’s elements.
- [rawView()](https://developer.apple.com/documentation/coreai/ndarray/rawview()) — Returns a read-only, raw view of this array’s storage.
- [mutableRawView()](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview()) — Returns a mutable, raw view of this array’s storage.

## Accessing views

- [NDArray.View](https://developer.apple.com/documentation/coreai/ndarray/view) — An immutable non-owning view over the contents of a `NDArray`.
- [NDArray.MutableView](https://developer.apple.com/documentation/coreai/ndarray/mutableview) — A mutable view over the storage of a tensor.
- [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview) — A type-erased immutable view over the memory owned by a tensor.
- [NDArray.MutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview) — A type-erased mutable view over the memory owned by a tensor.

## Defining scalar types

- [NDArray.ScalarType](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum) — The possible scalar types.

## Describing interleaved layouts

- [NDArray.InterleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/interleavelayout-swift.struct) — Describes the interleaved memory layout of an ndArray dimension.

## Supporting subscripts

- [NDArray.RangeExpression](https://developer.apple.com/documentation/coreai/ndarray/rangeexpression)

## Conforms To

- [Escapable](https://developer.apple.com/documentation/swift/escapable) — A type whose values can persist beyond their immediate local scope.
- [InferenceValue.MutableViewRepresentable](https://developer.apple.com/documentation/coreai/inferencevalue/mutableviewrepresentable) — A type that can provide a mutable view of itself as an inference value.
- [InferenceValue.ViewRepresentable](https://developer.apple.com/documentation/coreai/inferencevalue/viewrepresentable) — A type that can provide a read-only view of itself as an inference value.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Multidimensional arrays

- [Accessing multidimensional array data](https://developer.apple.com/documentation/coreai/accessing-multidimensional-array-data) — Read and write model inputs and outputs through views that match your memory layout.
- [NDArrayDescriptor](https://developer.apple.com/documentation/coreai/ndarraydescriptor) — A description of an array’s shape, scalar type, and memory layout expectations.
