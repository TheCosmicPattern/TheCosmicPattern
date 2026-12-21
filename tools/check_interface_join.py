#!/usr/bin/env python3
"""Exact finite checks for shared-interface compression. No dependencies."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import prod
from fractions import Fraction


def check_ports():
    records = [{(e*f,Fraction(e,s),s*f) for e,f in product(range(-2,3),repeat=2)}
               for s in (1,2,3)]
    for n in range(1,4):
        exact, relaxed = counts([[len(a) for a in records]]*n,(1,0,1))
        allowed = set().union(*(product(a,repeat=n) for a in records))
        same_parity = set(product(records[0]|records[2],repeat=n)) | set(product(records[1],repeat=n))
        extra = same_parity-allowed
        if not (allowed<=same_parity and relaxed-exact==(2**n-2)*25**n
                and len(allowed)==3*25**n-9**n-1 and len(extra)==49**n-2*25**n+1):
            raise AssertionError((n,exact,relaxed,len(allowed),len(extra)))
        if n==2 and ((1,1,1),(1,Fraction(1,3),3)) not in extra:
            raise AssertionError("incompatible odd scales")

def counts(rows, code):
    k, n = len(rows), len(code)
    exact = sum(prod(a[x] for a in rows) for x in range(n))
    relaxed = sum(prod(sum(a[x] for x in range(n) if code[x]==y)
                       for a in rows) for y in set(code))
    mixed = sum(prod(rows[i][x] for i,x in enumerate(xs))
                for xs in product(range(n), repeat=k)
                if len({code[x] for x in xs})==1 and len(set(xs))>1)
    active = [y for y in set(code) if all(any(a[x] for x in range(n) if code[x]==y) for a in rows)]
    equal_criterion = k==1 or all(len({x for a in rows for x in range(n)
                               if code[x]==y and a[x]})==1 for y in active)
    if relaxed-exact != mixed or (relaxed==exact) != equal_criterion:
        raise AssertionError((rows,code,exact,relaxed,mixed))
    return exact,relaxed

def check_common_words(starts):
    # Hold the actual operation and the relative word, allowing the
    # background to vary. Reconstruct the upper report, not just its count.
    conflicts = [set() for _ in range(4)]
    ties = Counter()
    for (d, word), cases in starts.items():
        tens = d // 10 % 10
        if (word[1] - 7 - tens) % 10 > 2:
            raise AssertionError((d, word, "tens outside borrow range"))
        if len(cases) == 1:
            continue
        if len(cases) != 2:
            raise AssertionError((d, word, cases))
        (c, low, r), (e, other, s) = cases
        ties[c, e, r, s] += 1
        for j in range(4):
            x, y = sorted((low // 10**j % 10, other // 10**j % 10))
            conflicts[j].add((x, y))
    if len(starts) != 959 or ties != {
        (7, 8, (6, 5), (5, 4)): 10,
        (3, 5, (0, 9), (9, 7)): 4,
        (5, 9, (8, 7), (4, 2)): 2,
    }:
        raise AssertionError(ties)
    if starts.get((449, (8, 2, 5, 8))) != [(7, 5295, (6, 5)), (8, 6306, (5, 4))]:
        raise AssertionError("missing 8528 comparison")
    expected = [
        {(0,4),(1,3),(2,3),(3,7),(5,6),(5,7)},
        {(0,9),(1,3),(1,7),(5,7)},
        {(0,8),(1,7),(2,3),(5,6)},
        {(0,8),(0,9),(1,7),(2,3),(5,6)},
    ]
    if conflicts != expected:
        raise AssertionError(conflicts)
    for j, edges in enumerate(conflicts):
        ones = {3,4,5} if j == 0 else {3,6,7,8,9}
        if any((x in ones) == (y in ones) for x,y in edges):
            raise AssertionError((edges, ones))
    for higher in conflicts[1:]:
        if not {(1,3), (1,7), (3,7)} <= conflicts[0] | higher:
            raise AssertionError("missing obstruction across places")
    pooled = set.union(*conflicts)
    if any(all(code[x] != code[y] for x,y in pooled) for code in product(range(2), repeat=10)):
        raise AssertionError("unexpected common bit")
    code = (0,0,0,1,1,0,1,2,1,1)
    if any(code[x] == code[y] for x,y in pooled):
        raise AssertionError("common three-symbol code failed")


def check_lower_rises(samples):
    # Key counts by number of distinct reports, exact conflicts by place
    # (units first), then a common mark for each actual digit 0 through 9.
    expected = {
        (None, 8): ({1: 8929, 2: 352},
                    '04 08 09 13 14 18 19 23 35 37 46 47 56 57 68',
                    '08 09 13 14 17 18 19 24 34 47 57 67', '0001201321'),
        (0, 8): ({1: 964, 2: 13}, '09 13 23 56 57', '09 13 57', '0001001111'),
        (1, None): ({1: 8363, 2: 280, 3: 1},
                    '04 06 08 09 13 16 19 23 34 37 39 49 56 57 67',
                    '06 08 09 13 16 17 19 39 49 57', '0001201223'),
        (1, 0): ({1: 916, 2: 16}, '04 23 37 56', '09 17', '0010101101'),
    }
    for readings, (counts, units, tens, code) in expected.items():
        groups = samples[readings]
        original = (449, (8, 2, 5, 8))
        if groups.get(original) != (samples[1, 8][original] if None in readings else None):
            raise AssertionError((readings, "unexpected starts at 449"))
        sizes = Counter(len({r for _, _, r in cases}) for cases in groups.values())
        if sizes != counts:
            raise AssertionError((readings, sizes))
        edges = [set() for _ in range(4)]
        for cases in groups.values():
            for (_, x, r), (_, y, s) in combinations(cases, 2):
                if r == s:
                    continue
                for j in range(4):
                    a, b = sorted((x // 10**j % 10, y // 10**j % 10))
                    edges[j].add(f'{a}{b}')
                    if code[a] == code[b]:
                        raise AssertionError((readings, j, a, b, cases))
        if edges[:2] != [set(units.split()), set(tens.split())]:
            raise AssertionError((readings, edges))
        # Even for just units and tens, one fewer mark must fail.
        pairs = [tuple(map(int, pair)) for pair in edges[0] | edges[1]]
        for smaller in product(range(len(set(code)) - 1), repeat=10):
            if all(smaller[x] != smaller[y] for x, y in pairs):
                raise AssertionError((readings, smaller))

    key = (74, (8, 8, 5, 5))
    if samples[1, None].get(key) != [
        (1, 6699, (2, 1)), (3, 8811, (0, 9)), (5, 33, (9, 7))
    ] or key in samples[1, 0]:
        raise AssertionError("unread second rise confused with zero at 74")
    print("Shared marks: four with either rise unread, two with either replaced by zero")


def check_deficits():
    # Twelve copies of the constant digit above four low places. The
    # tenth upper position is already in the resulting constant tail.
    rows = defaultdict(list)
    samples = defaultdict(lambda: defaultdict(list))
    starts = samples[1, 8]
    for c in range(10):
        for word in product((2,5,8), repeat=4):
            low = sum((v+c)%10 * 10**j for j,v in enumerate(word))
            total = low + 10000*(111111111111*c + 12345679)
            for d in range(1112):
                digits = str(total-d).zfill(16)[-16:][::-1]
                w = [ord(v)-ord(digits[-1]) for v in digits]
                a, b = -sum(w[1:]) % 10, -sum(w[2:]) % 10
                if a != 1 and b != 8:
                    continue
                if sum((i+1)*v for i,v in enumerate(w))%10 == 6:
                    report = (-sum(w[4:])%10, -sum(w[5:])%10)
                    case = (c, low, report)
                    if a == 1:
                        samples[1, None][d, word].append(case)
                    if b == 8:
                        samples[None, 8][d, word].append(case)
                    if (a, b) in ((1, 8), (0, 8), (1, 0)):
                        samples[a, b][d, word].append(case)
                    if (a, b) == (1, 8):
                        rows[report].append((d, word[1]))

    check_lower_rises(samples)
    check_common_words(starts)
    # Reassign the two actual blocks at 449. Every frequency and the
    # background/upper-rise table survive, but the digit placements change.
    key = (449, (8, 2, 5, 8))
    (c, x, r), (e, y, s) = starts[key]
    altered = dict(starts)
    altered[key] = [(c, y, r), (e, x, s)]
    try:
        check_common_words(altered)
    except AssertionError as exc:
        if str(exc) != "missing 8528 comparison":
            raise
    else:
        raise AssertionError("accepted exchanged blocks at 449")
    print("Exchanged blocks at 449 rejected with counts unchanged")
    def check_cover(reports, expected, minimum):
        sets = [{d for d,t in rows[r]} for r in reports]
        shared = set.intersection(*sets)
        outside = set.union(*sets)-shared
        if shared != expected:
            raise AssertionError((reports,shared))
        for n in range(len(sets)+1):
            for choice in combinations(range(len(sets)),n):
                if any(all(d in sets[i] for i in choice) for d in outside):
                    continue
                if len(shared)+n != minimum:
                    raise AssertionError((reports,choice))
                marks = {d: next(i for i in choice if d not in sets[i]) for d in outside}
                marks.update({d:-d-1 for d in shared})
                bins = [Counter(marks[d] for d,t in rows[r]) for r in reports]
                exact = [Counter(d for d,t in rows[r]) for r in reports]
                if sum(prod(b[k] for b in bins) for k in set(marks.values())) != sum(
                        prod(b[d] for b in exact) for d in shared):
                    raise AssertionError("a false assignment survived")
                return
        raise AssertionError("missing cover")

    three = ((3,2),(5,4),(7,6))
    check_cover(three,{149,479,509},6)
    check_cover(((2,1),(7,6),(8,7),(9,8)),set(),4)
    for d,missing in ((82,1),(146,2),(277,0)):
        if [i for i,r in enumerate(three) if all(a!=d for a,t in rows[r])] != [missing]:
            raise AssertionError((d,missing))
    observed = [Counter(t for _,t in rows[r]) for r in three]
    table = [[c[t] for c in observed] for t in (2,5,8)]
    if table != [[36,24,36],[36,24,36],[35,30,36]]:
        raise AssertionError(table)
    joined = Counter()
    for triple in product(*(rows[r] for r in three)):
        ds,ts = zip(*triple)
        joined[len(set(ds))==1,len(set(ts))==1] += 1
    if joined != {(True,True):6,(False,True):100002,(False,False):801360}:
        raise AssertionError(joined)

    support = defaultdict(set)
    for report, occurrences in rows.items():
        for d,_ in occurrences:
            support[d].add(report)
    if len(rows)!=13 or len(support)!=499:
        raise AssertionError("unexpected report or deficit population")
    for k,private,shared in ((2,243,13),(3,104,38)):
        packs = {frozenset(s) for s in support.values() if len(s)==k-1}
        separate = {d for d,s in support.items() if len(s)>=k}
        if (len(separate),len(packs)) != (private,shared):
            raise AssertionError("wrong allocation of marks")
        codes = {d:d if d in separate else next(p for p in packs if s<=p)
                 for d,s in support.items()}
        actual = {r:{codes[d] for d,t in a} for r,a in rows.items()}
        for selection in combinations(rows,k):
            common = set.intersection(*(actual[r] for r in selection))
            if common != {d for d,s in support.items() if s.issuperset(selection)}:
                raise AssertionError((selection,common))
    # Build forbidden mergers directly from different occurrences in the reports.
    cross, repeated = set(), set()
    for r,a in rows.items():
        for s,b in rows.items():
            target = repeated if r==s else cross
            target.update((d,e) for d,_ in a for e,_ in b if d<e)
    all_mergers = set(combinations(sorted(support),2))
    if cross | repeated != all_mergers or len(repeated-cross)!=3215:
        raise AssertionError("incorrect exclusions when reports repeat")
    if all_mergers-cross != {(a,b) for a,b in all_mergers if len(support[a]|support[b])==1}:
        raise AssertionError("misplaced singleton support")


def main():
    check_ports()
    check_deficits()
    checked = 0
    for k in (2,3):
        for rows in product(list(product(range(3), repeat=3)), repeat=k):
            for code in ((0,0,0),(0,0,1),(0,1,0),(0,1,1),(0,1,2)):
                counts(rows,code); checked+=1
    for m in range(2,11):
        for n in range(1,4):
            tuples=list(product(range(m),repeat=n))
            actual=counts_fast([1]*len(tuples),[m]*len(tuples),[sum(t)%m for t in tuples])
            if actual!=(m**(n+1),m**(2*n)):
                raise AssertionError((m,n,actual))
    # Surplus can be invisible to a target that depends only on the code.
    if counts(((1,1),(1,1)),(0,0))!=(2,4):
        raise AssertionError("positive-surplus twin")
    if counts(((1,0),(0,1)),(0,1))!=(0,0):
        raise AssertionError("inactive fibre twin")
    if counts(((1,0),(0,1)),(0,0))!=(0,1):
        raise AssertionError("false compatibility twin")
    print(f"{checked} multiplicity comparisons, 27 radix-width cases, 3 adversarial twins")
    print("Shared deficits verified across 901368 triples, 6 exact, 100002 false tens matches")
    print("Minimum marks verified for distinct patterns, 256 at two and 142 at three")
    print("959 deficit and word combinations, 16 ties, all 1024 common bits excluded")


def counts_fast(a,b,code):
    exact=sum(x*y for x,y in zip(a,b))
    relaxed=sum(sum(x for x,c in zip(a,code) if c==y)*sum(x for x,c in zip(b,code) if c==y) for y in set(code))
    return exact,relaxed

if __name__=="__main__":
    main()
