"""Generate proof814.lean from the merged A400813 proof (proof813.lean) and the minor certificate."""
import json, re
from cert814 import T

d = json.load(open("cert814.json"))
v, res = d["v"], d["residual"]
mid = T(res); tr = T(mid)
assert T(tr) == [-x for x in tr] and res[51] == mid[51] == tr[51] == 0
s = open("proof813.lean").read()


def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:70], s.count(old))
    s = s.replace(old, new)


arr = lambda xs: "weight #[" + ", ".join(map(str, xs)) + "]"
for k in range(6):
    s, c = re.subn(r"def v%d : Weight := weight #\[[^\]]*\]" % k, lambda m: "def v%d : Weight := %s" % (k, arr(v[k])), s)
    assert c == 1, k
s, c = re.subn(r"def residual : Weight := weight #\[[^\]]*\]",
               lambda m: "def residual : Weight := %s\n\ndef middle : Weight := %s" % (arr(res), arr(mid)), s)
assert c == 1
s, c = re.subn(r"def transient : Weight := weight #\[[^\]]*\]", lambda m: "def transient : Weight := %s" % arr(tr), s)
assert c == 1
rep("import OMAStatements.S_oeis_a400813", "import OMAStatements.S_oeis_a400814")
rep("""# The subdivision matrix for major star triples

This companion to the geometric proof checks the integer linear algebra for
the 105 cell types. Its input is the substitution table, with repeats denoting
multiplicity, and the indicator of the major-star vertex types. The accompanying
verifier reconstructs both inputs directly from Tatham's hexagon subdivision.""",
"""# The subdivision matrix for minor star triples

Adapted from the merged A400813 proof by @darylmartis: the same 105 cell types
and substitution table, with the indicator of the minor-star vertex types.
For minor stars the residual of the recurrence reaches the eigenvalue -1 one
step later, so the certificate has one extra vector, middle.""")
rep("private theorem step_residual : transfer residual = transient := by\n  funext i\n  exact (by decide : ∀ j : Cell, transfer residual j = (transient) j) i",
    "private theorem step_residual : transfer residual = middle := by\n  funext i\n  exact (by decide : ∀ j : Cell, transfer residual j = (middle) j) i\n\n"
    "set_option maxRecDepth 10000 in\nset_option maxHeartbeats 4000000 in\n"
    "private theorem step_middle : transfer middle = transient := by\n  funext i\n  exact (by decide : ∀ j : Cell, transfer middle j = (transient) j) i")
rep("""private theorem residual_zero : ∀ n, observe n residual = 0
  | 0 => by decide
  | n + 1 => by
    change observe n (transfer residual) = 0
    rw [step_residual, transient_zero]""",
"""private theorem middle_zero : ∀ n, observe n middle = 0
  | 0 => by decide
  | n + 1 => by
    change observe n (transfer middle) = 0
    rw [step_middle, transient_zero]

private theorem residual_zero : ∀ n, observe n residual = 0
  | 0 => by decide
  | n + 1 => by
    change observe n (transfer residual) = 0
    rw [step_residual, middle_zero]""")
rep("[count 0, count 1, count 2, count 3, count 4] = [0, 0, 0, 18, 236]", "[count 0, count 1, count 2, count 3, count 4] = [0, 0, 0, 10, 136]")
rep("(initial : [s 0, s 1, s 2, s 3, s 4] = [0, 0, 0, 18, 236])", "(initial : [s 0, s 1, s 2, s 3, s 4] = [0, 0, 0, 10, 136])")
assert s.count("2*x^3*(9+x)") == 3, s.count("2*x^3*(9+x)")
s = s.replace("2*x^3*(9+x)", "2*x^3*(5+3*x)")
rep("have hn : 2*x^3*(5+3*x) = C 18*x^3 + C 2*x^4", "have hn : 2*x^3*(5+3*x) = C 10*x^3 + C 6*x^4")
rep("tests the major star corner", "tests the minor star corner")
s = s.replace("OMA.S_oeis_a400813.major", "OMA.S_oeis_a400814.minor").replace("OMA.S_oeis_a400813", "OMA.S_oeis_a400814")
s = s.replace("SpectreCertificate", "SpectreMinorCertificate").replace("SpectreBridge", "SpectreMinorBridge")
left = [l for l in s.splitlines() if "major" in l or "400813" in l.replace("A400813", "")]
print("lines still mentioning major/400813:", left)
open("proof814.lean", "w").write(s)
print("proof written", len(s))
