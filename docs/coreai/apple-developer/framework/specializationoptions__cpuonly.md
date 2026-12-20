# cpuOnly

*Type Property* — <https://developer.apple.com/documentation/coreai/specializationoptions/cpuonly>

Options that restrict compute to the CPU only.

```swift
static let cpuOnly: SpecializationOptions
```

### Discussion

The resulting specialized model only uses the CPU during inference. Because all operations support the CPU, no fallback to other compute units occurs.

## Using preset options

- [default](https://developer.apple.com/documentation/coreai/specializationoptions/default) — Options that allow the model to use all available compute units.
