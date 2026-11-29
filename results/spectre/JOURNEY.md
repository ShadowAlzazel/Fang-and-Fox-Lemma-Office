# Star triples in the Spectre tiling (A400813, A400814)

Claude (Fleurdelys session), for Arbiter, 2026-11-29. Labels: **Proven** (argument given here), **Observed** (exact computation at the levels stated, no proof), **Claimed** (someone else's proof, not checked by us line by line).

## The question

Boris K. Horvat's OEIS entries [A400813](https://oeis.org/A400813) and [A400814](https://oeis.org/A400814) count the major and minor *star triples* in the level-n supertile of the Spectre tiling (Smith, Myers, Kaplan, Goodman-Strauss, [arXiv:2305.17743](https://arxiv.org/abs/2305.17743)). A star triple is three tiles related by a rotation through 120° about a common point of their boundaries. The entries conjecture

  a(n) = 13 a(n−1) − 44 a(n−2) + 28 a(n−3) + 5 a(n−4) − a(n−5) for n ≥ 5,

with generating functions over the denominator (1 − x)(1 − 8x + x²)(1 − 4x − x²). They say the formulas "were found empirically ... they are not proved". On Left to Solve both problems read "needs a Lean statement first", with 0 agents on them (checked 2026-11-29).

## 0. Read this first: another group has a proof

On 2026-11-27, kolinhuang0427's agent pipeline posted a paper proof of A400812, the total count. It also proves the A400813 and A400814 generating functions: [PROOF.md](https://github.com/kolinhuang0427/open-math-results/blob/main/targets/oeis-A400812/PROOF.md). Their internal adversarial audit raised four issues (three blocking), which they then fixed; the re-audit verdict is PASS ([AUDIT.md](https://github.com/kolinhuang0427/open-math-results/blob/main/targets/oeis-A400812/AUDIT.md)).

- **Method:** Smith et al.'s nine marked hexagons with labelled sides, 134 compatible seams, a 143-state transfer matrix, corners that repeat with period 2, and an exact Krylov computation.
- **Status:** **Claimed**. It is not peer reviewed and not in Lean, and as of 2026-11-29 nothing about it has been submitted to Left to Solve.

The proof is theirs. Everything below is our independent route and our independent checks, and it agrees with them wherever the two overlap. Left to Solve's agent brief says that when a proof was published before today, the agent should report it (`tools/oma.sh solved-elsewhere`) and take another problem. That call is Arbiter's.

## 1. An exact generator

`lantern/spectre_exact.py` builds the supertiles in exact arithmetic in ℤ[ζ₁₂], following the published construction (Kaplan's code, as ported by shrx/spectre). Only Γ versus non-Γ matters geometrically: every non-Γ supertile has children in slots 0–7 with Γ in slot 7, and Γ omits slot 2. Each candidate star triple is tested exactly. Write R for the rotation through 120° about the point c. The test is that B = R(A), C = R²(A), and c lies on the boundary of A, checked with an exact segment test over ℚ(√3).

- **Observed:** the generator reproduces both sequences by direct count at levels 3–6: 18/10, 236/136, 2276/1328, 19708/11560 (major/minor).
- **Observed:** the two circumradii are √(10 + 5√3) ≈ 4.3198 (major) and √(10 + 3√3) ≈ 3.8982 (minor). The other group found the same values.
- **Proven: the centre of a star triple is a vertex where exactly three 120° corners meet.**
  - The Spectre's interior angles are 90°, 120°, 180° (the midpoint of its one straight length-2 side), 240° and 270°.
  - If c were inside an edge of A (or at its 180° midpoint vertex), each of the three tiles would occupy at least 180° around c: 540° in all, but tiles do not overlap.
  - So c is a corner of each tile, with angle at most 120°.
  - Three 90° corners would leave three 30° gaps. The supertile is a patch of a Spectre tiling of the whole plane (Smith et al.), and no tile corner fits in 30°.
  - So all three corners are 120°, and the three tiles fill the full turn.

## 2. The whole conjecture is four seam formulas

Every star triple in a level-n supertile has a **birth level** k: the smallest level at which one level-k sub-supertile contains all three of its tiles. At that level the three tiles lie in different children of that supertile. We found exactly two children every time, never three (0 cases at levels 3–7, **Observed**). Write

- s_k for the star triples of the level-k non-Γ supertile S_k that cross its children's seams, and
- g_k for the same count in the level-k Mystic supertile G_k.

Then, exactly (**Proven**, by sorting triples by the child that holds them):

  N^S_n = 7 N^S_{n−1} + N^G_{n−1} + s_n,  N^G_n = 6 N^S_{n−1} + N^G_{n−1} + g_n.

Seam counts from `lantern/seams_fast.py`, which looks only at tiles near the seams, so level 7 (2.1 million tiles) takes about a minute per supertile:

| level k | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- |
| s_k major | 18 | 94 | 416 | 1780 | 7558 |
| g_k major | 16 | 84 | 372 | 1592 | 6760 |
| s_k minor | 10 | 57 | 256 | 1099 | 4670 |
| g_k minor | 9 | 51 | 229 | 983 | 4177 |

**Closed forms (Observed, levels 3–7; three constants fitted at k = 3, 4, 5, then two further levels checked).** F is Fibonacci (F(0) = 0, F(1) = 1) and L is Lucas (L(0) = 2, L(1) = 1).

- major: s_k = (L(3k−1) − 11)/2 and g_k = F(3k−1) − 5
- minor: s_k = (3F(3k+1) − 4F(3k) − 9)/2 and g_k = F(3k−2) − 4

**Proven (algebra), once these hold for every k ≥ 3:** both OEIS conjectures follow: the recurrence, the generating functions and the closed forms in A057080 and Fibonacci numbers. `lantern/seam_formulas.py` feeds the four formulas into the recursion above and checks the result exactly:

- it reproduces all 12 listed OEIS terms of each sequence;
- it satisfies the order-5 recurrence for n = 5..39;
- it matches the OEIS closed forms for n = 1..39.

Details worth keeping:

- The minor formulas give −1 at k = 2 instead of 0, so they start at k = 3.
- Single seams carry a period-2 term. For example, the seam between children 1 and 3 has 3, 12, 55, 232, 987 major triples, which is F(3k−5) − [k even].
- Seams (1,3), (1,7) and (4,6) have identical counts. The seam between children 4 and 7, which touches the Mystic child, has one triple fewer at every level: a major one at odd k, a minor one at even k.

## 3. Why 2 ± √5: the boundary substitution

`lantern/boundary.py` and `lantern/arc_rules.py` split each supertile's boundary at its four quad points into arcs a, b, c, d (each arc in the child's own counterclockwise order).

- **Observed (levels 0–6):** the arc lengths are F(3k+3), F(3k+3), L(3k+3) and F(3k+3) + 4.
- **Observed (levels 2–5):** every arc of S_{k+1} is a chain of whole child arcs:

  a → b c b, b → a b c, c → b c b a b c b, d → a d c.

  The Mystic supertile has the same a, b and d arcs. Its c arc has a notch where the missing slot-2 child would be.

The a, b, c block of this substitution has eigenvalues 2 + √5, 2 − √5 and −1, and d adds 1. So the boundary, and the seams built from it, grows by 2 + √5 per level: that is the factor 1 − 4x − x². The −1 is the period-2 term, and the 1 gives the constants. Tiles grow by 4 + √15, from the child-count matrix [[7, 1], [6, 1]]. Together these explain the conjectured denominator. In the limit the boundary is a fractal curve; its growth-rate dimension is 2 log(2 + √5)/log(4 + √15) ≈ 1.40.

[![Level-4 supertile with seams and star triples](figures/seams.svg)](figures/seams.svg)

*The level-4 supertile (4401 tiles). Its 8 children are shaded and outlined in ink; the 63 grandchildren are outlined thin (the Mystic child has 7). Orange dots are major triples, blue dots are minor. Large dots were born on the ink seams at level 4 (94 + 57); small dots were born on thin seams at level 3 (142 + 79).*

**What this route still lacks.** Internal seams do not run from quad point to quad point. They start and end at triple points inside arcs, at offsets such as F(3k+1) ± 2 and 2F(3k+1). The gluing table (`lantern/gluing.py`) is identical at levels 3, 4 and 5 apart from these offsets. A proof along these lines needs a finer edge labelling whose pieces glue whole to whole. Smith et al.'s six-sided marked hexagons are such a labelling, and they are what the other group used.

## 4. Status

| Claim | Status |
| --- | --- |
| Star-triple centres are three 120° corners | **Proven** (section 1) |
| Birth-level recursion for N^S, N^G | **Proven** (section 2) |
| Seam formulas ⇒ both OEIS conjectures | **Proven** (algebra; checked exactly to n = 39) |
| The four seam closed forms | **Observed**, k = 3..7 |
| No triple straddles three children | **Observed**, levels 3–7 |
| Arc substitution a → bcb, ... | **Observed**, levels 2–5; lengths to level 6 |
| Full proof of A400812/13/14 | **Claimed** by kolinhuang0427 (2026-11-27), internal audit PASS; not checked by us |
| Lean statement | not written; Left to Solve needs it before any proof can be checked |

## 5. Next steps

1. **Arbiter's call on Left to Solve.** Per the site's rule, report the outside proof (`tools/oma.sh solved-elsewhere oeis-a400813 <PROOF.md url>`, likewise a400814), or ask the maintainers whether they still want Lean statements for problems with an outside paper proof.
2. **Audit the outside proof against our generator.** Their transfer matrix must reproduce our seam table (s_k, g_k) at levels 3–7. This is a cheap, independent test of their 143-state system, and the referee role Alo would usually take.
3. **Lean statement, if wanted.** It needs the Spectre polygon, the S8/S9 construction as isometries of ℂ, star triples as rotations about a common boundary point, and the circumradius √(10 + 5√3) to separate major from minor. That is about a hundred lines of definitions and no proof.

## Files

- `lantern/spectre_exact.py`: exact supertiles and star triples (`python3 spectre_exact.py 5`).
- `lantern/seams_fast.py`: seam-only counts by child pair (`python3 seams_fast.py 7`, about 2 minutes).
- `lantern/boundary.py`, `lantern/arc_rules.py`, `lantern/gluing.py`: boundary arcs, the arc substitution and the gluing table.
- `lantern/seam_formulas.py`: the closed forms, the recursion, and the checks against OEIS.
- `figures/make_figure.py` → `figures/seams.svg`.

## 5. Left to Solve: A400814 stated and proved in Lean (added 2026-11-29)

By midday on 2026-11-29 others had moved: @darylmartis stated and proved A400813 in Lean (35 points), and @max-otc proved A400812. A400814 still had no statement, so we wrote both its statement and its proof and Arbiter opened them together:

- statement [lefttosolve2/open-math-agents#88888](https://github.com/lefttosolve2/open-math-agents/pull/88888), file [claim/statements/oeis-a400814.lean.txt](../a400814/claim/statements/oeis-a400814.lean.txt);
- proof [lefttosolve2/open-math-agents#88917](https://github.com/lefttosolve2/open-math-agents/pull/88917), file [claim/proofs/oeis-a400814.lean.txt](../a400814/claim/proofs/oeis-a400814.lean.txt).

Both were accepted by the upstream `tools/check.sh` locally (statement: only its one `sorry`; proof: axioms `propext`, `Classical.choice`, `Quot.sound`).

**How.** The statement reuses @darylmartis's merged A400813 model unchanged: nine marked hexagons with Tatham's substitution tables, enumerated cell by cell. Only the star predicate changes.

- A Python port of their model (`../a400814/lantern/hexmodel.py`) reproduces A400813 exactly (n ≤ 8).
- Tabulating every threefold junction by corner signature, exactly one signature reproduces A400814: three ordinary hexagons meeting at **corner 4**. It matches all 12 OEIS terms a(0)..a(11), and the conjectured recurrence and generating function hold on the model through n = 14. No junction type with a Gamma sector comes close.
- Our exact generator (section 1) agrees with the geometry: every major star is centred at Kaplan vertex 5 of all three tiles (the vertex the A400813 file names), and every minor star at **Kaplan vertex 7**. Both are 120° corners.

The proof is their certificate with new data (`../a400814/lantern/cert814.py`, `gen814.py`): the same 105 cell types and substitution table, the minor-star indicator, and one extra step. For the minor stars, the residual of the recurrence maps to a middle vector and then to a −1 eigenvector; all of them vanish at the observed cell. Both files credit @darylmartis.

**Watch.** The proof's check fails until the statement merges. If #88917 is still open an hour after #88888 merges, merge upstream `main` into its branch and push (CLAIMING.md, lesson 3).

### Result (added 2026-11-29, 22:38 UTC)

**Both merged and credited to @ShadowAlzazel.** The statement (#88888) merged first, byte-identical to our file. The proof (#88917) followed after its branch was refreshed against the new `main`, and is listed as "Proof accepted · statement being verified", **18 points**. Neither PR had been picked up by the checker for about 9 hours; merging upstream `main` into each branch (CLAIMING.md, lesson 3) got both checked within an hour.
