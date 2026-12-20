# default

*Type Property* — <https://developer.apple.com/documentation/coreai/aimodelcache/default>

The shared cache scoped to your app bundle.

```swift
static let `default`: AIModelCache
```

### Discussion

The shared specialized asset cache for your app bundle. The framework uses this cache by default whenever specialization happens automatically, such as during [init(contentsOf:options:)](https://developer.apple.com/documentation/coreai/aimodel/init(contentsof:options:)).
