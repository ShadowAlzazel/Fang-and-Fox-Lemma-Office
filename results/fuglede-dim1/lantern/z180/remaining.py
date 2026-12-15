"""Audit all journals of the Z_180 census: which of the pairs in pairs_180.json are decided, unknown or
untouched. Writes the undecided ones to the file named on the command line (for the next round)."""
import glob, json, sys
pairs = [tuple(p) for p in json.load(open("pairs_180.json"))["pairs"]]
decided, unknown, cands = {}, set(), []
for f in sorted(glob.glob("pairs_180*.jsonl")):
    for line in open(f):
        try:
            r = json.loads(line)
        except json.JSONDecodeError:
            continue
        keys = [(m, r["k"]) for m in r.get("masks", [r["m"]])]
        if r.get("result") == "unknown":
            unknown.update(keys)
        else:
            for key in keys:
                decided[key] = r["result"]
            if r["result"] == "candidate":
                cands.append(r)
rest = [p for p in pairs if p not in decided]
counts = {}
for p in pairs:
    if p in decided:
        counts[decided[p]] = counts.get(decided[p], 0) + 1
print(json.dumps({"pairs": len(pairs), "decided": counts, "undecided": len(rest),
                  "of_which_unknown_so_far": len(set(rest) & unknown), "candidates": len(cands)}))
if len(sys.argv) > 1:
    json.dump({"pairs": rest}, open(sys.argv[1], "w"))
