# InferenceFunction

*Structure* — <https://developer.apple.com/documentation/coreai/inferencefunction>

A function that performs inference on input values and produces output values.

```swift
struct InferenceFunction
```

### Overview

An `InferenceFunction` owns the resources needed for inference, including model weights and intermediate buffers. You load a function from an [AIModel](https://developer.apple.com/documentation/coreai/aimodel) and call [run(inputs:states:outputViews:)](https://developer.apple.com/documentation/coreai/inferencefunction/run(inputs:states:outputviews:)-14emi) to perform inference.

This type is `Sendable`, so you can run it concurrently from multiple tasks. The function automatically allocates additional intermediate buffers as needed to support concurrency.

## Running inference

- [run(inputs:states:outputViews:)](https://developer.apple.com/documentation/coreai/inferencefunction/run(inputs:states:outputviews:)-mqfb) — Runs the function on the provided input arrays and returns the output values.
- [run(inputs:states:outputViews:)](https://developer.apple.com/documentation/coreai/inferencefunction/run(inputs:states:outputviews:)-14emi) — Runs the function on the provided input values and returns the output values.
- [encode(inputs:states:outputViews:to:)](https://developer.apple.com/documentation/coreai/inferencefunction/encode(inputs:states:outputviews:to:)) — Encodes the inference onto the provided compute stream, returning async values for the outputs.

## Inspecting a function

- [descriptor](https://developer.apple.com/documentation/coreai/inferencefunction/descriptor) — The descriptor for this function’s inputs, outputs, and states.

## Supporting types

- [InferenceFunction.Inputs](https://developer.apple.com/documentation/coreai/inferencefunction/inputs) — A collection of named input values for an inference function.
- [InferenceFunction.Outputs](https://developer.apple.com/documentation/coreai/inferencefunction/outputs) — The output values produced by running an inference function.
- [InferenceFunction.MutableViews](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews) — A collection of `InferenceValue.MutableView`s which can be updated in-place by an `InferenceFunction`.

## Asynchronous inference

- [InferenceFunction.AsyncValue](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue) — A future which will provide an inference value once any pending write is complete.
- [InferenceFunction.AsyncMutableValue](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue) — An async value which can be provided as a mutable argument to an inference function.
- [InferenceFunction.AsyncMutableViews](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutableviews) — A collection of mutable references to async states, used as the states argument to an inference function.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Inference

- [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) — A description of an inference function’s signature.
- [InferenceValue](https://developer.apple.com/documentation/coreai/inferencevalue) — A value that an inference function accepts as input or produces as output.
- [ImageDescriptor](https://developer.apple.com/documentation/coreai/imagedescriptor) — A description of an image’s dimensions and pixel format.
- [ComputeStream](https://developer.apple.com/documentation/coreai/computestream) — A stream of work to be run asynchronously.
- [Background Inference](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference) — An entitlement that lets a background task run inference on the Neural Engine.
