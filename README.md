# ZenithCore Benchmark

A reproducible benchmark for measuring the efficiency of AI coding agents under a controlled workload.

## Why this benchmark matters

AI coding agents should be evaluated by the work they complete—not only by the amount of text they generate. ZenithCore Benchmark focuses on three practical signals:

- Correctly completed tasks
- Model token usage and request count
- Active task time

## Results

We ran OpenAI Codex and OpenAI Codex + ZenithCore simultaneously for 300 seconds. In this controlled workload, Codex completed 28 tasks correctly, while Codex + ZenithCore completed 161—5.75× as many.

| Metric | OpenAI Codex | OpenAI Codex + ZenithCore | Reduction |
| --- | ---: | ---: | ---: |
| Model tokens | 1,844,947 | 153,698 | 91.67% |
| Model requests | 135 | 18 | 86.67% |
| Total active task time | 297.79 s | 49.46 s | 83.39% |

These findings apply to this controlled workload. Six Turkish and English task variants were repeated on the same synthetic log. The runs shared provider capacity and prompt caching. Token totals include input and output tokens.

## Reproduce the results

The published CSV and JSON aggregates are included in this repository. Run:

```bash
python3 verify.py
```

Then inspect the data files and compare the recalculated metrics with the README table.

## Help shape the next benchmark

Run the benchmark with your own workload and open an issue with your results. We would especially like to hear which metric matters most to you—task completion, token efficiency, execution time, or reliability—and which real-world coding workload we should test next.

Please include the workload description, environment, configuration, and the command output so others can reproduce your result.

## Links

- [Benchmark methodology](https://bilgicai.com/en/benchmarks/)
- [Bilgiç AI](https://bilgicai.com/)

## Scope

This repository reports a controlled benchmark, not a universal claim about every model, task, or environment. Results may vary with workload, provider capacity, prompt caching, and configuration.
