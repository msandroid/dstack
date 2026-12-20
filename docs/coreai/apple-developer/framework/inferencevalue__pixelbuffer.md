# pixelBuffer

*Instance Property* — <https://developer.apple.com/documentation/coreai/inferencevalue/pixelbuffer>

Consume this value to access the underlying pixel buffer.

```swift
var pixelBuffer: CVMutablePixelBuffer? { get }
```

### Return Value

The underlying pixel buffer or `nil` if this was not an image value.

## Inspecting a value

- [kind](https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.property) — The kind of data this value contains.
- [ndArray](https://developer.apple.com/documentation/coreai/inferencevalue/ndarray) — The array that the value wraps.
