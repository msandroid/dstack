# shape

*Instance Property* — <https://developer.apple.com/documentation/coreai/ndarraydescriptor/shape>

The length of each dimension of the array.

```swift
var shape: [Int] { get }
```

### Discussion

The shape contains [rank](https://developer.apple.com/documentation/coreai/ndarraydescriptor/rank) elements. A value of `-1` in any dimension indicates a dynamic size.

## Inspecting descriptor properties

- [scalarType](https://developer.apple.com/documentation/coreai/ndarraydescriptor/scalartype) — The scalar type of the array.
- [rank](https://developer.apple.com/documentation/coreai/ndarraydescriptor/rank) — The number of dimensions in the array.
- [hasDynamicShape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/hasdynamicshape) — A Boolean value that indicates whether the shape has any dynamic dimensions.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarraydescriptor/interleavelayout) — Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.
