# stateNames

*Instance Property* — <https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/statenames>

The names of the function’s states.

```swift
var stateNames: [String] { get }
```

### Discussion

States are function arguments that the function both reads and writes during inference. You must provide a mutable view for every state when calling [run(inputs:states:outputViews:)](https://developer.apple.com/documentation/coreai/inferencefunction/run(inputs:states:outputviews:)-14emi).

## Describing state

- [stateDescriptor(of:)](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor/statedescriptor(of:)) — Returns the descriptor for the specified state.
