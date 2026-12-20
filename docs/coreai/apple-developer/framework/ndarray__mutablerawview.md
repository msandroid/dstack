# NDArray.MutableRawView

*Structure* — <https://developer.apple.com/documentation/coreai/ndarray/mutablerawview>

A type-erased mutable view over the memory owned by a tensor.

```swift
struct MutableRawView
```

## Creating a mutable raw view

- [init(mutableBytes:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/init(mutablebytes:byteoffset:scalartype:shape:strides:interleavelayout:)) — Initialize a raw view from existing raw memory, interpreted as the specified scalar type.
- [init(metalBuffer:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/init(metalbuffer:byteoffset:scalartype:shape:strides:interleavelayout:)) — Initialize a raw view from an existing metal buffer, interpreted as the specified scalar type.
- [init(ioSurface:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/init(iosurface:byteoffset:scalartype:shape:strides:interleavelayout:)) — Initialize a mutable raw view from an existing IOSurface, interpreted as the specified scalar type.

## Inspecting the view

- [scalarType](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/scalartype) — The scalar type of the ndArray.
- [shape](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/shape) — The shape of the ndArray.
- [strides](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/strides) — The strides of the ndArray.
- [mutableBytes](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/mutablebytes) — A mutable span over the backing bytes of this tensor.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/interleavelayout) — Returns which dimension is interleaved, and by what factor it is interleaved. Or returns `nil` if there is not an interleaved dimension.

## Creating typed views

- [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/view(as:)) — Create a typed `MutableView` of the same storage as this raw view.

## Converting to immutable

- [rawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/rawview) — Returns an immutable raw view over the same backing data.

## Slicing the view

- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/slice(at:)-47fbq) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/slice(at:)-82sdj) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [mutatingSlice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/mutatingslice(at:)-5tnq5) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [mutatingSlice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/mutatingslice(at:)-5ts4w) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.

## Instance Methods

- [withUnsafeMutableBytes(_:)](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview/withunsafemutablebytes(_:)) — Invokes the provided closure with the backing data and memory layout of this view.

## Accessing views

- [NDArray.View](https://developer.apple.com/documentation/coreai/ndarray/view) — An immutable non-owning view over the contents of a `NDArray`.
- [NDArray.MutableView](https://developer.apple.com/documentation/coreai/ndarray/mutableview) — A mutable view over the storage of a tensor.
- [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview) — A type-erased immutable view over the memory owned by a tensor.
