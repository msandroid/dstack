# scalarType

*Instance Property* — <https://developer.apple.com/documentation/coreai/ndarraydescriptor/scalartype>

The scalar type of the array.

```swift
var scalarType: NDArray.ScalarType { get }
```

## Inspecting descriptor properties

- [shape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/shape) — The length of each dimension of the array.
- [rank](https://developer.apple.com/documentation/coreai/ndarraydescriptor/rank) — The number of dimensions in the array.
- [hasDynamicShape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/hasdynamicshape) — A Boolean value that indicates whether the shape has any dynamic dimensions.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarraydescriptor/interleavelayout) — Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.
