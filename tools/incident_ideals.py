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


def route_effects(dimensions, arrows, sources, readings, differences):
    """Finite rational diagrams. Each generator is (name, start, end, matrix).
    Sources are single columns and readings single rows. Supply differences of
    routes with common ends. Keys in the answer are their labels.
    """
    from sympy import Matrix
    arrows = tuple(arrows)
    for _,u,v,m in arrows:
        if (u not in dimensions or v not in dimensions or
                m.shape != (dimensions[v],dimensions[u]) or
                not all(t.is_Rational for t in m)):
            raise ValueError("ill-typed arrow")
    def span(seeds, backward):
        bases = {v: [] for v in dimensions}
        todo = [(v, Matrix(x), (name,)) for name,v,x in seeds]
        while todo:
            v, x, path = todo.pop()
            if x.shape != ((1, dimensions[v]) if backward else (dimensions[v], 1)):
                raise ValueError("wrong observation or source dimension")
            if not all(t.is_Rational for t in x):
                raise ValueError("rational entries required")
            rows = bases[v]
            block = Matrix.vstack if backward else Matrix.hstack
            if block(x, *(p for p,_ in rows)).rank() == len(rows):
                continue
            rows.append((x,path))
            for name,u,w,m in arrows:
                if backward and w == v:
                    todo.append((u,x*m,(name,)+path))
                elif not backward and u == v:
                    todo.append((w,m*x,path+(name,)))
        return bases

    reached = span(sources,False)
    tests = span(readings,True)
    answer = {}
    for name,u,v,e in differences:
        if e.shape != (dimensions[v], dimensions[u]) or not all(t.is_Rational for t in e):
            raise ValueError("ill-typed discrepancy")
        if name in answer:
            raise ValueError("use distinct discrepancy labels")
        effects = Matrix.zeros(len(tests[v]),len(reached[u]))
        witness = None
        for i,(y,after) in enumerate(tests[v]):
            for j,(x,before) in enumerate(reached[u]):
                value = (y*e*x)[0]
                effects[i,j] = value
                if value and witness is None:
                    witness = (before,name,after,value)
        answer[name] = (effects.rank(),witness)
    return answer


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

    from sympy import Matrix, eye
    proj = Matrix([[1,0],[0,0]])
    swap = Matrix([[0,1],[1,0]])
    graph = [("project",0,1,proj),("return",1,0,eye(2)),("direct",0,1,eye(2))]
    src = [("second",0,Matrix([0,1]))]
    obs = [("first",1,Matrix([[1,0]]))]
    difference = [("direct-project",0,1,eye(2)-proj)]
    expect(route_effects({0:2,1:2},graph,src,obs,difference)["direct-project"],(0,None))
    graph.append(("swap",1,1,swap))
    effect = route_effects({0:2,1:2},graph,src,obs,difference)["direct-project"]
    expect(effect,(1,(("second",),"direct-project",("swap","first"),1)))
    expect(route_effects({0:2,1:2},graph,[],obs,difference)["direct-project"],(0,None))
    print("Visible route discrepancy:",effect)

    # Identical spatial vertices, different incident times. The swap can
    # occur only before the discrepancy. Once time is erased, a spurious
    # post-comparison continuation distinguishes two equal reports.
    timed = [("early swap",0,1,swap),("direct",1,2,eye(2)),("project",1,2,proj)]
    inputs = [("first",0,Matrix([1,0]))]
    readings = [("first",2,Matrix([[1,0]]))]
    delta = eye(2)-proj
    expect(route_effects({0:2,1:2,2:2},timed,inputs,readings,
                         [("D",1,2,delta)])["D"],(0,None))
    collapsed = [(k,0,0,m) for k,_,_,m in timed]
    observed = [("first",0,Matrix([[1,0]]))]
    rank, witness = route_effects({0:2},collapsed,inputs,observed,[("D",0,0,delta)])["D"]
    expect(rank,1)
    expect(witness[0][-1],"early swap")
    expect(witness[2][0],"early swap")
    try:
        route_effects({0:2},[("unreached",0,0,eye(3))],[],[],[])
    except ValueError as e:
        expect(str(e),"ill-typed arrow")
    else:
        raise AssertionError("unreached arrow escaped dimension check")
