# functionDescriptor(for:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/aimodel/functiondescriptor(for:)>

Returns a descriptor for the specified function.

```swift
func functionDescriptor(for functionName: String) -> InferenceFunctionDescriptor?
```

## Parameters

- `functionName`: The name of the function to describe.

### Return Value

A descriptor for the function, or `nil` if the model doesn’t contain a function with the specified name.

### Discussion

Use the descriptor to inspect the function’s inputs, outputs, and state names before loading it for inference.

## Loading inference functions

- [loadFunction(named:)](https://developer.apple.com/documentation/coreai/aimodel/loadfunction(named:))
- [functionNames](https://developer.apple.com/documentation/coreai/aimodel/functionnames) — The names of the inference functions in this model.
