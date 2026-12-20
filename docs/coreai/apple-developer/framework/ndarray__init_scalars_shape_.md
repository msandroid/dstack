# init(scalars:shape:)

*Initializer* — <https://developer.apple.com/documentation/coreai/ndarray/init(scalars:shape:)>

Initialize an ndArray with a copy of some sequence of scalars, stored in the ndArray in row-major order.

```swift
init<Scalar>(scalars: some Sequence, shape: [Int]) where Scalar : BitwiseCopyable
```

## Parameters

- `scalars`: A sequence of scalars to be copied into the new ndArray. Note that `Scalar` must be a type that corresponds to a scalar type found on the [NDArray.ScalarType](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.enum) enum.
- `shape`: The shape of the new ndArray. The ndArray will be stored in row-major order and the scalars will be assigned in row-major order.

### Discussion

This utility will construct an ndArray with a copy of the contents of some sequence. For example to make an int32 ndArray with increasing values:

```swift
var ndArray = NDArray(scalars: (0..<4) as Range<Int32>, shape: [2, 2])
// The resulting NDArray has contents:
[[0, 1], [2, 3]]
```

## Creating an array

- [init(shape:scalarType:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:)) — Creates an array with the specified shape and scalar type.
- [init(shape:scalarType:strides:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:)) — Creates an array with the specified shape, scalar type, and strides.
- [init(shape:scalarType:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:interleavelayout:)) — Initialize an NDArray with the provided shape, scalar type, strides, and interleaved dimension.
- [init(descriptor:)](https://developer.apple.com/documentation/coreai/ndarray/init(descriptor:)) — Creates an array with the shape and preferred strides from the specified descriptor.
