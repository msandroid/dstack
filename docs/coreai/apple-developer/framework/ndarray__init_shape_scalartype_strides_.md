# init(shape:scalarType:strides:)

*Initializer* — <https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:)>

Creates an array with the specified shape, scalar type, and strides.

```swift
init(shape: [Int], scalarType: NDArray.ScalarType, strides: [Int])
```

## Parameters

- `shape`: The length of each dimension.
- `scalarType`: The scalar element type.
- `strides`: The distance, in elements, between consecutive values along each dimension.

### Discussion

The `shape` and `strides` arrays must have the same number of elements.

## Creating an array

- [init(shape:scalarType:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:)) — Creates an array with the specified shape and scalar type.
- [init(shape:scalarType:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:interleavelayout:)) — Initialize an NDArray with the provided shape, scalar type, strides, and interleaved dimension.
- [init(scalars:shape:)](https://developer.apple.com/documentation/coreai/ndarray/init(scalars:shape:)) — Initialize an ndArray with a copy of some sequence of scalars, stored in the ndArray in row-major order.
- [init(descriptor:)](https://developer.apple.com/documentation/coreai/ndarray/init(descriptor:)) — Creates an array with the shape and preferred strides from the specified descriptor.
