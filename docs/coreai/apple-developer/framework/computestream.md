# ComputeStream

*Class* — <https://developer.apple.com/documentation/coreai/computestream>

A stream of work to be run asynchronously.

```swift
final class ComputeStream
```

### Overview

A compute stream is what is provided to [encode(inputs:states:outputViews:to:)](https://developer.apple.com/documentation/coreai/inferencefunction/encode(inputs:states:outputviews:to:)) to encode the work onto the stream. Multiple inferences encoded to the same stream are serialized as needed based on the the values read/written.

## Creating a stream

- [init()](https://developer.apple.com/documentation/coreai/computestream/init()) — Initialize an empty compute stream.
- [init(commandQueue:)](https://developer.apple.com/documentation/coreai/computestream/init(commandqueue:)) — Initialize a compute stream which will encode its work to the provided command queue.

## Waiting for work to finish

- [currentWorkCompleted()](https://developer.apple.com/documentation/coreai/computestream/currentworkcompleted()) — Waits for all previous work encoded to this stream to be complete.

## Inference

- [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) — A function that performs inference on input values and produces output values.
- [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) — A description of an inference function’s signature.
- [InferenceValue](https://developer.apple.com/documentation/coreai/inferencevalue) — A value that an inference function accepts as input or produces as output.
- [ImageDescriptor](https://developer.apple.com/documentation/coreai/imagedescriptor) — A description of an image’s dimensions and pixel format.
- [Background Inference](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference) — An entitlement that lets a background task run inference on the Neural Engine.
