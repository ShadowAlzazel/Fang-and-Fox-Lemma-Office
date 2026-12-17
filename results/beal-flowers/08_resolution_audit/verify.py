#!/usr/bin/env python3
"""Beal Stage 08: rerun the quick exact checks and print RESULT PASS or FAIL.

    python3 -B verify.py

Standard library only, about 15 seconds. Each check runs in its own folder.
The long searches (Lemma 2.1 at 2^57, the two Section 7 witness searches, the
10^17 census and the packing cube search) are not rerun here; their commands
and saved outputs are in finite/FINITE_REPLAY.md, open/WHAT_STAYS_OPEN.md and
intake_checks/packing/PACKING_CHECK.md.
"""
from __future__ import annotations

import ast
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def run(folder: str, script: str) -> tuple[int, str]:
    proc = subprocess.run([sys.executable, "-B", script], cwd=HERE / folder,
                          capture_output=True, text=True, timeout=900)
    return proc.returncode, proc.stdout + proc.stderr


def lattes_matches(out: str) -> bool:
    line = next(l for l in out.splitlines() if l.startswith("all "))
    mine = ast.literal_eval(line[4:])
    data = json.loads((HERE.parent / "07_lattes_transport" / "lattes_results.json").read_text())
    theirs = [(e["prime"], e["first_step"], e["coordinate"], e["exact_order_three"])
              for e in data["entries"]]
    return (mine == theirs and "good primes 78496" in out
            and "enter 69 excluded 78427" in out
            and data["good_primes_checked"] == 78496)


def strip_time(text: str) -> list[str]:
    return [l for l in text.strip().splitlines() if not l.startswith("(elapsed")]


CHECKS = [
    ("Part II constants (51 exact and interval checks)", "paperproof/scripts", "checks.py",
     lambda out: "ALL PASS" in out),
    ("Stage 06 family against Theorem 1.2", "paper", "recheck_family.py",
     lambda out: strip_time(out) == strip_time((HERE / "paper" / "recheck_family.out").read_text())),
    ("Small claims in Lemmas 2.3 and 2.4", "finite", "lemma_large_checks.py",
     lambda out: "ALL PASS" in out),
    ("2^74 supplement set sizes", "finite", "f74_cardinality.py",
     lambda out: "|F|=406323 |R|=35596" in out),
    ("The 10 known Fermat-Catalan solutions", "open", "verify_known.py",
     lambda out: "ALL 10 VERIFIED" in out),
    ("Stage 07 Lattès census, independent code", "intake_checks/lattes", "lattes_check.py",
     lattes_matches),
]


def main() -> int:
    ok_all = True
    for name, folder, script, test in CHECKS:
        code, out = run(folder, script)
        ok = code == 0 and test(out)
        ok_all &= ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}  ({folder}/{script})")
    print("RESULT", "PASS" if ok_all else "FAIL")
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
