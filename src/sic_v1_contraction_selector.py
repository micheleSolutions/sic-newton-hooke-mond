"""SIC v1 -- the Newton-Hooke contraction as a SELECTOR of the MOND kinetic exponent.

New branch: SIC (Scale-Invariance Completion). Core conjecture:

    Milgrom's deep-MOND limit  (a0 -> inf, G -> 0, G*a0 fixed; arXiv:0810.4065)
    ==  the Inonu-Wigner contraction  (c -> inf, tau = 1/H fixed)
        of relativistic gravity in de Sitter,
    PROVIDED  a0 = kappa * c * H0   (kappa ~ 0.18 empirically).

Under that identification:  a0 ∝ c -> inf automatically, and G*a0 fixed  <=>  G ∝ 1/c.

THE SELECTOR RESULT exhibited here:
For a single-scalar kinetic K(Y) = |Y|^p (Y = |grad phi|^2/a0^2), the spherical
deep-regime force law is (verified at machine precision in irg_entropy_kinetic_scaling_v2.py):

    a_p(r)  =  a0 * (a_N / a0)^gamma ,     gamma = 1/(2p - 1).

Insert the contraction scalings  a0 ∝ 1/eps,  G ∝ eps  (eps = 1/c -> 0):

    a_N ∝ eps ,    a_N/a0 ∝ eps^2 ,    a_p ∝ eps^(2*gamma - 1).

    p < 3/2  (gamma > 1/2):  a_p -> 0          (the sector DIES; includes Newton p=1)
    p = 3/2  (gamma = 1/2):  a_p -> const      (MARGINAL -- survives finite)
    p > 3/2  (gamma < 1/2):  a_p -> infinity   (the limit is ILL-DEFINED)

So p = 3/2 is the unique exponent with a well-defined, non-trivial Newton-Hooke
contraction. This converts AeST's hand-imposed asymptotic condition
"J -> (...)Y^{3/2} as grad phi -> 0" into a limit-EXISTENCE requirement:
a relativistic theory possesses a finite non-trivial NH contraction with a0 ∝ cH
if and only if its scalar kinetic has the 3/2 deep-branch.

Part 2 computes the approximate-scale-invariance window: the contracted dynamics
retains the NH cosmological term H^2*r (which breaks Milgrom dilatations), so
dilatation invariance is approximate in the window

    r_t      =  sqrt(G M / a0)              (MOND transition radius, lower edge)
    r_cosmo  =  (G M a0)^{1/4} / H = v_flat/H   (upper edge: rotation speed = Hubble flow)

Outputs:
    outputs/sic_v1_contraction_selector.csv
    outputs/sic_v1_scale_window.csv
    outputs/sic_v1_contraction_selector.png
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = PROJECT_ROOT / "outputs"

# physical constants (SI)
G0 = 6.6743e-11
C0 = 2.998e8
H0 = 67.4 * 1e3 / 3.0857e22          # 2.1846e-18 1/s
A0 = 1.2e-10                          # empirical Milgrom
KAPPA = A0 / (C0 * H0)                # 0.1832 -- held FIXED along the contraction
M_SUN = 1.989e30
KPC = 3.0857e19
MPC = 3.0857e22

P_VALUES = [1.0, 1.25, 1.5, 1.75, 2.0]


def contraction_scan():
    """Part 1: scan the contraction parameter eps = c0/c from 1 down to 1e-8."""
    eps = np.logspace(0, -8, 200)
    c_eps = C0 / eps
    a0_eps = KAPPA * c_eps * H0          # a0 ∝ c    -> infinity
    G_eps = G0 * eps                      # G  ∝ 1/c  -> 0 ;  G*a0 = const  (checked below)

    Ga0 = G_eps * a0_eps
    assert np.allclose(Ga0, Ga0[0]), "G*a0 must be invariant along the contraction"

    # fixed test system: massive disk galaxy at a deep-MOND radius
    M = 1e11 * M_SUN
    r = 20 * KPC

    rows = []
    slopes = {}
    for p in P_VALUES:
        gamma = 1.0 / (2 * p - 1)
        aN = G_eps * M / r ** 2
        a_p = a0_eps * (aN / a0_eps) ** gamma
        # theoretical slope d ln a / d ln eps = 2*gamma - 1
        slope_fit = np.polyfit(np.log(eps), np.log(a_p), 1)[0]
        slopes[p] = (slope_fit, 2 * gamma - 1)
        for i in range(len(eps)):
            rows.append({"p": p, "gamma": gamma, "eps": float(eps[i]),
                         "c_over_c0": float(1 / eps[i]),
                         "a_p_ms2": float(a_p[i]),
                         "slope_theory_2gamma_minus_1": 2 * gamma - 1})
    df = pd.DataFrame(rows)
    df.to_csv(OUTPUTS / "sic_v1_contraction_selector.csv", index=False)

    print("=== Part 1: contraction selector (eps = c0/c -> 0) ===")
    print(f"G*a0 invariance check: G*a0 = {Ga0[0]:.6e} (constant along scan)  OK")
    print(f"NH cosmological term H^2*r at r=20 kpc: {H0**2 * r:.3e} m/s^2 (eps-independent)")
    print()
    print(f"{'p':>5} {'gamma':>8} {'slope fit':>12} {'slope theory':>14}  verdict")
    for p, (sf, st) in slopes.items():
        if abs(st) < 1e-12:
            verdict = "MARGINAL  -> survives finite (MOND)"
        elif st > 0:
            verdict = "dies (-> 0)"
        else:
            verdict = "DIVERGES (limit ill-defined)"
        print(f"{p:>5.2f} {1/(2*p-1):>8.4f} {sf:>+12.6f} {st:>+14.6f}  {verdict}")
    return df


def window_scan():
    """Part 2: the approximate dilatation-invariance window [r_t, r_cosmo] per mass."""
    masses = np.array([1e8, 1e9, 1e10, 5e10, 1e11, 5e11]) * M_SUN
    rows = []
    print("\n=== Part 2: scale-invariance window (physical values, eps = 1) ===")
    print(f"{'M [Msun]':>10} {'r_t [kpc]':>10} {'r_cosmo [Mpc]':>14} "
          f"{'window decades':>15} {'v_flat [km/s]':>14}")
    for M in masses:
        r_t = np.sqrt(G0 * M / A0)
        v_flat = (G0 * M * A0) ** 0.25
        r_cosmo = v_flat / H0
        decades = np.log10(r_cosmo / r_t)
        rows.append({"M_Msun": M / M_SUN, "r_t_kpc": r_t / KPC,
                     "r_cosmo_Mpc": r_cosmo / MPC,
                     "window_decades": decades,
                     "v_flat_kms": v_flat / 1e3,
                     # symmetry-breaking ratio at the geometric middle of the window
                     "Hsq_r_over_a_at_mid": float(
                         (H0 ** 2 * np.sqrt(r_t * r_cosmo))
                         / (np.sqrt(G0 * M * A0) / np.sqrt(r_t * r_cosmo)))})
        print(f"{M/M_SUN:>10.0e} {r_t/KPC:>10.2f} {r_cosmo/MPC:>14.2f} "
              f"{decades:>15.2f} {v_flat/1e3:>14.1f}")
    df = pd.DataFrame(rows)
    df.to_csv(OUTPUTS / "sic_v1_scale_window.csv", index=False)
    return df


def make_plot(df_sel, df_win):
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.5), constrained_layout=True)
    colors = {1.0: "k", 1.25: "C0", 1.5: "C3", 1.75: "C1", 2.0: "C5"}

    ax = axes[0]
    for p in P_VALUES:
        sub = df_sel[df_sel.p == p]
        lbl = f"p={p}  (slope {sub.slope_theory_2gamma_minus_1.iloc[0]:+.2f})"
        if p == 1.5:
            lbl += "  <- MARGINAL = MOND"
        if p == 1.0:
            lbl += "  (Newton: dies)"
        ax.loglog(sub.eps, sub.a_p_ms2, color=colors[p],
                  lw=2.4 if p == 1.5 else 1.4, label=lbl)
    ax.axhline(np.sqrt(G0 * 1e11 * M_SUN * A0) / (20 * KPC), color="gray", lw=0.5, ls=":")
    ax.invert_xaxis()
    ax.set_xlabel(r"contraction parameter $\epsilon = c_0/c$   ($\to 0$ = NH limit)")
    ax.set_ylabel(r"$a_p$ at $r=20$ kpc, $M=10^{11} M_\odot$  [m/s$^2$]")
    ax.set_title("Newton-Hooke contraction as exponent selector:\n"
                 r"only $p=3/2$ survives finite ($a_0\propto c$, $G\propto 1/c$)")
    ax.legend(fontsize=8); ax.grid(True, which="both", alpha=0.3)

    ax = axes[1]
    Ms = df_win.M_Msun.to_numpy()
    ax.fill_between(Ms, df_win.r_t_kpc, df_win.r_cosmo_Mpc * 1e3,
                    alpha=0.25, color="C3", label="dilatation-invariance window")
    ax.loglog(Ms, df_win.r_t_kpc, "C3-", lw=1.5,
              label=r"$r_t=\sqrt{GM/a_0}$ (MOND onset)")
    ax.loglog(Ms, df_win.r_cosmo_Mpc * 1e3, "C0-", lw=1.5,
              label=r"$r_{\rm cosmo}=v_{\rm flat}/H_0$ ($H^2 r$ breaking)")
    ax.set_xlabel(r"$M_b$ [$M_\odot$]"); ax.set_ylabel("r [kpc]")
    ax.set_title("Approximate scale-invariance window per baryonic mass")
    ax.legend(fontsize=8); ax.grid(True, which="both", alpha=0.3)

    fig.savefig(OUTPUTS / "sic_v1_contraction_selector.png", dpi=120)
    plt.close(fig)
    print("\nwrote outputs/sic_v1_contraction_selector.png")


def main():
    print(f"kappa = a0/(c*H0) = {KAPPA:.4f}   (held fixed along the contraction)\n")
    df_sel = contraction_scan()
    df_win = window_scan()
    make_plot(df_sel, df_win)
    print("\nwrote outputs/sic_v1_contraction_selector.csv")
    print("wrote outputs/sic_v1_scale_window.csv")


if __name__ == "__main__":
    main()
