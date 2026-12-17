# Beal statement audit (openai/math @ d8a83e95)

Tags: **[proven]** = I checked it by reading source or by exact computation; **[observed]** = I saw it but it is not a full check; **[source's claim]** = someone else says so. I did not build or run any Lean or any code from the repo. All paths below are under `lean/` unless they start with `/`.

## Statement diff

- I downloaded the upstream file `FormalConjectures/Wikipedia/BealConjecture.lean` twice: at the commit GCD.lean cites (`9ffa7bd5…`) and at `main` (fetched 2026-12-17). The two files are byte-identical (sha256 `25e12b65…ae8b6`). The copies are not stored in the Office; the hash identifies them. **[proven]**
- I compared the `def bealConjecture` block token by token (script `08_resolution_audit/statement/scripts/tokdiff.py`): upstream lines 30–32, `ComparatorChallenges/Beal.lean:22-24` and `OAI/NumberTheory/Beal/GCD.lean:33-35`. All three have **65 tokens, identical tokens and identical bytes**. The line `theorem beal_conjecture : bealConjecture` is also identical (upstream :39, Beal.lean:26, GCD.lean:38). **[proven]**
- Only the surrounding context differs. Upstream uses `module`, `public import FormalConjecturesUtil`, `@[expose] public section` and `@[category research open, AMS 11]`. The challenge file uses `import Mathlib` and has no attribute. These differences should not change the statement's meaning, because the attribute is metadata and nothing in the statement depends on FormalConjecturesUtil. That is my judgment, not a compiled check: no one has elaborated the two files against each other. **[observed]**
- Upstream's own `flt_of_beal_conjecture` (lines 64–87) is not part of the challenge. **[proven]**

## Bridge to the gcd form

- `Beal.json` sets the challenge module to `ComparatorChallenges.Beal`, the solution module to `OAI.NumberTheory.Beal.GCD`, the theorem to `BealConjecture.beal_conjecture`, `definition_names: []`, axioms `propext`, `Quot.sound` and `Classical.choice`, and `enable_nanoda: false`. **[proven]**
- An empty `definition_names` is the correct setting here. Comparator's internals, step 4, require every declaration used in the challenge statement to be identical in the solution environment, `bealConjecture`'s body included. `definition_names` is only for sorried holes. **[proven, by reading the comparator README; its behavior is the source's claim]**
- `Main.lean:31-35` proves this: for all natural numbers `a, b, c, x, y, z` with `0 < a, b, c`, `3 ≤ x, y, z` and `a^x + b^y = c^z`, there is a prime `p` with `p ∣ a, b, c`. **[proven, the statement only]**
- `GCD.lean:38-47`, in plain words:
  1. Turn `A ≠ 0` into `0 < A`, and so on.
  2. Pass `2 < x` where Main.lean asks for `3 ≤ x`. On ℕ, Lean defines `2 < x` as `2+1 ≤ x`, so the two are definitionally equal.
  3. Get the common prime `p`.
  4. `p` divides each element of `{A,B,C}`, so it divides `Finset.gcd {A,B,C} id`.
  5. The gcd is not 0 because `A ≠ 0`.
  6. So `1 < p ≤ gcd`. **[proven, reasoning]**
- Edge cases:
  - `A ≠ 0` is the same as `0 < A` on ℕ. **[proven]**
  - `2 < x` is the same as `3 ≤ x` on ℕ. **[proven]**
  - If two bases are equal, the Finset drops the duplicate, which leaves the gcd unchanged. **[proven]**
  - When `A ≠ 0`, "gcd > 1" is equivalent to "some prime divides A, B and C". Only the direction the proof needs is used. **[proven]**
- ℕ versus ℤ:
  - The usual Beal conjecture is stated for positive integers with x, y, z > 2. This statement is exactly that. **[proven]**
  - Negative bases are not in the Lean statement. They add nothing mathematically: with all bases nonzero, ±|A|^x ± |B|^y = ±|C|^z forces one of the three absolute values to be the sum of the other two. That gives a positive solution with the same bases and the same exponents, possibly in a different order. **[proven, reasoning; also checked on the box 1..29 in `scripts/edge.py`]**
  - This ℤ corollary is **not formalized**. **[proven]**
- Sanity checks by exact computation: 2³+2³=2⁴ (gcd 2), 3³+6³=3⁵ (gcd 3), 7⁶+7⁷=98³ (gcd 7), and 3²+4²=5² (gcd 1, which shows why the exponents must be greater than 2). A small search found no coprime solutions with all exponents ≥ 3. **[observed; not evidence for the theorem]**

## Fermat corollary

- `ComparatorChallenges/FermatLastTheorem.lean:22` states Mathlib's `FermatLastTheorem` and adds no definitions. `FermatLastTheorem.json` uses the same axioms and `enable_nanoda: false`. **[proven]**
- At the pinned Mathlib commit, `FLT/Basic.lean` defines `FermatLastTheorem := ∀ n ≥ 3, FermatLastTheoremFor n`. It also provides `fermatLastTheoremWith_of_fermatLastTheoremWith_coprime`, which means it is enough to handle `{a,b,c}.gcd id = 1`. **[proven, read]**
- `OAI/NumberTheory/Beal/FermatLastTheorem.lean:32-38` applies that lemma, then applies `beal_conjecture` with x = y = z = n to get `1 < gcd`. Rewriting with `gcd = 1` gives `1 < 1`, a contradiction. **[proven, reasoning]**

## Toolchain

- `lean-toolchain`: `leanprover/lean4:v4.34.1`. `lakefile.lean:99-100` and `lake-manifest.json` pin Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`. **[proven]**
- `lakefile.lean` patches 27 non-Mathlib dependencies before or after resolution (`patches/*-lean4341.patch`). No patch targets Mathlib. **[proven]**
- The Beal proof tree also imports OAI modules from ExtendedRiemannHypothesis and Transcendence. **[observed]**
- `formalization.yaml` has no "family 385" key; the number 385 is only the docs file name. Its entries, verbatim:
  - lines 332–335: title "Beal's conjecture and primes of order three", authors ["OpenAI"], id `../preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf`, type article
  - lines 1193–1195: `comparator_config: ComparatorChallenges/Beal.json`, `declaration: BealConjecture.beal_conjecture`, `file: OAI/NumberTheory/Beal/GCD.lean`
  - lines 1533–1535: the FLT config, `OAI.NumberTheory.Beal.fermatLastTheorem`, `OAI/NumberTheory/Beal/FermatLastTheorem.lean`
  - line 1142: `status.scope` reads "Partial progress." (repo-wide) **[proven]**

## Who checked what

- `docs/385.md:12-14` says "Lean proves Beal's conjecture", and also that the Lean proof differs from the paper's proof. **[source's claim]**
- The repo has no CI that runs comparator; `.github/workflows` holds only `lock-prs.yml`. **[proven]**
- Andrew Sutherland's page (last updated 2026-12-15 15:21 UTC; checks run with Claude Code). My curl was blocked (403), so I read it only through a fetch summary of a stored copy dated 2026-12-16 09:42 UTC. Everything below is **[source's claim]**:
  - Commit `d8a83e95f278`, Lean v4.34.1, Mathlib `d13f23b7`; 925 modules, 176,218 lines; run on a 192-core EPYC machine in a sandbox with no network access.
  - The sandboxed build passed. The challenge files were compiled against a separate pristine Mathlib: 2 sorry warnings, 0 errors.
  - `#print axioms` shows only propext, Classical.choice and Quot.sound.
  - `leanchecker` and lean4lean accepted 925 of 925 modules.
  - On the exports, con-leche, con-ron, nanoda, the default kernel and the paranoid kernel all passed. Nanoda was run even though the config disables it.
  - `lake comparator` (v4.36.0) and standalone Comparator (v4.34.0) both printed "Your solution is okay!"
  - Beal's statement was matched to Formal Conjectures by comparing source text, not by compiling one against the other.

## What is not checked

- That the statements faithfully capture what the papers claim. The paper's own proof is also unchecked, because the Lean proof differs from it. **[source's claim, Sutherland]**
- An elaboration of upstream FormalConjectures against this challenge. **[observed: nobody reports doing it]**
- By me: any build, any kernel replay, and the 3,000+ lines of `OAI/NumberTheory/Beal/*` proof content. I audited the statement only.
- The ℤ or signed form of Beal, which is not formalized.
- Lean v4.36's lean4lean could not read the v4.34 exports. **[source's claim]**
