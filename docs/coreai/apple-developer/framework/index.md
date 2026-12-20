# Core AI

*Framework* — <https://developer.apple.com/documentation/coreai>

Run AI models in your app on Apple silicon.

### Overview

Core AI helps you build, run, and deploy AI models in your app. Designed with Apple silicon in mind, Core AI allows your app to use the latest model architectures and inference techniques across the CPU, GPU, and Neural Engine. The Swift API makes common tasks simple, while giving you more control over model specialization, caching, and inference performance when needed.

Alongside the framework, Core AI includes additional tools for model preparation, integration, and debugging. Prepare your models for Apple silicon with [Core AI Optimization](https://apple.github.io/coreai-optimization), then convert them into the `.aimodel` format with [Core AI PyTorch Extensions](https://apple.github.io/coreai-torch). To measure a model’s quality, use the [Evaluations](https://developer.apple.com/documentation/evaluations) framework. For language models specifically, you can also run the model through [Foundation Models](https://developer.apple.com/documentation/foundationmodels). The [Core AI Debugger](https://developer.apple.com/core-ai-debugger/) app supports visualization and numeric debugging, enabling you to inspect model structure and trace tensor values directly back to your Python source code. For a catalog of ready-to-export models and a Swift package with helpers for common inference patterns, see [Core AI Models](https://github.com/apple/coreai-models).

Core AI also integrates with Xcode and the developer toolchain. The Core AI debug gauge and Core AI instrument help you monitor and profile inference performance in your app. You can also compile models ahead of time with the `coreai-build` command-line tool.

If your app uses model types other than neural networks, such as decision trees or tabular feature engineering, see [Core ML](https://developer.apple.com/documentation/coreml).

## Essentials

- [Integrating on-device AI models in your app with Core AI](https://developer.apple.com/documentation/coreai/integrating-on-device-ai-models-in-your-app-with-core-ai) — Power your app’s intelligent features with an on-device AI model.
- [AIModel](https://developer.apple.com/documentation/coreai/aimodel) — A specialized model for running inference on a device.
- [AIModelAsset](https://developer.apple.com/documentation/coreai/aimodelasset) — An unspecialized source model asset.

## Inference

- [InferenceFunction](https://developer.apple.com/documentation/coreai/inferencefunction) — A function that performs inference on input values and produces output values.
- [InferenceFunctionDescriptor](https://developer.apple.com/documentation/coreai/inferencefunctiondescriptor) — A description of an inference function’s signature.
- [InferenceValue](https://developer.apple.com/documentation/coreai/inferencevalue) — A value that an inference function accepts as input or produces as output.
- [ImageDescriptor](https://developer.apple.com/documentation/coreai/imagedescriptor) — A description of an image’s dimensions and pixel format.
- [ComputeStream](https://developer.apple.com/documentation/coreai/computestream) — A stream of work to be run asynchronously.
- [Background Inference](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.background-tasks.continued-processing.inference) — An entitlement that lets a background task run inference on the Neural Engine.

## Multidimensional arrays

- [Accessing multidimensional array data](https://developer.apple.com/documentation/coreai/accessing-multidimensional-array-data) — Read and write model inputs and outputs through views that match your memory layout.
- [NDArray](https://developer.apple.com/documentation/coreai/ndarray) — A multidimensional array of scalar values used for model inference.
- [NDArrayDescriptor](https://developer.apple.com/documentation/coreai/ndarraydescriptor) — A description of an array’s shape, scalar type, and memory layout expectations.

## Configuration

- [Managing model specialization and caching](https://developer.apple.com/documentation/coreai/managing-model-specialization-and-caching) — Configure model specialization, manage cached assets, and reduce your app’s storage footprint.
- [Compiling Core AI models ahead of time](https://developer.apple.com/documentation/coreai/compiling-core-ai-models-ahead-of-time) — Reduce on-device specialization time by compiling Core AI models at build time.
- [AIModelCache](https://developer.apple.com/documentation/coreai/aimodelcache) — A cache that stores the specialized model artifacts for inference.
- [ComputeUnitKind](https://developer.apple.com/documentation/coreai/computeunitkind) — A type of hardware compute unit available for model inference.
- [SpecializationOptions](https://developer.apple.com/documentation/coreai/specializationoptions)

## Debugging and performance

- [Inspecting, debugging, and profiling Core AI models](https://developer.apple.com/documentation/coreai/inspecting-debugging-and-profiling-core-ai-models) — Investigate model behavior, monitor activity, and profile performance using the Core AI tools across Xcode and the Core AI Debugger app.

## Errors

- [AssetError](https://developer.apple.com/documentation/coreai/asseterror) — An error that occurs during model asset operations.
