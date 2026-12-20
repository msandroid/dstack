# stateDescriptor(of:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/statedescriptor(of:)>

Returns the descriptor for the specified state.

```swift
func stateDescriptor(of stateName: String) -> InferenceValue.Descriptor?
```

## Parameters

- `stateName`: The name of the state.

### Return Value

The descriptor for the state, or `nil` if the function doesn’t have a state with the specified name.

## Describing state

- [stateNames](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/statenames) — The names of the function’s states.
