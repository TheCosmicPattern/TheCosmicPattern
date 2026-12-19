#!/usr/bin/env python3
"""Verify pinned Atlas blob, contiguous interval coverage and issue linkage.
Run from a clone of TheCosmicPattern; no network or third-party dependencies.
This checks bookkeeping, not correctness or completeness of mathematical reading.
"""
import hashlib
import pathlib
import re
import subprocess
import sys

REV = "d08a9e4a57a326a007c636485cb33e4705def604"
BLOB = "97831784ebfdfacbfea196955bd382a34c424ab8"
UPDATE = "ea80fee5a72098073da1935dc4b484f0482692d7"
UPDATED_BLOB = "d8aed625dfd3c2e4c05019f0c56d96b67b31fe59"
ROOT = pathlib.Path(__file__).resolve().parents[1]
def require(ok, message):
    if not ok:
        raise SystemExit(message)
def check(source, ledger, revision=REV, blob=BLOB, first=1, last=None):
    digest = hashlib.sha1(b"blob " + str(len(source)).encode() + b"\0" + source).hexdigest()
    require(digest == blob, "wrong source revision/blob")
    next_line = first
    count = 0
    for line in ledger.splitlines():
        if not line.startswith("| [") or "/ATLAS.md#L" not in line:
            continue
        m = re.match(r"\| \[(\d+)–(\d+)\]\(https://github\.com/TheCosmicPattern/TheCosmicPattern/blob/"+ revision + r"/ATLAS\.md#L(\d+)-L(\d+)\) \|", line)
        require(m is not None, "bad source anchor: " + line[:100])
        a,b,c,d = map(int,m.groups())
        require((a,b)==(c,d) and a==next_line and b>=a, "gap, overlap, or mismatched range")
        matches = re.findall(r"\[#(\d+)\]\(https://github\.com/TheCosmicPattern/TheCosmicPattern/issues/(\d+)\)",line)
        require(matches and all(a == b for a,b in matches), "missing or mismatched inquiry link")
        next_line = b+1
        count += 1
    require(next_line-1 == (last or len(source.splitlines())), "not all source lines covered")
    return count, next_line-first

if __name__ == "__main__":
    # --source can supply the exact pinned source for an offline audit.
    source = pathlib.Path(sys.argv[2]).read_bytes() if len(sys.argv)==3 and sys.argv[1]=="--source" else subprocess.check_output(["git","show",REV+":ATLAS.md"],cwd=ROOT)
    current,marker,historical = (ROOT/"ATLAS_AUDIT.md").read_text(encoding="utf-8").partition("## Original assessment")
    require(marker, "missing original assessment")
    count, lines = check(source,historical)
    print(f"{count} chunks / {lines} lines; exact source hash and issue-anchor structure verified")
    updated = (ROOT/"ATLAS.md").read_bytes().replace(b"\r\n", b"\n")
    if len(sys.argv)==3 and sys.argv[1]=="--source":
        pinned = updated
    else:
        pinned = subprocess.check_output(["git","show",UPDATE+":ATLAS.md"],cwd=ROOT)
    count, lines = check(pinned,current,UPDATE,UPDATED_BLOB,507,655)
    old,new = source.splitlines(keepends=True),pinned.splitlines(keepends=True)
    require(old[:506]==new[:506] and old[610:]==new[655:], "change outside reassessed lines")
    print(f"{count} replacement chunks / {lines} lines; unchanged prefix and suffix verified")
    if updated!=pinned:
        print("STALE: current Atlas differs from the audited version; assess the changed passages and dependent claims.")
