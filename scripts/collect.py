"""Collect the latest default-branch commit of each repository into JSON."""

import json
import os
import urllib.error
import urllib.request
from pathlib import Path

REPOS = ["Soroush-Seydimoradi/kilid-backend", "Soroush-Seydimoradi/public_parking",
         "Soroush-Seydimoradi/python-ci-pipeline" , "Soroush-Seydimoradi/swarm-lab"]

OUTPUT = Path(__file__).resolve().parent.parent / "docs" / "data" / "repos.json"


def api(path):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "repo-dashboard",
    }
    if token := os.environ.get("GH_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request("https://api.github.com" + path, headers=headers)
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def collect(repo):
    commit = api(f"/repos/{repo}/commits?per_page=1")[0]
    message = commit["commit"]["message"].strip()
    return {
        "repository": repo,
        "sha": commit["sha"],
        "updated_at": commit["commit"]["committer"]["date"],
        "message": message.splitlines()[0] if message else "(no message)",
        "url": commit["html_url"],
    }


def main():
    rows = []
    for repo in REPOS:
        try:
            rows.append(collect(repo))
        except urllib.error.HTTPError as error:
            raise SystemExit(f"{repo}: GitHub API returned {error.code} {error.reason}")
        print(f"OK  {repo}")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUTPUT.with_suffix(".tmp")
    text = json.dumps(rows, indent=2, ensure_ascii=False) + "\n"
    tmp.write_text(text, encoding="utf-8", newline="\n")
    tmp.replace(OUTPUT)


if __name__ == "__main__":
    main()
