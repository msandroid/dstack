# InferenceValue.MutableViewRepresentable

*Protocol* — <https://developer.apple.com/documentation/coreai/inferencevalue/mutableviewrepresentable>

A type that can provide a mutable view of itself as an inference value.

```swift
protocol MutableViewRepresentable : ~Copyable
```

## Creating a mutable view

- [mutableView()](https://developer.apple.com/documentation/coreai/inferencevalue/mutableviewrepresentable/mutableview())

## Conforming Types

- [NDArray](https://developer.apple.com/documentation/coreai/ndarray) — A multidimensional array of scalar values used for model inference.

## Adopting representable protocols

- [InferenceValue.ViewRepresentable](https://developer.apple.com/documentation/coreai/inferencevalue/viewrepresentable) — A type that can provide a read-only view of itself as an inference value.
