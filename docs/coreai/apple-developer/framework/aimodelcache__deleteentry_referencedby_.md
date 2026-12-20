# deleteEntry(referencedBy:)

*Type Method* — <https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(referencedby:)>

Deletes a cache entry referenced by bookmark data.

```swift
static func deleteEntry(referencedBy bookmark: Data) throws
```

## Parameters

- `bookmark`: Data previously obtained from `AIModel.bookmarkData`.

### Discussion

Use this method to delete a cache entry referenced by bookmark data previously obtained from `AIModel.bookmarkData`. Because bookmark data encodes both the specific cache instance and the entry within it, this method is static and requires no cache instance to call.

> **Note:** If no [AIModel](https://developer.apple.com/documentation/coreai/aimodel) instance currently references the entry, deletion happens immediately. Otherwise, an error is thrown. Deletion can only occur for an entry when the last [AIModel](https://developer.apple.com/documentation/coreai/aimodel) releases it.

## Deleting cache entries

- [deleteEntry(for:options:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentry(for:options:)) — Deletes the cache entry for a specific model and specialization options combination.
- [deleteEntries(for:)](https://developer.apple.com/documentation/coreai/aimodelcache/deleteentries(for:)) — Deletes all cache entries for a specific model, regardless of specialization options.
- [deleteAll()](https://developer.apple.com/documentation/coreai/aimodelcache/deleteall()) — Deletes all entries in the cache.
