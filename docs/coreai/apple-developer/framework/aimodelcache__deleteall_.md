# deleteAll()

*Instance Method* — <https://developer.apple.com/documentation/coreai/aimodelcache/deleteall()>

Deletes all entries in the cache.

```swift
final func deleteAll() throws
```

### Discussion

Use this method to reclaim storage when the app no longer needs any of its specialized models, or to reset the cache during testing.

> **Note:** For each entry, if no [AIModel](https://developer.apple.com/documentation/coreai/aimodel) instance currently references it, deletion happens immediately. Otherwise, an error is thrown. Deletion can only occur for an entry when the last [AIModel](https://developer.apple.com/documentation/coreai/aimodel) releases it.

## Deleting cache entries

- [deleteEntry(for:options:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(for:options:)) — Deletes the cache entry for a specific model and specialization options combination.
- [deleteEntries(for:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentries(for:)) — Deletes all cache entries for a specific model, regardless of specialization options.
- [deleteEntry(referencedBy:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(referencedby:)) — Deletes a cache entry referenced by bookmark data.
