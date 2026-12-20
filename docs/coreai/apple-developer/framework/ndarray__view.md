# NDArray.View

*Structure* — <https://developer.apple.com/documentation/coreai/ndarray/view>

An immutable non-owning view over the contents of a `NDArray`.

```swift
struct View<Element> where Element : BitwiseCopyable
```

## Creating a view

- [init(span:shape:strides:)](https://developer.apple.com/documentation/coreai/ndarray/view/init(span:shape:strides:)) — Initialize a view from a `Span`.

## Inspecting the view

- [isContiguous](https://developer.apple.com/documentation/coreai/ndarray/view/iscontiguous) — Returns `true` if the elements in this view have a row-major contiguous layout.
- [rank](https://developer.apple.com/documentation/coreai/ndarray/view/rank) — The rank of the tensor.
- [shape](https://developer.apple.com/documentation/coreai/ndarray/view/shape) — The shape of the tensor.
- [strides](https://developer.apple.com/documentation/coreai/ndarray/view/strides) — The strides of the tensor.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/view/interleavelayout) — Returns which dimension is interleaved, and by what factor it is interleaved. Or returns `nil` if there is not an interleaved dimension.

## Accessing elements

- [contiguousElements](https://developer.apple.com/documentation/coreai/ndarray/view/contiguouselements) — Returns a `Span` over the backing memory of this view if the memory is in a contiguous layout, otherwise returns `nil`.
- [subscript(scalarAt:)](https://developer.apple.com/documentation/coreai/ndarray/view/subscript(scalarat:)) — Access the element at a multi-dimensional `index`.

## Accessing memory

- [withUnsafePointer(_:)](https://developer.apple.com/documentation/coreai/ndarray/view/withunsafepointer(_:)) — Invokes the provided closure with the backing data and memory layout of this view.

## Slicing the view

- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/view/slice(at:)-32gsh) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/view/slice(at:)-4yomr) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.

## Converting to a raw view

- [rawView](https://developer.apple.com/documentation/coreai/ndarray/view/rawview) — Returns a raw view over the same backing data

## Accessing views

- [NDArray.MutableView](https://developer.apple.com/documentation/coreai/ndarray/mutableview) — A mutable view over the storage of a tensor.
- [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview) — A type-erased immutable view over the memory owned by a tensor.
- [NDArray.MutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview) — A type-erased mutable view over the memory owned by a tensor.
