# AIModelCache

*Class* — <https://developer.apple.com/documentation/coreai/aimodelcache>

A cache that stores the specialized model artifacts for inference.

```swift
final class AIModelCache
```

### Overview

The cache holds the optimized, device-specific artifacts that [AIModel](https://developer.apple.com/documentation/coreai/aimodel) loads to execute its inference functions. Each cache entry contains a specialized asset formed from a specific `.aimodel` or `.aimodelc` and [SpecializationOptions](https://developer.apple.com/documentation/coreai/specializationoptions) combination.

## Accessing the default cache

- [default](https://developer.apple.com/documentation/coreai/aimodelcache/default) — The shared cache scoped to your app bundle.

## Creating a shared cache

- [init(appGroup:)](https://developer.apple.com/documentation/coreai/aimodelcache/init(appgroup:)) — Creates a cache that shares specialized assets across an app group.

## Loading a specialized model

- [model(for:options:)](https://developer.apple.com/documentation/coreai/aimodelcache/model(for:options:)) — Returns a previously specialized model from the cache, if available.

## Deleting cache entries

- [deleteEntry(for:options:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(for:options:)) — Deletes the cache entry for a specific model and specialization options combination.
- [deleteEntries(for:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentries(for:)) — Deletes all cache entries for a specific model, regardless of specialization options.
- [deleteAll()](https://developer.apple.com/documentation/coreai/aimodelcache/deleteall()) — Deletes all entries in the cache.
- [deleteEntry(referencedBy:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(referencedby:)) — Deletes a cache entry referenced by bookmark data.

## Controlling cache persistence

- [AIModelCache.Policy](https://developer.apple.com/documentation/coreai/aimodelcache/policy) — A policy that controls when the system purges specialized assets from a cache.

## Conforms To

- [Sendable](https://developer.apple.com/documentation/swift/sendable) — A thread-safe type whose values can be shared across arbitrary concurrent contexts without introducing a risk of data races.
- [SendableMetatype](https://developer.apple.com/documentation/swift/sendablemetatype) — A type whose metatype can be shared across arbitrary isolation domains without introducing a risk of data races.

## Configuration

- [Managing model specialization and caching](https://developer.apple.com/documentation/coreai/managing-model-specialization-and-caching) — Configure model specialization, manage cached assets, and reduce your app’s storage footprint.
- [Compiling Core AI models ahead of time](https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time) — Reduce on-device specialization time by compiling Core AI models at build time.
- [ComputeUnitKind](https://developer.apple.com/documentation/coreai/computeunitkind) — A type of hardware compute unit available for model inference.
- [SpecializationOptions](https://developer.apple.com/documentation/coreai/specializationoptions)
