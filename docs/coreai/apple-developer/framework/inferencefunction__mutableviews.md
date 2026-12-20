# InferenceFunction.MutableViews

*Structure* — <https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews>

A collection of `InferenceValue.MutableView`s which can be updated in-place by an `InferenceFunction`.

```swift
struct MutableViews
```

## Creating a collection

- [init()](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews/init()) — Initialize an empty instance.

## Adding views

- [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews/insert(_:for:)-1b2yx) — Insert a new value to the output views.
- [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews/insert(_:for:)-8ossp) — Insert the mutable view to be used as the ndArray value named `name`.
- [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews/insert(_:for:)-9ixpc) — Insert the mutable view for the value named `name`.

## Supporting types

- [InferenceFunction.Inputs](https://developer.apple.com/documentation/coreai/inferencefunction/inputs) — A collection of named input values for an inference function.
- [InferenceFunction.Outputs](https://developer.apple.com/documentation/coreai/inferencefunction/outputs) — The output values produced by running an inference function.
