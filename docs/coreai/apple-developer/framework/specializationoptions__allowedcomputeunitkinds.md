# allowedComputeUnitKinds

*Instance Property* — <https://developer.apple.com/documentation/coreai/specializationoptions/allowedcomputeunitkinds>

The set of compute units the specialized model can use.

```swift
var allowedComputeUnitKinds: Set<ComputeUnitKind> { get }
```

### Discussion

The model may use all or any subset of the kinds in this set during inference.

## Configuring compute units

- [preferredComputeUnitKind](https://developer.apple.com/documentation/coreai/specializationoptions/preferredcomputeunitkind) — The preferred compute unit kind, if one was specified.
