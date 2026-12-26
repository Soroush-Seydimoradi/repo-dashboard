# Repository Dashboard

A scheduled GitHub Actions workflow reads the latest commit of several repositories from the GitHub REST API, saves a JSON snapshot and publishes a static site on GitHub Pages.

## Architecture

```mermaid
flowchart LR
  API[GitHub REST API] --> C[scripts/collect.py]
  C --> J[docs/data/repos.json]
  J --> B[Commit to main]
  B --> A[Pages artifact] --> P[GitHub Pages] --> U[Browser]
```

The workflow is a batch backend, not a live API server. The JSON file is a snapshot, not a database.

## Run locally (Windows)

    py scripts\collect.py
    py -m http.server 8000 --directory docs

Open http://localhost:8000

## Publish

1. Settings → Pages → Source: **GitHub Actions**
2. Actions → Refresh repository dashboard → Run workflow

Edit `REPOS` in `scripts/collect.py` to choose the repositories. Never publish data from private repositories on a public page.
