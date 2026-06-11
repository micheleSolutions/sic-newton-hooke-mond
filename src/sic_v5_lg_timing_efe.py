"""SIC v5 -- Local Group timing argument with environmental EFE and past-encounter branch.

Upgrades over the v3 toy (sic_v3_window_edge_test.py):

  1. ENVIRONMENTAL EFE. The MW-M31 relative force uses an external-field-corrected
     interpolation: with y = g_N/a0 (internal Newtonian) and e_N the NEWTONIAN
     external field (Chae+ 2021 notation; LG fiducial e_N ~ 1e-3, corresponding to
     a MOND-level external field e ~ 0.03 as in the verified Chae+ environmental
     band), the relative acceleration is

         g(r) = g_N(r) * [ 1 + f_2b * ( nu(y + e_N) - 1 ) ]

     with nu(y) = 1/2 + sqrt(1/4 + 1/y) (simple), and f_2b = 0.786 the Milgrom-1994
     two-body deep-MOND correction for the M31/MW mass split 0.625/0.375.
     Limits: y >> e_N -> isolated deep-MOND two-body; y << e_N -> quasi-Newtonian
     with G_eff ~ f_2b*nu(e_N)*G (EFE truncation). Beyond ~0.4 Mpc the LG orbit is
     EFE-dominated: the v3 pure-1/r force was NOT the right regime.

  2. PAST-ENCOUNTER BRANCH (Zhao-Famaey-Lughausen-Kroupa 2013 found that with real
     baryonic masses MOND implies a past MW-M31 close passage). Implemented with a
     pass-through coordinate x in R (softened harmonic core inside r_soft=30 kpc):
     backward from today, the FIRST zero of x(s) is the past encounter, the SECOND
     zero must land at the big bang (s = t0).

  3. The SIC comparison: cosmological term variants
        none  |  +H_L^2 x  (SIC-Lambda NH term)  |  +(addot/a)(t) x  (LCDM tidal)

Shooting: bisect lambda = M_b / 1.6e11 Msun so the required zero (first or second)
lands at s = t0 = 13.8 Gyr. Report lambda, M_b, encounter lookback time.

Honesty notes (also in the doc): proper MOND LG timing exists in the literature
(Zhao+2013; Banik-Zhao 2016); the new content here is ONLY the SIC NH-term
comparison on top. Radial orbit (tangential velocity ~tens of km/s neglected);
dynamical friction at encounter neglected; e_N held constant along the orbit.

Outputs:
  outputs/sic_v5_lg_timing_efe.csv
  outputs/sic_v5_lg_timing_efe.png
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = PROJECT_ROOT / "outputs"

# constants (SI)
G = 6.6743e-11
A0 = 1.2e-10
H0 = 67.4 * 1e3 / 3.0857e22
OM_L, OM_M = 0.685, 0.315
H_L = H0 * np.sqrt(OM_L)
M_SUN = 1.989e30
KPC = 3.0857e19
MPC = 3.0857e22
GYR = 3.156e16
T0 = 13.8 * GYR

# Local Group setup
M31_FR, MW_FR = 0.625, 0.375           # mass fractions (1.0e11 / 0.6e11)
M_REF = 1.6e11 * M_SUN
R0 = 0.78 * MPC
VR0 = 110e3                            # closing speed today (m/s)
R_SOFT = 30 * KPC
F_2B = (2 / 3) * (1 - M31_FR ** 1.5 - MW_FR ** 1.5) / (M31_FR * MW_FR)  # = 0.786

E_N_FID = 1.0e-3                        # Newtonian external field on the LG (fiducial)
E_N_SCAN = [0.5e-3, 1.0e-3, 2.0e-3]


def nu_simple(y):
    return 0.5 + np.sqrt(0.25 + 1.0 / np.maximum(y, 1e-12))


def g_rel(r, lam, e_N):
    """EFE-corrected MW-M31 relative gravitational acceleration (magnitude)."""
    M = lam * M_REF
    r_eff = max(abs(r), R_SOFT)
    gN = G * M / r_eff ** 2
    y = gN / A0
    g = gN * (1.0 + F_2B * (nu_simple(y + e_N) - 1.0))
    if abs(r) < R_SOFT:                 # harmonic pass-through core
        g *= abs(r) / R_SOFT
    return g


def g_rel_pure(r, lam):
    """v3-style isolated deep-MOND two-body force (no EFE), for comparison."""
    M = lam * M_REF
    r_eff = max(abs(r), R_SOFT)
    gN = G * M / r_eff ** 2
    y = gN / A0
    g = gN * (1.0 + F_2B * (nu_simple(y) - 1.0))
    if abs(r) < R_SOFT:
        g *= abs(r) / R_SOFT
    return g


def a_LCDM(t):
    return (OM_M / OM_L) ** (1 / 3) * np.sinh(1.5 * H0 * np.sqrt(OM_L) * max(t, 1e-3 * GYR)) ** (2 / 3)


def addot_over_a(t):
    return H0 ** 2 * (OM_L - 0.5 * OM_M / a_LCDM(t) ** 3)


def zeros_backward(lam, force, cosmo, e_N):
    """Integrate backward (s = t0 - t); return list of zero-crossing times s."""
    def rhs(s, y):
        x, v = y
        grav = (g_rel(x, lam, e_N) if force == "efe" else g_rel_pure(x, lam))
        acc = -np.sign(x) * grav
        if cosmo == "sic":
            acc += H_L ** 2 * x
        elif cosmo == "lcdm":
            acc += addot_over_a(T0 - s) * x
        return [v, acc]

    cross = lambda s, y: y[0]
    cross.terminal, cross.direction = False, 0
    sol = solve_ivp(rhs, (0, 1.05 * T0), [R0, VR0], events=cross,
                    rtol=1e-9, atol=(1e8, 1e-4), max_step=0.02 * GYR)
    return list(sol.t_events[0])


def shoot(force, cosmo, branch, e_N=E_N_FID):
    """Find lambda such that the required zero lands at s = t0."""
    want_idx = 0 if branch == "first" else 1

    def f(lam):
        z = zeros_backward(lam, force, cosmo, e_N)
        if len(z) <= want_idx:
            return np.inf                # not enough crossings: too little mass
        return z[want_idx] - T0

    # bracket on a log grid
    grid = np.logspace(np.log10(0.05), np.log10(30), 45)
    vals = [f(l) for l in grid]
    lo = hi = None
    for i in range(len(grid) - 1):
        a_, b_ = vals[i], vals[i + 1]
        if np.isfinite(a_) and np.isfinite(b_) and a_ > 0 >= b_:
            lo, hi = grid[i], grid[i + 1]
            break
        if (not np.isfinite(a_)) and np.isfinite(b_) and b_ <= 0:
            lo, hi = grid[i], grid[i + 1]
            break
    if lo is None:
        return np.nan, np.nan
    for _ in range(45):
        mid = np.sqrt(lo * hi)
        fm = f(mid)
        if not np.isfinite(fm) or fm > 0:
            lo = mid
        else:
            hi = mid
    lam = np.sqrt(lo * hi)
    z = zeros_backward(lam, force, cosmo, e_N)
    enc_lookback = z[0] / GYR if (branch == "second_at_bb" or len(z) > 1) else np.nan
    return lam, (z[0] / GYR if want_idx == 1 else np.nan)


def main():
    print("=== SIC v5: LG timing with EFE + past-encounter branch ===")
    print(f"f_2b (Milgrom two-body factor, 0.625/0.375 split) = {F_2B:.3f}")
    print(f"fiducial Newtonian external field e_N = {E_N_FID}  "
          f"(MOND-level e ~ {nu_simple(E_N_FID)*E_N_FID:.3f})")
    print(f"EFE G_eff/G at large r ~ {1 + F_2B*(nu_simple(E_N_FID)-1):.1f}\n")

    rows = []
    print(f"{'force':>6} {'cosmo':>6} {'branch':>7} {'e_N':>8} {'lambda':>8} "
          f"{'M_b[Msun]':>10} {'t_enc[Gyr fa]':>13}")
    for force in ["pure", "efe"]:
        for cosmo in ["none", "sic", "lcdm"]:
            for branch in ["first", "second"]:
                lam, t_enc = shoot(force, cosmo, branch)
                Mb = lam * M_REF / M_SUN if np.isfinite(lam) else np.nan
                rows.append({"force": force, "cosmo": cosmo, "branch": branch,
                             "e_N": E_N_FID, "lambda": lam, "M_b_Msun": Mb,
                             "t_enc_Gyr_ago": t_enc})
                te = f"{t_enc:13.1f}" if np.isfinite(t_enc) else f"{'--':>13}"
                lm = f"{lam:8.3f}" if np.isfinite(lam) else f"{'--':>8}"
                mb = f"{Mb:10.2e}" if np.isfinite(Mb) else f"{'--':>10}"
                print(f"{force:>6} {cosmo:>6} {branch:>7} {E_N_FID:>8} {lm} {mb} {te}")

    # e_N sensitivity for the headline (efe + encounter branch, sic vs none vs lcdm)
    print("\n--- sensibilita' a e_N (ramo encounter, forza EFE) ---")
    for e_N in E_N_SCAN:
        out = {}
        for cosmo in ["none", "sic", "lcdm"]:
            lam, t_enc = shoot("efe", cosmo, "second", e_N)
            out[cosmo] = (lam, t_enc)
            rows.append({"force": "efe", "cosmo": cosmo, "branch": "second",
                         "e_N": e_N, "lambda": lam,
                         "M_b_Msun": lam * M_REF / M_SUN if np.isfinite(lam) else np.nan,
                         "t_enc_Gyr_ago": t_enc})
        ln, ls, ll = out["none"][0], out["sic"][0], out["lcdm"][0]
        if all(np.isfinite(v) for v in (ln, ls, ll)):
            print(f"  e_N={e_N:.4f}:  lam(none)={ln:.3f}  lam(SIC)={ls:.3f} "
                  f"({100*(ls/ln-1):+.0f}%)  lam(LCDM)={ll:.3f} ({100*(ll/ln-1):+.0f}%)")

    df = pd.DataFrame(rows)
    df.to_csv(OUTPUTS / "sic_v5_lg_timing_efe.csv", index=False)
    print(f"\nwrote outputs/sic_v5_lg_timing_efe.csv ({len(df)} rows)")

    # trajectory plot: encounter branch, efe force, three cosmo variants
    fig, ax = plt.subplots(figsize=(9, 5.5), constrained_layout=True)
    colors = {"none": "k", "sic": "C3", "lcdm": "C0"}
    labels = {"none": "senza termine cosmologico",
              "sic": r"+ $H_\Lambda^2 r$ (SIC)",
              "lcdm": r"+ $(\ddot a/a)(t)\, r$ (tidale $\Lambda$CDM)"}
    for cosmo in ["none", "sic", "lcdm"]:
        sub = df[(df.force == "efe") & (df.cosmo == cosmo) &
                 (df.branch == "second") & (df.e_N == E_N_FID)]
        if not len(sub) or not np.isfinite(sub.iloc[0]["lambda"]):
            continue
        lam = sub.iloc[0]["lambda"]

        def rhs(s, y):
            x, v = y
            acc = -np.sign(x) * g_rel(x, lam, E_N_FID)
            if cosmo == "sic":
                acc += H_L ** 2 * x
            elif cosmo == "lcdm":
                acc += addot_over_a(T0 - s) * x
            return [v, acc]
        sol = solve_ivp(rhs, (0, T0), [R0, VR0], rtol=1e-9,
                        atol=(1e8, 1e-4), max_step=0.02 * GYR, dense_output=True)
        s = np.linspace(0, T0, 1200)
        x = sol.sol(s)[0]
        t_gyr = (T0 - s) / GYR
        ax.plot(t_gyr, np.abs(x) / MPC, color=colors[cosmo], lw=1.7,
                label=f"{labels[cosmo]}  ($\\lambda$={lam:.2f})")
    ax.axhline(0, color="gray", lw=0.5)
    ax.scatter([13.8], [R0 / MPC], marker="*", s=120, c="C1", zorder=5,
               label="oggi: 0.78 Mpc, -110 km/s")
    ax.set_xlabel("tempo cosmico [Gyr]")
    ax.set_ylabel("|separazione MW-M31| [Mpc]")
    ax.set_title("Timing del Gruppo Locale in MOND+EFE, ramo incontro-passato:\n"
                 "traiettorie all'indietro per i tre termini cosmologici")
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)
    fig.savefig(OUTPUTS / "sic_v5_lg_timing_efe.png", dpi=120)
    plt.close(fig)
    print("wrote outputs/sic_v5_lg_timing_efe.png")


if __name__ == "__main__":
    main()
