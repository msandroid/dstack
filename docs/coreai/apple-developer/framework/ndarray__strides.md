# strides

*Instance Property* — <https://developer.apple.com/documentation/coreai/ndarray/strides>

The distance, in elements, between consecutive values along each dimension.

```swift
var strides: [Int] { get }
```

### Discussion

The strides array has the same number of elements as [shape](https://developer.apple.com/documentation/coreai/ndarray/shape), where `strides[i]` describes the distance between consecutive elements in the `i`th dimension.

## Inspecting an array

- [shape](https://developer.apple.com/documentation/coreai/ndarray/shape) — The length of each dimension of the array.
- [scalarType](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.property) — The scalar type of the array.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/interleavelayout-swift.property) — Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.
