"""Finite checks for Dephasing Code Sensing. Run with Python 3.10+ and NumPy."""
from fractions import Fraction
from itertools import permutations
from math import erf, exp, pi, sqrt

import numpy as np


N, D, K = 4, 16, 4
P = Fraction(1, 5)
p = float(P)
weight = np.array([x.bit_count() for x in range(D)])
distance = weight[np.bitwise_xor.outer(np.arange(D), np.arange(D))]
sign = np.array([[(-1) ** (x & e).bit_count() for e in range(D)] for x in range(D)])
law = [P**int(w) * (1-P)**int(N-w) for w in weight]


def close(actual, expected):
    np.testing.assert_allclose(actual, expected, atol=1e-10, rtol=0)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def bell_test(kraus):
    """Columns of the encoder are stacked in reference-first order."""
    cols = np.column_stack([a.conj().ravel() for a in kraus])
    test = cols @ cols.conj().T / K
    close(np.trace(test.reshape(K, D, K, D), axis1=0, axis2=2), np.eye(D) / K)
    return test


def receiver_fisher(v):
    """Differentiate the physical channel entrywise in the computational basis."""
    rho = v @ v.conj().T / K
    out = rho * (1-2*p)**distance
    deriv = -2 * distance * rho * (1-2*p)**(distance-1)
    lam, u = np.linalg.eigh(out)
    require(lam.min() > 0, "expected full-rank receiver state")
    qfi = np.sum(2 * np.abs(u.conj().T @ deriv @ u)**2 / np.add.outer(lam, lam))
    return qfi * p * (1-p) / N


def check_codes():
    # Every ordered pair of distinct nonzero rows is full-rank over GF(2).
    fractions = []
    collisions = np.zeros(D, dtype=int)
    for a, b in permutations(range(1, D), 2):
        bins = [[] for _ in range(4)]
        for e in range(D):
            syndrome = ((a & e).bit_count() % 2) + 2 * ((b & e).bit_count() % 2)
            bins[syndrome].append(e)
        collisions[bins[0]] += 1
        leaders = [max(group, key=law.__getitem__) for group in bins]
        fidelity = sum(law[e] for e in leaders)
        variance = N * P * (1-P)
        info = Fraction(0)
        for group in bins:
            score = sum(law[e] * (e.bit_count() - N*P) for e in group)
            info += score**2 / sum(law[e] for e in group) / variance
        fractions.append(info)

        # Synthesize the joint +1 eigenspace and the physical recovery map.
        v = sign[:, bins[0]] / sqrt(D)
        close(v.T @ v, np.eye(K))
        test = bell_test([v.T * sign[e] for e in leaders])
        psi = np.vstack([v[:, i, None] * sign for i in range(K)]) / sqrt(K)
        successes = np.sum(psi * (test @ psi), axis=0)
        close(successes, np.isin(np.arange(D), leaders))
        close(successes @ np.array(law, dtype=float), float(fidelity))
        close(receiver_fisher(v), float(info))

    count = len(fractions)
    require(count == 210, "missing check matrices")
    # For each fixed nonzero difference, the collision rate is (K-1)/(D-1).
    require(np.all(collisions[1:] * (D-1) == count * (K-1)), "collision count")
    require((min(fractions), max(fractions)) == (Fraction(415, 931), Fraction(9, 17)),
            "exact syndrome extrema")
    print(f"{count} codes: exact syndrome Fisher fraction {min(fractions)} to {max(fractions)}")


def check_nonuniform():
    rng = np.random.default_rng(513)

    def frame(k):
        raw = rng.standard_normal((D, k)) + 1j * rng.standard_normal((D, k))
        return np.linalg.qr(raw)[0]

    v = frame(K)
    test = bell_test(np.split(frame(D), D // K))
    psi = np.vstack([v[:, i, None] * sign for i in range(K)]) / sqrt(K)
    f = np.sum(psi.conj() * (test @ psi), axis=0).real
    require(f.sum() <= D / K + 1e-10, "fidelity budget")
    q = np.sum(abs(v)**2, axis=1) / K
    light = q <= 1 / D
    heavy_mass = q[~light].sum()
    require(0 < heavy_mass < 1, "the slice must be proper")
    r = q * (~light)

    # Direct weighted Gram matrix and independent Walsh expression.
    prob = np.array(law, dtype=float)
    c = np.sqrt(r[:, None] * prob[None, :]) * sign
    gram = (c.T @ c) / (prob[:, None] * prob[None, :])**0.25
    collision = np.trace(gram @ gram)
    eta = 2 * sqrt(p * (1-p))
    close(collision, (sign @ r)**2 @ (eta**weight))
    bound = np.mean((D*r)**(1+eta))**(2/(1+eta))
    require(collision <= bound + 1e-10, "hypercontractive bound")

    # Weighted factorization on a proper set of heavy coordinates.
    alpha = eta / (1 + eta)
    s = D * q
    lam = (1 + s.max()) / 2
    indices = np.flatnonzero(s >= lam)
    mass = q[indices].sum()
    band = (weight == 1) | (weight == 2)
    basis = np.zeros((K*D, len(indices)), dtype=complex)
    for col, j in enumerate(indices):
        basis[j::D, col] = v[j, :] / sqrt(K*q[j])
    close(basis.conj().T @ basis, np.eye(len(indices)))
    weighted = basis * s[indices]**(alpha/2)
    first = weighted.conj().T @ test @ weighted
    factors = s[indices]**(1-alpha) / D
    # The power that enters hypercontractivity must recover exactly the
    # original mass. Matching the product alone would allow other splits.
    close(np.sum((D*factors)**(1+eta)) / D, mass)
    require(1-2*alpha > 0, "concentration penalty")
    second = sign[indices][:, band] * np.sqrt(factors[:, None] * prob[band])
    heavy = psi[:, band] * np.tile(s >= lam, K)[:, None]
    success = np.sum(heavy.conj() * (test @ heavy) * prob[band]).real
    close(weighted @ second, heavy * np.sqrt(prob[band]))
    close(np.trace(first @ second @ second.T), success)
    first_sq = np.linalg.norm(first)**2
    second_sq = np.linalg.norm(second @ second.T)**2
    require(first_sq <= (D/K)*lam**(2*alpha-1)*mass + 1e-10, "decoder factor")
    require(second_sq <= prob[band].max()*mass**(2/(1+eta)) + 1e-10,
            "noise factor")
    require(success**2 <= first_sq * second_sq + 1e-10, "combined bound")

    # Physical projector onto the weight-zero image, lifted to the reference.
    proj = np.kron(np.eye(K), v @ v.conj().T)
    hit = np.sum(psi.conj() * (proj @ psi), axis=0).real
    close(hit[0], 1)
    projected = proj @ (np.tile(light, K)[:, None] * psi)
    g = np.sum(projected.conj() * (test @ projected), axis=0).real
    require(g.sum() <= D * q[light].max() + 1e-10, "truncated rank bound")
    upper = np.sqrt(np.maximum(g, 0)) + np.sqrt(1-f) + sqrt(heavy_mass)
    require(np.all(hit <= upper + 1e-10), "pointwise projection bound")
    print("Nonuniform isometry: collision and projection checks passed")


def check_gaussian():
    # Composite Simpson integration, including the derivative of the overflow mass.
    def moment(lo, hi, order):
        x = np.linspace(lo, hi, 4097)
        vals = x**order * np.exp(-x*x/2) / sqrt(2*pi)
        return (hi-lo) / 12288 * (
            vals[0] + vals[-1] + 4*vals[1::2].sum() + 2*vals[2:-1:2].sum()
        )

    for b in (-1, 0, 1):
        measured = moment(-12, b, 2) + moment(b, 12, 1)**2 / moment(b, 12, 0)
        phi = exp(-b*b/2) / sqrt(2*pi)
        cdf = (1 + erf(b/sqrt(2))) / 2
        close(measured, cdf - b*phi + phi**2 / (1-cdf))
        if b == 0:
            close(measured, 0.5 + 1/pi)
            print(f"Censored normal at b=0: {measured:.10f}")


if __name__ == "__main__":
    check_codes()
    check_nonuniform()
    check_gaussian()
