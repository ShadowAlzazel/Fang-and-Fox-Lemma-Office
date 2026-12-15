"""pairs_180.json: suspicious (shadow, size) pairs. Exact levels from the checkpoint; dense levels from bounds_census.py."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from shadows import Shadows
L0 = int(open("om_180.level").read())
sh = Shadows(180, "om_180.ckpt")
exact = [(m, sh.om[m]) for m in range(1 << len(sh.D)) if bin(m).count("1") <= L0
         and sh.om[m] % sh.k0(m) == 0 and (sh.om[m] != sh.k0(m) or not sh.t2(m))]
dense = [tuple(p) for p in json.load(open("bounds_pairs_180.json"))["pairs"]]
json.dump({"pairs": exact + dense}, open("pairs_180.json", "w"))
print("pairs:", len(exact), "exact +", len(dense), "dense =", len(exact) + len(dense))
