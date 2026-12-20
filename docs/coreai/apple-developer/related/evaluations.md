# Evaluations

*Framework* — <https://developer.apple.com/documentation/evaluations>

Measure the quality of your app’s intelligence-powered features.

### Overview

Use the Evaluations framework to systematically evaluate your app’s intelligence-powered features. Define datasets, generate model responses, apply metrics, and aggregate results, all with type-safe Swift APIs that integrate directly into your development workflow.

With the Evaluations framework, you can:

- Compare prompt strategies.

- Track quality over time.

- Catch regressions before they ship.

The framework evaluates your intelligence-powered features against the metrics you define, from simple pass or fail checks to detailed scoring with model-judge patterns. It aggregates the results into summaries that show you which approach performs best and where individual responses fall short. The framework works with any model available through [Foundation Models](https://developer.apple.com/documentation/foundationmodels), including on-device, Private Cloud Compute, and other models.

#### What’s new

- [Meet the Evaluations framework](https://developer.apple.comhttps://developer.apple.com/videos/play/wwdc2026/298)

- [Improve your prompts by hill-climbing with Evaluations](https://developer.apple.comhttps://developer.apple.com/videos/play/wwdc2026/335)

- [Create robust evaluations for agentic apps](https://developer.apple.comhttps://developer.apple.com/videos/play/wwdc2026/299)

## Essentials

- [Evaluating language model responses](https://developer.apple.com/documentation/evaluations/evaluating-language-model-responses) — Build an evaluation that runs your intelligence-powered feature against samples and scores each response.
- [Designing effective evaluations](https://developer.apple.com/documentation/evaluations/designing-effective-evaluations) — Design evaluations that tell you how well your feature works, why it fails, and where to focus next.
- [Book Tracker: Using Evaluations to evaluate an intelligent feature](https://developer.apple.com/documentation/evaluations/book-tracker-using-evaluations-to-evaluate-an-intelligent-feature) — Measure and improve the quality of your app’s intelligence-powered features using the Evaluations framework.
- [Evaluating multimodal prompts](https://developer.apple.com/documentation/evaluations/evaluating-multimodal-prompts) — Measure how well an on-device model classifies food photos, using a multimodal prompt and a streamed image dataset.
- [Evaluating a Core AI model](https://developer.apple.com/documentation/evaluations/evaluating-a-core-ai-model) — Bundle a model with your app and measure how well the model classifies sentiment compared to the default on-device model.
- [Evaluation](https://developer.apple.com/documentation/evaluations/evaluation) — A type that defines an evaluation.

## Datasets

- [Generating synthetic datasets](https://developer.apple.com/documentation/evaluations/generating-synthetic-evaluation-datasets) — Expand a small set of manually written evaluation samples into a larger dataset.
- [Designing datasets to test your feature](https://developer.apple.com/documentation/evaluations/designing-evaluation-datasets) — Build categorized test datasets that reflect the full range of real-world use of your feature.
- [ModelSample](https://developer.apple.com/documentation/evaluations/modelsample) — A general-purpose language model evaluation sample.
- [Loader](https://developer.apple.com/documentation/evaluations/loader) — A protocol for types that supply a dataset for evaluation.
- [SampleGenerator](https://developer.apple.com/documentation/evaluations/samplegenerator) — An actor that generates evaluation samples using a language model.

## Metrics and evaluators

- [Designing specific, measurable criteria in an evaluation suite](https://developer.apple.com/documentation/evaluations/designing-evaluation-criteria) — Define quality for your feature by choosing measurable criteria, scoring approaches, and ground-truth strategies.
- [Metric](https://developer.apple.com/documentation/evaluations/metric) — A named metric that carries a result value.
- [Evaluator](https://developer.apple.com/documentation/evaluations/evaluator) — A closure-based evaluator.
- [MetricsAggregator](https://developer.apple.com/documentation/evaluations/metricsaggregator) — A utility for computing aggregate statistics from evaluation metrics.

## Results

- [EvaluationResult](https://developer.apple.com/documentation/evaluations/evaluationresult) — The results of running a model evaluation.
- [EvaluationRunErrors](https://developer.apple.com/documentation/evaluations/evaluationrunerrors) — A summary of the failures encountered during an evaluation run.
- [ResultColumn](https://developer.apple.com/documentation/evaluations/resultcolumn) — A typed descriptor for a column in an evaluation result data frame.
- [inputColumn](https://developer.apple.com/documentation/evaluations/evaluation/inputcolumn) — A typed column descriptor for the input samples in the detailed [DataFrame](https://developer.apple.com/documentation/tabulardata/dataframe).
- [responseColumn](https://developer.apple.com/documentation/evaluations/evaluation/responsecolumn) — A typed column descriptor for the model responses in the detailed [DataFrame](https://developer.apple.com/documentation/tabulardata/dataframe).
- [expectedColumn](https://developer.apple.com/documentation/evaluations/evaluation/expectedcolumn) — A typed column descriptor for the expected values in the detailed [DataFrame](https://developer.apple.com/documentation/tabulardata/dataframe).

## Model-judge evaluations

- [Designing effective model-judge evaluators](https://developer.apple.com/documentation/evaluations/designing-effective-model-judges) — Configure model-judge evaluators that produce scores you correlate with human review.
- [Scoring with model-judge evaluators](https://developer.apple.com/documentation/evaluations/scoring-with-model-as-judge-evaluators) — Score subjective qualities like tone, accuracy, and relevance that programmatic checks cannot measure.
- [ModelJudgeEvaluator](https://developer.apple.com/documentation/evaluations/modeljudgeevaluator) — An evaluator that uses a language model as a judge to score responses.
- [ModelJudgePrompt](https://developer.apple.com/documentation/evaluations/modeljudgeprompt) — A configuration for how a model evaluator constructs its prompt.
- [ScoreDimension](https://developer.apple.com/documentation/evaluations/scoredimension) — A named scoring dimension for a model evaluator.

## Tool-call evaluation

- [Evaluating tool-calling behavior](https://developer.apple.com/documentation/evaluations/evaluating-tool-calling-behavior) — Analyze your model’s tool calls against expected trajectories, argument values, and call ordering.
- [ToolCallEvaluator](https://developer.apple.com/documentation/evaluations/toolcallevaluator) — An evaluator that verifies agentic tool calls against an expected trajectory.
- [TrajectoryExpectation](https://developer.apple.com/documentation/evaluations/trajectoryexpectation) — The expected pattern of tool calls for an evaluation.
- [ArgumentMatcher](https://developer.apple.com/documentation/evaluations/argumentmatcher) — The values that define how to validate a tool-call argument.

## Swift Testing integration

- [EvaluationTrait](https://developer.apple.com/documentation/evaluations/evaluationtrait) — A test trait that runs an evaluation and records the result as attachments.
- [EvaluationContext](https://developer.apple.com/documentation/evaluations/evaluationcontext) — A context that provides the evaluation result within a test scope.
