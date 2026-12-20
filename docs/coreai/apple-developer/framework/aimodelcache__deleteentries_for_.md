# deleteEntries(for:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/aimodelcache/deleteentries(for:)>

Deletes all cache entries for a specific model, regardless of specialization options.

```swift
final func deleteEntries(for modelURL: URL) throws
```

## Parameters

- `modelURL`: The URL of an `.aimodel` file that you previously specialized.

### Discussion

A model may have multiple entries in the cache. For example, one with [cpuOnly](https://developer.apple.com/documentation/coreai/specializationoptions/cpuonly) and another with [default](https://developer.apple.com/documentation/coreai/specializationoptions/default). This method deletes all of them.

> **Note:** For each entry, if no [AIModel](https://developer.apple.com/documentation/coreai/aimodel) instance currently references it, deletion happens immediately. Otherwise, an error is thrown. Deletion can only occur for an entry when the last [AIModel](https://developer.apple.com/documentation/coreai/aimodel) releases it.

## Deleting cache entries

- [deleteEntry(for:options:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(for:options:)) — Deletes the cache entry for a specific model and specialization options combination.
- [deleteAll()](https://developer.apple.com/documentation/coreai/aimodelcache/deleteall()) — Deletes all entries in the cache.
- [deleteEntry(referencedBy:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(referencedby:)) — Deletes a cache entry referenced by bookmark data.
