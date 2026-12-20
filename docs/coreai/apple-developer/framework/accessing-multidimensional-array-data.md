# Accessing multidimensional array data

*Article* — <https://developer.apple.com/documentation/coreai/accessing-multidimensional-array-data>

Read and write model inputs and outputs through views that match your memory layout.

### Overview

In Core AI, an [NDArray](https://developer.apple.com/documentation/coreai/ndarray) holds the multidimensional numeric data that goes into and comes out of a model, such as image pixels, text tokens, or probability scores. You read and write that data through a *view*, which gives you direct access to the array’s underlying memory. Immutable views, such as [NDArray.View](https://developer.apple.com/documentation/coreai/ndarray/view) and [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview), let you read data but not change it. Mutable views, such as [NDArray.MutableView](https://developer.apple.com/documentation/coreai/ndarray/mutableview) and [NDArray.MutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview), let you modify data in place.

The array’s memory layout affects how you use a view. An array is *contiguous* when its elements sit back-to-back in memory with no gaps or padding. Its *strides* give the number of elements you advance in memory to reach the next element along each dimension.

Core AI returns output arrays with a contiguous layout by default, so you can read them directly. Input arrays depend on the model. A compiled model can expect its inputs in a particular memory layout, and if your array uses another layout, Core AI might copy your data into the layout the model expects before running, which can take time. To avoid that copy, create input arrays from the model’s descriptor, which describes the layout the model expects.

### Read a contiguous view

When you allocate an array using [init(shape:scalarType:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:)), or when Core AI returns an output array from an inference call, the array is contiguous by default. Because the elements are stored without gaps, you can access the data directly as a Swift [Span](https://developer.apple.com/documentation/swift/span).

To read the elements, call [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/view(as:)) with the scalar type you expect, such as `Float.self`, to get a view of the array’s elements as that type. Then access the [contiguousElements](https://developer.apple.com/documentation/coreai/ndarray/view/contiguouselements) property, and iterate over the returned span or index directly into it. The example assumes a function without states and a model that defines a `logits` array output.

```swift
// Run inference.
var outputs = try await inferenceFunction.run(inputs: inputs)

// Get the `logits` output as an array.
let output = outputs.remove("logits")!.ndArray!

// Access the underlying buffer as a contiguous view.
let view = output.view(as: Float.self)

// Model outputs are contiguous by default; `contiguousElements` returns a valid `Span`.
let elements = view.contiguousElements!

for value in elements {
    // Process each scalar element sequentially.
    print(value)
}
```

The [contiguousElements](https://developer.apple.com/documentation/coreai/ndarray/view/contiguouselements) property returns an optional [Span](https://developer.apple.com/documentation/swift/span). It returns `nil` when the elements aren’t in a row-major contiguous layout, such as when the array has padding or an interleaved dimension. Because Core AI returns output arrays with a contiguous layout by default, force unwrapping the span is appropriate for a model output. For any other array, check whether it’s contiguous first. For more information, see “Handle a noncontiguous view with strides,” later in this article.

### Allocate a buffer that matches the expected layout

When preparing inputs for an inference function, query the model’s [NDArrayDescriptor](https://developer.apple.com/documentation/coreai/ndarraydescriptor) to create an array that already matches the layout the compiled function expects.

An [NDArrayDescriptor](https://developer.apple.com/documentation/coreai/ndarraydescriptor) provides the target shape, scalar type, and preferred strides. You get one from the function’s descriptor:

```swift
// Get the descriptor for the `feature_map` input.
let functionDescriptor = inferenceFunction.descriptor
let valueDescriptor = functionDescriptor.inputDescriptor(of: "feature_map")
guard case .ndArray(let descriptor) = valueDescriptor else {
    // Handle an input that isn't found or isn't an array.
    return
}

// Allocate an `NDArray` that uses the descriptor's preferred layout.
let inputArray = NDArray(descriptor: descriptor)
```

The array uses the descriptor’s preferred strides, which avoid layout changes during inference. Depending on the model, those strides might not be contiguous. Create a view with [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/view(as:)), then check its [isContiguous](https://developer.apple.com/documentation/coreai/ndarray/view/iscontiguous) property before you read or write elements. If the array isn’t contiguous, see “Handle a noncontiguous view with strides,” later in this article for how to read it.

### Resolve dynamic dimensions before allocation

Some models accept variable-length inputs, such as text sequences with varying word counts or images of different sizes. When an input has a flexible size, its [hasDynamicShape](https://developer.apple.com/documentation/coreai/ndarraydescriptor/hasdynamicshape) property is `true`, and its shape contains `-1` in each dynamic dimension.

You can’t allocate memory without an exact size. Before creating an array from a dynamic descriptor, call [resolvingDynamicDimensions(_:)](https://developer.apple.com/documentation/coreai/ndarraydescriptor/resolvingdynamicdimensions(_:)) with the shape of your current input. The new shape must have the same number of dimensions as the descriptor’s shape, and each dimension must either match the descriptor’s value or replace a `-1`.

```swift
let functionDescriptor = inferenceFunction.descriptor
let valueDescriptor = functionDescriptor.inputDescriptor(of: "input_ids")
guard case .ndArray(let descriptor) = valueDescriptor else {
    return
}

let concreteDescriptor: NDArrayDescriptor
if descriptor.hasDynamicShape {
    // The input's shape is `[1, -1]`. Replace the `-1` with a sequence of 32 tokens.
    concreteDescriptor = descriptor.resolvingDynamicDimensions([1, 32])
} else {
    concreteDescriptor = descriptor
}

// Allocate the array using the concrete descriptor.
let tokenArray = NDArray(descriptor: concreteDescriptor)
```

### Handle a noncontiguous view with strides

Always check whether your array is contiguous. For example, an array isn’t contiguous if you crop a section from a larger grid, wrap an external buffer that already contains padding, or allocate memory using a model descriptor that specifies custom strides.

When an array is noncontiguous, its strides tell you where each element lives. Take an array with two rows and three columns. In a contiguous layout, the strides are `[3, 1]`. Stepping down one row advances three elements, and stepping across one column advances one element. In a padded layout, the strides might be `[4, 1]`. The memory holds one unused element at the end of each row; stepping down one row advances four elements.

Before reading an arbitrary view, check [isContiguous](https://developer.apple.com/documentation/coreai/ndarray/view/iscontiguous). If the view is noncontiguous, use [withUnsafePointer(_:)](https://developer.apple.com/documentation/coreai/ndarray/view/withunsafepointer(_:)) to access a pointer to the first element, along with the view’s shape and strides:

```swift
let view = array.view(as: Float.self)

if view.isContiguous, let span = view.contiguousElements {
    // Fast path: linear sequential scan across unbroken memory.
    for value in span {
        print(value)
    }
} else {
    // Strided path: calculate memory offsets using dimension strides.
    view.withUnsafePointer { pointer, shape, strides in
        let rows = shape[0]
        let cols = shape[1]
        let rowStride = strides[0]
        let colStride = strides[1]

        for r in 0..<rows {
            for c in 0..<cols {
                let linearIndex = (r * rowStride) + (c * colStride)
                let value = pointer[linearIndex]
                print(value)
            }
        }
    }
}
```

The strided path finds each element’s position by multiplying its row and column by the matching strides and adding the results, so it never reads the padding. This calculation assumes the view has no interleaved dimension. If the view’s [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarray/view/interleavelayout) isn’t `nil`, use the offset calculation in “Match a block-interleaved layout,” later in this article.

### Wrap memory you already have

If you manage your own allocations, create views over that memory and pass them into inference calls. Wrapping memory this way avoids copying data into an [NDArray](https://developer.apple.com/documentation/coreai/ndarray).

To wrap a Swift [Span](https://developer.apple.com/documentation/swift/span), create an [NDArray.View](https://developer.apple.com/documentation/coreai/ndarray/view) with [init(span:shape:strides:)](https://developer.apple.com/documentation/coreai/ndarray/view/init(span:shape:strides:)). Use [init(mutableSpan:shape:strides:)](https://developer.apple.com/documentation/coreai/ndarray/mutableview/init(mutablespan:shape:strides:)) when you need to write. The view has the same lifetime as the span, so it’s valid only while the underlying memory remains alive.

```swift
// Wrap an existing `Span` into a view.
let values: [Float] = [1, 2, 3, 4]
let spanView = NDArray.View(
    span: values.span,
    shape: [2, 2],
    strides: [2, 1]
)
```

To wrap raw memory, such as a Metal buffer ([MTLBuffer](https://developer.apple.com/documentation/metal/mtlbuffer)), create an [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview) or [NDArray.MutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview). Create the Metal buffer with the [storageModeShared](https://developer.apple.com/documentation/metal/mtlresourceoptions/storagemodeshared) option, as the sample shows, and don’t write to it from anywhere else while the view is alive. These views also accept byte buffers and [IOSurface](https://developer.apple.com/documentation/iosurface/iosurface) objects.

```swift
// Wrap an existing Metal buffer into a raw view.
let byteCount = 2 * 2 * MemoryLayout<Float>.stride // rows * columns * element size

// Create a buffer in shared storage. This returns nil if allocation fails.
let metalBuffer = metalDevice.makeBuffer(length: byteCount, options: .storageModeShared)!

let rawView = NDArray.RawView(
    metalBuffer: metalBuffer,
    scalarType: .float32,
    shape: [2, 2],
    strides: [2, 1]
)

// Reintroduce a scalar type to inspect the values.
let typedView = rawView.view(as: Float.self)
```

> **Important:** If the shape and strides of your view don’t match the layout in the model’s input or output descriptor, Core AI might need to copy your data. Match the descriptor to avoid that copy.

Wrapping memory doesn’t always avoid a copy. Depending on which compute units the model uses, Core AI might need to copy your data into memory those compute units can read. If you pass the same memory into many inferences, Core AI might repeat that copy.

### Match a block-interleaved layout

In an interleaved layout, one dimension stores its elements in blocks of a fixed size. For example, an RGB image can store its channels as `RGBRGB...`, with each pixel’s red, green, and blue values together. Most arrays aren’t interleaved, but a model’s descriptor can specify an interleaved layout when it helps the compute units that run the model read the array.

An array you create from a descriptor carries the descriptor’s [interleaveLayout](https://developer.apple.com/documentation/coreai/ndarraydescriptor/interleavelayout) automatically. When you wrap memory you already have, pass the layout through the `interleaveLayout` parameter of the [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview) or [NDArray.MutableRawView](https://developer.apple.com/documentation/coreai/ndarray/mutablerawview) initializer.

For an interleaved dimension, the stride represents the distance between blocks, not between individual elements. To find an element’s position, divide its index along that dimension by the block size to get the block number. Multiply the block number by the stride, then add the element’s position within its block, which is the remainder from that division:

```swift
// Find where an element lives in memory when interleaving one dimension.
func memoryOffset(of index: [Int], in array: NDArray) -> Int {
    let strides = array.strides
    var offset = 0
    for (dimension, position) in index.enumerated() {
        if let layout = array.interleaveLayout, layout.dimension == dimension {
            // Store elements of this dimension in blocks of `factor` elements.
            offset += (position / layout.factor) * strides[dimension] + position % layout.factor
        } else {
            offset += position * strides[dimension]
        }
    }
    return offset
}
```

### Choose an approach for your scenario

Use this table as a quick reference for choosing an approach:

| Scenario | Recommended path | Memory layout |

|---|---|---|

| Reading model outputs | Get a view with [view(as:)](https://developer.apple.com/documentation/coreai/ndarray/view(as:)), then read [contiguousElements](https://developer.apple.com/documentation/coreai/ndarray/view/contiguouselements) | Contiguous by default. |

| Allocating model inputs | Create the array with [init(descriptor:)](https://developer.apple.com/documentation/coreai/ndarray/init(descriptor:)) | Matches the model’s layout; might be strided. |

| Handling dynamic inputs | Call [resolvingDynamicDimensions(_:)](https://developer.apple.com/documentation/coreai/ndarraydescriptor/resolvingdynamicdimensions(_:)), then [init(descriptor:)](https://developer.apple.com/documentation/coreai/ndarray/init(descriptor:)) | Concrete shape that matches the model’s layout. |

| Existing Metal or Span buffers | Wrap with [NDArray.View](https://developer.apple.com/documentation/coreai/ndarray/view) or [NDArray.RawView](https://developer.apple.com/documentation/coreai/ndarray/rawview) | Can avoid a copy if the layout matches the descriptor. |

| Creating a standalone array | Use [init(shape:scalarType:)](https://developer.apple.com/documentation/coreai/ndarray/init(shape:scalartype:)) | Contiguous, row-major. |

## Multidimensional arrays

- [NDArray](https://developer.apple.com/documentation/coreai/ndarray) — A multidimensional array of scalar values used for model inference.
- [NDArrayDescriptor](https://developer.apple.com/documentation/coreai/ndarraydescriptor) — A description of an array’s shape, scalar type, and memory layout expectations.
