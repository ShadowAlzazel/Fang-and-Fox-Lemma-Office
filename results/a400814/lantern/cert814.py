"""Build the A400814 certificate from the A400813 proof's 105-cell table.
Reads children/cells from proof813.lean, checks them against the Python port of the statement's model,
computes v0..v5, residual, transient for the minor indicator (corner 4), and checks the certificate."""
import re
from hexmodel import expand, joinVertex

src = open("proof813.lean").read()
ch_txt = src[src.index("def children"):src.index("def transfer")]
children = [[int(x) for x in re.findall(r"\d+", m)] for m in re.findall(r"\[([\d,\s]*)\]", ch_txt[ch_txt.index("#[") + 2:])]
cells_txt = src[src.index("def cells"):src.index("def geometricCell")]
cells = []
for line in cells_txt.splitlines()[1:]:
    line = line.strip().rstrip(",").rstrip("]")
    if line.startswith(".face"):
        cells.append(("face", line.split(".")[-1].strip()))
    elif line.startswith(".edge"):
        (a, i), (b, j) = re.findall(r"\(\.(\w), (\d)\)", line)
        cells.append(("edge", (a, int(i)), (b, int(j))))
    elif line.startswith(".vertex"):
        cells.append(("vertex", tuple((t, int(i)) for t, i in re.findall(r"\(\.(\w), (\d)\)", line))))
assert len(children) == 105 and len(cells) == 105, (len(children), len(cells))
idx = {c: k for k, c in enumerate(cells)}
# the table must agree with the model's expand (as multisets)
from collections import Counter
for k, c in enumerate(cells):
    assert Counter(expand(c)) == Counter(cells[j] for j in children[k]), k
print("children table matches the model; root cell 51 =", cells[51])

def minor(c):
    return c[0] == "vertex" and len(c[1]) == 3 and all(t != "G" and i == 4 for t, i in c[1])
def major(c):
    return c[0] == "vertex" and len(c[1]) == 3 and all(t != "G" and i == 3 for t, i in c[1])

def T(u): return [sum(u[j] for j in children[i]) for i in range(105)]

out = {}
for name, pred in (("major", major), ("minor", minor)):
    v = [[1 if pred(c) else 0 for c in cells]]
    for _ in range(5): v.append(T(v[-1]))
    res = [v[5][i] - 13 * v[4][i] + 44 * v[3][i] - 28 * v[2][i] - 5 * v[1][i] + v[0][i] for i in range(105)]
    tr = T(res)
    ok = T(tr) == [-x for x in tr] and res[51] == 0 and tr[51] == 0
    counts = [v[n][51] for n in range(5)]
    print(name, "certificate shape works:", ok, "count 0..4:", counts)
    out[name] = (v, res, tr)
if __name__ == "__main__":
    import json
    json.dump({"v": out["minor"][0], "residual": out["minor"][1], "transient": out["minor"][2]}, open("cert814.json", "w"))
    # compare major vectors with the ones in the A400813 proof, as a sanity check of the method
    for nm, vec in [("v0", out["major"][0][0]), ("v5", out["major"][0][5]), ("residual", out["major"][1]), ("transient", out["major"][2])]:
        m = re.search(r"def " + nm + r" : Weight := weight #\[([^\]]*)\]", src)
        print("major", nm, "equals the proof's:", [int(x) for x in m.group(1).split(",")] == vec)
