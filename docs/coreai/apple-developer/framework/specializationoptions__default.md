# default

*Type Property* — <https://developer.apple.com/documentation/coreai/specializationoptions/default>

Options that allow the model to use all available compute units.

```swift
static let `default`: SpecializationOptions
```

### Discussion

The specialization process selects the combination of compute units that minimizes inference latency.

## Using preset options

- [cpuOnly](https://developer.apple.com/documentation/coreai/specializationoptions/cpuonly) — Options that restrict compute to the CPU only.
