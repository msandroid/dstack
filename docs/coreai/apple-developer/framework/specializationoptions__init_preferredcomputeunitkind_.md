# init(preferredComputeUnitKind:)

*Initializer* — <https://developer.apple.com/documentation/coreai/specializationoptions/init(preferredcomputeunitkind:)>

Creates options with a preferred compute unit kind.

```swift
init(preferredComputeUnitKind: ComputeUnitKind)
```

## Parameters

- `preferredComputeUnitKind`: The compute unit kind the specialized model should prefer.

### Discussion

The specialization process maximizes use of the specified compute unit kind, falling back to other allowed compute units for incompatible operations.
