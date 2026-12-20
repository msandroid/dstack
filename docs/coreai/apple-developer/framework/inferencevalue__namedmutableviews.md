# InferenceValue.NamedMutableViews

*Structure* — <https://developer.apple.com/documentation/coreai/inferencevalue/namedmutableviews>

A collection of named mutable views into inference values.

```swift
struct NamedMutableViews
```

### Overview

Each view can only be taken once to ensure exclusive access.

## Accessing views

- [take(_:)](https://developer.apple.com/documentation/coreai/inferencevalue/namedmutableviews/take(_:)) — Takes the mutable view for the specified value.

## Accessing views

- [InferenceValue.View](https://developer.apple.com/documentation/coreai/inferencevalue/view) — A borrowed, read-only view of an inference value.
- [InferenceValue.MutableView](https://developer.apple.com/documentation/coreai/inferencevalue/mutableview) — A borrowed, mutable view of an inference value.
