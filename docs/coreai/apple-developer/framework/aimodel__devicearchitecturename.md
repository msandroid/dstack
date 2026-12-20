# deviceArchitectureName

*Type Property* — <https://developer.apple.com/documentation/coreai/aimodel/devicearchitecturename>

The Core AI architecture name of the current device.

```swift
static var deviceArchitectureName: String { get }
```

### Discussion

When compiling model assets ahead of time with `xcrun coreai-build compile`, the toolchain produces artifacts for specific device architectures. Use this property to discover which compiled asset matches the current device.

## Inspecting a model

- [bookmarkData](https://developer.apple.com/documentation/coreai/aimodel/bookmarkdata) — Create a bookmark for this AIModel’s cached specialized asset entry as serialized data.
