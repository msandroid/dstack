# outputDescriptor(of:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/outputdescriptor(of:)>

Returns the descriptor for the specified output.

```swift
func outputDescriptor(of outputName: String) -> InferenceValue.Descriptor?
```

## Parameters

- `outputName`: The name of the output.

### Return Value

The descriptor for the output, or `nil` if the function doesn’t have an output with the specified name.

## Describing outputs

- [outputCount](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/outputcount) — The number of outputs the function produces.
- [outputNames](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/outputnames) — The names of the function’s outputs.
