#!/usr/bin/env python3
"""Validate or refresh TheCosmicPattern/CENSUS.json (stdlib only, refuses -O)."""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if not __debug__:
    raise SystemExit("sync_census.py: refusing to run under python -O")

ROOT = Path(__file__).resolve().parent.parent
CENSUS_PATH = ROOT / "CENSUS.json"
HEX40 = re.compile(r"^[0-9a-f]{40}$")


def validate_census(data: dict) -> list[str]:
    """Return a list of structural errors (empty means valid)."""
    errors: list[str] = []
    if data.get("schema_version") != 1:
        errors.append("schema_version must equal 1")
    repos = data.get("repositories")
    if not isinstance(repos, dict) or len(repos) != 16:
        errors.append(f"repositories must contain all 16 workshop repos (got {len(repos) if isinstance(repos, dict) else 'non-dict'})")
        return errors
    for name, meta in repos.items():
        sha = meta.get("main_sha", "")
        if not isinstance(sha, str) or not HEX40.match(sha):
            errors.append(f"{name}: main_sha must be a 40-char lowercase hex SHA")
        if not meta.get("role") or not meta.get("primary_entry"):
            errors.append(f"{name}: role and primary_entry are required")
    shared = data.get("shared_files", [])
    if not isinstance(shared, list) or len(shared) < 11:
        errors.append(f"shared_files must list all 11 mirrored pairs (got {len(shared) if isinstance(shared, list) else 'non-list'})")
    for entry in shared:
        for key in ("authoritative_repo", "mirror_repo"):
            if entry.get(key) not in repos:
                errors.append(f"shared_files: unknown repo {entry.get(key)!r} in {key}")
        if entry.get("authoritative_repo") == entry.get("mirror_repo"):
            errors.append(f"shared_files: self-mirror {entry.get('authoritative_repo')!r}")
    edges = data.get("edges", [])
    if not isinstance(edges, list) or not edges:
        errors.append("edges must be a non-empty list")
    for edge in edges:
        if edge.get("from") not in repos or edge.get("to") not in repos:
            errors.append(f"edges: unknown endpoint in {edge!r}")
        if edge.get("from") == edge.get("to"):
            errors.append(f"edges: self-loop on {edge.get('from')!r}")
    # Every non-hub repo must be reachable from TheCosmicPattern
    hub_targets = {e["to"] for e in edges if e.get("from") == "TheCosmicPattern"}
    missing_from_hub = sorted(set(repos) - {"TheCosmicPattern"} - hub_targets)
    if missing_from_hub:
        errors.append(f"edges: hub missing links to {missing_from_hub}")
    return errors


def self_test_failing_twins(data: dict) -> None:
    """Prove validate_census rejects corrupted SHAs and dangling edges."""
    bad_sha = json.loads(json.dumps(data))
    bad_sha["repositories"]["hodge"]["main_sha"] = "not-a-sha"
    assert validate_census(bad_sha), "failing twin 1: invalid SHA was accepted"

    bad_edge = json.loads(json.dumps(data))
    bad_edge["edges"].append({"from": "hodge", "to": "nonexistent-repo", "kind": "test"})
    assert validate_census(bad_edge), "failing twin 2: dangling edge was accepted"

    bad_self = json.loads(json.dumps(data))
    bad_self["shared_files"].append({
        "authoritative_repo": "notes",
        "authoritative_path": "a",
        "mirror_repo": "notes",
        "mirror_path": "b",
    })
    assert validate_census(bad_self), "failing twin 3: self-mirror was accepted"


def fetch_main_sha(owner: str, repo: str, token: str | None) -> str:
    url = f"https://api.github.com/repos/{owner}/{repo}/commits/main"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "TheCosmicPattern-census"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))["sha"]


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or refresh TheCosmicPattern/CENSUS.json")
    parser.add_argument("--check", action="store_true", help="Validate CENSUS.json and run failing-twin self-tests")
    parser.add_argument("--refresh", action="store_true", help="Fetch latest main SHAs from GitHub API and write CENSUS.json")
    args = parser.parse_args()

    data = json.loads(CENSUS_PATH.read_text(encoding="utf-8"))
    errors = validate_census(data)
    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1
    self_test_failing_twins(data)

    if args.refresh:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        owner = data["workshop"]
        changed = 0
        for name, meta in data["repositories"].items():
            latest = fetch_main_sha(owner, name, token)
            if latest != meta["main_sha"]:
                print(f"Updated {name}: {meta['main_sha'][:7]} -> {latest[:7]}")
                meta["main_sha"] = latest
                changed += 1
        data["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        assert not validate_census(data)
        CENSUS_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
        print(f"Refreshed CENSUS.json ({changed} repo SHA(s) updated)")
        return 0

    print(
        f"[PASS] CENSUS.json valid: {len(data['repositories'])} repos, "
        f"{len(data['shared_files'])} shared-file pairs, {len(data['edges'])} edges (3/3 failing twins rejected)"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
