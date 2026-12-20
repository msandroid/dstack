# run(inputs:states:outputViews:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/inferencefunction/run(inputs:states:outputviews:)-mqfb>

Runs the function on the provided input arrays and returns the output values.

```swift
func run(inputs: [String : NDArray], states: consuming InferenceFunction.MutableViews = MutableViews(), outputViews: consuming InferenceFunction.MutableViews = MutableViews()) async throws -> InferenceFunction.Outputs
```

## Parameters

- `inputs`: A dictionary that maps input names to their [NDArray](https://developer.apple.com/documentation/coreai/ndarray) values.
- `states`: The in-out arguments of the function, which the function reads and writes during inference. You must provide views for all states; omitting any state produces an error.
- `outputViews`: Pre-allocated output values that the function updates during inference. Outputs with a provided view are updated in-place and are not included in the returned [InferenceFunction.Outputs](https://developer.apple.com/documentation/coreai/inferencefunction/outputs). Outputs without a provided view produce new values in the returned [InferenceFunction.Outputs](https://developer.apple.com/documentation/coreai/inferencefunction/outputs).

### Return Value

The outputs from the function.

### Discussion

This is a convenience overload that accepts a dictionary of [NDArray](https://developer.apple.com/documentation/coreai/ndarray) values instead of an [InferenceFunction.Inputs](https://developer.apple.com/documentation/coreai/inferencefunction/inputs) collection.

Any [NDArray](https://developer.apple.com/documentation/coreai/ndarray) values in the returned outputs have a row-major contiguous layout.

## Running inference

- [run(inputs:states:outputViews:)](https://developer.apple.com/documentation/coreai/inferencefunction/run(inputs:states:outputviews:)-14emi) — Runs the function on the provided input values and returns the output values.
- [encode(inputs:states:outputViews:to:)](https://developer.apple.com/documentation/coreai/inferencefunction/encode(inputs:states:outputviews:to:)) — Encodes the inference onto the provided compute stream, returning async values for the outputs.
