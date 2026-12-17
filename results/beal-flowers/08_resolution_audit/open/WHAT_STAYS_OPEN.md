# What stays open next to Beal (Stage 08, 2026-12-17)

Tags: **proven** (checked here or a standard published theorem), **observed** (our computation), **conjectural**, **source's claim** (asserted by a release or preprint, not checked by the Office). OpenAI paths are relative to `openai/math` (cloned read-only; nothing in it was run).

## 1. Fermat–Catalan status

**Statement.** Only finitely many value triples (a^x, b^y, c^z) satisfy a^x + b^y = c^z with gcd(a, b, c) = 1 and 1/x + 1/y + 1/z < 1. One exponent may be 2, and 1^m + 2^3 = 3^2 counts once.

- **Proven (exact, `verify_known.py`):** all 10 known solutions hold, are pairwise coprime and have hyperbolic signatures. Reciprocal sums (1^m taken as 1^7) are 41/42 (five), 19/20 (two), 23/24 (two) and 17/18. The largest term, 30042907² ≈ 9.03·10¹⁴, has 50 bits.
- **Not claimed by OpenAI as a theorem.** Family 385 (CONTENTS.md, `lean/docs/385.md`) claims Beal (all exponents ≥ 3), FLT, positive Nagell–Ljunggren, signed rational Catalan and Erdős–Mollin–Walsh. Fermat–Catalan appears only in a remark in the Beal paper (`build/main.tex`, §1.2). Applying the abc paper's Theorem A with ε = 1/42 gives M ≤ max{rad(xyz)^{43/42}, tow₆(43·10¹⁵)}. Since rad(xyz) ≤ M^{41/42}, this yields the uniform bound M ≤ tow₆(43·10¹⁵), "far beyond the range of exhaustive search" (**source's claim**). Finiteness follows at once, but it is the classical abc ⇒ Fermat–Catalan step of [Darmon–Granville §5.2](https://doi.org/10.1112/blms/27.6.513), not a new argument. The paper adds: "Our proof is independent of this estimate."
- **Lean.** No Fermat–Catalan statement appears in `lean/formalization.yaml` or `lean/ComparatorChallenges/`. The abc paper's effective Theorem A is formalized: EffectiveABC `explicit_abc_bound` and ClassicalABC `abc` (**source's claim**). The Beal Lean (`OAI/NumberTheory/Beal/Main.lean`) assumes all exponents are ≥ 3. **No exponent-2 signature is formalized.** Its rational-Catalan section reaches exponent 2 only through published results (Darmon–Merel; Euler's and Fermat's descents).
- **Web check (2026-12-17).** One independent researcher posted two unrefereed Zenodo records claiming Lean derivations of Fermat–Catalan finiteness:
  - [24982466](https://zenodo.org/records/24982466) (Dec 9), from Alpöge's *announced* abc statement.
  - [25134529](https://zenodo.org/records/25134529) (Dec 13), from OpenAI's Lean abc theorem `abc.variants.lt_constant_mul`. It calls the result "unconditional" only relative to OpenAI's unreviewed proof.
  
  Both are **the source's claim**. The Office has not replayed either one, and one linked GitHub issue could not be read: the fetch service hit its rate limit. No claim to an explicit, searchable bound turned up, nor any claim that the 10 known solutions are all of them. [Wikipedia](https://en.wikipedia.org/wiki/Fermat%E2%80%93Catalan_conjecture) (stored copy, Sept 2026) and the [2024 survey](https://arxiv.org/abs/2412.11933) list the conjecture as open.
- **Net.** Granting every OpenAI claim, Fermat–Catalan *finiteness* follows with an astronomical bound. Whether the list of 10 is complete stays **conjectural**.

## 2. Census

**What was searched** (`fc_census.py`, standard library, exact integers): every coprime a^x + b^y = c^z with all three values ≤ B, at B = 10¹⁵ and B = 10¹⁷. Each value gets its *maximal* exponent, and 1 gets ∞. A triple is hyperbolic exactly when it is so with maximal exponents, and then at most one value is a pure square. The search splits into three loops:
- L1: all pairs of values with exponent ≥ 4, plus 1 (21,346 at 10¹⁷), checking their sum and difference.
- L2: values with exponent ≥ 7, plus 1, against every cube, for {square, cube, 7+}.
- L3: a³ ± b³ = h through the divisors of h (a + b or c − a), for {cube, cube, 4+}.

Every hit is re-checked for equality, gcd = 1 and hyperbolicity.

| B | Coprime hyperbolic triples | Non-coprime candidates discarded | Time |
|---|---|---|---|
| 10¹⁵ | 10 | 1,791 | 41 s |
| 10¹⁷ | 10 | 3,571 | 6 min 16 s |

- **Observed:** both runs return exactly the 10 known solutions (all have M < 10¹⁵) and nothing else. `census_1e15.json` and `census_1e17.json` hold the outputs.
- **Control:** an independent brute force over all 10,491 perfect powers ≤ 10⁸ (`fc_bruteforce_control.py`, `control_output.txt`) agrees with the census: the 5 small solutions.
- **Honest scale.** [Sikora's search](https://arxiv.org/abs/2412.11933) (survey, Prop. 1.3) reached c^z < 2¹⁰⁰ ≈ 1.3·10³⁰. Ours is a reproducible control, not new territory.

**Stage 06 follow-up** (`e9_multiples.py`, exact rationals): on the Stage 06 curve E₉: Y² = X³ − 34992 with Q = (73, 595), each kQ gives m³ − n³ = 9h³. For 0 < |k| ≤ 240 (`e9_multiples_output_240.json`, 6 min 41 s, h up to 568,062 bits), **observed**:
- gcd(m, n, h) = 1;
- 9h³ is never a perfect power;
- h is never a square;
- v₂(h) = v₂(k) + 1, v₃(h) = v₃(k) + 1 and v₇₃(h) = v₇₃(k) + 1 (v₇₃(h) = 2 at k = 73, 146, 219).

## 3. Ranked open targets

**1. Office Lean rebuild of OpenAI's Beal proof.**
- *Statement:* `BealConjecture.beal_conjecture` (`ComparatorChallenges/Beal.lean`), checked against the Formal Conjectures text in `../statement/STATEMENT_AUDIT.md`.
- *Status:* **source's claim** (Comparator, `formalization.yaml`). Not rebuilt by the Office.
- *Facts:* 655 files and about 98k lines under `OAI/NumberTheory/Beal`. The closure is 924 files (`08_resolution_audit/leanmap/closure.json`). The toolchain is Lean v4.34.1, while the Office pins v4.33.1. `385.md` says the Lean proof **differs from the paper's proof**.
- *Attack:* METHOD.md's third-party replay: scan for `#eval`, `run_cmd`, `IO` and `initialize`; build offline in MasterCloud; run `#print axioms` on the headline theorem; diff the statement. Decisive, and the Office's strength.

**2. Erdős–Mollin–Walsh, an independent search.**
- *Statement:* if n − d, n, n + d are powerful with n > d > 0, then d ≥ 3.
- *Status:* **source's claim**, not Lean-checked. `formalization.yaml` has no entry for it, and `385.md`: "the formalization does not cover the main results of the other three papers". The d = 1, 2 cases rest on C++ ideal-lattice searches, to ns³ ≤ 2¹¹⁴ (46 pairs) and ns³ ≤ 3·2¹²⁶ (15 pairs). Prior work: a Lean check below 10¹⁴ (Mian–Siddique, arXiv:2609.25011, cited by the paper; not opened here).
- *Attack:* reimplement the d = 1 search from §V of the paper, without their code, and require the same 46 pairs (control: 8, 9 and the known pairs below 10¹⁴). The height bound (Theorem A:cut) stays a citation.

**3. Completeness of the Fermat–Catalan list, and h on E₉ as a square.**
- *Statements:*
  - (a) The 10 known solutions are all of them (**conjectural**). The smallest open signature is (2, 5, 7), and (2, 3, 11) is solved only under GRH ([Freitas–Naskręcki–Stoll](https://arxiv.org/abs/1703.05058)).
  - (b) No k ≠ 0 makes 9h³(kQ) a perfect power.
- *Status of (b):*
  - **proven** along 2ʲQ (the Beal paper's Proposition `prop:family`; Office-checked in Stage 06);
  - **observed** for |k| ≤ 240;
  - exponent e ≥ 3 would be a primitive (3, 3, e) Beal case. For primes e ≤ 10⁹ this is excluded in the literature ([Chen–Siksek](https://doi.org/10.1016/j.jalgebra.2009.03.010) with Kraus, Bruin and Dahmen; [Freitas](https://doi.org/10.4171/CMH/386) for e ≡ 2 mod 3);
  - **e = 2 is outside Beal:** 9h³ is a square exactly when h is a square (**proven**: v₃ = 2 + 3v₃(h)).
- *Attack:* prove the three observed valuation laws with the 2-, 3- and 73-adic formal groups. Q reduces mod 73 to (0, 11), a point of order 3 (**proven**: 11² ≡ −34992 mod 73). The laws would force any exponent e to divide v₂(k) + 1, 5 + 3v₃(k) and v₇₃(k) + 1. In particular a square h needs 2·3·73 = 438 | k (**conjectural**, conditional on the laws). That gives a first exact test at k = 438, plus a primitive-divisor argument (Silverman) for the rest. For (a), first replay the Zenodo Lean derivation (Step 0 before effort).

Ranked lower: human review of the Beal paper. Its Theorem 1.2 underlies the Stage 06 citations, and the Lean covers a different proof.
