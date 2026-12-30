"""Independent finite games for RESEARCH.md, 'Can one schedule serve both?'.

Run python3 -I tools/check_joint_readings.py. No imports from other verifiers.
A column is a label one may read. A row is an attainable complete record.
"""
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from collections import Counter, deque


def require(condition, case):
    if not condition:
        raise AssertionError(case)


def subsets(items):
    for size in range(len(items) + 1):
        yield from combinations(items, size)


def replies(family, position):
    groups = {}
    for row in family:
        groups.setdefault(row[position], []).append(row)
    return tuple(map(tuple, groups.values()))


def costs(rows):
    """Solve both games from actual answers, without cut or rank tests."""
    rows = tuple(rows)
    places = tuple(range(len(rows[0])))
    require(len(set(rows)) == len(rows), "full records collide")
    fixed = next(len(s) for s in subsets(places)
                 if len({tuple(row[i] for i in s) for row in rows}) == len(rows))

    @lru_cache(None)
    def play(family):
        if len(family) == 1:
            return 0
        return 1 + min(max(play(group) for group in split)
                       for split in (replies(family, i) for i in places)
                       if len(split) > 1)

    return fixed, play(rows)


def connected(edges, start=0):
    reached = {start}
    while True:
        before = len(reached)
        for u, v in edges:
            if u in reached or v in reached:
                reached.update((u, v))
        if len(reached) == before:
            return reached


def certificate(vertices, edges):
    """Return a minimum set of visit indices and a subset proving the lower bound.

    Unit cost, truthful paired replies, finite connected loopless graph.
    Edge indices distinguish even two visits to different parallel edges.
    """
    vertices, edges = set(vertices), tuple(edges)
    if not vertices or any(u == v or {u,v} - vertices for u,v in edges):
        raise ValueError("use nonempty vertices and loopless edges on those vertices")
    labels = set(range(len(edges)))

    def rank(selected):
        parent = {v:v for v in vertices}
        def root(a):
            while a != parent[a]:
                parent[a] = parent[parent[a]]
                a = parent[a]
            return a
        result = 0
        for j in selected:
            x,y = map(root, edges[j])
            if x != y:
                parent[x] = y
                result += 1
        return result

    target = len(vertices)-1
    if rank(labels) != target:
        raise ValueError("disconnected graph")
    hidden = set()
    while True:
        # Intersect the graphic and dual graphic matroids. A shortest
        # alternating path can increase the forest even when no single
        # deletion keeps both conditions. Never apply just its first swap.
        exposed = labels-hidden
        queue = deque(x for x in exposed if rank(hidden | {x}) > len(hidden))
        parent = dict.fromkeys(queue)
        while queue:
            x = queue.popleft()
            if x in exposed and rank(exposed-{x}) == target:
                path = set()
                while x is not None:
                    path.add(x)
                    x = parent[x]
                hidden ^= path
                break
            if x in hidden:
                next_edges = (y for y in exposed if rank((hidden-{x}) | {y}) == len(hidden))
            else:
                next_edges = (y for y in hidden if rank((exposed-{x}) | {y}) == target)
            for y in next_edges:
                if y not in parent:
                    parent[y] = x
                    queue.append(y)
        else:
            witness = labels - parent.keys()
            require(rank(hidden)==len(hidden) and rank(exposed)==target, "bad schedule")
            require(len(exposed)==target+len(witness)-2*rank(witness), "bad lower bound")
            return exposed, witness


def tree_flows(n, edges, root=0):
    """Orient each edge as supplied. Compute its signed flow by cutting the tree."""
    for tree in combinations(range(len(edges)), n-1):
        if len(connected([edges[j] for j in tree],root)) != n:
            continue
        values = [0]*len(edges)
        for j in tree:
            side = connected([edges[i] for i in tree if i!=j],edges[j][0])
            values[j] = len(side) - n*(root in side)
        yield tuple(values)


def height_rows(n, edges):
    for tail in product((0,1),repeat=n-1):
        h = (0,)+tail
        yield tuple(h[v]-h[u] for u,v in edges)


def supports(rows):
    return {frozenset(i for i,(a,b) in enumerate(zip(x,y)) if a!=b)
            for x,y in combinations(rows,2)}


def cheapest(places, differences, distance):
    """Find every minimum allocation. A repeated visit has its own fault slot."""
    require(frozenset() not in differences, "a full report is insufficient")
    minimal = [s for s in differences if not any(t<s for t in differences)]
    # A superset cannot cost less than a subset. Enumerate by increasing
    # total so ties keep their actual placements, including repeats.
    for total in range(places*distance+1):
        found = set()
        for choice in combinations_with_replacement(range(places),total):
            w = tuple(choice.count(i) for i in range(places))
            if max(w)<=distance and all(sum(w[j] for j in s)>=distance for s in minimal):
                found.add(w)
        if found:
            return found
    raise AssertionError("missing schedule")


def compare_distances(places, differences, expected):
    for limit,(total,number) in enumerate(expected,1):
        schedules = cheapest(places,differences,limit)
        require(len(schedules)==number and all(sum(w)==total for w in schedules),
                (limit,len(schedules),expected))
        if limit==2 and places==10:
            require(Counter(w.count(0) for w in schedules)=={2:15,3:30},"same cost, different omissions")


def graph_games():
    complete = tuple(combinations(range(4), 2))
    counts = Counter()
    for edges in subsets(complete):
        flows = tuple(tree_flows(4,edges))
        if not flows:
            continue
        routes = [set(e for e,v in zip(edges,row) if v) for row in flows]
        heights = tuple(height_rows(4,edges))
        paired = [tuple(zip(h,f)) for h,f in product(heights,flows)]
        # Independent structural prediction. A forest extends to a tree.
        valid = [s for s in subsets(edges) if len(connected(s)) == 4
                 and any(set(edges).difference(s) <= set(t) for t in routes)]
        optimum = min(map(len, valid))
        counts[optimum] += 1
        for records, expected in ((flows, len(edges)-3), (heights, 3), (paired, optimum)):
            require(costs(records) == (expected, expected), (edges, expected))
        if edges == complete:
            require(len(routes) == 16 and len(valid) == 12 + 15 + 6 + 1, valid)
            require(all(sorted(sum(v in e for e in s) for v in range(4)) == [1,1,2,2]
                        for s in valid if len(s) == 3), "a nonpath succeeded")
    require(counts == {3: 38}, counts)
    print("38 connected labelled four-vertex graphs, three targets each, 12 optimal K4 paths")


def dense_core():
    # Compare every small graph against literal schedules. Edges in this
    # comparison are distinct pairs. The optimizer also allows parallel edges.
    def compare(vertices, edges):
        visits, witness = certificate(vertices, edges)
        subset = {edges[i] for i in visits}
        options = [set(s) for s in subsets(edges) if len(connected(s))==len(vertices)
                   and all(v not in connected(set(edges)-set(s)-{(u,v)}, u)
                           for u,v in set(edges)-set(s))]
        require(subset in options and len(visits)==min(map(len,options)), edges)
        return len(visits), {edges[i] for i in witness}

    tested = 0
    for n in range(1,6):
        vertices = range(n)
        for graph in subsets(tuple(combinations(vertices,2))):
            if len(connected(graph)) == n:
                compare(vertices,graph)
                tested += 1
    require(tested==772, "missing small graph")
    core = tuple(combinations(range(5),2))
    for extra in (1,2):
        edges = core + ((4,5),(5,6))[:extra]
        optimum, proof = compare(range(5+extra),edges)
        require((optimum,proof)==(6+extra,set(core)), (optimum, proof))
        print("Complete core plus",extra,"bridges. Visits",optimum,"witness",sorted(proof))
    trap = core[:7]+((2,3),)
    greedy = set()
    for u,v in trap:
        candidate = greedy | {(u,v)}
        if v not in connected(greedy,u) and len(connected(set(trap)-candidate))==5:
            greedy = candidate
    require(len(greedy)==3 and compare(range(5),trap)[0]==4, "greedy trap")
    # At most one parallel edge can hide. At least one must remain
    # visible for the rise, even when the route is already forced.
    for copies in (1,2,33):
        visits, _ = certificate(range(2), [(0,1)]*copies)
        require(len(visits) == max(1, copies-1), "lost parallel edges")
    diff = supports(height_rows(5,core)) | supports(tree_flows(5,core))
    compare_distances(len(core),diff,[(6,120),(8,45),(10,1)])
    print(tested,"connected labelled graphs through five vertices. Greedy costs five instead of four.")


def early_answers(rows):
    """Maximize the number identified by a deadline, with no prior on bases."""
    positions = range(7)

    @lru_cache(None)
    def best(family, left):
        if len(family) == 1:
            return 1
        if not left:
            return 0
        return max(sum(best(g, left-1) for g in replies(family, i)) for i in positions)

    def identified(reports):
        # Retain the identities. Equal totals can conceal one basis
        # finishing earlier while another gets delayed.
        reports = tuple(reports)
        counts = Counter(reports)
        return {i for i, answer in enumerate(reports) if counts[answer] == 1}

    for i in positions:
        require(sorted(map(len, replies(rows,i))) == [3,3,3,3,16], "fixed position")

    for d in range(1,5):
        def read(row):
            # Position 1's response to 2 decides which row to read next.
            order = (0,2,1,3) if row[0][1] else (0,1,2,3)
            return tuple(row[i] for i in order[:d])

        fixed = identified(r[:d] for r in rows)
        guided = identified(map(read, rows))
        optimum = max(len(identified(tuple(r[i] for i in batch) for r in rows))
                      for batch in combinations(positions,d))
        require(fixed <= guided, ("swap delayed a case", fixed - guided))
        require(len(fixed) == optimum and len(guided) == best(tuple(rows),d),
                ("early stop", d))
        require((len(fixed),len(guided)) == [(0,0),(8,14),(24,24),(28,28)][d-1],
                (fixed,guided))
        print("Visits", d, "identified in fixed and guided orders", len(fixed), len(guided))


def hamming_games():
    # Columns are the nonzero three-bit vectors. Build each inverse by XOR.
    rows = []
    bases = {}
    for basis in combinations(range(1, 8), 3):
        lookup = {}
        for selected in subsets(basis):
            syndrome = 0
            for i in selected:
                syndrome ^= i
            lookup[syndrome] = selected
        if len(lookup) == 8:
            rows.append(tuple(tuple(int(i in lookup[s]) for s in (1, 2, 4))
                              for i in range(1, 8)))
            bases[basis] = rows[-1]
    require(len(rows) == 28, "bases")
    require(costs(rows) == (4, 4), "whole channel records")
    early_answers(rows)
    require(costs([tuple(int(any(bits)) for bits in row) for row in rows]) == (6, 6),
            "membership readings")
    compare_distances(7,supports(rows),[(4,28),(6,28),(7,1)])
    def channels(row, masks):
        # The final coordinate participates in all three observations.
        # A single failure there can spoil several separate outputs.
        def observed(word, mask):
            return sum(word[j] ^ word[6] for i,j in enumerate((2,4,5)) if mask >> i & 1) % 2
        return tuple(tuple(observed(word, m) for word in zip(*row)) for m in masks)

    for masks in ((1,2,4), (1,2,4,7), tuple(range(1,7)), tuple(range(1,8))):
        dist = min(map(len, supports(channels(row, masks) for row in rows)))
        require(dist > 0 and len(masks) == dist+(dist+1)//2+(dist+3)//4, (masks,dist))
    original = bases[1,2,4]
    rival = bases[1,2,7]
    require(channels(original[:-1]+(rival[-1],), masks)==channels(rival, masks),
            "one faulty input should imitate another basis")
    print("28 Hamming bases, whole records 4/4, membership alone 6/6 (fixed/adaptive)")


SURVEY = ((0,2),(0,3),(1,2),(1,3),(0,1),(2,3),(0,4),(1,4))


def final_pair(root, first):
    # The fifth visit is common to both plans, outside the balanced cut.
    require(len(first) == 4, "the signalling bit uses only the four cross edges")
    rises, flows = zip(*first)
    cyclic = rises[0] - rises[1] - rises[2] + rises[3] == 0
    balanced = sum(flows) == (3 if root in (2,3) else -2)
    return (7,6) if cyclic and balanced else (4,5)


def recover(root, replies):
    """Recover every edge on the stated one-false-visit model, using only replies."""
    def majority(values):
        answer, count = Counter(values).most_common(1)[0]
        require(2*count > len(values), "no majority")
        return answer

    demand = [1 - 5*(i == root) for i in range(5)]
    a,b,c,d = (r for r,_ in replies[:4])
    flow = [f for _,f in replies[:4]]
    if final_pair(root, replies[:4]) == (4,5):
        # A broken cycle or cut spends the fault in the first four.
        (w,z),(u,x),(v,y) = replies[4:]  # 04, 01, 23
        h2 = majority((a,b-v,c+u,d+u-v))
        height = (0,u,h2,h2+v,w)
        flow.extend([x,y,z,-demand[4]-z])
        residual = demand.copy()
        for (i,j),f in zip(SURVEY,flow):
            residual[i] -= f
            residual[j] += f
        if any(residual):
            i,j = (i for i,r in enumerate(residual) if r)
            flow[SURVEY.index((i,j))] += residual[i]
    else:
        # Convert 14 to the same paired answer as 04 before voting.
        (u,x),(v,y),(w,z) = replies[4:]  # 04, 14, 04
        h1 = a-c
        h4,f04 = majority(((u,x),(h1+v,-demand[4]-y),(w,z)))
        height = (0,h1,a,b,h4)
        flow.extend([demand[0]-flow[0]-flow[1]-f04, demand[2]+flow[0]+flow[2],
                     f04,-demand[4]-f04])
    return tuple((height[j]-height[i],f) for (i,j),f in zip(SURVEY,flow))


def paired_visits():
    # The cut into 2 and 3 is also a cycle. Ask exactly these four first.
    edges = SURVEY
    heights = tuple(height_rows(5,edges))
    flows = tuple(tree_flows(5,edges))
    hd, fd = supports(heights), supports(flows)
    for diff,cost in ((hd,8),(fd,8),(hd|fd,9)):
        schedules = cheapest(len(edges),diff,3)
        require(all(sum(v)==cost for v in schedules),cost)
    require(schedules=={(1,)*6+(j,3-j) for j in range(4)}, "fixed allocations")
    faults = [(None,0,0)] + [(j,x,y) for j in range(7)
                            for x,y in product((-1,0,1),repeat=2) if x or y]
    branches = Counter()
    for root in range(5):
        for f in tree_flows(5,edges,root):
            for h in heights:
                truth = tuple(zip(h,f))
                for j,dh,df in faults:
                    def read(slot,i):
                        return (h[i]+dh, f[i]+df) if slot==j else truth[i]
                    # Both branches use 04. Visit it before receiving
                    # any feedback. Never assume this fifth reply is true.
                    before = tuple(read(i,e) for i,e in enumerate((0,1,2,3,6)))
                    last = final_pair(root,before[:4])
                    reply = before+tuple(read(slot,i) for slot,i in enumerate(last,5))
                    # A decoder may see the replies and the root. Including
                    # the fault location or the true values would leak the answer.
                    require(recover(root,reply)==truth,"wrong reconstruction")
                    branches[last] += 1
    require(branches=={(7,6):80000,(4,5):102400},branches)
    # A persistent error at 04 for height 1 imitates one ordinary error
    # at 14 for height 0. Even the direction of the mistake is ambiguous.
    def biased(level, device, bias):
        return tuple((level*(i>=6)+bias*(i==device),flows[0][i]) for i in (0,1,2,3,6,7,6))
    require(biased(1,6,-1)==biased(0,7,1), "a second visit need not be independent")
    print("One wrong visit. Four minimum fixed schedules. Seven-visit trials",sum(branches.values()))


def feedback_windows():
    """Which fixed first batches can leave a winning fixed second batch?

    For impossibility, even the complete first replies can reach the
    scheduler. Test necessary conditions only. The decoder above proves
    sufficiency separately for the surviving batches.
    """
    slots = range(len(SURVEY))
    cuts = {frozenset(i for i,x in enumerate(row) if x)
            for row in height_rows(5, SURVEY) if any(row)}

    def batches(n):
        return combinations_with_replacement(slots, n)

    def hits(batch, support):
        return sum(i in support for i in batch)

    def possible(first, tails, flows):
        records = {f: tuple(f[i] for i in first) for f in flows}
        truthful = set(records.values())

        def compatible(prefix, options):
            costs = [(f, sum(x != y for x,y in zip(r, prefix))) for f,r in records.items()]
            # Use the same received prefix for both rivals. Each has
            # its own remaining allowance, possibly spent at different slots.
            demands = {(tuple(i for i in slots if f[i] != g[i]), 3-a-b)
                       for (f,a),(g,b) in combinations((p for p in costs if p[1] <= 1), 2)}
            return any(all(hits(last, diff) >= need for diff,need in demands)
                       for last in options)

        if not all(compatible(p, tails) for p in truthful):
            return False
        # A corrupted flow can spend the error. Do not impose the
        # truthful height requirements on such a prefix.
        all_tails = tuple(batches(7-len(first)))
        for j,i in enumerate(first):
            for value in {f[i] for f in flows}:
                for p in truthful:
                    if value != p[j] and not compatible(p[:j]+(value,)+p[j+1:], all_tails):
                        return False
        return True

    candidates = {}
    tested = 0
    for size in range(1,7):
        for first in batches(size):
            tested += 1
            # On a truthful zero-height prefix, shifting a whole side
            # of a cut can still fit if at most one crossing was read.
            need = [(cut, 3-hits(first,cut)) for cut in cuts if hits(first,cut) < 2]
            tails = [last for last in batches(7-size)
                     if all(hits(last,cut) >= d for cut,d in need)]
            if tails:
                candidates[first] = tails
    require((tested,len(candidates)) == (3002,180), "incomplete first-batch comparison")
    # Six reports at root 0 leave three trees. No column separates them,
    # even with a fully reliable last visit. Derive the rivals from the report.
    prefix = (0,-4,0,0,0,-1)
    rivals = [f for f in tree_flows(5,SURVEY)
              if sum(f[i] != x for i,x in zip((0,1,2,3,6,7),prefix)) <= 1]
    require(len(rivals)==3 and all(len(set(col)) < 3 for col in zip(*rivals)),
            ("late feedback", rivals))
    square = (0,1,2,3)
    for root in range(5):
        flows = tuple(tree_flows(5, SURVEY, root))
        require(len(set(flows))==40, "missing routing tree")
        surviving = {first for first,tails in candidates.items() if possible(first,tails,flows)}
        require(surviving == {square, square+(6,), square+(7,)}, (root,surviving))
    print(tested, "first batches. Only the four cross edges, alone or with 04 or 14.")


def panel_games():
    panels = []
    for partner in (1,2,3):
        pair = {0,partner}
        panels.append([tuple((int(j==a),int(j==b)) for j in range(4))
                       for a,b in product(pair,set(range(4))-pair)])
    for group in subsets(panels):
        if not group:
            continue
        records = [tuple(zip(*row)) for row in product(*group)]
        want = 3 if len(group)==3 else 2
        require(costs(records)==(want,want),len(group))
        if len(group)==3:
            compare_distances(4,supports(records),[(3,4),(4,1),(7,4)])
    print("Two visits for any two panels. Three for all three.")


def restricted_family():
    # Only four of eight binary heights on a rooted star can occur.
    rows = [(a, b if not a else 0, b if a else 0) for a, b in product(range(2), repeat=2)]
    require(costs(rows) == (3, 2), "correlated heights")
    for extra in set(product((0,1),repeat=3))-set(rows):
        require(costs(rows+[extra])==(3,3),"extra attainable height")
    print("Restricted star heights, fixed 3, adaptive 2. Any fifth possibility restores 3/3.")


if __name__ == "__main__":
    graph_games()
    paired_visits()
    feedback_windows()
    panel_games()
    dense_core()
    hamming_games()
    restricted_family()
