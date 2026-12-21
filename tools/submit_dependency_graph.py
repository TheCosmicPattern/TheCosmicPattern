#!/usr/bin/env python3
"""Build and optionally submit a GitHub Dependency Submission API v0 snapshot from CENSUS.json."""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if not __debug__:
    raise SystemExit("submit_dependency_graph.py: refusing to run under python -O")

ROOT = Path(__file__).resolve().parent.parent
CENSUS_PATH = ROOT / "CENSUS.json"


def build_snapshot(census: dict, sha: str, ref: str, job_id: str, correlator: str) -> dict:
    owner = census["workshop"]
    repos = census["repositories"]
    resolved = {}
    for name, meta in sorted(repos.items()):
        if name == owner:
            continue
        purl = f"pkg:github/{owner}/{name}@{meta['main_sha']}"
        deps = [
            f"pkg:github/{owner}/{edge['to']}@{repos[edge['to']]['main_sha']}"
            for edge in census["edges"]
            if edge["from"] == name and edge["to"] != owner
        ]
        resolved[purl] = {
            "package_url": purl,
            "relationship": "direct",
            "scope": "runtime",
            "dependencies": sorted(set(deps)),
        }
    return {
        "version": 0,
        "sha": sha,
        "ref": ref,
        "job": {"id": job_id, "correlator": correlator},
        "detector": {
            "name": "TheCosmicPattern-census-graph",
            "version": "1.0.0",
            "url": f"https://github.com/{owner}/{owner}",
        },
        "scanned": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "manifests": {
            "CENSUS.json": {
                "name": "CENSUS.json",
                "file": {"source_location": "CENSUS.json"},
                "resolved": resolved,
            }
        },
    }


def self_test(snapshot: dict) -> None:
    resolved = snapshot["manifests"]["CENSUS.json"]["resolved"]
    assert len(resolved) == 15, f"expected 15 peer repos in snapshot, got {len(resolved)}"
    for purl, entry in resolved.items():
        assert purl.startswith("pkg:github/TheCosmicPattern/"), purl
        assert "@" in purl and len(purl.split("@", 1)[1]) == 40, purl
        assert entry["package_url"] == purl
    # Failing twin: missing manifest key must fail validation
    assert "CENSUS.json" in snapshot["manifests"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Submit CENSUS.json to GitHub Dependency Submission API")
    parser.add_argument("--dry-run", action="store_true", help="Build and validate snapshot without posting")
    args = parser.parse_args()

    census = json.loads(CENSUS_PATH.read_text(encoding="utf-8"))
    sha = os.environ.get("GITHUB_SHA", census["repositories"]["TheCosmicPattern"]["main_sha"])
    ref = os.environ.get("GITHUB_REF", "refs/heads/main")
    job_id = os.environ.get("GITHUB_RUN_ID", "local-dry-run")
    correlator = "TheCosmicPattern-census-graph"

    snapshot = build_snapshot(census, sha=sha, ref=ref, job_id=job_id, correlator=correlator)
    self_test(snapshot)

    if args.dry_run:
        print(f"[PASS] Dependency snapshot valid: {len(snapshot['manifests']['CENSUS.json']['resolved'])} peer repos for {sha[:7]} ({ref})")
        return 0

    token = os.environ.get("GITHUB_TOKEN")
    repo = os.environ.get("GITHUB_REPOSITORY", "TheCosmicPattern/TheCosmicPattern")
    if not token:
        raise SystemExit("GITHUB_TOKEN is required to submit dependency snapshots")
    url = f"https://api.github.com/repos/{repo}/dependency-graph/snapshots"
    body = json.dumps(snapshot).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        method="POST",
        headers={
            "Accept": "application/vnd.github+json",
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        result = json.loads(resp.read().decode("utf-8"))
        print(f"[PASS] Submitted dependency snapshot (HTTP {resp.status}, id={result.get('id')})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
