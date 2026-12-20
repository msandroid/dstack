# interleaveLayout

*Instance Property* — <https://developer.apple.com/documentation/coreai/ndarraydescriptor/interleavelayout>

Returns the interleaved layout of this ndArray, or `nil` if there is no interleave.

```swift
var interleaveLayout: NDArray.InterleaveLayout? { get }
```

### Discussion

In the common case where the model was not explicitly converted with interleave specified on a tensor, this property will be `nil`.

See [NDArray.InterleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/interleavelayout-swift.struct) for full documentation on interleaved layouts.

## Inspecting descriptor properties

- [shape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/shape) — The length of each dimension of the array.
- [scalarType](https://developer.apple.com/documentation/coreai/ndarraydescriptor/scalartype) — The scalar type of the array.
- [rank](https://developer.apple.com/documentation/coreai/ndarraydescriptor/rank) — The number of dimensions in the array.
- [hasDynamicShape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/hasdynamicshape) — A Boolean value that indicates whether the shape has any dynamic dimensions.
