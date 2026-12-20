# deleteEntry(for:options:)

*Instance Method* — <https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(for:options:)>

Deletes the cache entry for a specific model and specialization options combination.

```swift
final func deleteEntry(for modelURL: URL, options: SpecializationOptions) throws
```

## Parameters

- `modelURL`: The URL of an `.aimodel` file that you previously specialized.
- `options`: The specialization options to match against.

### Discussion

> **Note:** If no [AIModel](https://developer.apple.com/documentation/coreai/aimodel) instance currently references the entry, deletion happens immediately. Otherwise, an error is thrown. Deletion can only occur for an entry when the last [AIModel](https://developer.apple.com/documentation/coreai/aimodel) releases it.

## Deleting cache entries

- [deleteEntries(for:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentries(for:)) — Deletes all cache entries for a specific model, regardless of specialization options.
- [deleteAll()](https://developer.apple.com/documentation/coreai/aimodelcache/deleteall()) — Deletes all entries in the cache.
- [deleteEntry(referencedBy:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(referencedby:)) — Deletes a cache entry referenced by bookmark data.
