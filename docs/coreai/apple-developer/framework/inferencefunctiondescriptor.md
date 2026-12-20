# InferenceFunctionDescriptor

*Structure* — <https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor>

A description of an inference function’s signature.

```swift
struct InferenceFunctionDescriptor
```

### Overview

Use a descriptor to inspect the names and types of a function’s inputs, outputs, and states before running inference. You obtain a descriptor from [functionDescriptor(for:)](https://developer.apple.com/documentation/coreai/aimodel/functiondescriptor(for:)) or from the [descriptor](https://developer.apple.com/documentation/coreai/inferencefunction/descriptor) property.

## Identifying the function

- [name](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/name) — The function’s name.

## Describing inputs

- [inputCount](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/inputcount) — The number of inputs the function accepts.
- [inputNames](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/inputnames) — The names of the function’s inputs.
- [inputDescriptor(of:)](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/inputdescriptor(of:)) — Returns the descriptor for the specified input.

## Describing outputs

- [outputCount](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/outputcount) — The number of outputs the function produces.
- [outputNames](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/outputnames) — The names of the function’s outputs.
- [outputDescriptor(of:)](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/outputdescriptor(of:)) — Returns the descriptor for the specified output.

## Describing state

- [stateNames](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/statenames) — The names of the function’s states.
- [stateDescriptor(of:)](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/statedescriptor(of:)) — Returns the descriptor for the specified state.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Inference

- [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) — A function that performs inference on input values and produces output values.
- [InferenceValue](https://developer.apple.com/documentation/coreai/inferencevalue) — A value that an inference function accepts as input or produces as output.
- [ImageDescriptor](https://developer.apple.com/documentation/coreai/imagedescriptor) — A description of an image’s dimensions and pixel format.
- [ComputeStream](https://developer.apple.com/documentation/coreai/computestream) — A stream of work to be run asynchronously.
- [Background Inference](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference) — An entitlement that lets a background task run inference on the Neural Engine.
