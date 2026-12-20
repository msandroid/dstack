# Monitoring model performance with the debug gauge

*Article* — <https://developer.apple.com/documentation/coreai/monitoring-model-performance-with-the-debug-gauge>

Track live inference activity and timing during a debug session.

### Overview

Use the Core AI debug gauge to monitor your Core AI model’s inference activity and performance in real time during a debug session. As your app runs, the gauge tracks inference, load, and specialization events. This helps you spot unexpected behavior and investigate individual events. For example, if your app uses an image classifier and you notice a misclassification during testing, find the corresponding Inference event in the gauge and capture its input values for further analysis.

To use the debug gauge, you need an Xcode project that uses at least one Core AI model. For more information on setting up a Core AI project, see [Integrating on-device AI models in your app with Core AI](https://developer.apple.com/documentation/coreai/integrating-on-device-ai-models-in-your-app-with-core-ai).

> **Note:** The gauge only appears in projects that link the [Core AI](https://developer.apple.com/documentation/coreai) framework. The gauge does not support the [Core ML](https://developer.apple.com/documentation/coreml) framework.

### Open the debug gauge in Xcode

With your Xcode project open, build and run the project. In Debug navigator, you’ll see gauges such as CPU, Memory, Energy Impact, and the Core AI gauge.

If you don’t see the gauge, verify that your project directly links the Core AI framework. To check, go to your project settings in the Xcode Navigator and scroll to Frameworks, Libraries, and Embedded Content in the General section. If you don’t see the Core AI framework, add it, then build and run your project again.

### Inspect model activity

With your app running and the Core AI debug gauge open, you can monitor and inspect any activity coming from your Core AI models. Run your model in your app, then look at the Core AI tray in the Debug Navigator. Vertical bars appear in the graph, where each bar represents the combined Core AI events that occur within a one-second interval. The horizontal axis shows time and the vertical axis shows the total duration of each combined event. Next to the bars, a label summarizes the median duration across all events combined.

You can open the gauge’s report page by clicking the Core AI tray in the Debug Navigator. Here, you see live, detailed information about the Core AI activity from your app. At the top, three separate metrics show the median duration for each event type:

- Inference: A single, complete inference from the model. Primary event type. Appears in blue in both the metrics and graph.

- Load: Preparation of the model for loading into memory. Appears in green in both the metrics and graph.

- Specialization: Runtime specialization of the model for the target device architecture. This only appears for models that aren’t specialized ahead of time. Appears in orange in both the metrics and graph.

### Analyze model activity with the activity graphs and table

As the debug gauge records Core AI activity from your app, you can watch the resulting Inference, Load, and Specialization events appear in each of the three graphs.

Each graph displays data for a single event type. Each bar represents the maximum activity duration within a one-second interval. The horizontal axis shows time elapsed during the debug session. The vertical axis shows event duration.

Alongside each graph, you see metrics collected for each type of event. The metrics are:

- High: Maximum event duration.

- Low: Minimum event duration.

- Count: Number of events.

You can also examine the individual events with additional information in the Activity table below the activity graph. The table shows events from oldest to newest. Scroll to the bottom to turn on automatic scrolling, which always shows the latest events. To examine a specific row, scroll up to turn off automatic scrolling.

The activity graphs and the table are interactive. For example, if you notice a bar with an unexpected duration, click it, and the table selects the corresponding events. You can then see detailed information about those events in the table rows. You can also select events in the table, and the charts highlight the corresponding bars.

The table displays the following columns:

- Start: Start time of the event. Uses `hh:mm:ss.sss` format, relative to start time of first event received.

- Duration: Total duration of event. Units change dynamically depending on time scale.

- Model: Name of the model that produced the event. Matches the model’s filename.

- Event: Type of event. Either a Load, Inference, or Specialization event.

When you notice incorrect output from your model in your app, use the gauge to investigate the specific Inference event that produced it. Find the row for the corresponding Inference event in the Activity table, then click the More button to the right of the row.

The options available are:

- Open in Core AI Debugger: Opens the external [Core AI Debugger](https://developer.apple.com/core-ai-debugger/) to inspect model structure and intermediate values.

- Export to file: Saves the input values for this inference to a file for later inspection.

> **Note:** The More button options aren’t available for events recorded before the report was open, so open the report page before you run the event you want to investigate. Opening an Inference event in Core AI Debugger also needs the Include Model Debug Information setting. For the steps to turn it on, see [Inspect a specific event further](https://developer.apple.com/documentation/coreai/monitoring-model-performance-with-the-debug-gauge#Inspect-a-specific-event-further). To satisfy both requirements, turn on the setting, build and run your project again, open the report page, then run the inference you want to inspect.

### Record performance data

The debug gauge provides a quick, high-level view of the activity coming from the Core AI models in your app. Use the Core AI instrument in Instruments to record profiling data, compare it with other sources like Neural Engine or GPU activity, or examine Core AI events in more detail.

Start profiling in Instruments by clicking the Profile in Instruments button in the top-right corner of the gauge’s report page.

Read [Analyzing model runtime performance with Instruments](https://developer.apple.com/documentation/coreai/analyzing-model-runtime-performance-with-instruments) for more details on the Core AI instrument.

### Inspect a specific event further

The debug gauge provides the only entry point to a live Core AI Debugger session, and the only way to capture the input tensors that produced a specific Inference event. After clicking the More button on a row in the Activity table, choose the option you need.

Core AI Debugger needs model debug information to open an Inference event that the debug gauge captured. To include that information, turn on the Include Model Debug Information setting before you build and run your project: choose Product > Scheme > Edit Scheme, select Run, click Diagnostics, then turn on the setting in the Core AI section. The Core AI framework then includes model debug information when it specializes models on device. The setting applies only to the Run action of the selected scheme, so it doesn’t affect builds you archive or distribute.

> **Important:** Turning on the Include Model Debug Information setting adds overhead each time the Core AI framework specializes a model on device. Load and inference timings aren’t affected. Turn off the setting before you measure specialization performance.

Choose Open in Core AI Debugger to start a Debugger session for the selected event. Core AI Debugger is a separate developer tool that visualizes a model’s structure and shows intermediate values throughout each operation. For more information, see [Inspecting Core AI models with Core AI Debugger](https://developer.apple.com/documentation/coreai/inspecting-core-ai-models-with-core-ai-debugger).

Choose Export to file to save the input tensors for the selected Inference event. A save dialog appears, letting you choose where to store the file. Single-tensor inputs save as `.npy` files; multi-tensor inputs save as zipped `.npz` files.

## Runtime monitoring and analysis

- [Analyzing model runtime performance with Instruments](https://developer.apple.com/documentation/coreai/analyzing-model-runtime-performance-with-instruments) — Diagnose model performance by capturing a trace in Instruments.
