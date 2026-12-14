# AI assistance and audit
Prompt: Build a Python 3.11 evaluation harness for 50 benchmark cases, isolated generation and judging, structured scores, bounded async concurrency, CI gate and dashboard.
## Design review examples (not historical bugs)
- Unsafe pattern: `predict(client, case.model_dump())` would leak ground truth. Final code calls `predict(client, c.query, c.context)`.
- Incorrect pattern: `hallucination < threshold` as failure condition. Final gate permits <= threshold and rejects above it. Boundary test included.
- Unbounded requests replaced in design by semaphore(5); judge uses temperature=0 and structured parsing.
These are design-review examples, not evidence of defects in an earlier saved draft. Student should perform and document actual review and live calibration.
