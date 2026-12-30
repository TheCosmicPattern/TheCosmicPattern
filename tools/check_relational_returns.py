#!/usr/bin/env python3
"""Exact finite replays for anchored shifts, fault ambiguity and information loss.
See RESEARCH.md and Axioms Faces IV/XIV for the arguments.
"""
from fractions import Fraction as F
from itertools import product, combinations, permutations
from math import comb, gcd, perm
from pathlib import Path

# The same finite words can be checked on Python 3.9.
weight = getattr(int, "bit_count", lambda x: bin(x).count("1"))

checks=0
def check(ok):
    global checks
    if not ok:
        raise RuntimeError(f"check {checks+1} failed")
    checks+=1

# Three entries in the Atlas triangle. Double the key coordinates so that
# the midpoint and the queries multiplying a weight by four use integers.
triangle = [(1, (0, 0), 0), (1, (2, 0), 0), (1, (0, 2), 1)]
midpoint = [(2, (1, 0), 0), (1, (0, 2), 1)]
def triangle_moments(rows):
    return tuple(sum(w * a(v) * b(k) for w, k, v in rows)
                 for a in (lambda v: 1, lambda v: v)
                 for b in (lambda k: 1, lambda k: k[0], lambda k: k[1]))

def triangle_share(rows, direction):
    weights = [w * 2**sum(d*x for d, x in zip(direction, k)) for w, k, _ in rows]
    return F(sum(w * v for w, (_, _, v) in zip(weights, rows)), sum(weights))

check(triangle_moments(triangle) == triangle_moments(midpoint))
for direction, original, merged in (((0, 0), F(1, 3), F(1, 3)),
                                    ((0, 1), F(2, 3), F(2, 3)),
                                    ((1, 0), F(1, 6), F(1, 5))):
    check(triangle_share(triangle, direction) == original)
    check(triangle_share(midpoint, direction) == merged)

# All shifts, with anchors and linear targets selected as specified below.
for m in range(2,9):
    for c in range(1,4):
        xs=list(product(range(m), repeat=c))
        # full cases through modulus 5; above, deterministic subset of weight rows
        rows=xs if m<=5 or c<=2 else xs[::m+1]
        for s in rows:
            fibres={}
            for x in xs:
                a=sum(i*j for i,j in zip(s,x))%m
                fibres.setdefault(a,[]).append(x)
            g=gcd(m,*s)
            check(set(fibres)==set(range(0,m,g)))
            check(all(len(v)==m**(c-1)*g for v in fibres.values()))
            multiples={tuple(k*i%m for i in s) for k in range(m)}
            for t in rows:
                zero_fibre=fibres[0]
                unique=all(sum(i*j for i,j in zip(t,x))%m==0 for x in zero_fibre)
                check(unique==(t in multiples))
check([(a,b) for a,b in product(range(10),repeat=2) if (a+b)%10==0 and a-b==0]==[(0,0),(5,5)])

def components(vs, adjacent):
    unseen=set(vs); cc=[]
    while unseen:
        todo=[unseen.pop()]; comp=set(todo)
        while todo:
            v=todo.pop()
            nxt={w for w in unseen if adjacent(v,w)}
            unseen-=nxt; comp|=nxt;todo.extend(nxt)
        cc.append(frozenset(comp))
    return set(cc)

def span(vs):
    w={0}
    for v in vs:
        w|={t^v for t in w}
    return w

# Direct common-report enumeration independent of the distance lemma.
for n in range(1,6):
    words=range(1<<n)
    # several actual subspaces and all single-bit linear side readings
    codes={frozenset(span(gs)) for gs in combinations(range(1,1<<n), min(2,n))}
    codes.add(frozenset(words))
    for C in codes:
        for visible in (2**n-1, (2**n-1)^1):
            for budget in (0,1,2):
                reports={x:{r&visible for r in words if weight((r^x)&visible)<=budget} for x in C}
                for L in words:
                    val=lambda x:weight(x&L)%2
                    cc=components(C,lambda a,b:val(a)==val(b) and bool(reports[a]&reports[b]))
                    W=span(h for h in C if val(h)==0 and weight(h&visible)<=2*budget)
                    check(cc=={frozenset(x^h for h in W) for x in C})

# Hamming codes: parity-check columns are 1,...,2**r-1.
for r in (2,3,4):
    n=2**r-1
    def syn(x):
        s=0
        for j in range(n):
            if x>>j&1:s^=j+1
        return s
    C={x for x in range(1<<n) if syn(x)==0}
    check(span(x for x in C if weight(x)==3)==C)
C={0,3,12,15}
check(span(x for x in C if weight(x)<=2)==C)
check(span(x for x in C if weight(x&5)%2==0 and weight(x)<=2)=={0})

# Exact chi-square conditional variance using tables of joint probabilities.
def chi(P):
    px=[sum(row) for row in P]
    py=[sum(row[j] for row in P) for j in range(len(P[0]))]
    return sum((P[i][j]-a*b)**2/(a*b) for i,a in enumerate(px) for j,b in enumerate(py) if a*b)
for vals in product(range(3),repeat=4):
    tot=sum(vals)
    if not tot:continue
    P=[[F(vals[2*i+j],tot) for j in range(2)] for i in range(2)]
    px=list(map(sum,P));py=[sum(row[j] for row in P) for j in range(2)]
    for a,b in product(range(4),repeat=2):
        K=[[F(a,3),F(3-a,3)],[F(b,3),F(3-b,3)]]
        Z=[[sum(P[i][j]*K[j][k] for j in range(2)) for k in range(2)] for i in range(2)]
        pz=[sum(row[k] for row in Z) for k in range(2)]
        residual=sum(px[i]*py[j]*K[j][k]*(P[i][j]/(px[i]*py[j])-Z[i][k]/(px[i]*pz[k]))**2
                     for i,j,k in product(range(2),repeat=3) if px[i]*py[j]*K[j][k])
        check(chi(P)-chi(Z)==residual)
r=(F(1,4),F(1,2),F(3,4));m=(F(1,4),F(3,4),F(1,4))
mean=lambda a:sum(a)/len(a)
check(mean(r)==F(1,2) and mean(m)==F(5,12) and mean(tuple(a*b for a,b in zip(r,m)))==F(5,24))
print(f"{checks} exact checks passed (anchors, target fibres, fault graph, Hamming span, information residual)")

# Reduction-track classification: compare actual transitions to the full
# residue-orbit partition, digit sums, and every bounded starting basin.
from math import gcd
def canon(n,x): return (n-1)%x+1
def reduce_track(y,b,x):
    y+=x
    while y%b==0:y//=b
    return y
def coprime_cycles(b, x):
    """Long division predicts the entire cycle attached to each residue."""
    unseen = set(range(1, x+1))
    by_residue = {}
    while unseen:
        orbit = []
        r = min(unseen)
        period = 0
        while r in unseen:
            unseen.remove(r)
            orbit.append(r)
            following = canon(b*r, x)
            period += (b*r-following)//x
            r = following
        check(r == orbit[0])
        states = set()
        for t in orbit:
            digit = (-t*pow(x, -1, b)) % b
            check(digit == next(i for i in range(b) if (t+i*x) % b == 0))
            states.update(t+j*x for j in range(digit))
        cycle = frozenset(states)
        check(len(cycle) == period)
        by_residue.update(dict.fromkeys(orbit, cycle))
    check(2*sum(map(len, set(by_residue.values()))) == (b-1)*(x+1))
    return by_residue


def literal_basin(y, b, x, cache):
    """Follow single additions. A full base period without division recurs modulo b."""
    path = []
    position = {}
    additions = 0
    while y not in cache and y not in position:
        position[y] = len(path)
        path.append(y)
        following = reduce_track(y, b, x)
        additions = additions+1 if following == y+x else 0
        if additions == b:
            result = None
            break
        y = following
    else:
        result = cache[y] if y in cache else frozenset(path[position[y]:])
    cache.update(dict.fromkeys(path, result))
    return result


tracks = mixed_tracks = escaping_starts = 0
for b in range(2, 13):
    for x in range(1, 81):
        common = gcd(b, x)
        a = x
        while gcd(a, b) > 1:
            a //= gcd(a, b)
        h = x//a
        by_residue = coprime_cycles(b, a)
        predicted = {frozenset(h*z for z in cycle) for cycle in set(by_residue.values())
                     if all(h*z % b != 0 for z in cycle)}
        cache = {}
        observed = set()
        # This also visits every candidate cyclic state, including ones above 3x.
        for start in range(1, max(3, b)*x+1):
            cycle = literal_basin(start, b, x, cache)
            if cycle is not None:
                observed.add(cycle)
            if h == 1:
                check(cycle == by_residue[canon(start, x)])
            else:
                # Independent basin test: jump to the first divisible sum, or
                # certify that no such sum exists. Every division strips all b's.
                y = start
                visited = set()
                while y not in visited and y % common == 0:
                    visited.add(y)
                    j = next(i for i in range(1, b+1) if (y+i*x) % b == 0)
                    y += j*x
                    while y % b == 0:
                        y //= b
                if y in visited:
                    check(cycle in predicted and y in cycle)
                else:
                    check(cycle is None and all((y+i*x) % b for i in range(1, b+1)))
                    escaping_starts += int(start <= 3*x)
        check(observed == predicted)
        if h > 1:
            mixed_tracks += len(observed)
        elif x >= 2:
            tracks += len(observed)
        if (b, x) == (4, 6):
            check(observed == {frozenset({2})} and cache[1] is None)
        if (b, x) == (4, 2):
            check(not observed)
check(tracks == 3682)
print(f"reduction tracks: {tracks} coprime cycles (x >= 2), {mixed_tracks} shared-factor cycles, "
      f"{escaping_starts} escaping starts through 3x; {checks} cumulative checks passed")

# First-crossing finite descent census; independently enumerate starts
# and all parity prefixes. Through L=10, verify exact word counts as well
# as the elementary rational tail bound.
def T(n): return (3*n+1)//2 if n&1 else n//2
for L in range(1,11):
    W=2**L; U=0; packets=[]
    for u in range(W):
        n=u; M=1; C=0; cap=None
        for j in range(1,L+1):
            bit=n&1; n=T(n)
            if bit:M*=3;C=3*C+2**(j-1)
            mu=2**j-M
            if mu>0:
                v=C//mu
                cap=v if cap is None else min(cap,v)
        if cap is None:U+=1
        packets.append((u,cap))
    check((U**5)*3456**L <= W**5*3125**L)
    for B in (1,W-1,W,3*W+17):
        retained=set()
        for u,h in packets:
            first=u or W
            bound=B if h is None else min(B,h)
            retained.update(range(first,bound+1,W))
        direct=set()
        for n in range(1,B+1):
            y=n
            for j in range(L):
                y=T(y)
                if y<n:break
            else:direct.add(n)
        check(retained==direct)
        check(len(retained)<=3**L+((B+W-1)//W)*U)
        if L==2 and B==3*W+17:
            # Both 1 and 5 follow odd, even. One returns to 1 and the
            # other falls to 4. Swapping them preserves every residue count.
            check(1 in direct and 5 not in direct)
            exchanged = retained.symmetric_difference({1,5})
            check(sorted(n%W for n in exchanged)==sorted(n%W for n in direct)
                  and exchanged!=direct)
print(f"{checks} cumulative exact checks passed, including finite trajectory membership")

# The diamond's two-edge cut failure and optimal extra link.
V=set(range(4)); E={(0,1),(1,3),(0,2),(2,3),(1,2)}
def mincut(edges):
    return min(sum((a in S)!=(b in S) for a,b in edges) for size in (1,2,3) for S in map(set,combinations(V,size)))
check(mincut(E)==2)
check([e for e in combinations(V,2) if mincut(list(E)+[e])>=3]==[(0,3)])

# A one-edge repair must subtract the entire cycle sum at that edge.
reported_rises = (1, 0, 0)
repairs = [tuple(value - (sum(reported_rises) if edge == chosen else 0)
                 for edge, value in enumerate(reported_rises)) for chosen in range(3)]
check(all(sum(rises) == 0 for rises in repairs))
for first, second in combinations(repairs, 2):
    check(sum(a == b for a, b in zip(first, second)) == 1)
check(all(len(set(column)) == 2 for column in zip(*repairs)))

# The block averages agree at the combined query but the shared zero can distinguish them.
corners = list(product((-2, 2), (-1, 1)))
for horizontal, vertical, expected in ((1, 0, 0), (0, 1, F(3, 5)), (1, 1, F(3, 5))):
    weights = [F(2) ** (horizontal * (x // 2) + vertical * y) for x, y in corners]
    numerator = sum(w * y for w, (_, y) in zip(weights, corners))
    check(numerator / sum(weights) == expected)
    if horizontal and vertical:
        check(numerator / (sum(weights) + 1) == F(15, 29))
collapsed = [(2 * F(2) ** y, y) for y in (-1, 1)]
total = sum(w * y for w, y in collapsed)
mass = sum(w for w, _ in collapsed)
check(total / mass == F(3, 5) and total / (mass + 1) == F(1, 2))

# Extended [8,4,4] side label theorem: exhaustive conflict graph and all
# linear side maps with one or two output bits (possibly redundant).
C={x|(weight(x)%2)<<7 for x in range(128) if not __import__('functools').reduce(int.__xor__,(i+1 for i in range(7) if x>>i&1),0)}
check(len(C)==16 and sorted(weight(x) for x in C)==[0]+[4]*14+[8])
check(all((weight(a^b)>4)==((a^b)==255) for a,b in combinations(C,2)))
for a,b in product(range(16),repeat=2):
    # systematic labels via a freely chosen linear isomorphic coordinate map
    basis=[]
    for v in sorted(C):
        if v not in span(basis):basis.append(v)
    vec={__import__('functools').reduce(int.__xor__,(g for j,g in enumerate(basis) if i>>j&1),0):i for i in range(16)}
    val=lambda x:(weight(vec[x]&a)%2,weight(vec[x]&b)%2)
    cc=components(C,lambda x,y:val(x)==val(y) and weight(x^y)<=4)
    check(cc=={frozenset(y for y in C if val(y)==val(x)) for x in C})
print(f"{checks} cumulative checks passed, including diamond and extended Hamming")

# Exact quadratic polar rank versus maximum isotropic dimension. Every
# alternating matrix through dimension 4, every subspace of those carriers.
for n in range(1,5):
    ws=range(1<<n)
    subspaces={frozenset(span(g)) for k in range(n+1) for g in combinations(range(1,1<<n),k)}
    pairs=list(combinations(range(n),2))
    for bits in product(range(2),repeat=len(pairs)):
        def polar(a,b):
            return sum(v*((((a>>i)&1)*((b>>j)&1))^(((a>>j)&1)*((b>>i)&1))) for (i,j),v in zip(pairs,bits))%2
        rad=[a for a in ws if not any(polar(a,b) for b in ws)]
        rank=n-(len(rad).bit_length()-1)
        best=max(len(U).bit_length()-1 for U in subspaces if all(not polar(a,b) for a in U for b in U))
        check(rank%2==0 and best==n-rank//2)

# BSD logical candidate fibres; Hodge trace quotient on cyclic module twins.
for r in range(2,101):
    candidates=[a for a in range(r+1) if a%2==r%2 and (a!=0 or r==0) and (a!=1 or r==1)]
    check(set(candidates)=={r-2*j for j in range(r//2)})
for m in range(2,12):
    for N in range(1,12):
        for i,p in product(range(m),repeat=2):
            if (p*i-N)%m:continue
            K={v for v in range(m) if p*v%m==0}
            I={i*v%m for v in range(m)}
            split={(a+b)%m for a in I for b in K}
            imP={p*v%m for v in range(m)}
            NB={N*v%m for v in range(m)}
            check(m//len(split)==len(imP)//len(NB))
            check(all(N*a%m in split for a in range(m)))
            check(I&K=={i*b%m for b in range(m) if N*b%m==0})

# Nonuniform plaquette: independently compare all principal minors of the
# actual rational Gram against the two Schur inequalities at loop phases 0,pi.
from itertools import permutations
def determinant(M):
    n=len(M);total=F(0)
    for p in permutations(range(n)):
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        v=F(sign)
        for i in range(n):v*=M[i][p[i]]
        total+=v
    return total
for r in product((F(0),F(1,3),F(1,2),F(3,5),F(1)),repeat=4):
    for phase in (1,-1):
        a,b,c,d=r
        M=[[1,a,0,d*phase],[a,1,b,0],[0,b,1,c],[d*phase,0,c,1]]
        actual=all(determinant([[M[i][j] for j in ix] for i in ix])>=0 for k in range(1,5) for ix in combinations(range(4),k))
        sigma=sum(v*v for v in r)
        ret=1-sigma+(a*c-b*d*phase)**2
        check(determinant(M)==ret and actual==(sigma<=2 and ret>=0))
# Check the blank by principal minors, independently of the prediction
# argument. Filling it with zero passes all four deletions for both signs.
for d, required in ((F(4, 5), F(24, 25)), (F(-4, 5), F(0))):
    a, b = F(3, 5), F(4, 5)
    admitted = []
    for k in range(-25, 26):
        s = F(k, 25)
        table = [[1,a,0,d], [a,1,b,s], [0,b,1,a], [d,s,a,1]]
        minors = {ix: determinant([[table[i][j] for j in ix] for i in ix])
                  for size in range(1, 5) for ix in combinations(range(4), size)}
        if s == 0:
            check(all(value >= 0 for ix, value in minors.items() if len(ix) < 4))
            check(all(value == 0 for ix, value in minors.items() if len(ix) == 3))
        if min(minors.values()) >= 0:
            admitted.append(s)
    check(admitted == [required])
# Predictions (A+C)/2 and (A-C)/2 leave half the variance each.
# With one spare dimension every feasible table must be singular.
half = F(1, 2)
for s, expected_det in ((-half, 0), (0, F(1, 4)), (half, 0), (1, F(-3, 4))):
    table = [[1,0,half,half], [0,1,half,-half],
             [half,half,1,s], [half,-half,s,1]]
    check(determinant(table) == expected_det)

def span_dimension(table):
    """Exact principal minors. None means no Gram realization."""
    rank = 0
    for size in range(1, len(table)+1):
        for ix in combinations(range(len(table)), size):
            minor = determinant([[table[i][j] for j in ix] for i in ix])
            if minor < 0:
                return None
            if minor:
                rank = size
    return rank


def recording(errors):
    ab, bc, cd, da, ac, bd = errors
    a, b = F(3,5), F(4,5)
    return [[1,a+ab,ac,b+da], [a+ab,1,b+bc,bd],
            [ac,b+bc,1,a+cd], [b+da,bd,a+cd,1]]


# All 64 corner choices, including the correlations reported as zero.
for radius in (F(1,8), F(2,15)):
    feasible = []
    for errors in product((-radius, radius), repeat=6):
        dimension = span_dimension(recording(errors))
        if dimension is not None:
            feasible.append((errors, dimension))
    check(feasible == ([] if radius == F(1,8) else [((-radius,)*4+(radius,)*2, 3)]))
for t, rank in ((-1,None), (F(-4,5),3), (F(-3,5),4), (F(-2,5),3), (F(-1,5),None)):
    check(span_dimension(recording((t,)*6)) == rank)
check(span_dimension(recording((F(-1,5),)*4+(0,0))) == 3)
check(span_dimension(recording((F(-3,10), F(1,5))*2+(F(3,10),)*2)) == 2)

# Overlapping triangles. For each zero pattern try both signs of AB.
# At 3/40 every all-full table works, even as four corners with one
# vanished entry have already crossed the singular boundary.
for t in (F(1,16), F(7,100), F(3,40)):
    failed = []
    for bits in product((0,1), repeat=4):
        ac, ad, bc, bd = (-6*t*i for i in bits)
        for ab in (-7*t, 7*t):
            matrix = [[1,ab,ac,ad], [ab,1,bc,-bd], [ac,bc,1,0], [ad,-bd,0,1]]
            rank = span_dimension(matrix)
            if rank is None:
                failed.append((bits, ab))
            else:
                check(rank == 4)
    expected = [((0,1,1,1),7*t), ((1,0,1,1),-7*t),
                ((1,1,0,1),7*t), ((1,1,1,0),-7*t)]
    check(failed == (expected if t == F(3,40) else []))

# Equal magnitudes in each column. Allow one to vary while the
# other is at its limit. Check the determinant directly on both sides.
for t in (F(3,40), F(79,1000)):
    x = 6*t
    for part in range(13):
        y = x*F(part,12)
        for p, q, r in ((x,y,-7*t), (y,x,7*t)):
            tied = [[1,r,-p,-q], [r,1,-p,q], [-p,-p,1,0], [-q,q,0,1]]
            check(determinant(tied) == (1-72*t*t-7*t)*(1-2*y*y+7*t))
            check(span_dimension(tied) == (4 if t == F(3,40) else None))
for sign, expected in ((-1,3), (1,4)):
    p, r = F(6,16), F(-7,16)
    check(span_dimension([[1,r,-p,-p], [r,1,-p,sign*p],
                          [-p,-p,1,0], [-p,sign*p,0,1]]) == expected)

# Enumerate all partitions of AC, AD, BC, BD by first appearance.
# Count the corners crossing by t=3/40 independently for each partition.
sharing = [p for p in product(range(4), repeat=4)
           if p[0] == 0 and all(p[i] <= 1+max(p[:i]) for i in range(1,4))]
check(len(sharing) == 15)
t = F(3,40)
without_singletons = []
for labels in sharing:
    singles = [i for i, g in enumerate(labels) if labels.count(g) == 1]
    if not singles:
        without_singletons.append(labels)
    rejected = []
    for values in product((0, -6*t), repeat=max(labels)+1):
        u, v, w, z = [values[g] for g in labels]
        for r in (-7*t, 7*t):
            table = [[1,r,u,v], [r,1,w,-z], [u,w,1,0], [v,-z,0,1]]
            if span_dimension(table) is None:
                rejected.append([i for i, entry in enumerate((u,v,w,z)) if not entry])
    check(sorted(rejected) == [[i] for i in singles])
check(without_singletons == [(0,0,0,0), (0,0,1,1), (0,1,0,1), (0,1,1,0)])

# Same A, B and C throughout. Hold the norm of the D column fixed
# while rotating its direction, including a small rational rotation.
for k in (0, 1, 7, 12, 13):
    x, y = -F(k,12)*F(4,5), F(k,12)*F(12,13)
    for u in (F(0), F(1,100000)):
        c, s = (1-u*u)/(1+u*u), 2*u/(1+u*u)
        p, q = c*x-s*y, s*x+c*y
        check(p*p+q*q == x*x+y*y)
        r, a, b = F(-33,65), F(-3,5), F(-5,13)
        matrix = [[1,r,a,p], [r,1,b,q], [a,b,1,0], [p,q,0,1]]
        expected = None if k > 12 or (k and u) else (2 if k == 12 else 3)
        check(span_dimension(matrix) == expected)

# Exact log offsets as coefficients of log 2, log 3 and log 5.
# Expand the signed powers in the polynomial ring before evaluating
# anything. Repeated words accumulate at their actual monomial.
def log_power(rows, degree):
    terms = {}
    for sign, coefficients in rows:
        for word in product(range(3), repeat=degree):
            powers = tuple(word.count(i) for i in range(3))
            value = sign
            for j in word:
                value *= coefficients[j]
            terms[powers] = terms.get(powers, 0) + value
    return {p: v for p, v in terms.items() if v}


divisors = (1,2,3,5,6,10,15,30)
marks = [tuple(int(d % p == 0) for p in (2,3,5)) for d in divisors]
for start in marks:
    rows = [((-1)**sum(m), tuple(x-y for x,y in zip(m,start))) for m in marks]
    check(all(log_power(rows, j) == {} for j in range(3)))
    check(log_power(rows, 3) == {(1,1,1): -6})
    check(log_power(rows, 4) == {tuple(1+int(i==j) for j in range(3)): 24*start[i]-12
                                 for i in range(3)})
    check(sum(not any(c) for _, c in rows) == 1)
    check(log_power([(s,c) for s,c in rows if any(c)], 0) != {})
changed = [(s, (a+2,b-1,c) if d % 6 == 0 else (a,b,c))
           for d,(s,(a,b,c)) in zip(divisors, [((-1)**sum(m),m) for m in marks])]
check(log_power(changed, 1) == {})
check(log_power(changed, 2) == {(1,0,1): -4, (0,1,1): 2})

# On the real chart at log h the sign of log d - log h is the sign
# of d-h. Include the missing chart direction (constant form 1).
for places in (divisors, tuple(2**a*3**b*5**c for _,(a,b,c) in changed)):
    check(all(x < y for x,y in zip(places,places[1:])))
    n = len(places)
    for i, place in enumerate(places):
        for gap in (False, True):
            if not gap:
                values = [x-place for x in places]
            elif i+1 == n:
                values = [1]*n
            else:
                values = [2*x-place-places[i+1] for x in places]
            failed = set()
            for j, d in enumerate(places):
                a, b = j-1, (j+1)%n
                if values[a]*values[b]*(places[a]-d)*(places[b]-d) > 0:
                    failed.add(j)
            expected = {i, (i+1)%n} if gap else {i}
            for mask in range(1 << n):
                omitted = {j for j in range(n) if mask & (1 << j)}
                check((failed <= omitted) == (expected <= omitted))

# At squared length 8/25, use exact outer products in units of 1/50.
# The four orientations are witnesses for all proper selections.
# The covering-arc proof in RESEARCH also excludes intermediate angles.
allowed = {}
for i, (k, l, m) in enumerate(((40,0,10), (25,15,25), (10,0,40), (25,-15,25))):
    admitted = {}
    for j, (x,y,z) in enumerate(((16,0,0), (8,8,8), (0,0,16), (8,-8,8))):
        residual = [[k-x,l-y], [l-y,m-z]]
        rank = span_dimension(residual)
        if rank is not None:
            admitted[j] = rank
    check(admitted == {i: 2, (i-1)%4: 1, (i+1)%4: 1})
    allowed[i] = set(admitted)
for n in range(5):
    for selection in combinations(range(4), n):
        common = set(range(4)).intersection(*(allowed[i] for i in selection))
        check(common == {(i+2)%4 for i in range(4) if i not in selection})

# An uncertain second moment occurs at three positions in one table.
for t, rank in ((F(1,4), None), (F(1,2), 3), (F(3,4), None)):
    check(span_dimension([[1,0,t], [0,t,F(3,5)], [t,F(3,5),1]]) == rank)
check(F(5,8)**4 > F(4,27))
check(span_dimension([[1,0,F(1,4)], [0,F(3,4),F(5,8)], [F(1,4),F(5,8),1]]) == 3)
print(f"{checks} cumulative checks passed, including sensor dimensions, shared moments and overlapping triangles")

# Direct projection check for a rational residual sensor: C=I, one
# existing nonzero row p, candidate a. Compare the two-row Gram inverse.
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def outer(a,b): return [[x*y for y in b] for x in a]
def mv(M,x): return [dot(r,x) for r in M]
for p in product(range(-1,2),repeat=3):
    pp=dot(p,p)
    if not pp:continue
    K=[[F(i==j)-F(p[i]*p[j],pp) for j in range(3)] for i in range(3)]
    for a in product(range(-1,2),repeat=3):
        Ka=mv(K,a);d=dot(a,Ka);aa=dot(a,a);pa=dot(p,a)
        det=pp*aa-pa*pa
        if not det:
            check(d==0 and not any(Ka));continue
        new=[[K[i][j]-Ka[i]*Ka[j]/d for j in range(3)] for i in range(3)]
        direct=[[F(i==j)-F(aa*p[i]*p[j]-pa*(p[i]*a[j]+a[i]*p[j])+pp*a[i]*a[j],det) for j in range(3)] for i in range(3)]
        check(new==direct)
        for t in ((1,0,0),(0,1,0),(0,0,1),(1,-1,1)):
            check(dot(t,mv(K,t))-dot(t,mv(new,t))==dot(t,Ka)**2/d)

# The complex energy identity is algebraic in A-1 and C-1:
# verify separately on their two rational components, without rounding.
for h,k in product(range(1,5),repeat=2):
    for x,y,u,v in product(range(-2,3),repeat=4):
        A=(F(x),F(y));C=(F(u),F(v))  # endpoints relative to B
        D1=tuple((c-a)/(h+k) for a,c in zip(A,C))
        D2=tuple(2*(h*c+k*a)/(h*k*(h+k)) for a,c in zip(A,C))
        check(sum(a*a for a in A)/h+sum(c*c for c in C)/k==
              (h+k)*(sum(a*a for a in D1)+F(h*k,4)*sum(a*a for a in D2)))
print(f"{checks} cumulative checks passed, including exact sensor gain and skew energy")

# Actual presentation choices: ordered parenthesizations, space-separated
# repunits, and directional flows in an undirected support.
from functools import lru_cache

@lru_cache(None)
def subtraction_signs(n):
    if n==1:
        return [(1,)]
    return [a+tuple(-x for x in b) for k in range(1,n)
            for a in subtraction_signs(k) for b in subtraction_signs(n-k)]

trees=0
for n in range(1,12):
    signs=subtraction_signs(n)
    expected=1 if n==1 else 2**(n-2)
    check(len(set(signs))==expected)
    check(len({sum(v*3**i for i,v in enumerate(row)) for row in signs})==expected)
    for row in signs:
        check(row[0]==1 and (n==1 or row[1]==-1))
    trees+=len(signs)

def partitions(n, low=1):
    if n==0:
        yield ()
    for k in range(low,n+1):
        for tail in partitions(n-k,k):
            yield (k,)+tail

widths=0
for b in range(2,13):
    for n in range(1,2*b+5):
        totals={}
        for p in partitions(n):
            val=sum((b**k-1)//(b-1) for k in p)
            totals.setdefault(val,[]).append(p)
            widths+=1
        ties={v:ps for v,ps in totals.items() if len(ps)>1}
        expected={} if n<2*b+4 else {(b+1)*(b+2):[(1,)*(2*b+1)+(3,),(2,)*(b+2)]}
        check(ties==expected)

# Reading the sum and the first r width counts: boundary of injectivity.
retained_widths=0
for b in range(2,5):
    for r in range(4):
        a=r*(2*b+2)+2*b+4
        z=r*(2*b+1)+3*(b+1)
        N=min(a,z)
        for n in (N-1,N):
            seen=set()
            excess=0
            for p in partitions(n):
                key=(tuple(sum(k>i for k in p) for i in range(r)),
                     sum((b**k-1)//(b-1) for k in p))
                excess+=key in seen
                seen.add(key)
                retained_widths+=1
            check(excess==0 if n<N else excess>=1)

# GCD records under separate rotations: compare both directions of the
# predicted partition of relative starts against actual observations.
from math import gcd

def prime_powers(m):
    for p in range(3,m+1,2):
        e=0
        while m%p==0:
            m//=p
            e+=1
        if e:
            yield p,e
        if m==1:
            break

def local_class(t,p,e):
    v=0
    while v<e and t%p**(v+1)==0:
        v+=1
    return None if 2*v>=e else (v,t%p**(e-v))

divisibility_observations=0
for m in range(3,244,2):
    factors=tuple(prime_powers(m))
    predictions={}
    records={}
    for t in range(m):
        pred=tuple(local_class(t,p,e) for p,e in factors)
        record=tuple(gcd(k*(k-t),m) for k in range(1,m))
        check(predictions.setdefault(pred,record)==record)
        check(records.setdefault(record,pred)==pred)
        divisibility_observations+=m-1
    count=1
    for p,e in factors:
        count*=1+sum((p-1)*p**(e-2*v-1) for v in range((e+1)//2))
    check(len(records)==count)

@lru_cache(None)
def graph_rank(n, es):
    # Exact row elimination on oriented incidence, independent of connectivity.
    A=[[int(v==b)-int(v==a) for a,b in es] for v in range(n)]
    r=0
    for j in range(len(es)):
        k=next((k for k in range(r,n) if A[k][j]),None)
        if k is None: continue
        A[k],A[r]=A[r],A[k]
        for k in range(r+1,n):
            if A[k][j]:
                a,z=A[r][j],A[k][j]
                A[k]=[a*x-z*y for x,y in zip(A[k],A[r])]
        r+=1
    return r

graph_cases=0
for n in range(1,6):
    edges=list(combinations(range(n),2))
    for flags in product((0,1),repeat=len(edges)):
        es=tuple(e for e,f in zip(edges,flags) if f)
        c=len(components(range(n),lambda a,b: tuple(sorted((a,b))) in es))
        check(graph_rank(n,es)==n-c)
        graph_cases+=1
        for flags2 in product((0,1),repeat=len(es)):
            unread=tuple(e for e,f in zip(es,flags2) if f)
            cu=len(components(range(n),lambda a,b: tuple(sorted((a,b))) in unread))
            check((graph_rank(n,unread)==len(unread))==(len(unread)==n-cu))
            graph_cases+=1

print(f"{checks} cumulative checks passed; {trees} grouping trees, {widths} width multisets, {retained_widths} retained-count cases, {graph_cases} incidence cases, {divisibility_observations} width divisibility observations")

# A triangular cut: full observation fibres for every radix through 1000.
from collections import Counter
from math import prod, lcm

def root_count(D,p,e):
    D%=p**e
    if D==0:return p**(e//2)
    v=0
    while D%p==0:D//=p;v+=1
    return 0 if v%2 or pow(D,(p-1)//2,p)!=1 else 2*p**(v//2)

cut_cases=0
for b in range(2,1001):
    u=b
    while u%2==0:u//=2
    fs=tuple(prime_powers(u)) if u>1 else ()
    counts=Counter(a*(a+1)//2%b for a in range(b))
    for y in range(b):
        check(counts[y]==prod(root_count(8*y+1,p,e) for p,e in fs))
        cut_cases+=1
    check(len(counts)==b//u*prod(1+sum((p-1)*p**(e-2*v-1)//2
                                   for v in range((e+1)//2)) for p,e in fs))
    check(max(counts.values())==prod(p**(e//2)*(1+e%2) for p,e in fs))

# Mixed carry closure: actual cyclic differences, including nonunit multipliers.
carry_cases=0
for M in range(2,9):
    for L in range(1,4):
        V=list(product(range(M),repeat=L))
        for bs in product(range(1,5),repeat=L):
            g=gcd(prod(bs)-1,M)
            counts=Counter(tuple((b*c[j]-c[(j+1)%L])%M for j,b in enumerate(bs)) for c in V)
            for d in V:
                R=0
                for b,x in zip(bs,d):R=b*R+x
                check(counts[d]==(g if R%g==0 else 0))
                carry_cases+=1

# Anchored affine components: compare the predicted target with actual roots.
anchor_cases=0
for M in range(2,9):
    ds=[g for g in range(1,M+1) if M%g==0]
    for gs in product(ds,repeat=2):
        H=list(product(*(range(g) for g in gs)))
        def reading(row,h):
            return sum(M//g*s*x for g,s,x in zip(gs,row,h))%M
        for S in H:
            counts=Counter(reading(S,h) for h in H)
            d=gcd(M,*(M//g*s for g,s in zip(gs,S)))
            check(set(counts)==set(range(0,M,d)) and set(counts.values())=={prod(gs)*d//M})
            K=[h for h in H if reading(S,h)==0]
            for T in H:
                check(all(reading(T,h)==0 for h in K)==
                      any(all((t-k*s)%g==0 for g,s,t in zip(gs,S,T)) for k in range(M)))
                anchor_cases+=1

# Cyclotomic factors from exact polynomial division; compare separate seam
# classes to the true common carry closure.
def monic_divide(a,b):
    a=list(a);out=[0]*(len(a)-len(b)+1)
    for i in reversed(range(len(out))):
        q=a[i+len(b)-1];out[i]=q
        for j,v in enumerate(b):a[i+j]-=q*v
    check(not any(a))
    return out

phis={}
for L in range(1,31):
    p=[-1]+[0]*(L-1)+[1]
    for d in range(1,L):
        if L%d==0:p=monic_divide(p,phis[d])
    phis[L]=p

# Evaluate the actual places in the ring of thirtieth roots, using
# the same polynomial division as the seam calculation. No trig tolerance.
def phases(terms):
    coeff = [0]*30
    for power, multiplicity in terms:
        coeff[power % 30] += multiplicity
    phi = phis[30]
    for i in range(30-len(phi), -1, -1):
        q = coeff[i+len(phi)-1]
        for j, value in enumerate(phi):
            coeff[i+j] -= q*value
    return tuple(coeff[:len(phi)-1])


vacant = phases([])

# No distinguished cut. Test the three operators first on every
# column basis vector, then on the six actual seventh rotations.
def phase_columns(word, polynomial):
    return tuple(sum(c*word[(j+k)%len(word)] for k,c in enumerate(polynomial))
                 for j in range(len(word)))


def place_value(word, base):
    return sum(x*base**i for i,x in enumerate(reversed(word)))


opposite, alternate, common = (1,0,0,1), (1,0,1,0,1), tuple(phis[6])
check(common == (1,-1,1))
seventh = (1,4,2,8,5,7)
# Work from all inscriptions with the given inventory, without supplying
# the order. Compare integer fractions with the forced adjacencies.
opp_words, alt_words = set(), set()
for word in permutations(sorted(seventh)):
    cuts = [place_value(word[j:]+word[:j],10) for j in range(6)]
    if all((cuts[i]+cuts[i+3])%999999 == 0 for i in range(3)):
        opp_words.add(word)
    if all(sum(cuts[i::2])%999999 == 0 for i in (0,1)):
        alt_words.add(word)
joint = opp_words & alt_words
check((len(opp_words),len(alt_words),len(joint)) == (48,72,12))
check(tuple(map(int,"147852")) in opp_words-alt_words)
for x in seventh:
    neighbours = {w[1] for w in joint if w[0] == x}
    other = {4,7,8} if x in (1,2,5) else {1,2,5}
    check(neighbours == other-{9-x})
for word in joint:
    oriented = word[word.index(1):]+word[:word.index(1)]
    check(oriented in (seventh,(1,7,5,8,2,4)))
    check(F(place_value(word,10),999999).denominator == (7 if oriented == seventh else 91))

for j in range(6):
    for word in (tuple(int(i==j) for i in range(6)),seventh[j:]+seventh[:j]):
        a,b,f = [phase_columns(word,p) for p in (opposite,alternate,common)]
        check(phase_columns(f,(1,1)) == a and phase_columns(f,(1,1,1)) == b)
        check(tuple(b[i]-a[(i+1)%6] for i in range(6)) == f)
    check(a == (9,)*6)
    check(b == tuple((8,19)[(i+j)%2] for i in range(6)))
    carries = tuple((i+j)%2 for i in range(6))
    check(phase_columns(carries,(10,-1)) == f)
    check(tuple(place_value(row,10) for row in (a,b,f)) ==
          (999999,999999*(1+j%2),999999*(j%2)))
    check(all(place_value(v,10)%999999 == 0 and any(v) for v in (a,b,f)))
    # F=B-TA differs from B-A on some columns although a constant
    # opposite sum makes this error invisible on the seventh.
    unit = tuple(int(i==j) for i in range(6))
    check(phase_columns(unit,common) != tuple(y-x for x,y in zip(
        phase_columns(unit,opposite),phase_columns(unit,alternate))))

# Check closure from the actual recurrence, with and without shifting
# the local place multipliers. Try every generator at every width.
def carry_allowed(bases, diff):
    residual = 0
    for radix, digit in zip(bases,diff):
        residual = radix*residual+digit
    return residual % (prod(bases)-1) == 0


for width in range(2,7):
    for bases in product((2,3,5),repeat=width):
        allowed = []
        for place in range(width):
            v = tuple(bases[place]*int(j==place)-int((j+1)%width==place)
                      for j in range(width))
            shifted = v[1:]+v[:1]
            check(carry_allowed(bases,v))
            check(carry_allowed(bases[1:]+bases[:1],shifted))
            allowed.append(carry_allowed(bases,shifted))
        check(all(allowed) == (len(set(bases)) == 1))

# Compare all subsets of the six starts, including the empty choice.
# The two kinds of minimal vanishing selections have different raw sums.
blocks = [place_value(seventh[i:]+seventh[:i],10) for i in range(6)]
whole = {frozenset(s) for k in range(7) for s in combinations(range(6),k)
         if sum(blocks[i] for i in s)%999999 == 0}
minimal = {s for s in whole if s and not any(t and t < s for t in whole)}
check(len(whole) == 10 and minimal == {
    frozenset((0,3)),frozenset((1,4)),frozenset((2,5)),
    frozenset((0,2,4)),frozenset((1,3,5))})

# Unordered fractions. Infer contact from omissions, before using the
# decimal expansions to compare with the table recovered above.
bag = {F(i,7) for i in range(1,7)}
selections = {frozenset(s) for k in range(1,7) for s in combinations(bag,k)
              if sum(s).denominator == 1}
smallest = {s for s in selections if not any(t < s for t in selections)}
for x in bag:
    missing = bag.difference(*(s for s in smallest if x in s))
    check({int(10*y) for y in missing} == {w[1] for w in joint if w[0] == int(10*x)})
    check(not bag.difference(*(s for s in selections if x in s)))


# Construct the observations on occurrences, including repeated fractions.
# Reconstruction uses only which occurrence indices shared a whole sum.
def seventh_contacts(values):
    partners = [set() for _ in values]
    triples = []
    for i,j in combinations(range(len(values)),2):
        if (values[i]+values[j])%7 == 0:
            partners[i].add(j)
            partners[j].add(i)
    for t in combinations(range(len(values)),3):
        if sum(values[i] for i in t)%7 == 0:
            triples.append(t)
    return list(map(frozenset,partners)), triples


for counts in product((1,2),repeat=6):
    values = [x for x in (6,1,4,3,2,5) for _ in range(counts[x-1])]
    peers, triples = seventh_contacts(values)
    names = dict(zip(peers,values))
    check(len(names)==6 and all(names[u]==x for u,x in zip(peers,values)))
    edges = {frozenset((u,peers[j])) for u in peers for j in u}
    oriented = set()
    for t in triples:
        types = [peers[i] for i in t]
        if len(set(types)) == 3:
            edges.add(frozenset(types))
        else:
            single = next(u for u in types if types.count(u)==1)
            repeated = next(u for u in types if types.count(u)==2)
            oriented.add((names[single],names[repeated]))
    check(len(edges)==5)
    for u,x in names.items():
        unused = set(names).difference(*(e for e in edges if u in e))
        check({names[v] for v in unused} == {3*x%7,5*x%7})
    check(oriented == {(y,10*y%7) for y in values if counts[10*y%7-1]>1})
    if all(c==2 for c in counts):
        check(all(any({i,j} <= set(t) for t in triples) or j in peers[i]
                  for i,j in combinations(range(len(values)),2)))
peers, _ = seventh_contacts([1,2,3,4])
check(peers[0] == peers[1] == frozenset())

# Compare actual steps with both divisibility tests, including nonunits.
for m in range(2,25):
    for x in range(1,m):
        q = m//gcd(x,m)
        for k in range(1,2*q):
            y = (-k*x)%m
            if not y:
                continue
            for b in range(2,17):
                check((b*y%m == x) == ((b*k+1)%q == 0))
                check((b*x%m == y) == ((b+k)%q == 0))


def whole_selections(values, modulus):
    return {s for size in range(len(values)+1)
            for s in combinations(range(len(values)),size)
            if sum(values[i] for i in s)%modulus == 0}


# All 32 decisions on five different cards. Never supply a first value to the search.
observed = {(),(2,4),(3,4),(0,1,2),(0,1,3),(0,1,2,3,4)}
explaining = {v for v in product(range(1,7),repeat=5) if whole_selections(v,7)==observed}
representatives = ((1,1,5,5,2),(1,2,4,4,3),(1,4,2,2,5))
check(len(explaining)==18 and explaining == {
    tuple(k*x%7 for x in row) for row in representatives for k in range(1,7)})
rejections = Counter()
for P,Q,R,S,T in explaining:
    rejections[(2*P+R)%7 != 0,(2*P+T)%7 != 0] += 1
    check(((2*P+R)%7 != 0 and (2*P+T)%7 != 0) ==
          (10*P%7 == T and 10*T%7 == Q))
    check(any((P+u+R)%7 and (P+u+T)%7 for u in range(1,7)))
    for b,c in product(range(7),repeat=2):
        for x,y in ((P,Q),(Q,P)):
            check((b*x%7==T and c*T%7==y) ==
                  ((b-1)*x%7==y and (b*c-b+1)*x%7==0))
check(rejections == {(True,True):6,(False,True):6,(True,False):6})
check({b for b in range(7) if (b*b-b+1)%7==0} == {3,5})
check(3*3%7 == 2*8%7 and 2%7 != 3)

# This time there is no given equality between the extra card and P.
def blocked_starts(values, columns):
    return tuple(-sum(values["PQRST".index(c)] for c in column)%7 for column in columns)


def extra_starts(blocked, places):
    check(len(blocked) == len(places))
    return {u for u in range(1,7) if all((u*h-s)%7 for s,h in zip(blocked,places))}


columns = "P R T QR RS PQT".split()
obstructions = tuple(blocked_starts(v,columns) for v in representatives)
check(obstructions == ((6,2,5,1,4,3),(6,3,4,1,6,1),(6,5,2,1,3,4)))
for headings,wanted in ((columns,1),("Q R T PR RS PQT".split(),2),
                        ("PT QT RS PQT PRS QRS".split(),0)):
    for values in explaining:
        blocked = blocked_starts(values,headings)
        remaining = extra_starts(blocked,(1,)*6)
        P,Q,R,S,T = values
        way = 1 if 10*P%7 == T else 2 if 10*Q%7 == T else 0
        scale = Q if wanted == 2 else P
        expected = {2,-2} if wanted else {1,2,5,6}
        check(remaining == ({scale*x%7 for x in expected} if way == wanted else set()))
        # Every block of every proper split can choose its own extra value.
        for size in range(6):
            for block in combinations(blocked,size):
                check(bool(extra_starts(block,(1,)*size)))

# Directly try every possible card at each placement. No product or sign test here.
survival = Counter(tuple(bool(extra_starts(row,h)) for row in obstructions)
                   for h in product(range(1,7),repeat=6))
check(survival == {(True,True,True):44640,(True,False,True):720,(False,True,True):576,
                   (True,True,False):576,(False,True,False):144})
for b in range(7):
    for start in range(1,7):
        places = tuple(start*pow(b,j,7) for j in range(6))
        admitted = tuple(extra_starts(row,places) for row in obstructions)
        check(tuple(map(bool,admitted)) == (b != 1,True,b != 1))
        if b == 3:
            check(tuple({start*u%7 for u in row} for row in admitted) == ({4,5},{4},{2,3}))
# Independently count all injections, without requiring a return at P and QR.
for b,example in ((3,(0,1,7,6,2,8)),(5,(0,2,8,6,1,7))):
    wins = Counter()
    for placement in permutations(range(9),6):
        h = tuple(pow(b,j,7) for j in placement)
        kept = tuple(extra_starts(row,h) for row in obstructions)
        if sum(map(bool,kept)) == 1:
            check(bool(kept[1]))
            wins[tuple(sorted(placement))] += 1
        if placement == example:
            check(kept == (set(),{2,5},set()))
    check(wins == {(0,1,2,6,7,8):24})
for m in range(2,21):
    for h,s in product(range(m),repeat=2):
        g = gcd(h,m)
        excluded = {u for u in range(m) if (h*u+s)%m == 0}
        check(len(excluded) == (0 if s%g else g))
        if excluded:
            check(excluded == set(range(min(excluded),m,m//g)))

# Change the selections themselves. Use the same start on both layouts, including
# starts rejected by the joint observation. Do not infer six matches from one verdict.
headings = tuple("".join(s) for k in range(6) for s in combinations("PQRST",k))
outside = {s:"".join(c for c in "PQRST" if c not in s) for s in headings}
stretches = (0,1,2,6,7,8)
packed = tuple(range(6))


def replies(v,u,b,word,positions):
    check(len(word) == len(positions))
    return tuple((u*pow(b,j,7)-x)%7 == 0
                 for j,x in zip(positions,blocked_starts(v,word)))


def possible(word,positions,b):
    return tuple({u for u in range(1,7) if not any(replies(v,u,b,word,positions))}
                 for v in representatives)


for b,word in ((3,"P R RS QR T PQT"),(5,"P RS R QR PQT T")):
    long = word.split()
    short = long[:3]+[outside[s] for s in long[3:]]
    check(len(set(short)) == 5)
    for v,u in product(explaining,range(1,7)):
        check(replies(v,u,b,long,stretches) == replies(v,u,b,short,packed))
    check(possible(short,packed,b) == (set(),{2,5},set()))

    # Match each original column to a new place and a distinct selection.
    # A column is compared on every candidate and start, not just the winners.
    def observed_column(s,j):
        return tuple((u*pow(b,j,7)-blocked_starts(v,[s])[0])%7 == 0
                     for v in representatives for u in range(1,7))

    required = [observed_column(s,j) for s,j in zip(long,stretches)]
    check(len(set(required)) == 6)
    offers = {col:[] for col in required}
    for s,j in product(headings,range(7)):
        col = observed_column(s,j)
        if col in offers:
            offers[col].append((s,j))
    fits = Counter()
    for choice in product(*(offers[col] for col in required)):
        names,locations = zip(*choice)
        if len(set(names)) == len(set(locations)) == 6:
            fits[tuple(sorted(set(range(7))-set(locations)))] += 1
    check(fits == ({(2,):6048,(5,):6048} if b == 3 else {(1,):6048,(4,):6048}))

check(all(possible_set for possible_set in possible("P R RS QR T PQT".split(),packed,3)))
check(possible("P R RS QST PQRS RS".split(),packed,3) == (set(),{5},{1}))
for v,u in product(explaining,range(1,7)):
    check(replies(v,u,3,"P R RS QR T PQT".split(),stretches) ==
          replies(v,u,3,"P R RS PRT S T".split(),(0,1,2,3,4,6)))
    # Sum the actual selected and unselected occurrences independently.
    cards = dict(zip("PQRST",v))
    cards["X"] = 4*u%7
    check(sum(cards.values())%7 == cards["X"] and (2*u+u)%7 != 0)
    check((2*3*u+u)%7 == 0 and (2*u)%7 != (10*u)%7)
    for selection in headings:
        for subset in (selection,selection+"X"):
            a = sum(cards[c] for c in subset)+2*u
            z = sum(x for c,x in cards.items() if c not in subset)+u
            check((a+z)%7 == 0 and (a%7==0) == (z%7==0))
            check((a+z-cards["X"])%7 != 0)
for b,u,s,j in product(range(7),range(1,7),range(7),packed):
    other = -s if j%2 else s
    check(((s+b**j*u)%7 == 0) == ((other+(-b)**j*u)%7 == 0))
for text,outcome in (("P S QRS QT PS PQT",({1,4},set(),set())),
                     ("P S PRS PQ QT QST",(set(),{2,5},set())),
                     ("Q S QRS PQ PT PST",(set(),set(),{1,6}))):
    word = text.split()
    check(tuple(map(len,word)) == (1,1,3,2,2,3))
    check(tuple("".join(word).count(c) for c in "PQRST") == (3,3,1,3,2))
    check(possible(word,packed,3) == outcome)
    check(possible(word[::-1],packed,5) ==
          tuple({u*pow(3,5,7)%7 for u in group} for group in outcome))

# Count every six-place assignment that leaves at most one row. A repeated
# exclusion makes that row impossible to eliminate in six places. Two such
# rows prune the branch. Group equal columns while accounting for their names.
profiles = Counter(zip(*(blocked_starts(v,headings) for v in representatives)))
check(profiles.pop((0,0,0)) == 6 and sum(profiles.values()) == 26)


def selection_counts(base):
    # After place zero a multiple of seven contributes zero. A whole
    # selection there contradicts the reported failure for every start.
    if base%7 == 0:
        check(all(len(extra_starts((x,)*6,(1,0,0,0,0,0))) == 5 for x in range(1,7)))
        checks = Counter()
        for first,second in product(headings,repeat=2):
            survivors = tuple(len(extra_starts(blocked_starts(v,[first,second]),(1,0)))
                              for v in representatives)
            checks[survivors] += 1
        check(checks == {(0,0,0):32*6,(5,5,5):26**2,(6,6,6):6*26})
        return ((0,0,0,perm(32,6)-27*perm(26,5)),(0,0,0,32**6-32*26**5))
    # Bits 0..5 are the six starts. None marks a row already certain to survive.
    columns_at = [[tuple(1 << (x*pow(base,-j,7)%7-1) for x in profile)
                   for profile in profiles] for j in range(6)]
    sizes = list(profiles.values())
    left = sizes.copy()
    totals = [[0]*4 for _ in range(2)]

    def take(j,covered,distinct,free):
        live = [i for i,c in enumerate(covered) if c is None]
        if len(live) >= 2:
            return
        if j == 6:
            check(all(c is None or c == 63 for c in covered))
            slot = live[0] if live else 3
            totals[0][slot] += distinct
            totals[1][slot] += free
            return
        for k,bits in enumerate(columns_at[j]):
            nxt = tuple(None if c is None or c & bit else c | bit
                        for c,bit in zip(covered,bits))
            available = left[k]
            left[k] -= 1
            take(j+1,nxt,distinct*max(0,available),free*sizes[k])
            left[k] += 1

    take(0,(0,0,0),1,1)
    return tuple(map(tuple,totals))


by_base = [selection_counts(b) for b in range(7)]
check(by_base[0] == ((0,0,0,439331040),(0,0,0,693537792)))
check(by_base[1] == ((985680,207360,207360,0),)*2)
check(by_base[6] == ((565056,58752,58752,0),by_base[1][1]))
check(by_base[2] == by_base[4] == ((19584,44376,44376,5760),(76816,53864,53864,60216)))
check(by_base[3] == by_base[5] == ((33408,28080,28080,5760),by_base[2][1]))

for m in range(2,19):
    for b,d,s in product(range(m),range(1,7),range(m)):
        factor = pow(b,d,m)
        check(all(((s+u)%m == 0) == ((-s+factor*u)%m == 0) for u in range(m))
              == (gcd(factor,m)==1 and (factor+1)*s%m==0))
    # The cyclic subgroup generated by the actual start can be proper.
    for b,x in product(range(m),range(1,m)):
        if (b*b-b+1)*x%m == 0:
            subgroup = {k*x%m for k in range(m)}
            check(all((b**3*y+y)%m == 0 for y in subgroup))
            check(all(((s+u)%m == 0) == ((-s+b**3*u)%m == 0)
                      for s,u in product(subgroup,repeat=2)))
check({u for u in range(14) if (2+u)%14 == 0} == {12})
check({u for u in range(14) if (-2+10**3*u)%14 == 0} == {5,12})
print("Changed selections: all 32 subsets, all seven radix residues and every shortest transfer")

# The base is hidden. Derive admissible cards from the positive selections
# and check every negative one. Test the placed sums directly, without
# assuming a unit base, the orientation or a value for the extra card.
def placed_hits(cards, b, u, reports, m):
    return {j for j, selection in reports.items()
            if (u*pow(b,j,m) + sum(cards[i] for i in selection)) % m == 0}


placed = {6:(1,2), 10:(4,), 15:(0,)}
survivors = {j:set() for j in (*placed, None)}
positive_only = set()
for q in range(1,30):
    cards = (1,q,30-q,30-q,q+1)
    hits = whole_selections(cards,31)
    check(observed <= hits)
    for b,u in product(range(31),range(1,31)):
        passed = placed_hits(cards,b,u,placed,31)
        if passed == placed.keys():
            positive_only.add((q,b,u))
        if hits == observed:
            for omitted, candidates in survivors.items():
                if placed.keys()-passed <= {omitted}:
                    candidates.add((q,b,u))
check(survivors[None] == {(5,6,1),(25,26,1)})
check(positive_only - survivors[None] == {(29,30,1)})
check(whole_selections((1,29,1,1,30),31)-observed == {(0,4),(1,2,3)})
for q,b,u in survivors[None]:
    check((b,b*(q+1)%31) == (q+1,q))
for j,b,count in ((6,3,20),(10,26,81),(15,25,28)):
    check(len(survivors[j]) == count and (5,b,1) in survivors[j])
    check((5,b,1) not in survivors[None])
check((26*5%31,26*6%31) == (6,1))
check(all(any(j in placed_hits((1,5,25,25,6),26,u,placed,31) for u in range(1,31))
          for j in placed))


def intervening(primes):
    n = prod(primes)
    positions = {p:n//p for p in primes}
    if positions[3]%6 != 4:
        positions[3] *= 2
    reports = {j:placed[{2:15,3:10}.get(p,6)] for p,j in positions.items()}
    check(len(reports) == len(primes))
    check(gcd(*(2*(positions[2]-positions[p]) for p in primes[2:])) == 6)
    return n, positions, reports


for primes in ((2,3,5,7),(2,3,5,7,11)):
    n,positions,reports = intervening(primes)
    b = 2**n
    m = b*b-b+1
    cards = (1,b-1,m-b,m-b,b)
    check(whole_selections(cards,m) == observed and gcd(b+1,m) == 1)
    check(placed_hits(cards,b,1,reports,m) == reports.keys())
    for p,j in positions.items():
        rival = b*pow(2,6*n//p,m)%m
        check(rival != b and placed_hits(cards,rival,1,reports,m) == reports.keys()-{j})
        check(all((pow(rival,k,m) == pow(b,k,m)) == (k != j) for k in reports))

# Same support and same placed successes. A nonzero factor need not cancel.
_,_,reports = intervening((2,3,5,7))
cards = (1,68,22,22,69)
check(whole_selections(cards,91) == observed)
check(placed_hits(cards,69,1,reports,91) == reports.keys())
check(69**2%91 == 29 and 70*(29-68)%91 == 0)
print("Hidden base: both orientations after omission, all remaining residues intact at four and five places")

# Keep occurrence multiplicity. Independent recurrence for subset-sum counts.
for modulus in range(2,9):
    for others in product(range(modulus),repeat=3):
        counts = Counter({0:1})
        for value in others:
            counts += Counter({(s+value)%modulus:k for s,k in counts.items()})
        for x,y in combinations(range(modulus),2):
            one = whole_selections((x,y)+others,modulus)
            other = whole_selections((y,x)+others,modulus)
            check(len(one ^ other)==2*(counts[-x%modulus]+counts[-y%modulus]))
for others, survives in (((3,4),True),((3,3,4),False),((3,4,4),True)):
    check((whole_selections((1,2)+others,7)==whole_selections((2,1)+others,7)) == survives)


def average_through(row, d):
    step = len(row)//d
    return tuple(F(sum(row[j%step::step]), d) for j in range(len(row)))


def simultaneous(row, primes):
    for p in primes:
        row = tuple(u-v for u,v in zip(row,average_through(row,p)))
    return row


# Test every column. Compare the Euler expansion, the projection in
# reverse order and the independently derived cyclotomic relation.
for n in range(2,31):
    primes = [p for p in range(2,n+1) if n%p == 0 and len(phis[p]) == p]
    for i in range(n):
        unit = tuple(int(i==j) for j in range(n))
        image = simultaneous(unit,primes)
        terms = [((-1)**k,average_through(unit,prod(subset)))
                 for k in range(len(primes)+1) for subset in combinations(primes,k)]
        check(image == tuple(sum(sign*v[j] for sign,v in terms) for j in range(n)))
        check(image[i]*n == len(phis[n])-1)
        check(simultaneous(image,reversed(primes)) == image)
        check(not any(phase_columns(image,phis[n])))
        check(all(not any(average_through(image,p)) for p in primes))

# Generate by positional divisibility and independently from the
# alternate columns. Keep both integer presentations of residue zero.
for base in range(2,33):
    period = base**6-1
    modulus = period//gcd(period,1+base**3,1+base**2+base**4)
    attained = set()
    for x in range(base):
        for y in range(base-1-x):
            z = base-2-x-y
            row = (x,base-1-z,y,base-1-x,z,base-1-y)
            for d in (row,row[1:]+row[:1]):
                attained.add(place_value(d,base))
    check(attained == set(range(modulus,period,modulus)))
    check(len(attained) == base*(base-1))
    frequencies = [[[0,0] for digit in range(base)] for place in range(6)]
    by_residual = {}
    for value in range(0,period+1,modulus):
        digits = tuple(value//base**i%base for i in range(5,-1,-1))
        a,b,f = [phase_columns(digits,p) for p in (opposite,alternate,common)]
        check(all(place_value(v,base)%period == 0 for v in (a,b,f)))
        if value in (0,period):
            check(len(set(digits)) == 1)
            continue
        check(a == (base-1,)*6 and set(b) == {base-2,2*base-1})
        residual = tuple(3*x-s for x,s in zip(digits,b))
        by_residual.setdefault(residual,set()).add(digits)
        check(not any(phase_columns(residual,opposite)))
        check(not any(phase_columns(residual,alternate)))
        if base in (2,8,10):
            check(residual == tuple(3*v for v in simultaneous(digits,(2,3))))
        for slot,digit,total in zip(frequencies,digits,b):
            slot[digit][int(total == 2*base-1)] += 1
        check(set(f) == {-1,base})
        check(sum(b) == 9*(base-1))
        check(sum(x>0 for x in b) == (3 if base == 2 else 6))
        for h in (1,2):
            check(phases((5*h*j,x) for j,x in enumerate(b)) == vacant)
        third = phases((15*j,x) for j,x in enumerate(b))
        check(abs(third[0]) == 3*(base+1) and third[1:] == vacant[1:])
    for slot in frequencies:
        check(slot == [[base-1-d,d] for d in range(base)])
    for residual, family in by_residual.items():
        for digits in family:
            alternatives = {digits}
            k, rem = divmod(base+1,3)
            if not rem:
                other = tuple(x+k if 3*x-r == base-2 else x-k
                              for x,r in zip(digits,residual))
                if all(0 <= x < base for x in other):
                    alternatives.add(other)
            else:
                for x,r in zip(digits,residual):
                    check([v//3 for v in (r+base-2,r+2*base-1) if v%3 == 0] == [x])
            check(family == alternatives)
    if base == 8:
        check(by_residual[-6,-6,0,6,6,0] == {(0,3,2,7,4,5),(3,0,5,4,7,2)})
        check({len(family) for family in by_residual.values()} == {1,2})
    if base == 10:
        check(by_residual[-5,-7,-2,5,7,2] == {seventh})
    # Sum of all squared four-row minors at the six sixth roots.
    # Squared chord lengths at steps 0 through 5 are integers.
    masses = (base-2,2*base-1)*3
    volume = sum(prod(masses[i] for i in J) *
                 prod((0,1,3,4,3,1)[j-i] for i,j in combinations(J,2))
                 for J in combinations(range(6),4))
    check(F(volume,sum(masses)**4) == 1-F(base+1,3*(base-1))**2)

# Compare shared kernels at all differences, without selecting a start.
for n in range(2,31):
    for base in range(2,13):
        M = base**n-1
        sums = [sum(base**(i*(n//p)) for i in range(p))
                for p in range(2,n+1) if n%p==0 and len(phis[p]) == p]
        check(gcd(M,*sums) == place_value(phis[n][::-1],base))

for h in range(1,31):
    terms = []
    for d,mark in zip(divisors,marks):
        coeff = phases((a*h,1) for a in range(30) if gcd(a,30) == d)
        expected = prod(p-1 if h % p == 0 else -1 for p in (2,3,5) if d % p)
        check(coeff == (expected,) + vacant[1:])
        terms.append((coeff[0],mark))
    order = sum(h % p != 0 for p in (2,3,5))
    check(next(j for j in range(4) if log_power(terms,j)) == order)
    if h == 1:
        without_zero = terms[:-1]  # only a=0 has gcd 30
        flat = without_zero + [(1,(0,0,0))]
        check(log_power(without_zero,0) == {(0,0,0):-1})
        check(log_power(flat,0) == {})
        check(log_power(flat,1) == {(1,0,0):-1,(0,1,0):-1,(0,0,1):-1})

for a in range(30):
    check(phases([(a,1)]) == phases([(a+15,-1)]))
    check(phases([(2*a,1)]) != phases([(2*(a+15),-1)]))
    for b in range(30):
        # D2 = omega^b D1. Also recover the mean-free part of every
        # individual displacement, hence every superposition by linearity.
        check((phases([(2*a,1),(a+b,-1)]) == vacant) == (a == b))
        check(phases((h*(a-b),1) for h in range(1,30)) ==
              (30*int(a == b)-1,) + vacant[1:])
check([phases((h*a,1) for a in (0,10,20)) for h in (1,2,3)] ==
      [vacant,vacant,(3,)+vacant[1:]])

# Equal weights on every triangle and quadrilateral in the 30-point
# grid. Detect regularity separately by the gaps, including wraparound.
for size in (3,4):
    for points in combinations(range(30),size):
        gaps = {b-a for a,b in zip(points,points[1:]+(points[0]+30,))}
        check(all(phases((a*h,1) for a in points) == vacant
                  for h in range(1,size)) == (len(gaps) == 1))

# The last winding can vary continuously while the earlier ones vanish.
# Work with rational orthogonal columns. Test the full cyclic span by
# the actual vectors, then check the first return and its sign.
for size in range(3,18):
    for a,b in ((F(-3,5),F(4,5)),(F(0),F(1)),(F(5,13),F(12,13))):
        basis = [tuple(int(i == j) for i in range(size)) for j in range(size)]
        columns = basis[1:-1]+[(a,)+(0,)*(size-2)+(b,), (b,)+(0,)*(size-2)+(-a,)]
        for i,j in product(range(size), repeat=2):
            check(sum(x*y for x,y in zip(columns[i],columns[j])) == int(i == j))
        v = basis[0]
        for h in range(1,size):
            v = tuple(sum(x*y for x,y in zip(row,v)) for row in zip(*columns))
            if h < size-1:
                check(v == basis[h])
            else:
                check(v[0] == a and v[-1] == b and b > 0)

# Return to the actual divisor positions. Check all eight monomials,
# the first one outside that span, and where the nonzero weights sit.
for q in range(31):
    ws = {d:prod(F(q-e,d-e) for e in divisors if e != d) for d in divisors}
    check({d for d,w in ws.items() if w} == ({q} if q in divisors else set(divisors)))
    for j in range(8):
        check(sum(w*d**j for d,w in ws.items()) == q**j)
    eighth = sum(w*(d-q)**8 for d,w in ws.items())
    check(eighth == -prod(q-d for d in divisors))
    if q in (6,8):
        check(eighth == {6:0,8:388080}[q])

seam_cases=0
for b in range(2,13):
    for L in range(1,17):
        fs=[sum(x*b**i for i,x in enumerate(phis[d])) for d in phis if L%d==0]
        Q=b**L-1;M=lcm(*fs)
        check(prod(fs)==Q)
        if Q<=100000:
            for x in range(Q):
                check(all(x%f==0 for f in fs)==(x%M==0))
                seam_cases+=1
check(lcm(9,11,111,91)==333333 and 333333%999999!=0)
print(f"{checks} cumulative checks; {cut_cases} triangular readings, {carry_cases} carry fibres, {anchor_cases} affine target comparisons, {seam_cases} seam residue classes")

# Simultaneous modular equations: no orientation or invertible pair assumed.
matrix_cases=target_cases=0
for m in range(2,9):
    V=list(product(range(m),repeat=2))
    for a,b,c,d in product(range(m),repeat=4):
        counts=Counter(((a*x+b*y)%m,(c*x+d*y)%m) for x,y in V)
        g=gcd(a,b,c,d); det=a*d-b*c
        diagonal=[] if not g else [g] if not det else [g,abs(det)//g]
        size=m**(2-len(diagonal))*prod(gcd(m,v) for v in diagonal)
        check(set(counts.values())=={size})
        K=[(x,y) for x,y in V if (a*x+b*y)%m==0 and (c*x+d*y)%m==0]
        row_span={((a*i+c*j)%m,(b*i+d*j)%m) for i,j in V}
        determined={(s,t) for s,t in V if all((s*x+t*y)%m==0 for x,y in K)}
        check(determined==row_span and len(K)==size and len(row_span)*len(K)==m*m)
        matrix_cases+=1
        target_cases+=m*m
print(f"{checks} cumulative checks; {matrix_cases} simultaneous-equation matrices, {target_cases} linear targets")

# Grammatical scope: separate admissible comparisons from one comparison.
# Arbitrary finite sets first; no field or linear-difference assumption.
pair_cases=0
cube=list(product(range(2),repeat=3))
for mask in range(256):
    S=[x for i,x in enumerate(cube) if mask>>i&1]
    for imask in range(8):
        I=[i for i in range(3) if imask>>i&1]
        direct=sum(x!=y and all(x[i]!=y[i] for i in I) for x in S for y in S)
        total=0
        for j in range(len(I)+1):
            for J in combinations(I,j):
                counts=Counter(tuple(x[i] for i in J) for x in S)
                total+=(-1)**j*sum(v*(v-1) for v in counts.values())
        check(total==direct)
        pair_cases+=1
# Distinct prime-field linear readings. Cardinality of each intersection is
# calculated by elimination, independently of the enumerated differences.
def scope_rank(rows,p,d):
    rows=[list(row) for row in rows]
    r=0
    for j in range(d):
        pivot=next((i for i in range(r,len(rows)) if rows[i][j]%p),None)
        if pivot is None: continue
        rows[r],rows[pivot]=rows[pivot],rows[r]
        inv=pow(rows[r][j]%p,-1,p)
        rows[r]=[(v*inv)%p for v in rows[r]]
        for i in range(r+1,len(rows)):
            f=rows[i][j]
            rows[i]=[(a-f*b)%p for a,b in zip(rows[i],rows[r])]
        r+=1
    return r
scope_cases=0
for p,d in [(2,2),(3,2),(5,2),(7,2),(2,3),(3,3)]:
    X=list(product(range(p),repeat=d))
    L=[x for x in X if next((a for a in x if a),0)==1]
    sizes=range(1,len(L)+1) if d==2 or p==2 else range(1,5)
    for k in sizes:
        for I in combinations(L,k):
            direct=sum(all(sum(a*b for a,b in zip(x,l))%p for l in I) for x in X)
            count=sum((-1)**j*p**(d-scope_rank(J,p,d)) for j in range(k+1) for J in combinations(I,j))
            check(count==direct)
            if k<=p: check(count>0)
            if d==2: check((count==0)==(k==p+1))
            scope_cases+=1
# Actual five records from PRES-16: (both, only one, only two, neither).
agreements=[(1,1),(1,0),(1,0),(0,0),(0,0)]
check(sum(not(a and b) for a,b in agreements)==4)
check(sum(not a and not b for a,b in agreements)==2)
# The two linear scopes in the parity triple, with each possible anchor.
even=[x for x in cube if sum(x)%2==0]
for x in even:
    check(all(any(all(x[i]!=y[i] for i in J) for y in even)
              for J in combinations(range(3),2)))
    check(not any(all(a!=b for a,b in zip(x,y)) for y in even))
# The extended Hamming code as all affine binary functions on three bits.
# Coefficient mask 8 is the constant-one function.
C=[tuple(((weight((u&7)&x)+((u>>3)&1))%2) for x in range(8)) for u in range(16)]
label_cases=good=0
for rows in product(range(1,16),repeat=3):
    labels=[tuple(weight(r&u)%2 for r in rows) for u in range(16)]
    if len(set(labels))!=8: continue
    # All distinct pairs in a side fibre, not just the first pair.
    diffs=[sum(a!=b for a,b in zip(C[u],C[v]))
           for u in range(16) for v in range(u+1,16) if labels[u]==labels[v]]
    check(len(diffs)==8)
    can_correct=min(diffs)>4
    check(can_correct==(labels[8]==labels[0]))
    check(sum(k==8 for k in diffs)==(8 if can_correct else 0))
    good+=can_correct
    label_cases+=1
check((good,label_cases)==(168,2520))
print(f"{checks} cumulative checks; {pair_cases} finite pair-count scenes, {scope_cases} field reading families, {label_cases} rank-three side labels ({good} successful)")

# The common count of admitted bitwise overlaps in two different codes.
for n in (7,8):
    code={word[:n] for word in C}
    d=min(sum(word) for word in code if any(word))
    M=len(code)
    D=sum(not any(a and b for a,b in zip(u,v)) for u in code for v in code)
    actual=sum(tuple(a&b for a,b in zip(u,v)) in code for u in code for v in code)
    check(3*d>n and (M,D,actual)==(16,45,88))
    check(actual==3*D-3*M+1)
# No missing joint outcome does not preclude a repeated occurrence: all
# nonnegative two-by-two tables through cell multiplicity four.
for cells in product(range(5),repeat=4):
    if not all((sum(cells[:2]),sum(cells[2:]),cells[0]+cells[2],cells[1]+cells[3])): continue
    witnesses=[(i//2,i%2,j) for i,n in enumerate(cells) for j in range(n)]
    B=sum(n-1 for n in Counter((a,b) for a,b,_ in witnesses).values())
    missing=4-len({(a,b) for a,b,_ in witnesses})
    check(B-missing==len(witnesses)-4)
print(f"{checks} cumulative checks; overlap closure and joint multiplicity")


def staffing(schedules):
    """Try complete staffing choices, including those with extra coverage."""
    def alternatives(shifts):
        staff = sorted(set("".join(shifts)))
        for selection in product((False, True), repeat=len(staff)):
            chosen = "".join(name for name, keep in zip(staff, selection) if keep)
            yield chosen, [len(set(row).intersection(chosen)) for row in shifts]

    original, changed = schedules
    for roster, histogram in zip(schedules, ({1:12, 2:3}, {0:1, 1:10, 2:4})):
        if len(roster) != 6 or any(len(set(row)) != 3 for row in roster):
            return False
        if Counter("".join(roster)) != Counter(dict.fromkeys("ABCDEF", 3)):
            return False
        counts = [ns for group, ns in alternatives(roster) if len(group) == 2]
        if Counter(ns.count(0) for ns in counts) != histogram:
            return False
        if any(ns.count(0) != ns.count(2) for ns in counts):
            return False
        if any(sum((n-1)**2 for n in ns) != 2*ns.count(0) for ns in counts):
            return False
    ce = [next(ns for group, ns in alternatives(roster) if group == "CE")
          for roster in schedules]
    if ce != [[0,2,1,1,1,1], [1]*6]:
        return False
    if [(i+1) for i,row in enumerate(original) if "C" in row] != [2,3,6]:
        return False
    if changed != [original[0].replace("D","C"), original[1].replace("C","D"), *original[2:]]:
        return False
    exact = lambda roster: [s for s, ns in alternatives(roster) if set(ns) == {1}]
    if exact(original) or exact(changed) != ["CE"]:
        return False
    replacements = iter("XYZ")
    split = [s.replace("C",next(replacements)) if "C" in s else s for s in changed]
    covers = [s for s, ns in alternatives(split) if min(ns)]
    return exact(split) == ["EXYZ"] and "ABF" in covers and min(map(len,covers)) == 3


def dispatch():
    """Reconstruct the books independently of the argument by cycles."""
    root = Path(__file__).resolve().parents[1]
    atlas = (root / "ATLAS.md").read_text(encoding="utf-8").replace("**", "")
    schedules = [[cell.strip() for cell in line.split("|")[2:-1]]
                 for line in atlas.splitlines()
                 if line.startswith(("| Original |", "| One exchange |"))]
    check(staffing(schedules))
    # An exchange in the opposite direction preserves all headcounts.
    check(not staffing(schedules[::-1]))
    guide = (root / "START_HERE.md").read_text(encoding="utf-8")
    rows = [line.split("|")[2:4] for line in guide.splitlines()
            if line.startswith(("| Ivy |", "| Kai |", "| Mia |", "| Leo |"))]
    shown = {tuple(tuple(cell.split()) for cell in column) for column in zip(*rows)}
    check(len(shown) == 2 and {next(i for i,r in enumerate(s) if r[1]=="A")
                               for s in shown} == {1,3})
    orders = list(permutations("ABCD"))
    def complete(prefix):
        if len(prefix) == 4:
            yield prefix
            return
        for row in orders:
            if all(x not in col for x, col in zip(row, zip(*prefix))):
                yield from complete(prefix + (row,))
    books = set(complete(()))
    check(len(books) == 576 and shown <= books)
    check(all(sum(b[i][j] == letter for b in books) == 144
              for i,j,letter in product(range(4), range(4), "ABCD")))
    moves = Counter(tuple(b[1].index(x) for x in b[0]) for b in books)
    check(Counter(moves.values()) == {96:3, 48:6})
    check(sum(n for m,n in moves.items() if m[m[0]] == 0) == 288)
    edges = [(0,1), (1,2), (2,0)]
    check(all(any(m[i] == j for m in moves) for i,j in edges))
    check(not any(all(m[i] == j for i,j in edges) for m in moves))
    # Read the dispatcher's choices from the guide. Testing a second copy
    # of the instructions would miss a wrong address on the page.
    rows = [line.split("|")[1:3] for line in guide.splitlines()
            if line.startswith(("| Same as ", "| Neither |", "| Matching positions |",
                                "| Opposite positions |"))]
    routes = {label.strip(): batch.split() for label, batch in rows}
    check(len(rows) == len(routes) == 5)
    six, seven = {}, set()
    for sheet in books:
        signed = {kind + str(locker): courier for courier, row in enumerate(sheet)
                  for locker, kind in enumerate(row, 1)}
        target = signed["A2"]
        available = {key: signer for key, signer in signed.items()
                     if key[0] != "A" and key[1] != "2"}
        check(Counter(available.values()) == {i: 2 + (i == target) for i in range(4)})

        def replies(first, choice):
            addresses = first + routes[choice]
            check(len(routes[choice]) == 3 and len(set(addresses)) == len(addresses))
            return tuple(available[key] for key in addresses)

        a, b, c = (available[key] for key in ("B1", "B3", "C4"))
        label = "Same as B1" if a == c else "Same as B3" if b == c else "Neither"
        record = replies(["B1", "B3", "C4"], label)
        six.setdefault(record, []).append(target)
        left, right = ("B3", "B4"), ("C1", "D1")
        matches = {i == j for i, x in enumerate(left) for j, y in enumerate(right)
                   if available[x] == available[y]}
        check(len(matches) == 1)
        label = "Matching positions" if True in matches else "Opposite positions"
        seven.add(replies(list(left + right), label))

    # The shorter transcript has to name the courier even in a tied pair
    # of sheets. The longer one has to identify every delivery.
    check(Counter(map(len, six.values())) == {1: 288, 2: 144})
    check(all(len(set(couriers)) == 1 for couriers in six.values()))
    check(len(seven) == len(books))
    print("Both schedules, split shifts, 576 sheets and both printed receipt rules checked")


def coverage():
    """Every allocation, including those outside the two-person rule."""
    by_score = {}
    for ns in product(range(7), repeat=6):
        if sum(ns) != 6:
            continue
        score = sum((n-1)**2 for n in ns)
        extra = sum(comb(n-1, 2) for n in ns if n)
        check(score == 2 * (ns.count(0) + extra))
        by_score.setdefault(score, Counter())[ns.count(0)] += 1
    check(sum(sum(hist.values()) for hist in by_score.values()) == 462)
    check(by_score[0] == {0: 1})
    check(by_score[6] == {2: 60, 3: 20})
    paper = (Path(__file__).resolve().parents[1] / "RESEARCH.md").read_text(encoding="utf-8")
    printed = {}
    for line in paper.split("Trained people per shift | Total |", 1)[-1].split("\n\n", 1)[0].splitlines():
        if not line.startswith("| 0,"):
            continue
        counts, total, score, missing = line.strip("|").split("|")
        ns = tuple(map(int, counts.split(",")))
        check(len(ns) == 6 and sum(ns) == int(total) == 6)
        check(sum((n-1)**2 for n in ns) == int(score) == 6)
        check(ns.count(0) == int(missing))
        printed[ns] = int(missing)
    check(set(printed.values()) == set(by_score[6]))
    print("462 allocations checked, including both gap counts at score six")


dispatch()
coverage()

# Shortened code: compare all retained subsets in four syndrome dimensions.
for mask in range(1<<15):
    A={j for j in range(1,16) if mask>>(j-1)&1}
    for t in set(range(1,16))-A:
        direct=sum((a^b)==t for a,b in combinations(A,2))
        check(2*direct==len(A & {a^t for a in A}) and
              (len(A)<=8 or direct>0))
for r in range(2,8):
    for m in range(1<<(r-1),1<<r):
        for t in range(m+1,1<<r):
            check(sum(a<(a^t)<=m for a in range(1,m+1))==m-(1<<(r-1))+1)

# Damping, exact scaled reports p'=(X,Y)/100 and d'=D/100.
reports=set()
for x,y,z in product(range(-4,5),repeat=3):
    if x*x+y*y+z*z<=16:
        for a in range(6):
            reports.add((5*a*x,5*a*y,a*a*(4-z)))
for X,Y,D in reports:
    for b in range(6):
        direct=(D==X==Y==0) if not b else (
            (X*b)**2+(Y*b)**2+(20*b*b-5*D)**2<=(20*b*b)**2)
        criterion=(X==Y==0) if not D else (
            b>0 and b*b*(200*D-X*X-Y*Y)>=25*D*D)
        check(direct==criterion)
# Compare all pairs via the deeper report as a constructive witness, not a
# privileged origin. The square root relation is checked by squared integers.
def same_normalized(a,b,d,e):
    return ((a>0)-(a<0))==((b>0)-(b<0)) and a*a*e==b*b*d
for a,b in combinations(sorted(reports),2):
    x,y,d=a; X,Y,D=b
    compatible=not d or not D or (
        same_normalized(x,X,d,D) and same_normalized(y,Y,d,D))
    if D>d: x,y,d,X,Y,D=X,Y,D,x,y,d
    # If both north, or one north, the other report is a common preparation.
    if D==0: direct=X==Y==0
    else:
        direct=all((U==0 and u==0) or
                   (U*u>0 and U*U*d==u*u*D) for U,u in ((X,x),(Y,y)))
    check(compatible==direct)

# Strict thermal comparisons, weights powers of two. Work in scaled
# logarithms only to test all 4096 finite comparison graphs on three sites.
arcs=[(i,j) for i in range(3) for j in range(3) if i!=j]
for weights in product((None,-1,0,1),repeat=6):
    edges={arc:w for arc,w in zip(arcs,weights) if w is not None}
    cycle_ok=True
    for u,v in arcs:
        paths=[[(u,v),(v,u)],[(u,v),(v,3-u-v),(3-u-v,u)]]
        for path in paths:
            if all(e in edges for e in path) and sum(edges[e] for e in path)<=0:
                cycle_ok=False
    vals=[0,0,0]
    for _ in range(2):
        nxt=vals[:]
        for (u,v),w in edges.items(): nxt[v]=min(nxt[v],vals[u]+4*w-1)
        vals=nxt
    check(cycle_ok==all(vals[v]<vals[u]+4*w for (u,v),w in edges.items()))

# Two occasions, three encoder cells, three possible answers; a zero
# bitmask is an inhabited occasion with no valid answer.
partitions=[[(0,1,2)],[(0,1),(2,)],[(0,2),(1,)],[(1,2),(0,)],[(0,),(1,),(2,)]]
for v in product(range(8),repeat=6):
    rows=(v[:3],v[3:])
    bad=[]
    for m in range(1,8):
        if any(not any(all(not (m>>i&1) or row[i]>>ans&1
                           for i in range(3)) for ans in range(3)) for row in rows):
            bad.append(m)
    for B in partitions:
        masks=[sum(1<<i for i in b) for b in B]
        direct=all(any(all(row[i]>>ans&1 for i in b) for ans in range(3))
                   for b in B for row in rows)
        check(direct==all(not any((m&h)==h for h in bad) for m in masks))
print(f"{checks} cumulative checks; shortened leaders, damping compatibility, thermal comparisons, answer-set hyperedges")

# All error supports in the ten-place scene, not just the shortest ones.
spectra=[[0]*11 for _ in range(16)]
for mask in range(1024):
    t=0
    for a in range(1,11):
        if mask>>(a-1)&1: t^=a
    spectra[t][weight(mask)]+=1
poly=[[0]*11 for _ in range(16)]; poly[0][0]=1
for a in range(1,11):
    nxt=[row[:] for row in poly]
    for t,k in product(range(16),range(10)):
        nxt[t^a][k+1]+=poly[t][k]
    poly=nxt
check(poly==spectra and all(sum(row)==64 for row in spectra))
check(spectra[11]==[0,0,3,10,12,12,16,10,0,0,1])
check(spectra[13]==[0,0,3,9,13,15,13,7,3,1,0])
for n in range(2,13):
    Y=(1<<n)-1
    for m in range(1<<n):
        common=Y
        for i in range(n):
            if m>>i&1: common &= Y^(1<<i)
        check(bool(common)==(m!=Y))
print(f"{checks} cumulative checks; full support spectra and arbitrary arity")

# Compare the arc integral with the frequency experiment without importing
# the manuscript verifier. Integrate the two-point kernel on the circle.
def arc_points(n, shift=F(0)):
    return [((F(a,n)+shift)%1, F(1,gcd(a,n))) for a in range(n)]

def arc_square(points):
    return sum(w*v*(t*t-t+F(1,6)) for x,w in points for y,v in points
               for t in [(x-y)%1])

turn=F(1,12)
check(arc_square(arc_points(4))+arc_square(arc_points(6))==F(25,96))
check(arc_square(arc_points(4)+arc_points(6))==F(25,96))
check(arc_square(arc_points(4,turn)+arc_points(6,turn))==F(25,96))
check(arc_square(arc_points(4)+arc_points(6,turn))==F(23,64))
rows6=[arc_points(n) for n in range(1,7)]
check(sum(map(arc_square,rows6))==F(751,800))
check(arc_square(sum(rows6,[]))==F(1453,2400))
check(arc_square([p for n in range(1,7) for p in arc_points(n,F(n,2))])==F(2033,2400))
counts6=[0]*7
for d in range(6,0,-1):
    counts6[d]=1-sum(counts6[2*d::d])
check(counts6[1:]==[-1,-1,0,1,1,1])
swapped=counts6.copy()
swapped[2],swapped[4]=swapped[4],swapped[2]
check(sorted(swapped)==sorted(counts6))
check([d for d in range(1,7) if sum(swapped[d::d])!=1]==[4])

# Descend from actual masses to full grids at every denominator.
grids={}
for d in range(6,0,-1):
    mass=sum(w for row in rows6 for x,w in row if x==F(1,d)%1)
    grids[d]=mass-sum(v for h,v in grids.items() if h%d==0)
spectrum=[sum(d*w for d,w in grids.items() if k%d==0) for k in range(60)]
check(sum(spectrum[gcd(k,l)%60]**2 for k,l in product(range(60),repeat=2))
      ==3600*6*arc_square(sum(rows6,[])))
check(sum(x*x for x in spectrum)!=60*6*arc_square(sum(rows6,[])))

def norm_five_tests(k,l):
    return ((2*k-l)%5==0,(2*k+l)%5==0)

from collections import Counter
flags5=[norm_five_tests(k,l) for k,l in product(range(5),repeat=2)]
check([(2+s*1j)**4 for s in (1,-1)]==[-7+24j,-7-24j])
check([F(48,5)*(a-b) for a,b in (norm_five_tests(1,l) for l in (0,2,-2))]
      ==[0,F(48,5),-F(48,5)])
def common5(pairs):
    return Counter((a and c,b and d) for (a,b),(c,d) in pairs)
check(common5(product(flags5,repeat=2))=={(1,1):1,(1,0):24,(0,1):24,(0,0):576})
check(common5(zip(flags5,flags5))=={(1,1):1,(1,0):4,(0,1):4,(0,0):16})
print("Winding comparison verified on 3600 frequency pairs and all 625 norm-five pairs")

# At fixed residual length vary the direction. Compute the distance from
# the nearest point and the lower bound from a perpendicular vector.
for x2 in (F(0),F(1,2),F(1)):
    y2=1-x2
    nearest=F(4,25)*x2 + F(1,25)*x2 + y2
    projected=(x2+y2)**2/(4*x2+x2+y2)
    check(F(1,5)<=projected<=nearest)
    check((projected==nearest)==(x2 in (0,1)))
    if x2==F(1,2):
        check((projected,nearest)==(F(1,3),F(3,5)))
print("Fixed length, two axes and the mixed direction checked")

# Compare exact carry lifting with congruence-only admissibility.
for seam in range(-12,31):
    if seam == 0:
        continue
    for m in range(2,10):
        for result in range(-30,31):
            residues = [x for x in range(m) if (seam*x-result) % (m*abs(seam))==0]
            check(residues == ([result//seam % m] if result % seam==0 else []))
            modular = [x for x in range(m) if (seam*x-result)%m==0]
            check(len(modular)==(gcd(m,seam) if result%gcd(m,seam)==0 else 0))

# The same actual offset must fit every supplied finite parity report.
def offset_word_coeff(word):
    M,C=1,0
    for j, bit in enumerate(word):
        if bit:
            M,C=3*M,3*C+(1<<j)
    return M,C

def offset_observed(start,q,length):
    bits=[]
    for _ in range(length):
        bits.append(start%2)
        start=(3*start+q)//2 if start%2 else start//2
    return tuple(bits),start%2

def offset_requirement(start,word,terminal):
    M,C=offset_word_coeff(word)
    W=1<<len(word)
    h=2*W if terminal is not None else W
    D=(W*terminal if terminal is not None else 0)-M*start
    d=gcd(C,h)
    if D%d:
        return None
    h//=d
    return ((D//d)*pow(C//d,-1,h)%h,h) if h>1 else (0,1)

def common_offset(reports):
    v,m=1,2
    for start,word,terminal in reports:
        requirement=offset_requirement(start,word,terminal)
        if requirement is None:
            return None
        u,h=requirement
        if (u-v)%min(h,m):
            return None
        if h>m:
            v,m=u,h
    return v,m

for L in range(1,6):
    for word in product(range(2),repeat=L):
        for start in range(1,9):
            for terminal in (None,0,1):
                req=common_offset(((start,word,terminal),))
                for q in range(1,2**(L+1),2):
                    truth,final=offset_observed(start,q,L)
                    check((req is not None and (q-req[0])%req[1]==0)
                          ==(truth==word and (terminal is None or final==terminal)))
reports=[(u,(1,),b) for u in (1,3,5,7) for b in (None,0,1)]
for group in product(reports,repeat=3):
    req=common_offset(group)
    for q in range(1,8,2):
        check((req is not None and (q-req[0])%req[1]==0)
              ==all(offset_observed(u,q,len(w))[0]==w and
                     (b is None or offset_observed(u,q,len(w))[1]==b) for u,w,b in group))
check(common_offset(((1,(1,),0),(3,(1,),0))) is None)
print(f"{checks} cumulative checks; exact carry residue and common-offset parity reports")

# Exact joint traces: compare convolution with direct admitted choices.
mark_sets = [tuple(x for i, x in enumerate((-1, 0, 2)) if mask & (1 << i))
             for mask in range(1, 8)]
trace_weights = list(product(range(-1, 2), repeat=2))
for A, B in product(mark_sets, repeat=2):
    for u, v in product(trace_weights, repeat=2):
        poly = Counter({(0, 0): 1})
        for domain, weight in ((A, u), (B, v)):
            extended = Counter()
            for (x, y), multiplicity in poly.items():
                for a in domain:
                    extended[x + weight[0]*a, y + weight[1]*a] += multiplicity
            poly = extended
        direct = Counter((u[0]*a+v[0]*b, u[1]*a+v[1]*b)
                         for a, b in product(A, B))
        check(poly == direct)
totals = Counter(2*a+3*b for a, b in product(range(3), repeat=2))
check(totals == {0:1, 2:1, 3:1, 4:1, 5:1, 6:1, 7:1, 8:1, 10:1})
check([(a, b, 2*a+3*b) for a, b in product(range(3), repeat=2)
       if (2*a+3*b-9)%2 == (2*a+3*b-9)%3 == 0] == [(0, 1, 3)])
for q in range(1, 100, 2):
    a, b, c = ((3*u+q)//2 for u in (1, 3, 5))
    check(2*b == a+c and 2*(a+b+c) == 27+3*q)
print(f"{checks} cumulative checks; nonuniform simultaneous trace fibres")

# Whole winning sets given all ties, not a selected winning index.
def returned_winners(scores, selected):
    return frozenset(i for i in selected if all(scores[i] >= scores[j] for j in selected))

row_selections = [frozenset(i for i in range(4) if mask & (1 << i))
                  for mask in range(1, 16)]
for selection_family in combinations(row_selections, 3):
    observed = {}
    for scores in product(range(4), repeat=4):
        reports = tuple(returned_winners(scores, s) for s in selection_family)
        observed.setdefault(reports, set()).add(returned_winners(scores, range(4)))
    for reports, actual in observed.items():
        classes = [{i} for i in range(4)]
        for winners in reports:
            joined = [c for c in classes if c & winners]
            classes = [c for c in classes if not c & winners] + [set().union(*joined)]
        unbeaten = [c for c in classes if all(not c & (s-w)
                    for s, w in zip(selection_family, reports))]
        predicted = {frozenset().union(*group) for k in range(1, len(unbeaten)+1)
                     for group in combinations(unbeaten, k)}
        check(predicted == actual)

# Whole Hamming admission sizes, and exact count per native vacancy support.
for r in range(2, 5):
    n = (1 << r)-1
    actual = Counter()
    for bits in product((0, 1), repeat=n):
        syndrome = 0
        for i, bit in enumerate(bits, 1):
            if bit:
                syndrome ^= i
        if syndrome == 0:
            actual[sum(bits)] += 1
    for k in range(n+1):
        signed = sum((-1)**j*comb(1 << (r-1), j)*comb((1 << (r-1))-1, k-j)
                     for j in range(k+1))
        check((1 << r)*actual[k] == comb(n, k)+n*signed)

def column_count(b, total, participants):
    if participants == 0:
        return int(total == 0)
    return sum(column_count(b, total-d, participants-1) for d in range(b))

for b in (2, 3):
    for k in (1, 2, 3):
        marks = tuple(product(range(b), repeat=2))
        actual = Counter((sum(x[0] for x in group), sum(x[1] for x in group),
                          sum(x != (0, 0) for x in group))
                         for group in product(marks, repeat=k))
        for x, y in product(range(k*(b-1)+1), repeat=2):
            for m in range(k+1):
                exact = comb(k, m)*sum((-1)**(m-h)*comb(m, h)*column_count(b, x, h)
                                         *column_count(b, y, h) for h in range(m+1))
                check(exact == actual[x, y, m])
print(f"{checks} cumulative checks; winning sets, admitted sizes and vacancy counts")

# Complete independent-bit syndrome invariants, including erased characters.
for hs in product(range(4), repeat=3):
    by_signature, by_law = {}, {}
    for ps in product(range(5), repeat=3):
        U = {0}
        for h, p in zip(hs, ps):
            if p == 2:
                U |= {u ^ h for u in U}
        rep = lambda h: min(u ^ h for u in U)
        groups, sign = [F(1)] * 4, 0
        mass = [1, 0, 0, 0]
        for h, p in zip(hs, ps):
            mass = [(4-p)*mass[s] + p*mass[s^h] for s in range(4)]
            h = rep(h)
            if h:
                groups[h] *= abs(F(2-p, 2))
                if p > 2:
                    sign ^= h
        signature = (frozenset(U), tuple(groups), sign)
        law = tuple(mass)
        check(by_signature.setdefault(signature, law) == law)
        check(by_law.setdefault(law, signature) == signature)

print(f"{checks} cumulative checks; complete syndrome invariants")

# A specified eventual report: exact positive offsets versus actual iterates.
def word_end(u, q, word):
    for bit in word:
        if u%2 != bit:
            return None
        u = (3*u+q)//2 if bit else u//2
    return u

words_a = [w for L in range(3) for w in product(range(2), repeat=L)]
words_w = [w for L in range(1, 6) for w in product(range(2), repeat=L)]
for a, w in product(words_a, words_w):
    Ma, Ca = offset_word_coeff(a)
    M, C = offset_word_coeff(w)
    D = (1<<len(w))-M
    for q in range(1, 16, 2):
        v = F(q*C, D)
        u = F(q*((1<<len(a))*C-D*Ca), D*Ma)
        admitted = v>0 and u>0 and u.denominator==v.denominator==1
        if admitted:
            check(word_end(int(u), q, a)==v and word_end(int(v), q, w)==v)
        for x in range(1, 6):
            y = word_end(x, q, a)
            check((y is not None and word_end(y, q, w)==y)==(admitted and x==u))

# Noncommuting group-valued links: distances across all four-vertex graphs.
from itertools import permutations
S3 = list(permutations(range(3)))
gm = [[S3.index(tuple(p[z] for z in q)) for q in S3] for p in S3]
gi = [row.index(0) for row in gm]
edges4 = list(combinations(range(4), 2))
coherent = [tuple(gm[g[v]][gi[g[u]]] for u, v in edges4)
            for tail in product(range(6), repeat=3) for g in [(0,)+tail]]
for mask in range(1, 64):
    J = [j for j in range(6) if (mask>>j)&1]
    cut = min(sum(((U>>edges4[j][0])^(U>>edges4[j][1]))&1 for j in J)
              for U in range(1, 15))
    if cut:
        distance = min(sum(a[j]!=b[j] for j in J)
                       for a,b in combinations(coherent, 2))
        check(distance == cut)
print(f"{checks} cumulative checks; eventual reports and noncommuting fault cuts")

# Arbitrary digit marks and all gap arrangements; direct integer block reading.
for b in range(2, 6):
    for n in range(1, 6):
        for ds in product(range(b), repeat=n):
            for gaps in product((0,1), repeat=n-1):
                actual, block = 0, ds[0]
                for i, g in enumerate(gaps):
                    if g:
                        block = b*block + ds[i+1]
                    else:
                        actual += block
                        block = ds[i+1]
                actual += block
                predicted = sum(ds) + (b-1)*sum(
                    ds[i]*b**(j-i)*prod(gaps[i:j+1])
                    for i in range(n-1) for j in range(i,n-1))
                check(actual == predicted)

# Modular image sizes and modular homology of integral Smith blocks.
for p in (2,3,5):
    for k in (1,2,3):
        q = p**k
        kernels = [sum((p**e*x)%q==0 for x in range(q)) for e in range(5)]
        for es in product(range(5), repeat=3):
            a,b,c = (kernels[e] for e in es)
            groups = (a,a*b,b*c,c)
            previous = 1
            for i, value in enumerate(groups):
                returned = value // previous
                check(value==previous*returned and returned==(
                    p**min(k,es[i]) if i<3 else 1))
                previous = returned
            check(prod(q//kernels[e] for e in es)==
                  p**sum(max(0,k-e) for e in es))

# Positive shear energy Gram rank; rational z=e^(-2 nu t) in (0,1].
for n in range(1,6):
    for m in range(1,5):
        for shift in (1,2,3):
            z = [F(i*i+shift, 40) for i in range(n)]
            G = [[sum(j*(x*y)**(j*j) for j in range(1,m+1))
                  for y in z] for x in z]
            for k in range(1,n+1):
                check((determinant([row[:k] for row in G[:k]])>0)==(k<=m))
print(f"{checks} cumulative checks; arbitrary digit blocks, modular group profiles and positive shear Gram ranks")

# Many actual one-odd Collatz cycles coexist at the same odd offset.
for mask in range(1,256):
    lengths = [k for k in range(2,10) if mask & (1<<(k-2))]
    q = lcm(*(2**k-3 for k in lengths))
    occupied = set()
    for k in lengths:
        u = q//(2**k-3)
        x = u
        for j in range(k):
            check(x not in occupied and x%2 == (j==0))
            occupied.add(x)
            x = (3*x+q)//2 if x%2 else x//2
        check(x==u)
print(f"{checks} cumulative checks; simultaneous one-odd cycle realizations")


# Irregular spacing records: the actual simultaneous count, including unknown radix.
def block_read(b, ds, gaps):
    total, block = 0, ds[0]
    for d, g in zip(ds[1:], gaps):
        if g:
            block = b*block+d
        else:
            total, block = total+block, d
    return total+block

admitted = [(b, ds) for b in (2, 3) for ds in product(range(b), repeat=3)
            if tuple(block_read(b, ds, g) for g in ((1,0), (0,1))) == (9,7)]
check(admitted == [(3,(2,1,2))])
for n in range(1,5):
    gaps = list(product((0,1), repeat=n-1))
    for k in range(1, len(gaps)+1):
        for records in combinations(gaps, k):
            for b in (2,3,4):
                ws = [tuple(b**next((j for j,g in enumerate(row[i:]) if g == 0),
                                    len(row[i:])) for row in records) for i in range(n)]
                poly = Counter({(0,)*k: 1})
                for w in ws:
                    new = Counter()
                    for values,count in poly.items():
                        for d in range(b):
                            new[tuple(v+d*a for v,a in zip(values,w))] += count
                    poly = new
                actual = Counter(tuple(block_read(b,ds,g) for g in records)
                                 for ds in product(range(b), repeat=n))
                check(poly == actual)
                check(all((v-values[0])%(b-1)==0 for values in actual for v in values))
                free = sum(all(wj==1 for wj in w) for w in ws)
                for t in range(b):
                    check(actual[(t,)*k] == comb(t+free-1,free-1))

# Common divisor along actual odd-offset iterates and arbitrary starting values.
for q in range(1,102,2):
    for u in range(1,102):
        x, power = u, 1
        for t in range(51):
            check(gcd(x,q)==gcd(power*u,q))
            if x%2:
                power = (3*power)%q
                x = (3*x+q)//2
            else:
                x //= 2

# Sharpness for positive Stieltjes records: signed residues of a rational function
# with arbitrary uneven positive zeros and distinct nonnegative support locations.
for m in range(1,7):
    xs = [i*i+i+1 for i in range(2*m)]
    locations = [i*i+2*i for i in range(2*m+1)]
    weights = [F(prod(-l-x for x in xs), prod(z-l for z in locations if z!=l))
               for l in locations]
    check(sum(w>0 for w in weights)==m+1 and sum(w<0 for w in weights)==m)
    for x in xs:
        check(sum(w/(x+l) for l,w in zip(locations,weights)) == 0)
    x = xs[-1]+1
    check(sum(w/(x+l) for l,w in zip(locations,weights)) != 0)
print(f"{checks} cumulative checks; irregular spacing, common divisors and sharp positive-mixture ambiguity")



# Algebraic support: positive shifted companion form certifies without
# rational-root extraction; two negative directions can hide in a determinant.
for s in ((2,4,12,40,136), (2,1,5,7,17)):
    H0 = [[F(s[i+j]) for j in range(2)] for i in range(2)]
    H1 = [[F(s[i+j+1]) for j in range(2)] for i in range(2)]
    check(determinant(H0)>0)
    if s[1]==4:
        check(determinant(H1)==16)
        check(all(s[i+2]==4*s[i+1]-2*s[i] for i in range(3)))
        check([sum(comb(i,j)*s[j] for j in range(i+1))*(-1)**(4-i)
               for i in range(4,-1,-1)]==[386,-90,22,-6,2])
    else:
        check(determinant(H1)==-18)
        check(all(s[i+2]==s[i+1]+2*s[i] for i in range(3)))
        check([sum(comb(i,j)*2**(i-j)*s[j] for j in range(i+1))*(-1)**(4-i)
               for i in range(4,-1,-1)]==[257,-65,17,-5,2])
# Positive determinant for two negative eigenvalues is not PSD.
Hnegative = [[F((-2)**(i+j+1)+(-1)**(i+j+1)) for j in range(2)] for i in range(2)]
check(Hnegative[0][0]<0 and determinant(Hnegative)>0)
print(f"{checks} cumulative checks; algebraic positive support and determinant-sign failing twin")


# Torsion downstairs: the same reduced images, distinct internal doubled images.
G1={(j,0) for j in range(4)}
G2=set(product((0,2),range(2)))
for G in (G1,G2):
    check(len({(a%2,b) for a,b in G})==2 and len(G)==4)
check(len({(2*a%4,2*b%2) for a,b in G1})==2)
check(len({(2*a%4,2*b%2) for a,b in G2})==1)

# Two different integral differentials coincide at every supplied modulus.
for moduli in ((2,4,3),(5,9,16),(7,11,13,17)):
    L=lcm(*moduli)
    check(L!=0 and all(all((L*x)%m==0 for x in range(m)) for m in moduli))

# Actual complex disk centers with rational coordinates: all two-neighbor
# restrictions feasible, but the weighted squared distance excludes the whole.
radius=F(24,49)
centers=[(F(25,49),F(0)),(F(-15,49),F(20,49)),(F(-15,49),F(-20,49))]
weights=[F(3,8),F(5,16),F(5,16)]
for u,v in combinations(centers,2):
    check(sum((a-b)**2 for a,b in zip(u,v))<=4*radius**2)
check([sum(w*c[j] for w,c in zip(weights,centers)) for j in (0,1)]==[0,0])
check(sum(w*sum(x*x for x in c) for w,c in zip(weights,centers))==F(625,2401)>radius**2)

# Independent AND output classes: enumerate every nonzero XOR, confirm
# nonzero polar form and scalar rank 2, while common x_1=0 restriction suffices.
for n in range(2,8):
    words=range(1<<n)
    for mask in range(1,1<<(n-1)):
        def f(x):
            return (x&1)*(bin((x>>1)&mask).count('1')%2)
        polars={tuple(f(u^v)^f(u)^f(v)^f(0) for v in words) for u in words}
        check(len(polars)==4)
        check(all(f(x)==0 for x in words if x%2==0))
    check(len({tuple((x&1)*(bin((x>>1)&mask).count('1')%2) for x in words)
               for mask in range(1<<(n-1))})==1<<(n-1))
print(f"{checks} cumulative checks; torsion downstairs, indistinguishable complexes, joint contacts and quadratic outputs")


# Range-dependent continuation: retain directional witnesses even when
# their resultant agrees. All ternary binary incidence scenes, not just
# Cartesian products of independently admitted pair relations.
def occurrence_fibres(records, readings):
    """Every reading of the same labelled occurrences, including equal rows."""
    fibres = {name: {} for name in readings}
    for uid, record in records.items():
        for name, read in readings.items():
            fibres[name].setdefault(read(record), {})[uid] = record
    return fibres


def range_return(rows, admitted):
    """Set projection for ternary relations only. Preserve occurrences upstream."""
    inside, outside = {}, {}
    for x, y, z in rows:
        target = inside if y in admitted else outside
        target.setdefault((x, z), set()).add(y)
    return inside, outside

for mask in range(256):
    rows = {row for i, row in enumerate(product(range(2), repeat=3))
            if mask & (1 << i)}
    for c in range(4):
        admitted = {y for y in range(2) if c & (1 << y)}
        inside, outside = range_return(rows, admitted)
        reconstructed = {(x,y,z) for table in (inside,outside)
                         for (x,z), witnesses in table.items() for y in witnesses}
        check(reconstructed == rows)
        for x,z in product(range(2), repeat=2):
            a = inside.get((x,z), set())
            b = outside.get((x,z), set())
            check(not a & b)
            check(a | b == {y for u,y,v in rows if (u,v)==(x,z)})

# A locally attained resultant does not exclude another directional witness
# or another resultant. Re-enter both through a further typed relation.
rows = {(0,-1,0),(0,1,0),(0,2,3)}
inside,outside = range_return(rows,{1})
check(inside == {(0,0):{1}})
check(outside == {(0,0):{-1},(0,3):{2}})
next_relation = {(0,4),(0,5),(3,5),(3,6)}
continued = {(x,y,z,w) for x,y,z in rows for v,w in next_relation if z==v}
check(len(continued)==6)
check({w for x,y,z,w in continued if y==1}=={4,5})
check({w for x,y,z,w in continued if y!=1}=={4,5,6})
print(f"{checks} cumulative checks; range-dependent directional resultant return")


# Variable-place carry: construct actual occurrences before reading intervals.
def interval_return(bs, ds):
    if len(bs) != len(ds):
        raise ValueError("one difference per place")
    P, D = 1, 0
    for b,d in zip(bs,ds):
        P,D = b*P,b*D+d
    return P,D

for bs in product((-2,0,1,2,3), repeat=3):
    for cs in product(range(-2,3), repeat=4):
        ds = tuple(b*x-y for b,x,y in zip(bs,cs,cs[1:]))
        P,D = interval_return(bs,ds)
        check(P*cs[0]-D == cs[-1])
        for j in range(4):
            A,B = interval_return(bs[:j],ds[:j])
            E,Fd = interval_return(bs[j:],ds[j:])
            check((E*A,E*B+Fd)==(P,D))
            check(A*cs[0]-B==cs[j])
# Same endpoint relation, distinct interior carries.
check(interval_return((2,3),(0,0)) == interval_return((2,3),(1,-3)))
for x in range(-5, 6):
    paths = []
    for ds in ((0,0),(1,-3)):
        path = [x]
        for b,d in zip((2,3),ds):
            path.append(b*path[-1]-d)
        paths.append(path)
    check(paths == [[x,2*x,6*x],[x,2*x-1,6*x]])
print(f"{checks} cumulative checks; variable-place carry and interval subdivision")

# Changing the odd rule at each native time: generate the whole cylinder.
def offset_path_cylinder(word, offsets):
    """All occurrence rows have the form base[j] + stride[j] * k."""
    if len(word) != len(offsets) or any(p not in (0,1) for p in word):
        raise ValueError("one parity per time")
    if any(q%2 == 0 for q in offsets):
        raise ValueError("odd offsets required")
    base, stride = [0], [1]
    for bit, q in zip(word, offsets):
        digit = (bit - base[-1]) % 2  # The terminal stride is odd.
        base = [x + s*digit for x,s in zip(base,stride)]
        stride = [2*s for s in stride]
        a = 3 if bit else 1
        base.append((a*base[-1] + bit*q)//2)
        stride.append(a*stride[-1]//2)
    return base, stride

def timed_path(start, offsets):
    path, word = [start], []
    for q in offsets:
        x=path[-1]
        word.append(x%2)
        path.append((3*x+q)//2 if x%2 else x//2)
    return path, tuple(word)

for L in range(1,5):
    N=1<<L
    for offsets in product((-5,1,5,7), repeat=L):
        for word in product(range(2), repeat=L):
            base,stride=offset_path_cylinder(word,offsets)
            check(0<=base[0]<N and stride[0]==N)
            for k in (-4,-1,0,1,8):
                path=[x+s*k for x,s in zip(base,stride)]
                check(timed_path(path[0],offsets)==(path,word))

# Equal endpoint law and, at the representative, equal unordered directed
# edges. Neither supplies the direction of the third native step.
qa,qb=(1,1,5,1),(5,1,1,1)
ba,sa=offset_path_cylinder((1,0,1,0),qa)
bb,sb=offset_path_cylinder((1,0,0,1),qb)
check((ba,sa)==([1,2,1,4,2],[16,24,12,18,9]))
check((bb,sb)==([1,4,2,1,2],[16,24,12,6,9]))
check(sorted(zip(ba,ba[1:]))==sorted(zip(bb,bb[1:])))
check((ba[3]-ba[2],sa[3]-sa[2])==(3,6))
check((bb[3]-bb[2],sb[3]-sb[2])==(-1,-6))
print(f"{checks} cumulative checks; changing offset cylinders and native-time direction")

# Disjoint time windows are composed at their shared native occurrence.
# The terminal stride is odd, the next start stride is a power of two.
def join_offset_windows(left,right):
    v,s=left
    r,t=right
    N=t[0]
    d=((r[0]-v[-1])*pow(s[-1],-1,N))%N if N>1 else 0
    h=(v[-1]+s[-1]*d-r[0])//N
    return ([x+a*d for x,a in zip(v,s)]+
            [x+a*h for x,a in zip(r[1:],t[1:])],
            [a*N for a in s]+[a*s[-1] for a in t[1:]])

# Build parameter ranges by pulling each bound back to the joined start.
# lo/hi=None are unbounded; None return means empty.
def offset_range(bounds):
    lo=hi=None
    for a,b,lower,upper in bounds:
        if b==0:
            if (lower is not None and a<lower) or (upper is not None and a>upper):
                return None
            continue
        if b<0:
            a,b,lower,upper=-a,-b,(-upper if upper is not None else None),(-lower if lower is not None else None)
        if lower is not None:
            L=-((a-lower)//b)
            lo=L if lo is None else max(lo,L)
        if upper is not None:
            H=(upper-a)//b
            hi=H if hi is None else min(hi,H)
        if lo is not None and hi is not None and lo>hi:
            return None
    return lo,hi

# Empty windows are identities. Split arbitrary words, including negative
# schedules; both parenthesizations are literally the canonical whole path.
for L in range(1,5):
    for offsets in product((-5,1,5,7),repeat=L):
        for word in product(range(2),repeat=L):
            whole=offset_path_cylinder(word,offsets)
            for i in range(L+1):
                for j in range(i,L+1):
                    A=offset_path_cylinder(word[:i],offsets[:i])
                    B=offset_path_cylinder(word[i:j],offsets[i:j])
                    C=offset_path_cylinder(word[j:],offsets[j:])
                    check(join_offset_windows(join_offset_windows(A,B),C)==whole)
                    check(join_offset_windows(A,join_offset_windows(B,C))==whole)
check(offset_range(((3,6,1,None),))==(0,None))
check(offset_range(((-1,-6,1,None),))==(None,-1))
for coeffs in product(range(-3,4),repeat=4):
    a,b,c,d=coeffs
    for lower,upper in ((None,-1),(0,None),(-1,2),(None,None)):
        bounds=((a,b,lower,upper),(c,d,-2,3))
        window=offset_range(bounds)
        for k in range(-7,8):
            read=window is not None and (window[0] is None or k>=window[0]) and (window[1] is None or k<=window[1])
            truth=all((low is None or low<=u+v*k) and (high is None or u+v*k<=high)
                      for u,v,low,high in bounds)
            check(read==truth)
print(f"{checks} cumulative checks; exact timed-window joins and joint parameter ranges")


# Recover time-indexed offsets directly from native endpoints.
for length in range(1, 6):
    scale = 4**(length-1)
    for schedule in product((-3, 1, 5), repeat=length):
        contrasts = [0]*length
        total = 0
        for word in product((0, 1), repeat=length):
            path, strides = offset_path_cylinder(word, schedule)
            torque = 2**length * path[-1] - strides[-1] * path[0]
            total += torque
            for t, bit in enumerate(word):
                contrasts[t] += (2*bit-1)*torque
        # Every omitted coordinate, using only the others.
        relation = [-2**(length-1)] + [2**t for t in range(length)]
        readings = [total] + contrasts
        for missing, coefficient in enumerate(relation):
            partial = sum(c*y for j,(c,y) in enumerate(zip(relation, readings))
                          if j != missing)
            value, rem = divmod(-partial, coefficient)
            check(rem == 0 and value == readings[missing])
        recovered = []
        for contrast in contrasts[:-1]:
            q, rem = divmod(2*contrast-scale*sum(recovered), 2*scale)
            check(rem == 0)
            recovered.append(q)
        check(total % scale == 0)
        recovered.append(total//scale-sum(recovered))
        check(tuple(recovered) == schedule)
        check(2*contrasts[-1] == total + scale*recovered[-1])

for seam, expected in [('a', (1,2,1)), ('b', (1,2,2))]:
    left = [('a',0), ('b',1), ('b',1)]
    right = [('a',0), ('b',1), (seam,2)]
    classes = [max(i,j) for s,i in left for t,j in right if s == t]
    check(tuple(classes.count(i) for i in range(3)) == expected)
for places in product((-2,0,3), repeat=4):
    for diff in product(range(-2,3), repeat=4):
        h = [0]
        for b,d in zip(places,diff):
            h.append(b*h[-1]-d)
        moves = [0]*4
        for i in range(1,4):
            moves[i-1] -= h[i]
            moves[i] += places[i]*h[i]
        check((tuple(moves) == diff) == (h[-1] == 0))
print(f"{checks} cumulative checks; timed torque inversion, seam multiplicity and hidden cuts")

# Four windows around a circuit. Each local row has its own occurrence id.
# The final cut must agree with the initial one. Preserve parallel incidents.
def circuit(windows):
    partial = {(): ()}
    for window in windows:
        partial = {ids+(uid,): path+((a,b),)
                   for ids,path in partial.items()
                   for uid,(a,b) in enumerate(window)
                   if not path or path[-1][1] == a}
    return {ids:path for ids,path in partial.items() if path[-1][1] == path[0][0]}


same = ((0,0),(1,1))
swap = ((0,1),(1,0))
parallel = same + ((0,0),)
for windows in product((same,swap,parallel, same+swap), repeat=4):
    histories = circuit(windows)
    for shift in range(4):
        rotated = circuit(windows[shift:]+windows[:shift])
        check(rotated == {k[shift:]+k[:shift]: v[shift:]+v[:shift]
                          for k,v in histories.items()})
    groups = occurrence_fibres(histories, {i:lambda path,i=i:path[i] for i in range(4)})
    for i, table in groups.items():
        check({k:v for bucket in table.values() for k,v in bucket.items()} == histories)
        for row in windows[i]:
            check(table.get(row,{}) == {k:v for k,v in histories.items() if v[i]==row})
check(len(circuit((parallel,)*4)) == 17)
check(not circuit((same,same,same,swap)))
print(f"{checks} cumulative checks; all incident fibres and all cyclic cuts")

# A parity relation can be generated in four directions.
def complete_decisions(bits, dependent):
    return tuple(bit if i != dependent else (sum(bits)-bit) % 2
                 for i,bit in enumerate(bits))


decisions = list(product(range(2), repeat=4))
closed = {row for row in decisions if sum(row) % 2 == 0}
for dependent in range(4):
    check({complete_decisions(row, dependent) for row in decisions} == closed)
    for row in closed:
        for i in range(4):
            changed = tuple(b ^ (i == j) for j,b in enumerate(row))
            after = complete_decisions(changed, dependent)
            check({j for j in range(4) if after[j] != row[j]} == ({i} ^ {dependent}))
            check(changed not in closed and after in closed)
print(f"{checks} cumulative checks; identical histories with different rules of change")

# A rule can be a premise. All labels here are optional sources.
# An antichain retains minimal source sets. Distinct proofs with the same
# support remain distinct in the proof tree, which this projection forgets.
def minimal_supports(labels, rules):
    families = {x: {frozenset([x])} for x in labels}
    while True:
        nxt = {x: set(family) for x,family in families.items()}
        for premises, conclusion in rules:
            for choices in product(*(families[p] for p in premises)):
                nxt[conclusion].add(frozenset().union(*choices))
        nxt = {x: {s for s in sets if not any(t < s for t in sets)}
               for x,sets in nxt.items()}
        if nxt == families:
            return nxt
        families = nxt


def forward_closure(given, rules):
    current = set(given)
    while True:
        before = len(current)
        for premises, conclusion in rules:
            if set(premises) <= current:
                current.add(conclusion)
        if len(current) == before:
            return current


labels = tuple("abrc")
scheme = [('a','b'), ('b','a'), ('ab','r'), ('ar','c'), ('b','c'),
          ('c','r'), ('','a'), ('rr','c')]
for mask in range(1 << len(scheme)):
    rules = [rule for j,rule in enumerate(scheme) if mask & (1 << j)]
    minimal = minimal_supports(labels,rules)
    for kept in product((False,True),repeat=len(labels)):
        present = {k for k,keep in zip(labels,kept) if keep}
        reached = forward_closure(present,rules)
        for t in labels:
            check((t in reached) == any(s <= present for s in minimal[t]))
            check((t not in reached) == all(s & (set(labels)-present) for s in minimal[t]))
check(forward_closure([],scheme[:2]) == set())
check(forward_closure('a',scheme[:2]) == {'a','b'})
check(forward_closure('a',scheme[:4]) == set(labels))
check('c' not in forward_closure('a',[scheme[0],scheme[1],scheme[3]]))

# Compare every pair of binary bracketings at every ordered triple.
# The section can change at each incidence. Reuse a single value at each seam.
for bx,by,bz,bu,bv,bt in product((-1,0,1),repeat=6):
    for x,y,z in product(range(3),repeat=3):
        X,Y,Z = x+3*bx,y+3*by,z+3*bz
        U,V = (x+y)%3+3*bu,(y+z)%3+3*bv
        T = (x+y+z)%3+3*bt
        left = (X+Y-U,U+Z-T)
        right = (Y+Z-V,X+V-T)
        check(sum(left)==sum(right)==X+Y+Z-T)
        # Shift only one copy of the shared occurrence.
        check(left[0]+(U+3+Z-T)==sum(right)+3)
print(f"{checks} cumulative checks; rule premises, joint withdrawal and displaced carries")
def check_cross_scene_returns():
    from itertools import combinations, product
    from math import gcd
    weight = getattr(int, "bit_count", lambda x: bin(x).count("1"))
    # Verify the joint refresh law by enumerating independent replacement values.
    for n in range(1, 5):
        masks = range(1 << n)
        for law in ([int(weight(s)==1) for s in masks],
                    [int(s in (0, 2**n-1)) for s in masks],
                    [s+1 for s in masks]):
            eigen = []
            for a in masks:
                total = sum(w * (-1)**weight(a & s & y)
                            for s,w in enumerate(law) for y in masks)
                check(total == len(masks)*sum(w for s,w in enumerate(law) if not a & s))
                eigen.append(total//len(masks))
            for s in masks:
                check(sum((-1)**weight(s ^ t)*eigen[(len(masks)-1)^t]
                          for t in masks if t & s == t) == law[s])
            check(max(eigen[1:]) == max(eigen[1<<i] for i in range(n)))

    # Affine cells on three bits. Vary every subset of disjoint two-point cells.
    for direction in range(1,8):
        cells = [{x,x^direction} for x in range(8) if x < (x^direction)]
        for mask in range(16):
            parts = [c for j,c in enumerate(cells) if mask >> j & 1]
            accepted = set().union(*parts)
            counts = []
            for d in range(8):
                pairs = sum(len(a & {x^d for x in b}) for a,b in product(parts,repeat=2))
                check(pairs == sum((x^d) in accepted for x in accepted))
                counts.append(pairs)
            check(sum(counts)==len(accepted)**2)
            for e in range(1,8):
                D = sorted({0,1,e,1^e})
                survivors = sum(all(x^d in accepted for d in D) for x in accepted)
                joint = sum(len(set.intersection(*[{x^d for x in c} for c,d in zip(assign,D)]))
                            for assign in product(parts,repeat=len(D)))
                check(joint==survivors and joint%len(D)==0)

    # Cyclic reductions attain the full depth loss in a tower.
    for p in (2,3,5):
        for k,a,b in product((1,2),range(3),range(3)):
            modulus = p**(k+a+b)
            lifts = range(1,modulus,p**k)
            check(all(gcd(x,modulus)==1 for x in lifts))
            for j in range(1,k+1):
                roots = sum((x*p**j)%p**k==0 for x in range(modulus))
                check(roots==p**(j+a+b))

    # Compare boundary contributions on every level, before and after summing.
    for a,b,c,d in product(range(5),repeat=4):
        balance = [(a>r)+(c>r)-(b>r)-(d>r) for r in range(5)]
        check((max(balance)<=0)==all(x<=y for x,y in zip(sorted((a,c)),sorted((b,d)))))
        check(sum(balance)==a+c-b-d)

    # Spanning trees on four labelled vertices. Compute unit-demand flows by
    # summing the oriented paths from every nonroot vertex to the root.
    trees_seen = set()
    for tree in combinations(combinations(range(4),2),3):
        parent = {0:None}
        for _ in range(3):
            for u,v in tree:
                if u in parent and v not in parent:
                    parent[v] = u
                elif v in parent and u not in parent:
                    parent[u] = v
        if len(parent) != 4:
            continue
        flow = {}
        for v in (1,2,3):
            while v:
                u = parent[v]
                edge = tuple(sorted((v,u)))
                flow[edge] = flow.get(edge,0) + (1 if v<u else -1)
                v = u
        check({e for e,t in flow.items() if t}==set(tree))
        trees_seen.add(tuple(sorted(flow.items())))
    check(len(trees_seen)==16)
    # All observed subsets, all pairs of routes, and all nonempty even
    # subgraphs (in K4 these are exactly the simple cycles).
    edges = set(combinations(range(4),2))
    cycles = [set(c) for k in (3,4) for c in combinations(edges,k)
              if all(sum(v in e for e in c)%2==0 for v in range(4))]
    check(len(cycles)==7)
    for size in range(7):
        for S in combinations(edges,size):
            distance = min(sum(f.get(e,0)!=g.get(e,0) for e in S)
                           for f,g in combinations(list(map(dict,trees_seen)),2))
            check(distance == min(len(c.intersection(S)) for c in cycles))
    # Independent construction of binary right inverses. Keep each channel
    # as a record across three probes. Test every coordinate deletion.
    def syn(w):
        y = 0
        for j in range(7):
            if w>>j&1:
                y ^= j+1
        return y
    code = [w for w in range(128) if not syn(w)]
    circuits = [w for w in code if w and not any(0<v<w and v&w==v for v in code)]
    tables = []
    for basis in range(128):
        if weight(basis)!=3:
            continue
        b = {syn(w):w for w in range(128) if not w&~basis}
        if len(b)==8:
            tables.append(tuple(b[t] for t in (1,2,4)))
    check(len(tables)==28 and len(circuits)==14)
    for mask in range(128):
        d = min(weight(mask & ((x^a)|(y^b)|(z^c)))
                for (x,y,z),(a,b,c) in combinations(tables,2))
        check(d==min(weight(w & mask) for w in circuits))
    # Three linear channels on code differences, each comparing two places.
    pairs = next((a,b,c) for a,b,c in combinations(range(1,128),3)
                 if all(weight(m)==2 for m in (a,b,c)) and
                 all(any(weight(w&m)%2 for m in (a,b,c)) for w in circuits))
    check(all(not any(weight(w&m)%2 for m in pairs) for w in (0,127)))
    print(f"{checks} cumulative checks; response laws, witness changes, lift depth, levels and trees")

    # One shared experiment. Evaluate by ordered pairs and by labelled characters.
    for mask in range(256):
        accepted = [x for x in range(8) if mask >> x & 1]
        modes = [sum((-1)**weight(x&a) for x in accepted) for a in range(8)]
        for s in range(8):
            pairs = sum(not (x^y) & ~s for x,y in product(accepted,repeat=2))
            check(pairs*8 == (1<<weight(s))*sum(m*m for a,m in enumerate(modes) if not a&s))
    print(f"{checks} cumulative checks; joint acceptance by both native calculations")


check_cross_scene_returns()


def boundary_rules(vocabulary, exposed, rules):
    supports = minimal_supports(vocabulary, rules)
    return [(s, y) for y in exposed for s in supports[y]
            if s <= exposed and y not in s]


def check_returned_rules():
    boundary = set("abcd")
    first = [('a','p'), ('p','b'), ('c','q'), ('q','d')]
    second = [('b','c')]
    narrow = boundary_rules('abcdpq', set('ad'), first)
    check('d' not in forward_closure('a', narrow + second))
    check('d' in forward_closure('a', boundary_rules('abcdpq', boundary, first) + second))
    # Joint premises, private cycles, rules that require a return, and facts.
    def variants(vocabulary, candidates):
        for mask in range(1 << len(candidates)):
            rules = [r for j,r in enumerate(candidates) if mask & (1 << j)]
            yield rules, boundary_rules(vocabulary, boundary, rules)
    left = list(variants('abcdpq', first + [('b','p'), ('ac','d'), ('','p')]))
    right = list(variants('abcdx', [('b','x'), ('x','c'), ('d','a'), ('bc','a'), ('','b')]))
    for (l,lr),(r,rr) in product(left,right):
        grouped = boundary_rules('abcd', set('ad'), lr + rr)
        for i in range(16):
            given = {x for j,x in enumerate('abcd') if i & (1 << j)}
            direct = forward_closure(given,l+r)
            check(forward_closure(given,lr+rr) == direct & boundary)
            if given <= set('ad'):
                check(forward_closure(given,grouped) == direct & set('ad'))
    print(f"{checks} cumulative checks; shared premises and regrouping")


check_returned_rules()


def check_joint_instruments():
    weight = getattr(int, "bit_count", lambda x: bin(x).count("1"))
    # All homomorphisms between the indicated cyclic 2-groups.
    for a,b in product(range(1,5),repeat=2):
        for g in range(2**b):
            if (g<<a) % (2**b):
                continue
            def order_depth(x):
                return (x & -x).bit_length()-1 if x else 0
            def depth(x,n):
                return n-order_depth(x) if x else 0
            first = {}
            for x in range(2**a):
                y = g*x % (2**b)
                first[y] = min(first.get(y,a),depth(x,a))
            size = {(j,k):sum(d<=j and depth(y,b)<=k for y,d in first.items())
                    for j in range(a+1) for k in range(b+1)}
            for j,k in product(range(1,a+1),range(1,b+1)):
                corners = [size[j,k],size[j-1,k],size[j,k-1],size[j-1,k-1]]
                u,v,w,z = corners
                check(u-v-w+z==sum(d==j and depth(y,b)==k for y,d in first.items()))
                check(u*z>=v*w and all((x & (x-1))==0 for x in corners))
    # One-step acceptance from direct enumeration of old and refreshed bits.
    for n in range(1,5):
        words = range(1<<n)
        for a in range(1,1<<n):
            for s in words:
                accepted = sum(not (weight(x&a)%2 or weight(((x&~s)|(y&s))&a)%2)
                               for x,y in product(words,repeat=2))
                check(4*accepted==(1+int(not s&a))*len(words)**2)
    # Incidence before taking a positive part at every possible cut.
    for a,b,c in product(range(5),repeat=3):
        level = lambda x,y,r: int(x>r)-int(y>r)
        direct = [level(a,c,r) for r in range(4)]
        check(direct==[level(a,b,r)+level(b,c,r) for r in range(4)])
        check(sum(max(0,x) for x in direct)==max(sum(x for j,x in enumerate(direct)
              if m>>j&1) for m in range(16)))
    print(f"{checks} cumulative checks; lifts, adaptive inputs and threshold selections")


check_joint_instruments()
