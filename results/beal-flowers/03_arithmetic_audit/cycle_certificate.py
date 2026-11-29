#!/usr/bin/env python3
"""Exact rational interval certificate for a non-root Newton period-four cycle.

Map: N(T) = T - (6*T**2 - 8*T**3 + 3*T**4 + 37/20)
                    / (12*T*(1-T)**2).

Every operation used in the certificate is a fractions.Fraction operation.
Decimal output is for display only. No floating-point orbit is used.
Run with Python 3.11+: python3 cycle_certificate.py
"""
from __future__ import annotations

import json
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction as Q
from pathlib import Path


@dataclass(frozen=True)
class Interval:
    lo: Q
    hi: Q

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("Reversed interval")

    @classmethod
    def point(cls, q):
        q = Q(q)
        return cls(q, q)

    def __add__(self, other):
        other = as_interval(other)
        return Interval(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-as_interval(other))

    def __rsub__(self, other):
        return as_interval(other) + (-self)

    def __mul__(self, other):
        other = as_interval(other)
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return Interval(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = as_interval(other)
        if other.lo <= 0 <= other.hi:
            raise ZeroDivisionError("Interval denominator contains zero")
        return self * Interval(1 / other.hi, 1 / other.lo)

    def __pow__(self, exponent):
        if not isinstance(exponent, int) or exponent < 0:
            raise ValueError("Only nonnegative integer powers are supported")
        if exponent == 0:
            return Interval.point(1)
        if exponent % 2:
            return Interval(self.lo**exponent, self.hi**exponent)
        lower = 0 if self.lo <= 0 <= self.hi else min(self.lo**exponent, self.hi**exponent)
        return Interval(Q(lower), max(self.lo**exponent, self.hi**exponent))

    def round_outward(self, denominator):
        """Exact outward rounding to multiples of 1/denominator."""
        lo_scaled, hi_scaled = self.lo * denominator, self.hi * denominator
        floor_lo = lo_scaled.numerator // lo_scaled.denominator
        ceil_hi = -((-hi_scaled.numerator) // hi_scaled.denominator)
        rounded = Interval(Q(floor_lo, denominator), Q(ceil_hi, denominator))
        assert rounded.lo <= self.lo <= self.hi <= rounded.hi
        return rounded

    def contains(self, value):
        return self.lo <= value <= self.hi

    def max_abs(self):
        return max(abs(self.lo), abs(self.hi))


def as_interval(value):
    return value if isinstance(value, Interval) else Interval.point(value)


def beta(t):
    return ((3 * t - 8) * t + 6) * t * t


def beta_prime(t):
    return 12 * t * (1 - t)**2


def beta_second(t):
    return 12 * (1 - t) * (1 - 3 * t)


PARAMETER = Q(-37, 20)
ROUND_DENOMINATOR = 10**24


def newton(q):
    """Exact map evaluation at a rational point."""
    return q - (beta(q) - PARAMETER) / beta_prime(q)


def derivative_enclosure(domain):
    """N'(I) subset (beta(I)-t)*beta''(I)/beta'(I)^2."""
    if domain.contains(0) or domain.contains(1):
        raise ZeroDivisionError("Domain meets a Newton pole")
    bound = (beta(domain) - PARAMETER) * beta_second(domain) / beta_prime(domain)**2
    return bound.round_outward(ROUND_DENOMINATOR)


def centered_image(domain, derivative):
    midpoint = (domain.lo + domain.hi) / 2
    image = newton(midpoint) + derivative * (domain - midpoint)
    return image.round_outward(ROUND_DENOMINATOR)


def decimal_string(value):
    with localcontext() as ctx:
        ctx.prec = 40
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def interval_record(interval):
    return {"lower": str(interval.lo), "upper": str(interval.hi),
            "lower_decimal": decimal_string(interval.lo),
            "upper_decimal": decimal_string(interval.hi)}


def build_certificate():
    midpoint = Q("0.33140686692482876036")
    radius = Q(1, 10**10)
    initial = Interval(midpoint - radius, midpoint + radius)
    intervals = [initial]
    derivative_bounds = []
    lipschitz_product = Q(1)

    for _ in range(4):
        derivative = derivative_enclosure(intervals[-1])
        derivative_bounds.append(derivative)
        lipschitz_product *= derivative.max_abs()
        intervals.append(centered_image(intervals[-1], derivative))

    final = intervals[4]
    maps_strictly_inside = initial.lo < final.lo and final.hi < initial.hi
    disjoint_pairs = []
    for i in range(4):
        for j in range(i+1, 4):
            disjoint = intervals[i].hi < intervals[j].lo or intervals[j].hi < intervals[i].lo
            assert disjoint, (i, j)
            disjoint_pairs.append([i, j])

    assert maps_strictly_inside
    assert 0 <= lipschitz_product < 1
    assert lipschitz_product < Q('0.091199880374')
    for domain in intervals[:4]:
        assert not domain.contains(0) and not domain.contains(1)

    # For t<0, beta has a positive minimum beta(0)=0 on the entire
    # real line. The displayed intervals also certify beta(T)-t != 0.
    polynomial_residual_intervals = [beta(domain) - PARAMETER for domain in intervals[:4]]
    assert all(not residual.contains(0) for residual in polynomial_residual_intervals)

    # Certify that the distinguished critical point belongs to this basin.
    critical_seed = Q(1, 3)
    capture_orbit = [Interval.point(critical_seed)]
    capture_step = None
    for step in range(1, 65):
        domain = capture_orbit[-1]
        image = centered_image(domain, derivative_enclosure(domain))
        capture_orbit.append(image)
        if initial.lo <= image.lo <= image.hi <= initial.hi:
            capture_step = step
            break
    assert capture_step is not None, 'Critical-point capture was not established within the limit'
    critical_capture = {
        'seed': str(critical_seed),
        'capture_step': capture_step,
        'capture_interval': interval_record(capture_orbit[-1]),
        'capture_interval_subset_I0': True,
        'exact_interval_orbit': [interval_record(domain) for domain in capture_orbit],
        'conclusion': 'The distinguished critical point enters the certified period-four basin.'
    }

    return {
        "status": "EXACT_INTERVAL_CERTIFICATE_PASS",
        "parameter": str(PARAMETER),
        "signature_pair": [2, 3],
        "polynomial": "beta(T)-t = 3*T^4 - 8*T^3 + 6*T^2 + 37/20",
        "newton_map": "T - (beta(T)-t)/(12*T*(1-T)^2)",
        "initial_midpoint": str(midpoint),
        "initial_radius": str(radius),
        "outward_rounding_denominator": str(ROUND_DENOMINATOR),
        "intervals_I0_through_I4": [interval_record(domain) for domain in intervals],
        "derivative_bounds_on_I0_through_I3": [interval_record(bound) for bound in derivative_bounds],
        "product_of_derivative_absolute_upper_bounds": str(lipschitz_product),
        "product_upper_bound_decimal": decimal_string(lipschitz_product),
        "N_fourth_maps_I0_strictly_inside_I0": maps_strictly_inside,
        "I0_through_I3_pairwise_disjoint": disjoint_pairs,
        "all_four_domains_avoid_poles": True,
        "polynomial_residual_intervals": [interval_record(residual) for residual in polynomial_residual_intervals],
        "distinguished_critical_point_capture": critical_capture,
        "proof": [
            "Exact interval arithmetic and the real mean value theorem give N(I_j) subset I_(j+1).",
            "N^4 is defined and continuously differentiable on I0, maps I0 into itself, and has derivative magnitude bounded by L<1.",
            "The Banach contraction theorem gives a unique fixed point of N^4 in I0.",
            "Its first four orbit points lie in four pairwise disjoint intervals, so its least period is four.",
            "The cycle multiplier magnitude is at most L<1, so this is an attracting cycle, also for the holomorphic map near that cycle.",
            "The nonzero polynomial residual intervals confirm this cycle consists of non-root points.",
            f"Exact interval iteration from w=1/3 enters I0 after {capture_step} steps, so this distinguished critical orbit converges to the certified attracting cycle."
        ],
        "scope": "This certifies one attracting non-root cycle. It establishes neither a Mandelbrot copy nor a Beal arithmetic obstruction."
    }


def main():
    certificate = build_certificate()
    output = Path(__file__).with_name("cycle_certificate.json")
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(certificate["status"])
    print("Contraction upper bound:", certificate["product_upper_bound_decimal"])
    print(output)


if __name__ == "__main__":
    main()
