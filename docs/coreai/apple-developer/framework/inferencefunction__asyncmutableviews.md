# InferenceFunction.AsyncMutableViews

*Structure* — <https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutableviews>

A collection of mutable references to async states, used as the states argument to an inference function.

```swift
struct AsyncMutableViews
```

## Creating a collection

- [init()](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutableviews/init()) — Initialize an empty `AsyncMutableViews`.

## Adding values

- [insert(_:for:)](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutableviews/insert(_:for:)) — Insert the view to be used as the async mutable value for `name`.

## Asynchronous inference

- [InferenceFunction.AsyncValue](https://developer.apple.com/documentation/coreai/inferencefunction/asyncvalue) — A future which will provide an inference value once any pending write is complete.
- [InferenceFunction.AsyncMutableValue](https://developer.apple.com/documentation/coreai/inferencefunction/asyncmutablevalue) — An async value which can be provided as a mutable argument to an inference function.
