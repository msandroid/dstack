# mutableView(as:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/ndarray/mutableview(as:)>

Returns a mutable, typed view of this array’s elements.

```swift
mutating func mutableView<T>(as type: T.Type = T.self) -> NDArray.MutableView<T> where T : BitwiseCopyable
```

## Parameters

- `type`: The Swift type that corresponds to this array’s [scalarType](https://developer.apple.com/documentation/coreai/ndarray/scalartype-swift.property). For example, pass `Int32.self` for an array with scalar type `.int32`.

### Return Value

A mutable view of the array’s elements.

## Accessing elements

- [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/view(as:)) — Returns a read-only, typed view of this array’s elements.
- [rawView()](https://developer.apple.com/documentation/coreai/ndarray/rawview()) — Returns a read-only, raw view of this array’s storage.
- [mutableRawView()](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview()) — Returns a mutable, raw view of this array’s storage.
