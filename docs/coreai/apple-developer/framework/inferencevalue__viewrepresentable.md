# InferenceValue.ViewRepresentable

*Protocol* — <https://developer.apple.com/documentation/coreai/inferencevalue/viewrepresentable>

A type that can provide a read-only view of itself as an inference value.

```swift
protocol ViewRepresentable : ~Copyable
```

## Creating a view

- [view()](https://developer.apple.com/documentation/coreai/inferencevalue/viewrepresentable/view())

## Conforming Types

- [NDArray](https://developer.apple.com/documentation/coreai/ndarray) — A multidimensional array of scalar values used for model inference.

## Adopting representable protocols

- [InferenceValue.MutableViewRepresentable](https://developer.apple.com/documentation/coreai/inferencevalue/mutableviewrepresentable) — A type that can provide a mutable view of itself as an inference value.
