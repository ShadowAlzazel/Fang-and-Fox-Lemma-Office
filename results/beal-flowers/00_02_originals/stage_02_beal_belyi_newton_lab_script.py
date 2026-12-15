#!/usr/bin/env python3
"""
Stage 02: Beal Belyi-Newton Parameter Plane, Parity Dichotomy, and Exact p-adic Audit.

Works out of the box with ONLY the Python 3.11+ standard library for exact rational
verification, orbit classification, cycle multiplier computation, and control audits.
Pass --plot (requires numpy and matplotlib) to save high-res PNGs into output/stage02/.

Examples:
    python stage02_beal_newton.py
    python stage02_beal_newton.py --plot
    python stage02_beal_newton.py --x 2 --y 3 --plot
"""

from __future__ import annotations

import argparse
import cmath
import math
import os
from dataclasses import dataclass
from fractions import Fraction
from typing import List, Optional, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Belyi-Beta Polynomial Construction (Integer / Rational Arithmetic)
# ---------------------------------------------------------------------------

def beta_coeffs(x: int, y: int) -> List[int]:
    """
    Exact integer coefficients [c_0, c_1, ..., c_d] of beta_{x,y}(T),
    where d = x + y - 1 and beta'_{x,y}(T) = K_{x,y} * T^(x-1) * (1 - T)^(y-1).
    """
    d = x + y - 1
    coeffs = [0] * (d + 1)
    for j in range(y):
        sign = -1 if (j % 2 == 1) else 1
        coeffs[x + j] = sign * math.comb(d, x + j) * math.comb(x + j - 1, j)
    return coeffs


def K_const(x: int, y: int) -> int:
    d = x + y - 1
    return math.factorial(d) // (math.factorial(x - 1) * math.factorial(y - 1))


def eval_poly_exact(coeffs: List[int], T: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(coeffs):
        acc = acc * T + c
    return acc


def eval_beta_prime_exact(x: int, y: int, T: Fraction) -> Fraction:
    return Fraction(K_const(x, y)) * (T ** (x - 1)) * ((1 - T) ** (y - 1))


def newton_step_exact(x: int, y: int, coeffs: List[int], t: Fraction, T: Fraction) -> Fraction:
    bp = eval_beta_prime_exact(x, y, T)
    if bp == 0:
        raise ZeroDivisionError(f"Landed on pole T={T}")
    return T - (eval_poly_exact(coeffs, T) - t) / bp


def v_p(q: Fraction, p: int) -> int:
    """Exact p-adic valuation of a nonzero rational Fraction."""
    if q == 0:
        raise ValueError("v_p(0) is +infinity")
    v = 0
    num = abs(q.numerator)
    den = q.denominator
    while num % p == 0:
        num //= p
        v += 1
    while den % p == 0:
        den //= p
        v -= 1
    return v


def prime_factors(n: int) -> List[int]:
    n = abs(n)
    factors = []
    f = 2
    while f * f <= n:
        if n % f == 0:
            factors.append(f)
            while n % f == 0:
                n //= f
        f += 1
    if n > 1:
        factors.append(n)
    return factors


# ---------------------------------------------------------------------------
# 2. Fast Complex Dynamics & Multiplier Computation
# ---------------------------------------------------------------------------

def eval_poly_complex(coeffs: List[int], z: complex) -> complex:
    acc = 0j
    for c in reversed(coeffs):
        acc = acc * z + c
    return acc


def eval_beta_prime_complex(x: int, y: int, K: float, z: complex) -> complex:
    return K * (z ** (x - 1)) * ((1.0 - z) ** (y - 1))


def newton_step_complex(x: int, y: int, coeffs: List[int], K: float, t: complex, z: complex) -> complex:
    bp = eval_beta_prime_complex(x, y, K, z)
    if abs(bp) < 1e-15:
        return complex(float("inf"), float("inf"))
    return z - (eval_poly_complex(coeffs, z) - t) / bp


def newton_deriv_complex(x: int, y: int, z: complex, z_next: complex) -> complex:
    """
    Proposition 2.3 (Exact Anchor-Form Derivative):
        N'(z) = (z - N(z)) * ((x - 1) - (d - 1)*z) / (z * (1 - z))
    """
    d = x + y - 1
    denom = z * (1.0 - z)
    if abs(denom) < 1e-15:
        return complex(float("inf"), float("inf"))
    return (z - z_next) * ((x - 1) - (d - 1) * z) / denom


@dataclass
class OrbitClassification:
    status: str               # "ROOT_REAL", "ROOT_COMPLEX", "CYCLE", "POLE_ESCAPE", "CHAOTIC"
    period: int               # 1 for root, >=2 for attracting cycle, 0 otherwise
    limit_point: Optional[complex]
    multiplier: Optional[complex]
    lyapunov: float
    steps: int


def classify_critical_orbit(
    x: int,
    y: int,
    t: complex,
    max_iter: int = 300,
    tol_root: float = 1e-9,
    tol_cycle: float = 1e-5,
) -> OrbitClassification:
    coeffs = beta_coeffs(x, y)
    K = float(K_const(x, y))
    d = x + y - 1
    z = complex((x - 1) / (d - 1), 0.0)

    orbit: List[complex] = [z]
    lyap_sum = 0.0
    lyap_count = 0

    for n in range(1, max_iter + 1):
        z_next = newton_step_complex(x, y, coeffs, K, t, z)
        if not (math.isfinite(z_next.real) and math.isfinite(z_next.imag)) or abs(z_next) > 1e8:
            return OrbitClassification("POLE_ESCAPE", 0, None, None, float("nan"), n)

        deriv = newton_deriv_complex(x, y, z, z_next)
        if n > 20 and math.isfinite(abs(deriv)) and abs(deriv) > 1e-30:
            lyap_sum += math.log(abs(deriv))
            lyap_count += 1

        if abs(z_next - z) < tol_root and abs(eval_poly_complex(coeffs, z_next) - t) < 1e-6:
            status = "ROOT_REAL" if abs(z_next.imag) < 1e-6 else "ROOT_COMPLEX"
            return OrbitClassification(status, 1, z_next, 0j, float("-inf"), n)

        z = z_next
        orbit.append(z)

    # Check for attracting cycle of period 2..32 in the tail
    z_end = orbit[-1]
    for p in range(2, 33):
        if abs(z_end - orbit[-1 - p]) < tol_cycle:
            # Verify full cycle & compute exact multiplier via Proposition 2.3
            cycle_pts = orbit[-p:]
            mult = 1.0 + 0j
            for j in range(p):
                zj = cycle_pts[j]
                zj1 = cycle_pts[(j + 1) % p]
                mult *= newton_deriv_complex(x, y, zj, zj1)
            lyap = math.log(max(abs(mult), 1e-300)) / p
            return OrbitClassification("CYCLE", p, z_end, mult, lyap, max_iter)

    lyap_est = lyap_sum / lyap_count if lyap_count > 0 else float("nan")
    return OrbitClassification("CHAOTIC", 0, z_end, None, lyap_est, max_iter)


# ---------------------------------------------------------------------------
# 3. Look-Alike Control Suite & S_3 / C_3 Mobius Lifts
# ---------------------------------------------------------------------------

@dataclass
class BealControl:
    name: str
    A: int
    x: int
    B: int
    y: int
    C: int
    z: int
    note: str


CONTROLS = [
    BealControl("C1_Hyperbolic_Exp2_A", 13, 2, 7, 3, 2, 9, "13^2 + 7^3 = 2^9 (coprime, hyperbolic, x=2)"),
    BealControl("C2_Hyperbolic_Exp2_B", 7, 2, 2, 5, 3, 4, "7^2 + 2^5 = 3^4 (coprime, hyperbolic, x=2)"),
    BealControl("C3_NonCoprime_OddOdd", 3, 3, 6, 3, 3, 5, "3^3 + 6^3 = 3^5 (gcd=3, Odd-Odd)"),
    BealControl("C4_NonCoprime_OddEven", 7, 3, 7, 4, 14, 3, "7^3 + 7^4 = 14^3 (gcd=7, Odd-Even)"),
    BealControl("C5_Coprime_NearMiss", 5, 3, 6, 3, 7, 3, "5^3 + 6^3 = 341 vs 7^3 = 343 (misses by 2)"),
]


def complex_c3_lift(t: float) -> complex:
    """Complex Mobius lift M_omega(t) = (t + omega) / (omega * t + 1), omega = e^(2*pi*i/3)."""
    omega = cmath.exp(2j * math.pi / 3.0)
    return (t + omega) / (omega * t + 1.0)


def run_exact_stage01_and_02_checks() -> None:
    print("=" * 80)
    print("STAGE 02 EXACT RATIONAL CHECKS (Belyi Polynomials, Thresholds & p-adic Trap)")
    print("=" * 80)

    for x, y in [(2, 3), (3, 3), (3, 4), (3, 5), (2, 5)]:
        coeffs = beta_coeffs(x, y)
        d = x + y - 1
        w = Fraction(x - 1, d - 1)
        bw = eval_poly_exact(coeffs, w)
        bpw = eval_beta_prime_exact(x, y, w)
        t_minus = bw - w * bpw
        t_plus = bw + (1 - w) * bpw
        assert eval_poly_exact(coeffs, Fraction(0)) == 0
        assert eval_poly_exact(coeffs, Fraction(1)) == 1
        assert newton_step_exact(x, y, coeffs, t_minus, w) == 0
        assert newton_step_exact(x, y, coeffs, t_plus, w) == 1
        parity = f"{'Even' if x % 2 == 0 else 'Odd'}-{'Even' if y % 2 == 0 else 'Odd'}"
        print(
            f"(x,y)=({x},{y}) d={d} [{parity:9s}]  w={str(w):4s}  "
            f"t-={str(t_minus):11s} ({float(t_minus):+.5f})  "
            f"t+={str(t_plus):11s} ({float(t_plus):+.5f})"
        )

    print("\n--- Exact p-adic Sphere Trap Verification (Stage 01 Theorem 4.1) ---")
    # Test on t = 5 / 11^3 for (3,3) (d=5, prime p=11 > d, v_11(t) = -3)
    x, y = 3, 3
    coeffs = beta_coeffs(x, y)
    p = 11
    t_test = Fraction(5, p ** 3)
    T = Fraction(x - 1, x + y - 2)
    vals = []
    for step in range(1, 5):
        T = newton_step_exact(x, y, coeffs, t_test, T)
        vals.append(v_p(T, p))
    print(f"(3,3) at t = 5/11^3 (v_11(t) = -3): v_11(T_1..T_4) = {vals}  [Expected: [-3, -3, -3, -3]]")
    assert vals == [-3, -3, -3, -3]

    # Also test C1's S_3 lift t_2 = -169/343 at p = 7 > d = 4 for (2,3)
    x, y = 2, 3
    coeffs = beta_coeffs(x, y)
    t_c1_2 = Fraction(-169, 343)
    T = Fraction(x - 1, x + y - 2)
    vals_c1 = []
    for step in range(1, 5):
        T = newton_step_exact(x, y, coeffs, t_c1_2, T)
        vals_c1.append(v_p(T, 7))
    print(f"C1 (2,3) at t_2 = -169/7^3 (v_7(t_2) = -3): v_7(T_1..T_4) = {vals_c1}  [Expected: [-3, -3, -3, -3]]")
    assert vals_c1 == [-3, -3, -3, -3]


def run_control_suite_audit() -> None:
    print("\n" + "=" * 80)
    print("STAGE 02 LOOK-ALIKE CONTROL SUITE AUDIT (S_3 Real Lifts + C_3 Complex Lift)")
    print("=" * 80)

    for ctrl in CONTROLS:
        Ax, By, Cz = ctrl.A ** ctrl.x, ctrl.B ** ctrl.y, ctrl.C ** ctrl.z
        g = math.gcd(math.gcd(ctrl.A, ctrl.B), ctrl.C)
        t0 = Ax / Cz
        lifts = [
            ("t0 = A^x/C^z   ", complex(t0, 0.0)),
            ("t1 = C^z/A^x   ", complex(Cz / Ax, 0.0)),
            ("t2 = -A^x/B^y  ", complex(-Ax / By, 0.0)),
            ("M_w(t0) [C3]   ", complex_c3_lift(t0)),
            ("M_w(t2) [C3]   ", complex_c3_lift(-Ax / By)),
        ]
        print(f"\n[{ctrl.name}] {ctrl.note} | gcd={g} | diff={Ax + By - Cz}")
        for label, t_val in lifts:
            res = classify_critical_orbit(ctrl.x, ctrl.y, t_val)
            mult_str = f"|lam|={abs(res.multiplier):.4f}" if res.multiplier is not None else "n/a"
            lyap_str = f"lyap={res.lyapunov:+.4f}" if math.isfinite(res.lyapunov) else "lyap=-inf"
            print(
                f"  {label}  t=({t_val.real:+.4f}{t_val.imag:+.4f}j) -> "
                f"{res.status:12s} (per={res.period:2d}, steps={res.steps:3d}, {mult_str:12s}, {lyap_str})"
            )


def scan_real_mandelbrot_windows(x: int, y: int, t_min: float, t_max: float, samples: int = 800) -> None:
    print(f"\n--- Scanning Real Ray [{t_min}, {t_max}] for ({x},{y}) ({samples} samples) ---")
    counts = {"ROOT_REAL": 0, "CYCLE": 0, "CHAOTIC": 0, "POLE_ESCAPE": 0}
    sample_cycles: List[Tuple[float, int, float]] = []
    for i in range(samples):
        t_val = t_min + (t_max - t_min) * (i + 0.5) / samples
        res = classify_critical_orbit(x, y, complex(t_val, 0.0), max_iter=240)
        counts[res.status] = counts.get(res.status, 0) + 1
        if res.status == "CYCLE" and len(sample_cycles) < 6:
            sample_cycles.append((t_val, res.period, abs(res.multiplier) if res.multiplier else 0.0))
    print(f"  Summary counts: {counts}")
    if sample_cycles:
        print("  Example real Mandelbrot-window hits (t, period, |multiplier|):")
        for tv, per, lam in sample_cycles:
            print(f"    t = {tv:+.6f}  period = {per:2d}  |lambda| = {lam:.5f}")


# ---------------------------------------------------------------------------
# 4. Optional High-Res PNG Rendering (--plot)
# ---------------------------------------------------------------------------

def render_plots(x: int, y: int, out_dir: str = "output/stage02", size: int = 420) -> None:
    try:
        import numpy as np
        import matplotlib.pyplot as plt
    except ImportError:
        print("\n[INFO] --plot requires numpy and matplotlib. Skipping PNG output.")
        return

    os.makedirs(out_dir, exist_ok=True)
    coeffs = beta_coeffs(x, y)
    K = float(K_const(x, y))
    d = x + y - 1
    w = (x - 1) / (d - 1)

    # 1. Complex t-Parameter Plane
    re = np.linspace(-2.2, 3.2, size)
    im = np.linspace(-2.2, 2.2, size)
    T_grid = re[None, :] + 1j * im[:, None]
    Z = np.full_like(T_grid, w + 0j)
    active = np.ones(T_grid.shape, dtype=bool)
    conv_step = np.zeros(T_grid.shape, dtype=float)
    root_angle = np.zeros(T_grid.shape, dtype=float)

    max_iter = 90
    for step in range(1, max_iter + 1):
        za = Z[active]
        ta = T_grid[active]
        # Horner evaluation of beta(z)
        val = np.zeros_like(za)
        for c in reversed(coeffs):
            val = val * za + c
        bp = K * (za ** (x - 1)) * ((1.0 - za) ** (y - 1))
        safe = np.abs(bp) > 1e-14
        dz = np.zeros_like(za)
        dz[safe] = (val[safe] - ta[safe]) / bp[safe]
        z_new = za - dz

        done = (~safe) | (np.abs(z_new) > 1e6) | ((np.abs(dz) < 1e-6) & (np.abs(val - ta) < 1e-4))
        idx = np.flatnonzero(active)
        done_idx = idx[done]
        conv_step.flat[done_idx] = step
        root_angle.flat[done_idx] = np.angle(z_new[done])
        Z.flat[idx] = z_new
        active.flat[done_idx] = False
        if not np.any(active):
            break

    # Color: converged pixels by root angle & steps; non-converged (Mandelbrot copies!) bright gold/black
    img = np.zeros((size, size, 3), dtype=float)
    converged = ~active
    hue = (root_angle[converged] + math.pi) / (2 * math.pi)
    shade = 0.25 + 0.75 * np.exp(-conv_step[converged] / 28.0)
    # HSV-like jewel map
    img[converged, 0] = (0.5 + 0.5 * np.cos(2 * math.pi * hue)) * shade
    img[converged, 1] = (0.5 + 0.5 * np.cos(2 * math.pi * (hue + 0.33))) * shade
    img[converged, 2] = (0.5 + 0.5 * np.cos(2 * math.pi * (hue + 0.67))) * shade
    # Non-converged (Mandelbrot copies & chaotic regions)
    img[active] = [0.95, 0.78, 0.22]

    fig, ax = plt.subplots(figsize=(8, 6.6), dpi=160)
    ax.imshow(img, extent=[-2.2, 3.2, -2.2, 2.2], origin="lower")
    ax.axhline(0, color="white", lw=0.5, alpha=0.4)
    ax.axvline(0, color="white", lw=0.5, alpha=0.4)
    ax.axvline(1, color="white", lw=0.5, alpha=0.4)
    ax.set_title(f"Stage 02: Unicritical Beal Belyi-Newton t-Plane for (x,y)=({x},{y}), w={x-1}/{d-1}")
    ax.set_xlabel("Re(t)")
    ax.set_ylabel("Im(t)")
    out_path = os.path.join(out_dir, f"beal_t_plane_{x}_{y}.png")
    fig.tight_layout()
    fig.savefig(out_path)
    plt.close(fig)
    print(f"[SAVED] {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Stage 02 Beal Belyi-Newton Lab")
    parser.add_argument("--x", type=int, default=2, help="Exponent x for optional plot (default: 2)")
    parser.add_argument("--y", type=int, default=3, help="Exponent y for optional plot (default: 3)")
    parser.add_argument("--plot", action="store_true", help="Render PNG parameter plane into output/stage02/")
    args = parser.parse_args()

    run_exact_stage01_and_02_checks()
    run_control_suite_audit()

    # Demonstrate the Parity Dichotomy directly across real rays
    scan_real_mandelbrot_windows(2, 3, -3.0, -0.02, samples=600)
    scan_real_mandelbrot_windows(3, 3, -3.0, -0.02, samples=600)
    scan_real_mandelbrot_windows(3, 4, 1.02, 10.0, samples=600)

    if args.plot:
        render_plots(args.x, args.y)


if __name__ == "__main__":
    main()