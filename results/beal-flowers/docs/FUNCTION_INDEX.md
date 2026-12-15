# Beal collection — code function index

This index locates the included implementations. Mathematical functions and their assumptions are cataloged separately in [FORMULA_CATALOG.md](FORMULA_CATALOG.md). No body was removed: all original Python and HTML programs, all final Stage 03 programs, and the collection runner are included in full.

**145 indexed entries across 11 files:** 102 Python, 43 JavaScript.

Python functions, methods, and lambdas are extracted with the Python AST. The JavaScript scan indexes named function declarations and named arrow bindings; anonymous event handlers and callbacks remain in the full HTML sources. Line numbers refer to the exact included files.

Original Stage 00–02 code is historical: names such as `c3Mobius`, `classify_critical_orbit`, and render functions do not validate their old group, attraction, chaos, or Mandelbrot labels. Read the [Stage 02 audit](../03_arithmetic_audit/STAGE02_AUDIT.md). Source docstrings are not independently certified claims.

## 00_02_originals/stage_01_beal_exact_verification_script.py

[Open source](../00_02_originals/stage_01_beal_exact_verification_script.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `beta_coeffs` | [41](../00_02_originals/stage_01_beal_exact_verification_script.py#L41) | `x: int, y: int` | function or method |
| `K_const` | [51](../00_02_originals/stage_01_beal_exact_verification_script.py#L51) | `x: int, y: int` | function or method |
| `poly_eval` | [56](../00_02_originals/stage_01_beal_exact_verification_script.py#L56) | `coeffs: List[Fraction] \| List[int], T: Fraction` | function or method |
| `poly_deriv` | [63](../00_02_originals/stage_01_beal_exact_verification_script.py#L63) | `coeffs: List[Fraction] \| List[int]` | function or method |
| `newton_step` | [67](../00_02_originals/stage_01_beal_exact_verification_script.py#L67) | `x: int, y: int, coeffs: List[int], t: Fraction, T: Fraction` | function or method |
| `v_p` | [72](../00_02_originals/stage_01_beal_exact_verification_script.py#L72) | `q: Fraction, p: int` | function or method |
| `det_exact` | [86](../00_02_originals/stage_01_beal_exact_verification_script.py#L86) | `matrix: List[List[Fraction]]` | function or method |
| `discriminant_via_sylvester` | [112](../00_02_originals/stage_01_beal_exact_verification_script.py#L112) | `coeffs_asc: List[Fraction]` | function or method |
| `formula_discriminant` | [134](../00_02_originals/stage_01_beal_exact_verification_script.py#L134) | `x: int, y: int, t: Fraction` | function or method |
| `verify_stage00_controls` | [147](../00_02_originals/stage_01_beal_exact_verification_script.py#L147) | `` | function or method |
| `verify_prop11_and_gift` | [175](../00_02_originals/stage_01_beal_exact_verification_script.py#L175) | `` | function or method |
| `verify_lemma31_monotonicity` | [212](../00_02_originals/stage_01_beal_exact_verification_script.py#L212) | `` | function or method |
| `verify_theorem41_discriminants` | [244](../00_02_originals/stage_01_beal_exact_verification_script.py#L244) | `` | function or method |
| `verify_theorem42_and_51_padic` | [258](../00_02_originals/stage_01_beal_exact_verification_script.py#L258) | `` | function or method |

## 00_02_originals/stage_01_beal_precursor_berkovich_explorer.html

[Open source](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `fact` | [305](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L305) | `n` | named function declaration |
| `comb` | [306](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L306) | `n, k` | named function declaration |
| `gcd` | [313](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L313) | `a, b` | named function declaration |
| `buildBeta` | [331](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L331) | `x, y` | named function declaration |
| `evalBeta` | [342](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L342) | `m, T` | named function declaration |
| `evalBetaP` | [347](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L347) | `m, T` | named function declaration |
| `renderFlower` | [354](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L354) | `` | named function declaration |
| `renderBetaMonotone` | [423](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L423) | `` | named function declaration |
| `toX` | [435](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L435) | `u` | named arrow-function binding |
| `toY` | [436](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L436) | `v` | named arrow-function binding |
| `cPow` | [516](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L516) | `zr, zi, n` | named function declaration |
| `renderInnerVertex` | [526](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L526) | `canvasId, mExp` | named function declaration |
| `renderOrbifold` | [593](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L593) | `` | named function declaration |
| `refreshAll` | [661](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L661) | `` | named function declaration |
| `loadControl` | [678](../00_02_originals/stage_01_beal_precursor_berkovich_explorer.html#L678) | `key` | named function declaration |

## 00_02_originals/stage_02_beal_belyi_newton_lab_script.py

[Open source](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `beta_coeffs` | [30](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L30) | `x: int, y: int` | function or method |
| `K_const` | [43](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L43) | `x: int, y: int` | function or method |
| `eval_poly_exact` | [48](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L48) | `coeffs: List[int], T: Fraction` | function or method |
| `eval_beta_prime_exact` | [55](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L55) | `x: int, y: int, T: Fraction` | function or method |
| `newton_step_exact` | [59](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L59) | `x: int, y: int, coeffs: List[int], t: Fraction, T: Fraction` | function or method |
| `v_p` | [66](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L66) | `q: Fraction, p: int` | function or method |
| `prime_factors` | [82](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L82) | `n: int` | function or method |
| `eval_poly_complex` | [101](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L101) | `coeffs: List[int], z: complex` | function or method |
| `eval_beta_prime_complex` | [108](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L108) | `x: int, y: int, K: float, z: complex` | function or method |
| `newton_step_complex` | [112](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L112) | `x: int, y: int, coeffs: List[int], K: float, t: complex, z: complex` | function or method |
| `newton_deriv_complex` | [119](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L119) | `x: int, y: int, z: complex, z_next: complex` | function or method |
| `classify_critical_orbit` | [141](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L141) | `x: int, y: int, t: complex, max_iter: int=300, tol_root: float=1e-09, tol_cycle: float=1e-05` | function or method |
| `complex_c3_lift` | [218](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L218) | `t: float` | function or method |
| `run_exact_stage01_and_02_checks` | [224](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L224) | `` | function or method |
| `run_control_suite_audit` | [275](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L275) | `` | function or method |
| `scan_real_mandelbrot_windows` | [302](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L302) | `x: int, y: int, t_min: float, t_max: float, samples: int=800` | function or method |
| `render_plots` | [323](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L323) | `x: int, y: int, out_dir: str='output/stage02', size: int=420` | function or method |
| `main` | [397](../00_02_originals/stage_02_beal_belyi_newton_lab_script.py#L397) | `` | function or method |

## 00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html

[Open source](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `factorial` | [364](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L364) | `n` | named function declaration |
| `comb` | [370](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L370) | `n, k` | named function declaration |
| `buildBetaModel` | [381](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L381) | `x, y` | named function declaration |
| `evalPolyReal` | [397](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L397) | `coeffs, T` | named function declaration |
| `cMul` | [404](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L404) | `ar, ai, br, bi` | named function declaration |
| `evalBetaComplex` | [406](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L406) | `coeffs, zr, zi` | named function declaration |
| `evalBetaPrimeComplex` | [416](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L416) | `model, zr, zi` | named function declaration |
| `newtonStep` | [433](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L433) | `model, tr, ti, zr, zi` | named function declaration |
| `newtonDeriv` | [444](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L444) | `model, zr, zi, znr, zni` | named function declaration |
| `findRoots` | [459](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L459) | `model, tr, ti` | named function declaration |
| `c3Mobius` | [509](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L509) | `tReal` | named function declaration |
| `getPresetLifts` | [518](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L518) | `p` | named function declaration |
| `analyzeOrbit` | [562](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L562) | `model, tr, ti, maxIter = 260` | named function declaration |
| `renderTPlane` | [610](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L610) | `` | named function declaration |
| `toX` | [680](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L680) | `r` | named arrow-function binding |
| `toY` | [681](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L681) | `im` | named arrow-function binding |
| `renderZPlane` | [742](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L742) | `orbitInfo` | named function declaration |
| `toX` | [796](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L796) | `r` | named arrow-function binding |
| `toY` | [797](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L797) | `im` | named arrow-function binding |
| `renderBifurcation` | [861](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L861) | `` | named function declaration |
| `toY` | [885](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L885) | `v` | named arrow-function binding |
| `renderFlower` | [937](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L937) | `` | named function declaration |
| `gcd3` | [997](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L997) | `a, b, c` | named arrow-function binding |
| `g2` | [998](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L998) | `u, v` | named arrow-function binding |
| `rebuildLiftButtons` | [1012](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L1012) | `` | named function declaration |
| `updateMetrics` | [1035](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L1035) | `orbitInfo` | named function declaration |
| `refreshAll` | [1097](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L1097) | `` | named function declaration |
| `loadPreset` | [1106](../00_02_originals/stage_02_interactive_beal_belyi_newton_explorer.html#L1106) | `key` | named function declaration |

## 03_arithmetic_audit/audit_dynamics.py

[Open source](../03_arithmetic_audit/audit_dynamics.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `coefficients` | [17](../03_arithmetic_audit/audit_dynamics.py#L17) | `x, y` | function or method |
| `beta` | [24](../03_arithmetic_audit/audit_dynamics.py#L24) | `x, y, z` | function or method |
| `beta_prime` | [31](../03_arithmetic_audit/audit_dynamics.py#L31) | `x, y, z` | function or method |
| `newton` | [36](../03_arithmetic_audit/audit_dynamics.py#L36) | `x, y, t, z` | function or method |
| `derivative` | [40](../03_arithmetic_audit/audit_dynamics.py#L40) | `x, y, z, next_z` | function or method |
| `original_classifier_recurrence` | [44](../03_arithmetic_audit/audit_dynamics.py#L44) | `x, y, t, iterations=300` | function or method |
| `run` | [72](../03_arithmetic_audit/audit_dynamics.py#L72) | `` | function or method |
| `run.lambda@L93` | [93](../03_arithmetic_audit/audit_dynamics.py#L93) | `z` | lambda |

## 03_arithmetic_audit/audit_exact_checks.py

[Open source](../03_arithmetic_audit/audit_exact_checks.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `beta_coeffs` | [14](../03_arithmetic_audit/audit_exact_checks.py#L14) | `x, y` | function or method |
| `evaluate` | [25](../03_arithmetic_audit/audit_exact_checks.py#L25) | `c, t` | function or method |
| `derivative` | [32](../03_arithmetic_audit/audit_exact_checks.py#L32) | `c` | function or method |
| `vp` | [36](../03_arithmetic_audit/audit_exact_checks.py#L36) | `q, p` | function or method |
| `homogeneous` | [50](../03_arithmetic_audit/audit_exact_checks.py#L50) | `c, degree, u, v` | function or method |
| `multiply` | [54](../03_arithmetic_audit/audit_exact_checks.py#L54) | `a, b` | function or method |
| `check_collision` | [62](../03_arithmetic_audit/audit_exact_checks.py#L62) | `` | function or method |
| `check_green` | [81](../03_arithmetic_audit/audit_exact_checks.py#L81) | `x, y, p, t, steps=4` | function or method |
| `main` | [119](../03_arithmetic_audit/audit_exact_checks.py#L119) | `` | function or method |

## 03_arithmetic_audit/cycle_certificate.py

[Open source](../03_arithmetic_audit/cycle_certificate.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `Interval.__post_init__` | [25](../03_arithmetic_audit/cycle_certificate.py#L25) | `self` | function or method |
| `Interval.point` | [30](../03_arithmetic_audit/cycle_certificate.py#L30) | `cls, q` | function or method |
| `Interval.__add__` | [34](../03_arithmetic_audit/cycle_certificate.py#L34) | `self, other` | function or method |
| `Interval.__neg__` | [40](../03_arithmetic_audit/cycle_certificate.py#L40) | `self` | function or method |
| `Interval.__sub__` | [43](../03_arithmetic_audit/cycle_certificate.py#L43) | `self, other` | function or method |
| `Interval.__rsub__` | [46](../03_arithmetic_audit/cycle_certificate.py#L46) | `self, other` | function or method |
| `Interval.__mul__` | [49](../03_arithmetic_audit/cycle_certificate.py#L49) | `self, other` | function or method |
| `Interval.__truediv__` | [57](../03_arithmetic_audit/cycle_certificate.py#L57) | `self, other` | function or method |
| `Interval.__pow__` | [63](../03_arithmetic_audit/cycle_certificate.py#L63) | `self, exponent` | function or method |
| `Interval.round_outward` | [73](../03_arithmetic_audit/cycle_certificate.py#L73) | `self, denominator` | function or method |
| `Interval.contains` | [82](../03_arithmetic_audit/cycle_certificate.py#L82) | `self, value` | function or method |
| `Interval.max_abs` | [85](../03_arithmetic_audit/cycle_certificate.py#L85) | `self` | function or method |
| `as_interval` | [89](../03_arithmetic_audit/cycle_certificate.py#L89) | `value` | function or method |
| `beta` | [93](../03_arithmetic_audit/cycle_certificate.py#L93) | `t` | function or method |
| `beta_prime` | [97](../03_arithmetic_audit/cycle_certificate.py#L97) | `t` | function or method |
| `beta_second` | [101](../03_arithmetic_audit/cycle_certificate.py#L101) | `t` | function or method |
| `newton` | [109](../03_arithmetic_audit/cycle_certificate.py#L109) | `q` | function or method |
| `derivative_enclosure` | [114](../03_arithmetic_audit/cycle_certificate.py#L114) | `domain` | function or method |
| `centered_image` | [122](../03_arithmetic_audit/cycle_certificate.py#L122) | `domain, derivative` | function or method |
| `decimal_string` | [128](../03_arithmetic_audit/cycle_certificate.py#L128) | `value` | function or method |
| `interval_record` | [134](../03_arithmetic_audit/cycle_certificate.py#L134) | `interval` | function or method |
| `build_certificate` | [140](../03_arithmetic_audit/cycle_certificate.py#L140) | `` | function or method |
| `main` | [226](../03_arithmetic_audit/cycle_certificate.py#L226) | `` | function or method |

## 03_arithmetic_audit/height_lab.py

[Open source](../03_arithmetic_audit/height_lab.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `beta_coeffs` | [21](../03_arithmetic_audit/height_lab.py#L21) | `x: int, y: int` | function or method |
| `log_integer` | [31](../03_arithmetic_audit/height_lab.py#L31) | `n: int` | function or method |
| `homogeneous_eval` | [39](../03_arithmetic_audit/height_lab.py#L39) | `coeffs: list[int], r: int, s: int` | function or method |
| `primitive_lift` | [45](../03_arithmetic_audit/height_lab.py#L45) | `x: int, y: int, t: Fraction` | function or method |
| `solve_exact_many` | [65](../03_arithmetic_audit/height_lab.py#L65) | `matrix: list[list[int]], rhs: list[list[int]]` | function or method |
| `convolution` | [84](../03_arithmetic_audit/height_lab.py#L84) | `a: list[int], b: list[int]` | function or method |
| `height_certificate` | [92](../03_arithmetic_audit/height_lab.py#L92) | `f: list[int], g: list[int]` | function or method |
| `normalize` | [129](../03_arithmetic_audit/height_lab.py#L129) | `r: int, s: int` | function or method |
| `exact_step_fraction` | [139](../03_arithmetic_audit/height_lab.py#L139) | `x: int, y: int, t: Fraction, q: Fraction` | function or method |
| `valuation` | [146](../03_arithmetic_audit/height_lab.py#L146) | `n: int, p: int` | function or method |
| `local_sphere_audit` | [156](../03_arithmetic_audit/height_lab.py#L156) | `x: int, y: int, t: Fraction, p: int` | function or method |
| `orbit_height` | [190](../03_arithmetic_audit/height_lab.py#L190) | `x: int, y: int, t: Fraction, *, iterations=5, bit_cap=200000, primes=(2, 3, 5, 7, 11, 13)` | function or method |
| `run` | [273](../03_arithmetic_audit/height_lab.py#L273) | `iterations=5, bit_cap=200000` | function or method |
| `main` | [289](../03_arithmetic_audit/height_lab.py#L289) | `` | function or method |

## 03_arithmetic_audit/plot_stage03.py

[Open source](../03_arithmetic_audit/plot_stage03.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `style` | [19](../03_arithmetic_audit/plot_stage03.py#L19) | `` | function or method |
| `basin` | [26](../03_arithmetic_audit/plot_stage03.py#L26) | `n, size=520, steps=60` | function or method |
| `flower` | [57](../03_arithmetic_audit/plot_stage03.py#L57) | `ax, A, x, B, y, C, z, color, title` | function or method |
| `make_flowers` | [76](../03_arithmetic_audit/plot_stage03.py#L76) | `` | function or method |
| `make_heights` | [104](../03_arithmetic_audit/plot_stage03.py#L104) | `` | function or method |
| `make_cycle` | [156](../03_arithmetic_audit/plot_stage03.py#L156) | `` | function or method |
| `make_cycle.newton` | [166](../03_arithmetic_audit/plot_stage03.py#L166) | `t` | function or method |

## 03_arithmetic_audit/resultant_ledger.py

[Open source](../03_arithmetic_audit/resultant_ledger.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `bareiss_determinant` | [12](../03_arithmetic_audit/resultant_ledger.py#L12) | `matrix` | function or method |
| `homogeneous_resultant_abs` | [34](../03_arithmetic_audit/resultant_ledger.py#L34) | `f, g` | function or method |
| `formula` | [44](../03_arithmetic_audit/resultant_ledger.py#L44) | `x, y, t` | function or method |
| `factor_integer` | [60](../03_arithmetic_audit/resultant_ledger.py#L60) | `n` | function or method |
| `run` | [73](../03_arithmetic_audit/resultant_ledger.py#L73) | `` | function or method |

## run_collection.py

[Open source](../run_collection.py)

| Function | Line | Parameters | Kind |
|---|---:|---|---|
| `verify_collection` | [23](../run_collection.py#L23) | `` | function or method |
| `run_program` | [41](../run_collection.py#L41) | `path, label` | function or method |
| `reproduce` | [52](../run_collection.py#L52) | `working, *, include_originals=False, plots=False` | function or method |
| `main` | [86](../run_collection.py#L86) | `` | function or method |

The machine-readable equivalent is [FUNCTION_INDEX.json](FUNCTION_INDEX.json). The exact certificate uses standard-library fractions; plotting and the optional high-precision numerical control have their recorded dependencies.
