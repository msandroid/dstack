# init(descriptor:)

*Initializer* — <https://developer.apple.com/documentation/coreai/ndarray/init(descriptor:)>

Creates an array with the shape and preferred strides from the specified descriptor.

```swift
init(descriptor: consuming NDArrayDescriptor)
```

## Parameters

- `descriptor`: The descriptor that defines the array’s shape and scalar type.

### Discussion

The resulting array may not have a contiguous layout. The strides match the values returned by the descriptor’s preferred strides, so `contiguousElements` on a view of this array may return `nil`. In that case, use `withUnsafePointer` or `withUnsafeMutablePointer` to access the data while respecting the strides.

If the descriptor has an [NDArray.InterleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/interleavelayout-swift.struct), the resulting ndArray will carry that interleave metadata. See [NDArray.InterleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/interleavelayout-swift.struct) for details on how interleaved layouts affect stride semantics.

The descriptor’s [hasDynamicShape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/hasdynamicshape) must be `false`. If the descriptor has dynamic shapes, call [resolvingDynamicDimensions(_:)](https://developer.apple.com/documentation/coreai/ndarraydescriptor/resolvingdynamicdimensions(_:)) first.

## Creating an array

- [init(shape:scalarType:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:)) — Creates an array with the specified shape and scalar type.
- [init(shape:scalarType:strides:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:)) — Creates an array with the specified shape, scalar type, and strides.
- [init(shape:scalarType:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:strides:interleavelayout:)) — Initialize an NDArray with the provided shape, scalar type, strides, and interleaved dimension.
- [init(scalars:shape:)](https://developer.apple.com/documentation/coreai/ndarray/init(scalars:shape:)) — Initialize an ndArray with a copy of some sequence of scalars, stored in the ndArray in row-major order.
