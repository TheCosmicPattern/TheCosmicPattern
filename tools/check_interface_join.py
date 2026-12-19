#!/usr/bin/env python3
"""Exact finite checks for shared-interface compression. No dependencies."""
from itertools import product
from math import prod

def counts(rows, code):
    k, n = len(rows), len(code)
    exact = sum(prod(a[x] for a in rows) for x in range(n))
    relaxed = sum(prod(sum(a[x] for x in range(n) if code[x]==y)
                       for a in rows) for y in set(code))
    mixed = sum(prod(rows[i][x] for i,x in enumerate(xs))
                for xs in product(range(n), repeat=k)
                if len({code[x] for x in xs})==1 and len(set(xs))>1)
    active = [y for y in set(code) if all(any(a[x] for x in range(n) if code[x]==y) for a in rows)]
    equal_criterion = all(len({x for a in rows for x in range(n)
                               if code[x]==y and a[x]})==1 for y in active)
    if relaxed-exact != mixed or (relaxed==exact) != equal_criterion:
        raise AssertionError((rows,code,exact,relaxed,mixed))
    return exact,relaxed

def main():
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
