# NDArray.RawView

*Structure* — <https://developer.apple.com/documentation/coreai/ndarray/rawview>

A type-erased immutable view over the memory owned by a tensor.

```swift
struct RawView
```

## Creating a raw view

- [init(bytes:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/rawview/init(bytes:byteoffset:scalartype:shape:strides:interleavelayout:)) — Initialize a raw view from existing raw memory, interpreted as the specified scalar type.
- [init(metalBuffer:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/rawview/init(metalbuffer:byteoffset:scalartype:shape:strides:interleavelayout:)) — Initialize a raw view from an existing metal buffer, interpreted as the specified scalar type.
- [init(ioSurface:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/rawview/init(iosurface:byteoffset:scalartype:shape:strides:interleavelayout:)) — Initialize a raw view from an existing IOSurface, interpreted as the specified scalar type.

## Inspecting the view

- [scalarType](https://developer.apple.com/documentation/coreai/ndarray/rawview/scalartype)
- [shape](https://developer.apple.com/documentation/coreai/ndarray/rawview/shape) — The shape of the tensor.
- [strides](https://developer.apple.com/documentation/coreai/ndarray/rawview/strides) — The strides of the tensor.
- [bytes](https://developer.apple.com/documentation/coreai/ndarray/rawview/bytes) — A span over the backing bytes of this tensor.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/rawview/interleavelayout) — Returns which dimension is interleaved, and by what factor it is interleaved. Or returns `nil` if there is not an interleaved dimension.

## Creating typed views

- [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/rawview/view(as:)) — Consume this raw view to create a typed view.

## Slicing the view

- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/rawview/slice(at:)-1gght) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/rawview/slice(at:)-kd5b) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.

## Instance Methods

- [withUnsafeBytes(_:)](https://developer.apple.com/documentation/coreai/ndarray/rawview/withunsafebytes(_:)) — Invokes the provided closure with the backing data and memory layout of this view.

## Accessing views

- [NDArray.View](https://developer.apple.com/documentation/coreai/ndarray/view) — An immutable non-owning view over the contents of a `NDArray`.
- [NDArray.MutableView](https://developer.apple.com/documentation/coreai/ndarray/mutableview) — A mutable view over the storage of a tensor.
- [NDArray.MutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview) — A type-erased mutable view over the memory owned by a tensor.
