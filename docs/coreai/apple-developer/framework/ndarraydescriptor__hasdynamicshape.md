# hasDynamicShape

*Instance Property* — <https://developer.apple.com/documentation/coreai/ndarraydescriptor/hasdynamicshape>

A Boolean value that indicates whether the shape has any dynamic dimensions.

```swift
var hasDynamicShape: Bool { get }
```

## Inspecting descriptor properties

- [shape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/shape) — The length of each dimension of the array.
- [scalarType](https://developer.apple.com/documentation/coreai/ndarraydescriptor/scalartype) — The scalar type of the array.
- [rank](https://developer.apple.com/documentation/coreai/ndarraydescriptor/rank) — The number of dimensions in the array.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarraydescriptor/interleavelayout) — Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.
