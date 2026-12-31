#!/usr/bin/env python3
"""Verify pinned Atlas blob, contiguous interval coverage and issue linkage.
Run from a clone of TheCosmicPattern; no network or third-party dependencies.
This checks bookkeeping, not correctness or completeness of mathematical reading.
"""
import argparse
import hashlib
import pathlib
import re
import subprocess

REV = "d08a9e4a57a326a007c636485cb33e4705def604"
BLOB = "97831784ebfdfacbfea196955bd382a34c424ab8"
UPDATE = "ea80fee5a72098073da1935dc4b484f0482692d7"
UPDATED_BLOB = "d8aed625dfd3c2e4c05019f0c56d96b67b31fe59"
WORD = "77de925eb1ced51b01f72aedb5d28cbe6dcff76d"
WORD_BLOB = "4b536e5cddd4350abe61d89d3b3143b919996d94"
RETURN = "18c6de8434372db7d1dad809d2526d892fef1762"
RETURN_BLOB = "8b297847556d86e5824b694b4aca8576efdeb5f3"
SCOPE = "89b7f75f7166c9f2e7a1a246a4f869ac6e9aa89e"
SCOPE_BLOB = "126e4796ffeaf5a2c1c06dd227490f6c13f34a3b"
DECISIONS = "49fa296cabeb0cc36b9b12bafdc9d6c13c3657c3"
DECISIONS_BLOB = "c1f65a5ab35b032006c78d652c3e33d9f6dca577"
RELATIONS = "d2fef08b65d5756240d460e6dc29fedc790c0573"
RELATIONS_BLOB = "f6b256ba64e6cadb5d6ab4018b82720f7b568a11"
WINDINGS = "44edaa45ecdbc701b37b3c898c935000c9421c5b"
WINDINGS_BLOB = "804f6d39946b4f4752807aab9c90367478207669"
SEVENTHS_BASE = "4466f18544dc4edd877da2644fca4bb53b7a187d"
SEVENTHS_BLOB = "fef16957a150e2d17eda03baca57c307bf9335b0"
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
        issues = list(re.finditer(r"\[#(\d+)\]", line))
        require(issues, f"missing inquiry link at Atlas lines {a}–{b}")
        for issue in issues:
            number = issue[1]
            target = f"(https://github.com/TheCosmicPattern/TheCosmicPattern/issues/{number})"
            require(line.startswith(target, issue.end()),
                    f"wrong destination for inquiry #{number} at Atlas lines {a}–{b}")
        next_line = b+1
        count += 1
    require(next_line-1 == (last or len(source.splitlines())), "not all source lines covered")
    return count, next_line-first

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=pathlib.Path, help="exact original Atlas for offline checking")
    parser.add_argument("--word", type=pathlib.Path, help="exact shared-word Atlas for offline checking")
    parser.add_argument("--scope", type=pathlib.Path, help="exact scope revision for offline checking")
    parser.add_argument("--decisions", type=pathlib.Path, help="exact decision revision for offline checking")
    parser.add_argument("--relations", type=pathlib.Path, help="exact common-answer revision for offline checking")
    parser.add_argument("--windings", type=pathlib.Path, help="exact winding revision for offline checking")
    args = parser.parse_args()
    source = args.source.read_bytes() if args.source else subprocess.check_output(["git","show",REV+":ATLAS.md"],cwd=ROOT)
    ledger = (ROOT/"ATLAS_AUDIT.md").read_text(encoding="utf-8")
    current,marker,historical = ledger.partition("## Original assessment")
    require(marker, "missing original assessment")
    added,marker,previous = current.partition("## Previous assessment")
    require(marker, "missing previous assessment")
    count, lines = check(source,historical)
    print(f"{count} chunks / {lines} lines; exact source hash and issue-anchor structure verified")
    updated = (ROOT/"ATLAS.md").read_bytes().replace(b"\r\n", b"\n")
    if args.word:
        latest = args.word.read_bytes()
        parts = latest.splitlines(keepends=True)
        pinned = b"".join(parts[:593]+parts[595:])
    else:
        latest = subprocess.check_output(["git","show",WORD+":ATLAS.md"],cwd=ROOT)
        pinned = subprocess.check_output(["git","show",UPDATE+":ATLAS.md"],cwd=ROOT)
    count, lines = check(pinned,previous,UPDATE,UPDATED_BLOB,507,655)
    old,new = source.splitlines(keepends=True),pinned.splitlines(keepends=True)
    require(old[:506]==new[:506] and old[610:]==new[655:], "change outside reassessed lines")
    print(f"{count} replacement chunks / {lines} lines; unchanged prefix and suffix verified")
    check(latest,added,WORD,WORD_BLOB,594,595)
    parts = latest.splitlines(keepends=True)
    require(parts[:593]+parts[595:]==new, "change outside shared-word passage")
    print("Shared-word passage verified at 594–595; 922 other lines unchanged")
    # Revisit the changed passages, then run the entire earlier audit intact.
    current_blob = hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
    require(current_blob == "fc10ed940aefaffcd7696eb4353222f8232dadd4", "STALE: reassess the current Atlas")
    require(current_blob in ledger, "missing current Atlas assessment")
    # Keep all earlier byte comparisons intact. Only the Dossiers revision
    # addresses moved. A change of destination path or fragment is substantive.
    previous_atlas = subprocess.check_output(
        ["git", "show", "126ead45f2893ba131409ada4e0e6d2b125d56f6:ATLAS.md"], cwd=ROOT)
    pin = re.compile(rb"(github\.com/TheCosmicPattern/dossiers/(?:blob|tree)/)[0-9a-f]{7,40}\b")
    require(pin.sub(rb"\1", updated) == pin.sub(rb"\1", previous_atlas),
            "unexpected change alongside Dossiers revision addresses")
    updated = previous_atlas
    current_lines = updated.splitlines(keepends=True)
    updated = subprocess.check_output(["git", "show", "c9c564da854efba12b7b2c2bf4163e0b988c6c89:ATLAS.md"], cwd=ROOT)
    nav_lines = updated.splitlines(keepends=True)
    unchanged = [(0, 37, 0, 37), (38, 41, 38, 41), (42, 43, 42, 43), (44, 46, 54, 56), (46, 907, 84, 945), (908, 922, 946, 960), (922, 984, 987, 1049)]
    for i,j,k,l in unchanged:
        require(nav_lines[i:j] == current_lines[k:l], "unexpected change outside reassessed passages")
    for anchor in ("#each-from-all", "#when-a-rule-becomes-a-participant",
                   "#can-the-same-return-move-in-opposite-directions-at-the-same-time"):
        require("ATLAS.md"+anchor in ledger, "missing assessment for "+anchor)
    print("Timed histories, intervention and changes of rule verified against the prior Atlas")
    require(hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
            == "1874986cb20a27cb964dd6718c91841715261d19", "STALE: reassess the current Atlas")
    for reference in ("Precipitated offset differential relations across the seven kernels",
                      "Navigating across charts, chains, and primordial cleaves"):
        require(reference in ledger, "missing navigation assessment in audit: " + reference)
    base_nav = subprocess.check_output(["git", "show", "5162618:ATLAS.md"], cwd=ROOT)
    base_nav_lines = base_nav.splitlines(keepends=True)
    require(nav_lines[:17] == base_nav_lines[:17]
            and nav_lines[28:937] == base_nav_lines[18:927]
            and nav_lines[969:] == base_nav_lines[927:],
            "change outside audited index router, precipitated-offset, and cleave-navigation passages")
    updated = base_nav
    signal_lines = updated.splitlines(keepends=True)
    require(hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
            == "7ed5b5ff2fc24f04f60eda9100417db4098e2c1a", "STALE: reassess the current Atlas")
    require("46004c8/benchmarks/README.md#L72-L77" in ledger, "missing patch experiment in audit")
    updated = b"".join(signal_lines[:859] + signal_lines[861:])
    current_parts = updated.splitlines(keepends=True)
    prior = subprocess.check_output(["git", "show", "1891910:ATLAS.md"], cwd=ROOT)
    prior_parts = prior.splitlines(keepends=True)
    digest = hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
    require(digest == "5d33f37a8aeb1c1b1828c6345463db73d4183320", "STALE: reassess the current Atlas")
    require(current_parts[:802] == prior_parts[:802]
            and current_parts[805:858] == prior_parts[803:856]
            and current_parts[860:] == prior_parts[856:], "change outside the two reviewed comparisons")
    for reference in ("2b176ee/docs/PROOFS_AND_PLAYBOOKS.md#L410-L419",
                      "c4032a4/benchmarks/README.md#L60"):
        require(reference in ledger, "missing comparison source: " + reference)
    updated = prior
    require(hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
            == "1e1da80f0cfc939e1bbde33f41b0337efcb5360a", "STALE: reassess the current Atlas")
    require("https://github.com/TheCosmicPattern/dossiers/pull/6" in ledger,
            "missing attention proof and test reference")
    parts = updated.splitlines(keepends=True)
    updated = b"".join(parts[:852] + parts[856:])
    require(hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
            == "39a0ae6aad67d62a698a429957bcb6de314b82b9",
            "STALE: current Atlas differs from the assessed support-speed example.")
    require("fc21007" in ledger and "can-the-returning-waves-fix-a-moving-reference" in ledger,
            "missing support-speed derivation in the Atlas audit")
    lines = updated.splitlines(keepends=True)
    updated = b"".join(lines[:887] + lines[889:])
    require(hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
            == "9b00f37614e72109682873dc5db13fbd4379efdf", "STALE: current Atlas differs from the audited version; reassess changed passages.")
    prior_grammar = subprocess.check_output(["git","show","aaec9fb1f35b359ef4c9d2937f7f054e29e42244:ATLAS.md"],cwd=ROOT)
    grammar_parts, old_grammar = updated.splitlines(keepends=True), prior_grammar.splitlines(keepends=True)
    require(len(grammar_parts)==len(old_grammar)==930 and grammar_parts[:21]==old_grammar[:21]
            and grammar_parts[22:]==old_grammar[22:] and grammar_parts[21]!=old_grammar[21],
            "change outside reassessed grammar passage at 22")
    require("proof/PROOF.md#classification-of-the-fifteen-expression-grammar" in ledger,
            "missing grammar reassessment")
    updated = prior_grammar
    trace_parts = updated.splitlines(keepends=True)
    require(hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
            == "ce65180bfa43abb2c4a6eb74cbdb15046c2739ce", "wrong prior Atlas revision")
    require(len(trace_parts) == 930, "unexpected trace return length")
    require("blob/0ca6aa2804e37231af3e728f09bffc061ed1b95e/ATLAS.md#L36-L37" in ledger,
            "missing trace return source anchor")
    prior_atlas = subprocess.check_output(["git","show","d15571934f2937de4f58e118c3b4e96bbdb91c3d:ATLAS.md"],cwd=ROOT)
    prior_parts = prior_atlas.splitlines(keepends=True)
    require(trace_parts[:808] == prior_parts[:808] and trace_parts[809:] == prior_parts[809:],
            "change outside reassessed observation paragraph")
    require("ATLAS.md#how-far-does-that-distinction-extend" in ledger, "missing observation reassessment")
    updated = b"".join(prior_parts[:35] + prior_parts[37:])
    print("Joint trace return at 36–37 verified; remaining 928 lines reassessed through their prior revision")
    digest = hashlib.sha1(b"blob " + str(len(updated)).encode() + b"\0" + updated).hexdigest()
    require(digest == SEVENTHS_BLOB, "changed outside the assessed trace return")
    scope = args.scope.read_bytes() if args.scope else subprocess.check_output(
        ["git","show",SCOPE+":ATLAS.md"],cwd=ROOT)
    require(hashlib.sha1(b"blob " + str(len(scope)).encode() + b"\0" + scope).hexdigest()
            == SCOPE_BLOB, "wrong prior scope revision")
    old, new = latest.splitlines(keepends=True), scope.splitlines(keepends=True)
    require(len(old)==924 and len(new)==926, "unexpected return line count")
    require(old[:14]==new[:14] and old[15:23]==new[15:23] and
            old[23:31]==new[25:33] and old[32:92]==new[34:94] and
            old[93:740]==new[95:742] and old[741:]==new[743:],
            "change outside assessed return passages")
    for interval in ("L15-L15", "L24-L25", "L34-L34", "L743-L743"):
        require("blob/"+RETURN+"/ATLAS.md#"+interval in ledger,
                "missing return source anchor: "+interval)
    require("blob/"+SCOPE+"/ATLAS.md#L95-L95" in ledger,
            "missing reassessed scope passage")
    print("Return passages 15, 24–25, 34, 95 and 743 verified; 920 original lines unchanged")
    decisions = args.decisions.read_bytes() if args.decisions else subprocess.check_output(
        ["git","show",DECISIONS+":ATLAS.md"],cwd=ROOT)
    require(hashlib.sha1(b"blob " + str(len(decisions)).encode() + b"\0" + decisions).hexdigest()
            == DECISIONS_BLOB, "wrong prior decision revision")
    old, new = new, decisions.splitlines(keepends=True)
    require(old[:4] == new[:4] and old[13:48] == new[13:48] and
            old[73:923] == new[75:925] and old[924:] == new[926:],
            "change outside assessed decision passages")
    for interval in ("L5-L13", "L49-L75", "L926-L926"):
        require("blob/"+DECISIONS+"/ATLAS.md#"+interval in ledger,
                "missing decision source anchor: "+interval)
    print("Decision passages verified against the previous revision")
    relations = args.relations.read_bytes() if args.relations else subprocess.check_output(
        ["git","show",RELATIONS+":ATLAS.md"],cwd=ROOT)
    require(hashlib.sha1(b"blob " + str(len(relations)).encode() + b"\0" + relations).hexdigest()
            == RELATIONS_BLOB, "wrong prior common-answer revision")
    old, new = new, relations.splitlines(keepends=True)
    require(len(old)==len(new) and old[:31]==new[:31] and old[32:]==new[32:],
            "change outside reassessed common-answer passage")
    require("blob/"+RELATIONS+"/ATLAS.md#L32-L32" in ledger, "missing common-answer source anchor")
    print("Common-answer passage 32 verified; every other line unchanged")
    windings = args.windings.read_bytes() if args.windings else subprocess.check_output(
        ["git","show",SEVENTHS_BASE+":ATLAS.md"],cwd=ROOT)
    require(hashlib.sha1(b"blob " + str(len(windings)).encode() + b"\0" + windings).hexdigest()
            == WINDINGS_BLOB, "wrong prior winding revision")
    old, new = new, windings.splitlines(keepends=True)
    require(len(old)==len(new)==928 and old[:925]==new[:925] and old[926:]==new[926:]
            and old[925]!=new[925], "expected the winding comparison at 926 alone")
    require("blob/"+WINDINGS+"/ATLAS.md#L926-L926" in ledger, "missing winding source anchor")
    print("Winding comparison at 926 verified against the prior Atlas")
    old, new = new, updated.splitlines(keepends=True)
    require(len(old)==len(new) and old[:735]==new[:735] and old[736:]==new[736:]
            and old[735]!=new[735], "expected only the seventh comparison at 736")
    require("blob/"+SEVENTHS_BASE+"/ATLAS.md#L736-L736" in ledger, "missing seventh source anchor")
    print("Sevenths at 736 verified against the previous Atlas")
