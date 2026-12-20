# preferredComputeUnitKind

*Instance Property* — <https://developer.apple.com/documentation/coreai/specializationoptions/preferredcomputeunitkind>

The preferred compute unit kind, if one was specified.

```swift
var preferredComputeUnitKind: ComputeUnitKind? { get }
```

### Discussion

When set, the specialization process maximizes use of this compute unit kind. Fallback to other kinds in [allowedComputeUnitKinds](https://developer.apple.com/documentation/coreai/specializationoptions/allowedcomputeunitkinds) may still occur for operations or operation patterns that are incompatible with the preferred kind. Operation patterns refer to groups of operations that are fused or transformed together during specialization; an operation that is individually compatible with the preferred unit kind may be part of a fused pattern that is not.

## Configuring compute units

- [allowedComputeUnitKinds](https://developer.apple.com/documentation/coreai/specializationoptions/allowedcomputeunitkinds) — The set of compute units the specialized model can use.
