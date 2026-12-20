# init(commandQueue:)

*Initializer* — <https://developer.apple.com/documentation/coreai/computestream/init(commandqueue:)>

Initialize a compute stream which will encode its work to the provided command queue.

```swift
init(commandQueue: any MTLCommandQueue)
```

## Parameters

- `commandQueue`: The queue which inference will be encoded to when running [encode(inputs:states:outputViews:to:)](https://developer.apple.com/documentation/coreai/inferencefunction/encode(inputs:states:outputviews:to:)).

### Discussion

You can use this to encode inferences to your own metal queue.

## Creating a stream

- [init()](https://developer.apple.com/documentation/coreai/computestream/init()) — Initialize an empty compute stream.
