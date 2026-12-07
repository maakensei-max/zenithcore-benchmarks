# OpenAI Codex with and without ZenithCore

We ran both configurations simultaneously for 300 seconds. OpenAI Codex completed 28 tasks correctly. OpenAI Codex + ZenithCore completed 161, or 5.75× as many.

| Same 28 correctly completed tasks | OpenAI Codex | OpenAI Codex + ZenithCore | Reduction |
| --- | ---: | ---: | ---: |
| Model tokens | 1,844,947 | 153,698 | 91.67% |
| Model requests | 135 | 18 | 86.67% |
| Total active task time | 297.79 s | 49.46 s | 83.39% |

Six Turkish and English task variants were repeated on the same synthetic log. The runs shared provider capacity and prompt caching. The table includes the corresponding attempts both configurations answered correctly. Token totals include input and output tokens. The full-window counts cover all correctly completed tasks. These findings apply to this controlled workload.

Run `python3 verify.py` to compare the published CSV and JSON aggregates and recalculate the results.

[Benchmark and methodology](https://bilgicai.com/en/benchmarks/)
