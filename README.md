# Prompt Experiment Review Board

LLM teams need a structured review surface for prompt experiments, reproducibility, and candidate promotion.

Inspired by [microsoft/PromptWizard](https://github.com/microsoft/PromptWizard).

## What is included

- Production-style FastAPI app scaffold
- 3D GitHub Pages landing page
- Upstream issue and pull request review memo
- Docker, Compose, CI, and smoke test

## Run locally

```bash
pip install -r requirements.txt
uvicorn src.app.main:app --reload
```

## Pages target

`https://r-behera.github.io/prompt-experiment-review-board/`
