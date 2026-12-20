# SpecializationOptions

*Structure* — <https://developer.apple.com/documentation/coreai/specializationoptions>

```swift
struct SpecializationOptions
```

## Using preset options

- [default](https://developer.apple.com/documentation/coreai/specializationoptions/default) — Options that allow the model to use all available compute units.
- [cpuOnly](https://developer.apple.com/documentation/coreai/specializationoptions/cpuonly) — Options that restrict compute to the CPU only.

## Creating custom options

- [init(preferredComputeUnitKind:)](https://developer.apple.com/documentation/coreai/specializationoptions/init(preferredcomputeunitkind:)) — Creates options with a preferred compute unit kind.

## Configuring compute units

- [allowedComputeUnitKinds](https://developer.apple.com/documentation/coreai/specializationoptions/allowedcomputeunitkinds) — The set of compute units the specialized model can use.
- [preferredComputeUnitKind](https://developer.apple.com/documentation/coreai/specializationoptions/preferredcomputeunitkind) — The preferred compute unit kind, if one was specified.

## Configuring specialization behavior

- [expectFrequentReshapes](https://developer.apple.com/documentation/coreai/specializationoptions/expectfrequentreshapes) — Setting to allow more optimal specialization if the model performs frequent reshapes based on usage

## Conforms To

- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Hashable](https://developer.apple.com/documentation/swift/hashable) — A type that can be hashed into a `Hasher` to produce an integer hash value.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Configuration

- [Managing model specialization and caching](https://developer.apple.com/documentation/coreai/managing-model-specialization-and-caching) — Configure model specialization, manage cached assets, and reduce your app’s storage footprint.
- [Compiling Core AI models ahead of time](https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time) — Reduce on-device specialization time by compiling Core AI models at build time.
- [AIModelCache](https://developer.apple.com/documentation/coreai/aimodelcache) — A cache that stores the specialized model artifacts for inference.
- [ComputeUnitKind](https://developer.apple.com/documentation/coreai/computeunitkind) — A type of hardware compute unit available for model inference.
