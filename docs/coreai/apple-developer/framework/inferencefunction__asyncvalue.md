# InferenceFunction.AsyncValue

*Class* — <https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue>

A future which will provide an inference value once any pending write is complete.

```swift
final class AsyncValue
```

### Overview

An `AsyncValue` contains an underlying `InferenceValue` however that value may be actively in-use by some previously dispatched async work, and thus accessing the underlying value below an `AsyncValue` requires an `await` to wait for any previous compute writing it to be complete.

An `AsyncValue` is immutable once any previous compute has completed.

Async values can be used in async pipelines of inference to dispatch multiple inference functions in sequence without waiting for each to complete before dispatching the next. This can improve performance by parallelizing phases of the inferences which are not data dependent:

```swift
 // Pipeline encoding of a text embedding function followed by decoder
 var textTokens: NDArray = ...
 let embeddingOutputs = try textEmbeddingFunction.encode(inputs: ["tokens": .init(textTokens)])
 let embeddings: InferenceFunction.AsyncValue = embeddingsOutputs["embeddings"]

 let decoderOutputs = try decodingFunction.encode(inputs: ["embeddings": embeddings])
 let logits = decoderOutputs["logits"]!
 // Await the compute of logits to be complete
 let logitsNDArray = try await logits.ndArray
```

## Creating an async value

- [init(_:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/init(_:)-5qtut) — Initialize the `AsyncValue` holding the provided pixel buffer.
- [init(_:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/init(_:)-90hbj) — Initialize an async value from an existing mutable async value.
- [init(_:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/init(_:)-9wk3) — Initialize the `AsyncValue` holding the provided ndArray.
- [init(unsafeBuffer:byteOffset:scalarType:shape:strides:interleaveLayout:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/init(unsafebuffer:byteoffset:scalartype:shape:strides:interleavelayout:)) — Creates an async ndArray value that directly references the provided metal buffer, interpreted as the specified scalar type and shape.

## Accessing an async value

- [kind](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/kind) — The kind of inference value held by this async value.
- [ndArray](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/ndarray) — Waits for any pending write access on the underlying ndArray to complete, then returns it.
- [pixelBuffer](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue/pixelbuffer) — Waits for any pending write access on the underlying pixel buffer to complete, then returns it.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Asynchronous inference

- [InferenceFunction.AsyncMutableValue](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue) — An async value which can be provided as a mutable argument to an inference function.
- [InferenceFunction.AsyncMutableViews](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutableviews) — A collection of mutable references to async states, used as the states argument to an inference function.
