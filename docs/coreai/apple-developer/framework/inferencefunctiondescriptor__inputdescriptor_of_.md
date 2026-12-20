# inputDescriptor(of:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/inputdescriptor(of:)>

Returns the descriptor for the specified input.

```swift
func inputDescriptor(of inputName: String) -> InferenceValue.Descriptor?
```

## Parameters

- `inputName`: The name of the input.

### Return Value

The descriptor for the input, or `nil` if the function doesn’t have an input with the specified name.

## Describing inputs

- [inputCount](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/inputcount) — The number of inputs the function accepts.
- [inputNames](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/inputnames) — The names of the function’s inputs.
