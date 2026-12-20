# InferenceFunction.AsyncMutableValue

*Structure* — <https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue>

An async value which can be provided as a mutable argument to an inference function.

```swift
struct AsyncMutableValue
```

### Overview

When dispatching an [encode(inputs:states:outputViews:to:)](https://developer.apple.com/documentation/coreai/inferencefunction/encode(inputs:states:outputviews:to:)), mutable values are what is included in the states and output vaiews.

Similar to [InferenceFunction.AsyncValue](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue), this type is a wrapper around an underlying inference value, however this type may be mutated repeatedly after construction by providing it as a state argument in sequence to one or more inference functions.

When encoding a sequence of inferences which each mutate the same `AsyncMutableValue`, the framework will insert the necessary synchronization to avoid it being read or written while a previous write is occurring.

## Creating an async mutable value

- [init(_:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/init(_:)-4aqgq) — Initialize the state from an existing pixel buffer.
- [init(_:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/init(_:)-x6se) — Initialize the state from an existing ndArray.
- [init(descriptor:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/init(descriptor:)) — Initialize a new state by creating a value matching the provided descriptor.
- [init(unsafeBuffer:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/init(unsafebuffer:byteoffset:scalartype:shape:strides:interleavelayout:)) — Creates an async ndArray value that directly references the provided metal buffer, interpreted as the specified scalar type and shape.

## Accessing an async mutable value

- [ndArray](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/ndarray) — Consume this value to access the underlying NDArray once any pending write is complete.
- [pixelBuffer](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue/pixelbuffer) — Consume this value to access the underlying pixel buffer once any pending write is complete.

## Asynchronous inference

- [InferenceFunction.AsyncValue](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue) — A future which will provide an inference value once any pending write is complete.
- [InferenceFunction.AsyncMutableViews](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutableviews) — A collection of mutable references to async states, used as the states argument to an inference function.
