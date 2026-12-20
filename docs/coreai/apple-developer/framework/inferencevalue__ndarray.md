# ndArray

*Instance Property* — <https://developer.apple.com/documentation/coreai/inferencevalue/ndarray>

The array that the value wraps.

```swift
var ndArray: NDArray? { get }
```

### Discussion

This property is `nil` when the value contains an image instead of an array. Accessing this property consumes the value and transfers ownership of the array to the caller.

## Inspecting a value

- [kind](https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.property) — The kind of data this value contains.
- [pixelBuffer](https://developer.apple.com/documentation/coreai/inferencevalue/pixelbuffer) — Consume this value to access the underlying pixel buffer.
