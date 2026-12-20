# mutableRawView()

*Instance Method* — <https://developer.apple.com/documentation/coreai/ndarray/mutablerawview()>

Returns a mutable, raw view of this array’s storage.

```swift
mutating func mutableRawView() -> NDArray.MutableRawView
```

### Return Value

A mutable raw view of the array’s underlying bytes.

## Accessing elements

- [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/view(as:)) — Returns a read-only, typed view of this array’s elements.
- [mutableView(as:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview(as:)) — Returns a mutable, typed view of this array’s elements.
- [rawView()](https://developer.apple.com/documentation/coreai/ndarray/rawview()) — Returns a read-only, raw view of this array’s storage.
