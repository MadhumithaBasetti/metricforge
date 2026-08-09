# MetricForge Prompt Sets

Each scenario directory is a self-contained prompt set for `metricforge-exp run --prompt-set`. The prompt sets are checked into this repository and require no external source directory or synchronization step.

Each set combines human-readable Markdown condition templates, declarative `experiment.json` wiring, the MetricForge judge manifest, and aggregation documentation. Edit these files directly when intentionally creating a new experiment version.

The runner hashes the complete prompt set into the run manifest. Treat any template, manifest, config, or weight change as a new experiment version; use a new result filename after changing one.