# InferenceFunction.Inputs

*Structure* — <https://developer.apple.com/documentation/coreai/inferencefunction/inputs>

A collection of named input values for an inference function.

```swift
struct Inputs
```

### Overview

Build an `Inputs` collection by calling [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/inputs/insert(_:for:)-2htrp) for each named input the function expects, then pass it to [run(inputs:states:outputViews:)](https://developer.apple.com/documentation/coreai/inferencefunction/run(inputs:states:outputviews:)-14emi).

## Creating inputs

- [init()](https://developer.apple.com/documentation/coreai/inferencefunction/inputs/init()) — Creates an empty set of inputs.

## Adding inputs

- [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/inputs/insert(_:for:)-3eg32) — Inserts a raw array view as the input with the specified name.
- [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/inputs/insert(_:for:)-2htrp) — Inserts a view of the value as the input with the specified name.
- [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/inputs/insert(_:for:)-5o5oi) — Inserts a typed array view as the input with the specified name.

## Supporting types

- [InferenceFunction.Outputs](https://developer.apple.com/documentation/coreai/inferencefunction/outputs) — The output values produced by running an inference function.
- [InferenceFunction.MutableViews](https://developer.apple.com/documentation/coreai/inferencefunction/mutableviews) — A collection of `InferenceValue.MutableView`s which can be updated in-place by an `InferenceFunction`.
