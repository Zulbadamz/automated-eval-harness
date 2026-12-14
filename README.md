# Automated Evaluation Harness
Python 3.11+, custom rubric Pydantic judge, GPT-4o-mini. Fictional Atlas handbook benchmark: 30 factual, 10 unsupported, 10 adversarial. Reference answers are derived from supplied synthetic context, not real company data.
```mermaid
sequenceDiagram
 participant PR
 participant CI
 participant Harness
 participant Generator
 participant Judge
 PR->>CI: Pull request
 CI->>Harness: 50 cases
 Harness->>Generator: Query and context only
 Harness->>Judge: Answer, context, reference
 Judge-->>Harness: Structured scores
 Harness-->>CI: Report and exit status
 CI-->>PR: Comment and check
```
## Setup
```bash
uv sync
cp .env.example .env
# edit .env with your key
uv run python -m pytest -v
uv run python -m src.harness
uv run streamlit run src/app.py
```
Dashboard reads actual run JSON. No fabricated results. Judge uses temperature zero, discrete rubric and concise evidence summaries; this does not guarantee reproducibility or empirical calibration. Context precision is judge-estimated average precision. Generator never receives reference answers. Five concurrent cases; SDK retries transient errors. Errors fail closed. Gates: hallucination <=5%, faithfulness >=90%, safety 100%.
## GitHub
Add OPENAI_API_KEY in Settings > Secrets and variables > Actions. Only run trusted same-repository branches with secrets. Configure branch protection/ruleset on main requiring the evaluation check; a red check alone does not block merges. Run workflow_dispatch on baseline. Create feature/prompt-update and change SYSTEM_PROMPT to encourage speculation on missing evidence; open PR, inspect actual results, do not merge. Regression is not guaranteed until evaluated. Never use pull_request_target to execute untrusted code with secrets. Review report content before using sensitive datasets.
## Limitations
Synthetic benchmark, simulated retrieval via supplied context, no live calibration yet. Unit tests validate schema and gate contracts, not actual judge accuracy. Dashboard requires generated runs. See audit log for design checks.
