"""Exact simultaneous closure under polynomial maps and flows. Requires SymPy."""
from sympy import Float, Poly, QQ, groebner, symbols, sympify


def close(coordinates, residuals, fields, arrows):
    """Return reduced bases over Q. Each vertex has a nonempty tuple of symbols.
    fields[v] is a list of vector fields. Each arrow (v,w,f) maps v to w.
    Maps and fields are total polynomial expressions. No domain guards.
    """
    variables = {v: tuple(xs) for v, xs in coordinates.items()}
    if (set(fields) | set(residuals)) - set(variables):
        raise ValueError("unknown vertex")
    for xs in variables.values():
        if not xs or len(set(xs)) != len(xs) or not all(x.is_Symbol for x in xs):
            raise ValueError("expected distinct coordinate symbols")

    def polynomial(v, p):
        p = sympify(p)
        if p.has(Float):
            raise ValueError("use rational coefficients")
        return Poly(p, *variables[v], domain=QQ).as_expr()

    def components(v, w, f):
        terms = tuple(polynomial(v, p) for p in f)
        if len(terms) != len(variables[w]):
            raise ValueError("target dimension mismatch")
        return dict(zip(variables[w], terms))

    maps = [(v, w, components(v, w, f)) for v, w, f in arrows]
    flows = [(v, components(v, v, f)) for v in fields for f in fields[v]]
    rows = {v: [polynomial(v, p) for p in residuals.get(v, ())]
            for v in variables}
    while True:
        bases = {v: groebner(rows[v], *xs, domain=QQ) for v, xs in variables.items()}
        rows = {v: [p.as_expr() for p in basis.polys] for v, basis in bases.items()}
        candidates = {v: [] for v in variables}
        for v, w, f in maps:
            candidates[v].extend(p.xreplace(f) for p in rows[w])
        for v, f in flows:
            candidates[v].extend(sum(p.diff(x)*a for x, a in f.items()) for p in rows[v])
        changed = False
        for v, terms in candidates.items():
            for p in terms:
                remainder = bases[v].reduce(p)[1]
                if remainder != 0:
                    rows[v].append(remainder)
                    changed = True
        if not changed:
            return rows


if __name__ == "__main__":
    x, y, z, u, v = symbols("x y z u v")
    coords = {"A": (x,y,z), "B": (u,v)}
    obs = {"B": [u]}
    fields = {"A": [(y,z,0)]}
    edges = [("A","B",(x**2,y)), ("B","A",(u,v,0))]

    def expect(actual, expected):
        if actual != expected:
            raise ArithmeticError((actual, expected))

    expected = {"A": [x**2,x*y,x*z,y**2,y*z,z**2], "B": [u,v**2]}
    result = close(coords, obs, fields, edges)
    expect(result, expected)
    expect(close(coords, obs, fields, reversed(edges)), result)
    expect(close(coords, obs, fields, edges[:1])["A"],
           [x**2, x*y, x*z + y**2, y**3, y*z, z**2])
    expect(close(coords, obs, fields, [])["A"], [])
    expect(close({"A":(x,y)}, {"A":[x]}, {}, [("A","A",(y,x))]), {"A":[x,y]})
    expect(close({"A":(x,)}, {"A":[x]}, {"A":[(1,)]}, []), {"A":[1]})
    # Every vertex in a four-cycle receives every reachable residual.
    # Cutting one arrow changes the available paths without adding an inverse.
    names = symbols("a:4")
    spaces = {i: (a,) for i,a in enumerate(names)}
    ring = [(i, (i+1)%4, (names[i],)) for i in spaces]
    for source in spaces:
        seed = {source: [names[source]]}
        expect(close(spaces, seed, {}, ring), {i:[a] for i,a in enumerate(names)})
        for cut in spaces:
            chain = [edge for edge in ring if edge[0] != cut]
            expect(close(spaces, seed, {}, chain),
                   {i: [a] if (source-i)%4 <= (cut-i)%4 else []
                    for i,a in enumerate(names)})
    print(result)
