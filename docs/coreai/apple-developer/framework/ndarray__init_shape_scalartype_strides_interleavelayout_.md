# init(shape:scalarType:strides:interleaveLayout:)

*Initializer* — <https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:interleavelayout:)>

Initialize an NDArray with the provided shape, scalar type, strides, and interleaved dimension.

```swift
init(shape: [Int], scalarType: NDArray.ScalarType, strides: [Int], interleaveLayout: NDArray.InterleaveLayout)
```

## Parameters

- `shape`: The length of each dimension of the ndArray.
- `scalarType`: The type of elements in the ndArray.
- `strides`: The strides of the ndArray.
- `interleaveLayout`: Which dimension is interleaved and by what factor. See [NDArray.InterleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/interleavelayout-swift.struct).

### Discussion

`shape` and `strides` must have the same number of elements.

## Creating an array

- [init(shape:scalarType:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:)) — Creates an array with the specified shape and scalar type.
- [init(shape:scalarType:strides:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:)) — Creates an array with the specified shape, scalar type, and strides.
- [init(scalars:shape:)](https://developer.apple.com/documentation/coreai/ndarray/init(scalars:shape:)) — Initialize an ndArray with a copy of some sequence of scalars, stored in the ndArray in row-major order.
- [init(descriptor:)](https://developer.apple.com/documentation/coreai/ndarray/init(descriptor:)) — Creates an array with the shape and preferred strides from the specified descriptor.
