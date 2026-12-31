"""AVI-MRA-1-SCREEN-0001: Kontrollrechnungen zum Minimal Response Algebra Screen.
Run: python experiments/avi-mra-1-screen-0001.py
Requires: numpy

Alle Zahlen sind synthetisch. Es gehen keine Messdaten und keine Anomalien ein.
"""
import json
import numpy as np

rng = np.random.default_rng(20261231)


def rank(a, tol=1e-9):
    s = np.linalg.svd(np.asarray(a, float), compute_uv=False)
    return int((s > tol * s[0]).sum()) if s.size and s[0] > 0 else 0


def low_rank_counts(m, n, r):
    """Freie Parameter und Tests einer m x n-Datenmatrix vom Rang r."""
    return {"channels": m, "configurations": n, "rank": r,
            "parameters": r * (m + n - r), "tests": (m - r) * (n - r)}


def class_1_2_eft_inclusion(m=6, q=3, n=5):
    """Feste Richtung n ist ein Punkt im EFT-Raum; Rang 1 gilt fuer jeden Einzeltraeger."""
    K = rng.normal(size=(m, q))              # Standard-Sensitivitaeten
    X = rng.normal(size=n)                   # Zustand in n Konfigurationen
    direction = np.array([1.0, 2.0, -1.0])
    direction /= np.linalg.norm(direction)
    lam = 0.01
    fixed = lam * np.outer(K @ direction, X)
    free_d = rng.normal(size=q)              # beliebige EFT-Kopplungen, ein Feld
    generic = np.outer(K @ free_d, X)
    two = generic + np.outer(K @ rng.normal(size=q), rng.normal(size=n))
    d_fit = np.linalg.lstsq(K, fixed, rcond=None)[0]
    left_null = np.linalg.svd(K)[0][:, q:]   # Nullrichtungen aus Standard-K
    return {
        "eft_fit_residual_of_fixed_direction": float(np.abs(K @ d_fit - fixed).max()),
        "rank_fixed_direction": rank(fixed),
        "rank_generic_single_field": rank(generic),
        "rank_two_fields": rank(two),
        "null_directions_from_standard_K": int(left_null.shape[1]),
        "null_directions_hold_for_any_couplings": float(np.abs(left_null.T @ two).max()),
        "counts": [low_rank_counts(m, 1, 1), low_rank_counts(m, 2, 1), low_rank_counts(m, n, 1)],
    }


def angular_momentum_z2(j):
    """Diagonale von T20 ~ 3 Jz^2 - J^2 aus expliziten Drehimpulsmatrizen."""
    m = np.arange(j, -j - 1, -1)
    jp = np.diag(np.sqrt(j * (j + 1) - m[1:] * (m[1:] + 1)), 1)
    jx, jy, jz = (jp + jp.T) / 2, (jp - jp.T) / 2j, np.diag(m)
    jj = (jx @ jx + jy @ jy + jz @ jz).real
    return m, np.diag(3 * jz @ jz - jj)


def class_3_symmetry():
    """Ein Quadrupol-Hintergrund: feste Verhaeltnisse, Nullkanaele. Ein Skalar: nichts davon."""
    out = {}
    for j in (0.5, 1.5, 2.5):
        m, t = angular_momentum_z2(j)
        out[f"J={j}"] = {"M": m.tolist(), "relative_shift": np.round(t, 10).tolist(),
                         "sum_over_M": float(abs(t.sum()))}
    # Skalarer Hintergrund: invariante Operatoren je Niveau sind Vielfache der Eins,
    # der Vorfaktor ist je Niveau frei -> so viele Parameter wie Niveaus.
    out["scalar_background_free_parameters_for_6_levels"] = 6
    out["quadrupole_background_free_parameters_J=5/2"] = 1
    return out


def class_4_no_signalling():
    """Singulett: Bobs Mittelwert bei Messung von Alice in z oder x."""
    def pure(axis, sign):
        r = np.zeros(3)
        r[axis] = -sign
        return r
    linear = lambda r: 0.3 * r[2] + 0.1
    nonlinear = lambda r: 0.3 * r[2] ** 2
    mean = lambda f, axis: 0.5 * (f(pure(axis, 1)) + f(pure(axis, -1)))
    return {"linear_difference_z_vs_x": abs(mean(linear, 2) - mean(linear, 0)),
            "nonlinear_difference_z_vs_x": abs(mean(nonlinear, 2) - mean(nonlinear, 0))}


def class_5_markov(dt):
    """Kausaler Kern aus Exponentialen = Gedaechtnis durch Hilfsvariablen."""
    c, g = np.array([1.0, -0.4]), np.array([0.5, 2.0])
    drive = lambda t: np.sin(1.3 * t) + 0.2 * t
    t = np.arange(0, 10 + dt / 2, dt)
    kernel = (c[:, None] * np.exp(-np.outer(g, t))).sum(0)
    x = drive(t)
    conv = np.array([np.trapezoid(kernel[: i + 1][::-1] * x[: i + 1], dx=dt) for i in range(t.size)])
    a, embedded = np.zeros(2), [0.0]
    f = lambda a, s: -g * a + drive(s)
    for s in t[:-1]:
        k1 = f(a, s); k2 = f(a + dt * k1 / 2, s + dt / 2)
        k3 = f(a + dt * k2 / 2, s + dt / 2); k4 = f(a + dt * k3, s + dt)
        a = a + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        embedded.append(float(c @ a))
    return {"dt": dt, "max_difference": float(np.abs(conv - np.array(embedded)).max())}


def hankel_ranks():
    """Zahl der noetigen Hilfsvariablen = Rang der Hankel-Matrix des Kerns."""
    s = 0.5 * np.add.outer(np.arange(12), np.arange(12))
    kernels = {"two_exponentials": np.exp(-0.5 * s) - 0.4 * np.exp(-2 * s),
               "power_law_1/(1+t)": 1 / (1 + s)}
    return {name: {f"tol={tol:g}": rank(h, tol) for tol in (1e-3, 1e-6, 1e-9)}
            for name, h in kernels.items()}


if __name__ == "__main__":
    result = {
        "id": "AVI-MRA-1-SCREEN-0001", "class": "CONTROL", "data": "synthetic",
        "class_1_2": class_1_2_eft_inclusion(),
        "class_3": class_3_symmetry(),
        "class_4": class_4_no_signalling(),
        "class_5": {"embedding": [class_5_markov(d) for d in (0.04, 0.02, 0.01)],
                    "hankel_rank": hankel_ranks()},
    }
    c12, c4, c5 = result["class_1_2"], result["class_4"], result["class_5"]
    assert c12["eft_fit_residual_of_fixed_direction"] < 1e-12
    assert (c12["rank_fixed_direction"], c12["rank_generic_single_field"], c12["rank_two_fields"]) == (1, 1, 2)
    assert c12["null_directions_hold_for_any_couplings"] < 1e-12
    assert c12["counts"][0]["tests"] == 0
    assert np.allclose(result["class_3"]["J=0.5"]["relative_shift"], 0)
    assert np.allclose(result["class_3"]["J=2.5"]["relative_shift"], [10, -2, -8, -8, -2, 10])
    assert c4["linear_difference_z_vs_x"] < 1e-12 < c4["nonlinear_difference_z_vs_x"]
    errors = [e["max_difference"] for e in c5["embedding"]]
    assert errors[0] / errors[1] > 3.5 and errors[1] / errors[2] > 3.5   # Fehler 2. Ordnung
    print(json.dumps(result, indent=2))
