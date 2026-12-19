#!/usr/bin/env python3
"""Exact finite checks for shared-interface compression. No dependencies."""
from itertools import product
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

def main():
    check_ports()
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
    print(f"{checked} exact multiplicity/partition comparisons; 27 radix-width cases; 3 adversarial twins")
def counts_fast(a,b,code):
    exact=sum(x*y for x,y in zip(a,b))
    relaxed=sum(sum(x for x,c in zip(a,code) if c==y)*sum(x for x,c in zip(b,code) if c==y) for y in set(code))
    return exact,relaxed

if __name__=="__main__":
    main()
