# ComputeUnitKind

*Enumeration* — <https://developer.apple.com/documentation/coreai/computeunitkind>

A type of hardware compute unit available for model inference.

```swift
enum ComputeUnitKind
```

### Overview

You use compute unit kinds with [SpecializationOptions](https://developer.apple.com/documentation/coreai/specializationoptions) to control which hardware the framework targets when specializing a model. By default, specialization uses all available compute units on the device.

## Defining compute unit types

- [ComputeUnitKind.cpu](https://developer.apple.com/documentation/coreai/computeunitkind/cpu) — The central processing unit.
- [ComputeUnitKind.gpu](https://developer.apple.com/documentation/coreai/computeunitkind/gpu) — The graphics processing unit.
- [ComputeUnitKind.neuralEngine](https://developer.apple.com/documentation/coreai/computeunitkind/neuralengine) — The Neural Engine.

## Checking availability

- [availableKinds](https://developer.apple.com/documentation/coreai/computeunitkind/availablekinds) — The compute unit kinds available on the current device.

## Conforms To

- [Equatable](https://developer.apple.com/documentation/swift/equatable) — A type that can be compared for value equality.
- [Hashable](https://developer.apple.com/documentation/swift/hashable) — A type that can be hashed into a `Hasher` to produce an integer hash value.
- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Configuration

- [Managing model specialization and caching](https://developer.apple.com/documentation/coreai/managing-model-specialization-and-caching) — Configure model specialization, manage cached assets, and reduce your app’s storage footprint.
- [Compiling Core AI models ahead of time](https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time) — Reduce on-device specialization time by compiling Core AI models at build time.
- [AIModelCache](https://developer.apple.com/documentation/coreai/aimodelcache) — A cache that stores the specialized model artifacts for inference.
- [SpecializationOptions](https://developer.apple.com/documentation/coreai/specializationoptions)
