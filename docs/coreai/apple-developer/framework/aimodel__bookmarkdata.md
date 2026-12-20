# bookmarkData

*Instance Property* — <https://developer.apple.com/documentation/coreai/aimodel/bookmarkdata>

Create a bookmark for this AIModel’s cached specialized asset entry as serialized data.

```swift
var bookmarkData: Data { get }
```

### Discussion

The data returned  can be stored and later resolved to re-create a model with init?(resolvingBookmark:). It contains information about the cache and entry backing the model

> **Note:** Bookmark data is just data. It does not pin entries in the cache. Only a `AIModel` will pin its associated entry in the cache while it is held.

## Inspecting a model

- [deviceArchitectureName](https://developer.apple.com/documentation/coreai/aimodel/devicearchitecturename) — The Core AI architecture name of the current device.
