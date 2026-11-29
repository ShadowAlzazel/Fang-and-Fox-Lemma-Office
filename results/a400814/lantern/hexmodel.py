"""Line-by-line Python port of the merged OMA statement oeis-a400813.lean (marked-hexagon Spectre model),
used to find and check the minor-star predicate for A400814."""
from functools import lru_cache
from collections import Counter

HEX = "DFGJLPSXY"
IDX = {h: i for i, h in enumerate(HEX)}

def sectorLE(a, b):
    return IDX[a[0]] < IDX[b[0]] or (a[0] == b[0] and a[1] <= b[1])

def pairEdge(a, b):
    return ("edge", a, b) if sectorLE(a, b) else ("edge", b, a)

def insertSector(a, bs):
    if not bs: return [a]
    b = bs[0]
    return [a] + bs if sectorLE(a, b) else [b] + insertSector(a, bs[1:])

def joinVertex(ss):
    acc = []
    for s in reversed(ss):  # foldr insertSector []
        acc = insertSector(s, acc)
    return ("vertex", tuple(acc))

CH = {"D": "FPGSXDFX", "F": "FPGSYDFY", "G": "FXGSPDJ", "J": "FPGSYDFP", "L": "FPGSYDFX",
      "P": "FYGSYDFX", "S": "LPGSXDFX", "X": "FYGSYDFP", "Y": "FYGSYDFY"}
PAIRS = [((0,0),(2,5)), ((0,1),(3,5)), ((0,2),(1,0)), ((1,1),(3,4)), ((2,2),(4,1)), ((2,3),(5,1)), ((2,4),(3,0)),
         ((3,1),(5,0)), ((3,2),(6,0)), ((4,0),(5,2)), ((5,4),(7,1)), ((5,5),(6,1)), ((6,2),(7,0))]

def adjacencies(t): return [p for p in PAIRS if p[1][0] < len(CH[t])]

def across(t, h):
    for a, b in adjacencies(t):
        if a == h: return b
        if b == h: return a
    return None

nextCorner = lambda i: (i + 1) % 6
prevSide = lambda i: (i + 5) % 6

def localVertex(t, i, v):
    out = [(i, v)]
    x = across(t, (i, prevSide(v)))
    if x is not None: out.append(x)
    y = across(t, (i, v))
    if y is not None: out.append((y[0], nextCorner(y[1])))
    return out

def mark(t, h):
    return (CH[t][h[0]] if h[0] < len(CH[t]) else "D", h[1])

def boundary(t):
    if t == "G":
        return [(4,2),(2,1),(2,0),(0,5),(0,4),(0,3),(1,5),(1,4),(1,3),(1,2),
                (3,3),(6,5),(6,4),(6,3),(6,2),(5,4),(5,3),(4,5),(4,4),(4,3)]
    cyc = [(4,3),(4,2),(2,1),(2,0),(0,5),(0,4),(0,3),(1,5),(1,4),(1,3),(1,2),
           (3,3),(6,5),(6,4),(6,3),(7,5),(7,4),(7,3),(7,2),(5,3),(4,5),(4,4)]
    return cyc if t in ("D", "S") else cyc[1:] + cyc[:1]

SL = {"D": [3,5,2,4,3,5], "F": [2,5,2,4,4,5], "G": [2,3,3,5,5,2], "J": [2,5,2,6,2,5], "L": [2,5,2,4,3,6],
      "P": [2,3,4,4,3,6], "S": [5,3,2,4,3,5], "X": [2,3,4,6,2,5], "Y": [2,3,4,4,4,5]}

def sides(t, i):
    L = SL[t]
    return boundary(t)[sum(L[:i]):][: (L[i] if i < len(L) else 0)]

def startSectors(t, h):
    return [mark(t, s) for s in localVertex(t, h[0], nextCorner(h[1]))]

def cornerSectors(s):
    sd = sides(s[0], s[1])
    return startSectors(s[0], sd[0]) if sd else []

def insideFace(t):
    tiles = CH[t]
    edges = [pairEdge(mark(t, a), mark(t, b)) for a, b in adjacencies(t)]
    verts = []
    for i in range(len(tiles)):
        for v in range(6):
            ss = localVertex(t, i, v)
            if len(ss) == 3 and all(i <= s[0] for s in ss):
                verts.append(joinVertex([mark(t, s) for s in ss]))
    return [("face", x) for x in tiles] + edges + verts

def insideEdge(a, b):
    left, right = sides(a[0], a[1]), sides(b[0], b[1])
    rr = list(reversed(right))
    edges = [pairEdge(mark(a[0], u), mark(b[0], v)) for u, v in zip(left, rr)]
    lp = [startSectors(a[0], h) for h in left[1:]]
    rp = list(reversed([startSectors(b[0], h) for h in right[1:]]))
    return edges + [joinVertex(x + y) for x, y in zip(lp, rp)]

def expand(c):
    if c[0] == "face": return insideFace(c[1])
    if c[0] == "edge": return insideEdge(c[1], c[2])
    return [joinVertex([s2 for s in c[1] for s2 in cornerSectors(s)])]

@lru_cache(maxsize=None)
def counts(n, c):
    """Counter of vertex cells among descendants n c (memoized, since descendants is a pure tree expansion)."""
    if n == 0:
        return Counter([c]) if c[0] == "vertex" else Counter()
    tot = Counter()
    for d in expand(c):
        tot.update(counts(n - 1, d))
    return tot

def major(c):
    ss = c[1]
    return len(ss) == 3 and all(t != "G" and i == 3 for t, i in ss)

if __name__ == "__main__":
    A400813 = [0, 0, 0, 18, 236, 2276, 19708, 162112, 1297680]
    for n in range(9):
        cnt = counts(n, ("face", "D"))
        print(n, sum(v for c, v in cnt.items() if major(c)), A400813[n])
