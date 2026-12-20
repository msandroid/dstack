# ImageDescriptor

*Structure* — <https://developer.apple.com/documentation/coreai/imagedescriptor>

A description of an image’s dimensions and pixel format.

```swift
struct ImageDescriptor
```

## Inspecting image properties

- [pixelFormatType](https://developer.apple.com/documentation/coreai/imagedescriptor/pixelformattype) — The four-character code that identifies the pixel format.
- [width](https://developer.apple.com/documentation/coreai/imagedescriptor/width) — The width of the image, in pixels.
- [height](https://developer.apple.com/documentation/coreai/imagedescriptor/height) — The height of the image, in pixels.

## Conforms To

- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Inference

- [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) — A function that performs inference on input values and produces output values.
- [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) — A description of an inference function’s signature.
- [InferenceValue](https://developer.apple.com/documentation/coreai/inferencevalue) — A value that an inference function accepts as input or produces as output.
- [ComputeStream](https://developer.apple.com/documentation/coreai/computestream) — A stream of work to be run asynchronously.
- [Background Inference](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference) — An entitlement that lets a background task run inference on the Neural Engine.
