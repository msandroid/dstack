# InferenceValue

*Structure* — <https://developer.apple.com/documentation/coreai/inferencevalue>

A value that an inference function accepts as input or produces as output.

```swift
struct InferenceValue
```

### Overview

An `InferenceValue` wraps either an [NDArray](https://developer.apple.com/documentation/coreai/ndarray) or a pixel buffer, and you retrieve it after inference using the [ndArray](https://developer.apple.com/documentation/coreai/inferencevalue/ndarray) property.

## Inspecting a value

- [kind](https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.property) — The kind of data this value contains.
- [ndArray](https://developer.apple.com/documentation/coreai/inferencevalue/ndarray) — The array that the value wraps.
- [pixelBuffer](https://developer.apple.com/documentation/coreai/inferencevalue/pixelbuffer) — Consume this value to access the underlying pixel buffer.

## Creating a value

- [init(_:)](https://developer.apple.com/documentation/coreai/inferencevalue/init(_:)) — Creates an inference value that wraps the specified pixel buffer.

## Describing values

- [InferenceValue.Descriptor](https://developer.apple.com/documentation/coreai/inferencevalue/descriptor) — A description of the type and shape of an inference value.
- [InferenceValue.Kind](https://developer.apple.com/documentation/coreai/inferencevalue/kind-swift.enum) — The type of data an inference value contains.

## Accessing views

- [InferenceValue.View](https://developer.apple.com/documentation/coreai/inferencevalue/view) — A borrowed, read-only view of an inference value.
- [InferenceValue.MutableView](https://developer.apple.com/documentation/coreai/inferencevalue/mutableview) — A borrowed, mutable view of an inference value.
- [InferenceValue.NamedMutableViews](https://developer.apple.com/documentation/coreai/inferencevalue/namedmutableviews) — A collection of named mutable views into inference values.

## Adopting representable protocols

- [InferenceValue.ViewRepresentable](https://developer.apple.com/documentation/coreai/inferencevalue/viewrepresentable) — A type that can provide a read-only view of itself as an inference value.
- [InferenceValue.MutableViewRepresentable](https://developer.apple.com/documentation/coreai/inferencevalue/mutableviewrepresentable) — A type that can provide a mutable view of itself as an inference value.

## Inference

- [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) — A function that performs inference on input values and produces output values.
- [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) — A description of an inference function’s signature.
- [ImageDescriptor](https://developer.apple.com/documentation/coreai/imagedescriptor) — A description of an image’s dimensions and pixel format.
- [ComputeStream](https://developer.apple.com/documentation/coreai/computestream) — A stream of work to be run asynchronously.
- [Background Inference](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference) — An entitlement that lets a background task run inference on the Neural Engine.
