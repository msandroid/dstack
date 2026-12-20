# InferenceFunction.Outputs

*Structure* — <https://developer.apple.com/documentation/coreai/inferencefunction/outputs>

The output values produced by running an inference function.

```swift
struct Outputs
```

## Accessing outputs

- [remove(_:)](https://developer.apple.com/documentation/coreai/inferencefunction/outputs/remove(_:)) — Removes and returns the output value with the specified name.
- [count](https://developer.apple.com/documentation/coreai/inferencefunction/outputs/count) — The number of outputs in this collection.
- [names](https://developer.apple.com/documentation/coreai/inferencefunction/outputs/names) — The names of the outputs in this collection.

## Supporting types

- [InferenceFunction.Inputs](https://developer.apple.com/documentation/coreai/inferencefunction/inputs) — A collection of named input values for an inference function.
- [InferenceFunction.MutableViews](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews) — A collection of `InferenceValue.MutableView`s which can be updated in-place by an `InferenceFunction`.
