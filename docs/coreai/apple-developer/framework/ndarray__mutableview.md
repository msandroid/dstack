# NDArray.MutableView

*Structure* — <https://developer.apple.com/documentation/coreai/ndarray/mutableview>

A mutable view over the storage of a tensor.

```swift
struct MutableView<Element> where Element : BitwiseCopyable
```

## Creating a mutable view

- [init(mutableSpan:shape:strides:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/init(mutablespan:shape:strides:)) — Initialize a view from a `MutableSpan`.

## Inspecting the view

- [isContiguous](https://developer.apple.com/documentation/coreai/ndarray/mutableview/iscontiguous) — Returns `true` if the elements in this view have a row-major contiguous layout.
- [rank](https://developer.apple.com/documentation/coreai/ndarray/mutableview/rank) — The rank of the tensor.
- [shape](https://developer.apple.com/documentation/coreai/ndarray/mutableview/shape) — The shape of the tensor.
- [strides](https://developer.apple.com/documentation/coreai/ndarray/mutableview/strides) — The strides of the tensor.
- [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/mutableview/interleavelayout) — Returns which dimension is interleaved, and by what factor it is interleaved. Or returns `nil` if there is not an interleaved dimension.

## Accessing elements

- [contiguousElements](https://developer.apple.com/documentation/coreai/ndarray/mutableview/contiguouselements) — Returns a `MutableSpan` over the backing memory of this view if the memory is in a contiguous layout, otherwise returns `nil`.
- [subscript(scalarAt:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/subscript(scalarat:)) — Access the element at a multi-dimensional `index`.

## Writing data

- [copyElements(from:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/copyelements(from:)) — Copies the elements from `sequence` into this view in row-major order.
- [copyElements(fromContentsOf:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/copyelements(fromcontentsof:)) — Copies the elements from `collection` into this view in row-major order.

## Accessing memory

- [withUnsafeMutablePointer(_:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/withunsafemutablepointer(_:)) — Invokes the provided closure with the backing data and memory layout of this view.

## Slicing the view

- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/slice(at:)-50cpv) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [slice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/slice(at:)-qyjq) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [mutatingSlice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/mutatingslice(at:)-30asd) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.
- [mutatingSlice(at:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/mutatingslice(at:)-9pmi4) — Returns a sub-view with the same rank as this view by slicing the dimensions at the provided ranges.

## Converting to other views

- [view](https://developer.apple.com/documentation/coreai/ndarray/mutableview/view) — An immutable view of this mutable view.
- [mutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutableview/mutablerawview) — Returns a mutable raw view over the same data.

## Accessing views

- [NDArray.View](https://developer.apple.com/documentation/coreai/ndarray/view) — An immutable non-owning view over the contents of a `NDArray`.
- [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview) — A type-erased immutable view over the memory owned by a tensor.
- [NDArray.MutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview) — A type-erased mutable view over the memory owned by a tensor.
