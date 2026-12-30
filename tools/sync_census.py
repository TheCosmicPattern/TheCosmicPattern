#!/usr/bin/env python3
"""Validate or refresh TheCosmicPattern/CENSUS.json (stdlib only, refuses -O)."""
from __future__ import annotations

import argparse
import ast
import json
import os
import re
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

if not __debug__:
    raise SystemExit("sync_census.py: refusing to run under python -O")

ROOT = Path(__file__).resolve().parent.parent
CENSUS_PATH = ROOT / "CENSUS.json"
HEX40 = re.compile(r"^[0-9a-f]{40}$")

# State each obligation once. The catalogue and both checkout paths follow.
# Notes builds the letters. A brief can agree byte for byte while its next
# editor is still undecided. Comparison alone never authorizes a transfer.
def shared_files():
    def pair(source, target, filename, **policy):
        a, ap = source.split("/", 1)
        b, bp = target.split("/", 1)
        return dict(authoritative_repo=a, authoritative_path=ap+"/"+filename,
                    mirror_repo=b, mirror_path=bp+"/"+filename, **policy)

    for letter, brief in (
        ("E2_Bose_Fermi_QEC_Letter.tex", "E2_BOSE_FERMI_LETTER_BRIEF.md"),
        ("E3_Cographic_Holonomy_SLAM_Letter.tex", "E3_SLAM_HOLONOMY_BRIEF.md"),
    ):
        yield pair("notes/tex", "dossiers/shipping_pack", letter)
        yield pair("notes/notes", "dossiers/shipping_pack", brief, comparison_only=True)
    for program in ("boson_fermion_stabilizer_and_symplectic_pauli.py",
                    "nonabelian_gauge_holonomy_and_cographic_faults.py",
                    "coalescing_nodes_divided_differences.py"):
        yield pair("dossiers/demonstrators", "notes/verify", program)
    for prefix in ("", "test_"):
        yield pair("dossiers/shipping_pack", "notes/notes", prefix+"nordic_rectangular_bbp_shrink.m")
    yield pair("collatz/shipping_pack", "notes/tex", "D2_Carrier_Bias_Order_Note.tex")
    yield pair("collatz/explore/verification", "notes/verify", "verify_two_sided_ladder.py")


def dependencies(pairs):
    # A consumer depends on its supplier. Reversing both paths still
    # passes byte comparison and reverses the next correction.
    return {(p["mirror_repo"], p["authoritative_repo"]) for p in pairs if not p.get("comparison_only")}


def validate_census(data: dict) -> list[str]:
    if (not isinstance(data, dict) or type(data.get("schema_version")) is not int
            or data["schema_version"] != 1 or data.get("workshop") != "TheCosmicPattern"):
        return ["expected TheCosmicPattern catalogue version 1"]
    repos, edges = data.get("repositories"), data.get("edges")
    if not isinstance(repos, dict) or not isinstance(edges, list) or not edges:
        return ["missing repositories or edges"]
    errors = []
    # The offline directory independently names the participants. Check
    # its two declarations here. Atlas also runs them and tests the paths.
    html = (ROOT / "docs/index.html").read_text(encoding="utf-8")
    cards = html.partition("const REPOS =")[2].partition("let activeRepoFilter")[0]
    names = re.findall(r"""^\s*(?:\{\s*name\s*:|frontier\s*\()\s*['"]([^'"]+)['"]""", cards, re.M)
    if not names or sorted(names) != sorted(repos):
        errors.append("workshop and inventory name different repositories")
    for name, meta in repos.items():
        if not isinstance(meta, dict) or not meta.get("role") or not meta.get("primary_entry"):
            errors.append(f"{name}: role and primary_entry are required")
        elif not isinstance(meta.get("main_sha"), str) or not HEX40.fullmatch(meta["main_sha"]):
            errors.append(f"{name}: invalid main_sha")
    expected = list(shared_files())
    actual = data.get("shared_files")
    if not isinstance(actual, list):
        return errors + ["shared_files must list the reviewed pairs"]
    errors.extend(check_uses(actual, expected, "supply policy"))
    seen = set()
    for edge in edges:
        if not isinstance(edge, dict) or not all(isinstance(edge.get(k), str) for k in ("from", "to", "kind")):
            return errors + ["invalid dependency"]
        a, b, kind = edge["from"], edge["to"], edge["kind"]
        if a not in repos or b not in repos or a == b or (a,b,kind) in seen:
            errors.append(f"unknown, repeated or self dependency: {edge!r}")
        seen.add((a,b,kind))
    if {b for a,b,_ in seen if a == data["workshop"]} != repos.keys() - {data["workshop"]}:
        errors.append("incomplete workshop routes")
    if {(a,b) for a,b,k in seen if k == "shared-evidence"} != dependencies(expected):
        errors.append("shared-evidence edges must run from consumer to supplier")
    return errors


def self_test_failing_twins(data: dict) -> None:
    pairs = data["shared_files"]
    assert not validate_census(dict(data, shared_files=pairs[::-1]))
    assert validate_census(dict(data, repositories={**data["repositories"], "other": data["repositories"]["notes"]}))
    for i, p in enumerate(pairs):
        before, after = pairs[:i], pairs[i+1:]
        reverse = dict(p, authoritative_repo=p["mirror_repo"], authoritative_path=p["mirror_path"],
                       mirror_repo=p["authoritative_repo"], mirror_path=p["authoritative_path"])
        for change in ([], [p,p], [pairs[i-1]], [reverse], [dict(p, mirror_path=p["authoritative_path"])],
                       [dict(p, mirror_repo=p["authoritative_repo"])], [dict(p, comparison_only=not p.get("comparison_only"))]):
            assert validate_census(dict(data, shared_files=before+change+after)), (p, change)
    bad_edge = {"kind":"test", "from":"hodge", "to":"absent"}
    assert validate_census(dict(data, edges=data["edges"] + [bad_edge]))
    bad = dict(data["repositories"]["hodge"], main_sha="bad")
    assert validate_census(dict(data, repositories=dict(data["repositories"], hodge=bad)))


def receiving_pairs(root):
    """Read the other end without importing or executing a peer's code."""
    notes = root / "notes"
    source = (notes / "tools/sync_shared_files.py").read_text(encoding="utf-8")
    (imports,) = [ast.literal_eval(s.value) for s in ast.parse(source).body
                  if isinstance(s, ast.Assign) and any(isinstance(t, ast.Name)
                      and t.id == "UPSTREAM_FILES" for t in s.targets)]
    for repo, path, local in imports:
        yield dict(authoritative_repo=repo, authoritative_path=path,
                   mirror_repo="notes", mirror_path=local)

    # The two routes have different meanings. The TeX source must build
    # here. A brief is linked here but can only be compared. B3's linked
    # proof and the pointer in the shipping pack deliberately differ.
    build = (notes / "Makefile").read_text(encoding="utf-8")
    guide = (notes / "README.md").read_text(encoding="utf-8")
    letters = set(re.findall(r"\btex/[\w.-]+_Letter\.tex\b", build))
    briefs = set(re.findall(r"\]\((notes/[\w.-]+_BRIEF\.md)\)", guide))
    for local in sorted(letters | briefs):
        pair = dict(authoritative_repo="notes", authoritative_path=local,
                    mirror_repo="dossiers", mirror_path="shipping_pack/"+Path(local).name)
        if local in briefs:
            pair["comparison_only"] = True
        yield pair


def check_uses(pairs, expected, source="Notes"):
    # Consume each occurrence once. A second copy of a letter can replace a
    # solver without changing either the count or the repository graph.
    errors, remaining = [], list(expected)
    for p in pairs:
        if p in remaining and ("comparison_only" not in p or p["comparison_only"] is True):
            remaining.remove(p)
        else:
            errors.append(f"Unexpected or repeated pair against {source}: {p!r}")
    return errors + [f"Missing pair required by {source}: {p!r}" for p in remaining]


def compare(pairs, root):
    """Compare the same checkouts used for independent execution."""
    uses = list(receiving_pairs(root))
    errors = check_uses(pairs, uses)
    if not errors:
        # Lose the same row from the rule and the file it generates.
        # The independent use must still demand it.
        for i, p in enumerate(uses):
            assert check_uses(uses[:i] + uses[i+1:], uses), p
    for p in pairs:
        a, b = (Path(p[side+"_repo"])/p[side+"_path"] for side in ("authoritative","mirror"))
        label = f"{a} {'↔' if p.get('comparison_only') else '→'} {b}"
        if any(not (root/path).is_file() or (root/path).resolve() != root.resolve()/path for path in (a,b)):
            errors.append(f"Missing or redirected: {label}")
        elif (root/a).read_bytes() != (root/b).read_bytes():
            errors.append(f"Different: {label}")
        else:
            print(f"Matched {label}")
    return errors


def fetch_main_sha(owner: str, repo: str, token: str | None) -> str:
    url = f"https://api.github.com/repos/{owner}/{repo}/commits/main"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "TheCosmicPattern-census"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))["sha"]


def load_census(derive=False):
    def unique(items):
        if len(dict(items)) != len(items):
            raise ValueError("repeated JSON field")
        return dict(items)
    data = json.loads(CENSUS_PATH.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if derive:
        data["shared_files"] = list(shared_files())
        edges = data["edges"]
        # Keep the other dependencies, including independent mathematical
        # uses of the same two repositories.
        first = next((i for i,e in enumerate(edges) if e["kind"]=="shared-evidence"), len(edges))
        edges = [e for e in edges if e["kind"]!="shared-evidence"]
        edges[first:first] = [{"from":a, "to":b, "kind":"shared-evidence"}
                              for a,b in sorted(dependencies(data["shared_files"]))]
        data["edges"] = edges
    errors = validate_census(data)
    if errors:
        raise SystemExit("\n".join(errors))
    return data


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate or refresh TheCosmicPattern/CENSUS.json")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Validate the inventory and test wrong assignments")
    mode.add_argument("--refresh", action="store_true", help="Refresh main revisions from GitHub")
    mode.add_argument("--derive", action="store_true", help="Regenerate file pairs and shared dependencies, retaining all pins")
    mode.add_argument("--compare", type=Path, help="Directory containing notes, dossiers and collatz checkouts")
    args = parser.parse_args()

    data = load_census(args.derive)
    self_test_failing_twins(data)
    if args.compare:
        errors = compare(data["shared_files"], args.compare)
        if errors:
            raise SystemExit("\n".join(errors))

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
        print(f"Refreshed CENSUS.json ({changed} repo SHA(s) updated)")
    if args.derive or args.refresh:
        CENSUS_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")

    print(
        f"[PASS] CENSUS.json valid: {len(data['repositories'])} repos, "
        f"{len(data['shared_files'])} shared-file pairs, {len(data['edges'])} edges. "
        "Reordering accepted. Missing, duplicate, reversed and redirected files rejected."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
