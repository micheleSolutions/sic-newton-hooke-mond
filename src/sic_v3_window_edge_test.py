"""SIC v3 -- the window-edge test: where does the NH breaking term H^2 r actually bite?

Three computations, all honest:

PART 1 -- the three-acceleration map.
  a_int(r)  = sqrt(G M_b a0) / r          internal deep-MOND acceleration
  a_NH(r)   = H_L^2 r                      SIC/Newton-Hooke cosmological repulsion
                                           (H_L = H0 sqrt(Omega_L): late-time/Lambda value)
  g_ext     = e_N * a0                     environmental external field (Chae+ 2021 band
                                           e_N ~ 0.003 - 0.03, values from literature, to verify)
  Crossing radii:
    r_EFE(e_N) where a_int = g_ext  (standard environmental EFE truncation)
    r_NH       where a_int = a_NH   ( = v_flat / H_L : the SIC window edge )
  KEY DERIVED OBJECT: the "cosmological EFE floor"
    e_floor(M_b) = H_L * v_flat / a0  ∝ M_b^{1/4}
  -- the irreducible pseudo-external acceleration at the SIC edge. No galaxy can
  ever behave as more isolated than this, in SIC. Compare with the most isolated
  SPARC environments.

PART 2 -- rotation-curve decline (the honest unobservability exhibit).
  v^2(r) = v_flat^2 - H_L^2 r^2   =>   Delta v / v = (1/2) (H_L r / v_flat)^2
  evaluated at SPARC-like outer radii. Expected: <= 2e-4. The SIC term is
  UNOBSERVABLE in rotation curves; the detected Chae+ EFE is environmental and
  ~100x larger at those radii.

PART 3 -- Local Group timing argument (where the term DOES bite).
  Two-body deep-MOND force (Milgrom 1994 two-body form, as used by
  Zhao-Famaey-Lughausen-Kroupa 2013):
      F = (2/3) (sqrt(G a0)/r) [ (M1+M2)^{3/2} - M1^{3/2} - M2^{3/2} ]
  Relative EOM:  r''  =  -F/mu  (+ NH term variants), mu = M1 M2/(M1+M2)
  Variants:
    (a) pure deep-MOND 2-body
    (b) + H_L^2 r                          (SIC constant-Lambda NH term)
    (c) + (addot/a)(t) r                   (LCDM background tidal term, time-dep)
  Backward shooting: start today (r0 = 0.78 Mpc, vr = -110 km/s), integrate
  back, require r -> 0 at the big bang. Bisect the total baryonic mass
  M_b = lambda * 1.6e11 Msun. Report lambda per variant => the % mass shift
  induced by the SIC term in a real dynamical observable.

Outputs:
  outputs/sic_v3_window_edge_map.csv
  outputs/sic_v3_lg_timing.csv
  outputs/sic_v3_window_edge_test.png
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
H0 = 67.4 * 1e3 / 3.0857e22            # 2.1846e-18 s^-1
OM_L, OM_M = 0.685, 0.315
H_L = H0 * np.sqrt(OM_L)               # late-time (Lambda) Hubble rate, 1.808e-18 s^-1
M_SUN = 1.989e30
KPC = 3.0857e19
MPC = 3.0857e22
GYR = 3.156e16
T0 = 13.8 * GYR


# ----------------------------------------------------------------- PART 1 + 2
def part12():
    masses = np.array([1e8, 1e9, 1e10, 5e10, 1e11, 5e11]) * M_SUN
    eN_band = (0.003, 0.03)            # Chae+ 2021-like environmental band (to verify)

    rows = []
    print("=== PART 1: three-acceleration map ===")
    print(f"H_L = H0*sqrt(Om_L) = {H_L:.3e} 1/s")
    print(f"{'M_b[Msun]':>10} {'v_flat':>7} {'r_NH[Mpc]':>10} {'e_floor':>9} "
          f"{'r_EFE(.003)[kpc]':>17} {'r_EFE(.03)[kpc]':>16} {'NH-equiv e @30kpc':>18}")
    for M in masses:
        v_flat = (G * M * A0) ** 0.25
        r_NH = v_flat / H_L
        e_floor = H_L * v_flat / A0
        # r_EFE: sqrt(GMa0)/r = eN*a0  =>  r = v_flat^2/(eN*a0)
        r_EFE_lo = v_flat ** 2 / (eN_band[0] * A0)
        r_EFE_hi = v_flat ** 2 / (eN_band[1] * A0)
        e_equiv_30 = H_L ** 2 * (30 * KPC) / A0
        rows.append({
            "M_b_Msun": M / M_SUN, "v_flat_kms": v_flat / 1e3,
            "r_NH_Mpc": r_NH / MPC, "e_floor": e_floor,
            "r_EFE_eN0.003_kpc": r_EFE_lo / KPC,
            "r_EFE_eN0.03_kpc": r_EFE_hi / KPC,
            "NH_equiv_e_at_30kpc": e_equiv_30,
            "NH_equiv_e_at_100kpc": H_L ** 2 * (100 * KPC) / A0,
        })
        print(f"{M/M_SUN:>10.0e} {v_flat/1e3:>7.1f} {r_NH/MPC:>10.2f} {e_floor:>9.2e} "
              f"{r_EFE_lo/KPC:>17.0f} {r_EFE_hi/KPC:>16.0f} {e_equiv_30:>18.2e}")
    df = pd.DataFrame(rows)
    df.to_csv(OUTPUTS / "sic_v3_window_edge_map.csv", index=False)

    print("\n=== PART 2: rotation-curve decline from the NH term (unobservability) ===")
    for v_kms, r_kpc in [(80, 15), (150, 40), (200, 60), (300, 100)]:
        x = H_L * (r_kpc * KPC) / (v_kms * 1e3)
        print(f"  v_flat={v_kms:>4d} km/s, r_out={r_kpc:>4d} kpc:  "
              f"Delta v/v = {0.5*x**2:.2e}   (frazione del declino EFE tipico ~2-5%)")
    return df


# --------------------------------------------------------------------- PART 3
M31_B = 1.0e11 * M_SUN
MW_B = 0.6e11 * M_SUN
M_REF = M31_B + MW_B                    # 1.6e11 Msun reference
R0_LG = 0.78 * MPC
VR_LG = -110e3                          # m/s (approaching)


def a_LCDM(t):
    """Scale factor a(t) for flat LCDM (analytic)."""
    return (OM_M / OM_L) ** (1 / 3) * np.sinh(1.5 * H0 * np.sqrt(OM_L) * t) ** (2 / 3)


def addot_over_a(t):
    """Background tidal term (a''/a)(t) for flat LCDM."""
    a = a_LCDM(max(t, 1e-4 * GYR))
    return H0 ** 2 * (OM_L - 0.5 * OM_M / a ** 3)


def mond_2body_rel_acc(r, lam):
    """Relative acceleration magnitude of the deep-MOND two-body problem."""
    M1, M2 = lam * M31_B, lam * MW_B
    Mtot = M1 + M2
    mu = M1 * M2 / Mtot
    F = (2 / 3) * (np.sqrt(G * A0) / max(r, 0.5 * KPC)) * (
        Mtot ** 1.5 - M1 ** 1.5 - M2 ** 1.5)
    return F / mu


def integrate_back(lam, variant):
    """Integrate backward from today; return backward-time s* at which r -> 0.

    s = t0 - t. Reversed velocity: dr/ds(0) = +110 km/s (receding into the past).
    EOM in s: d2r/ds2 = -a_MOND(r) + NH-term (force law even under time reversal).
    """
    def rhs(s, y):
        r, vr = y
        acc = -mond_2body_rel_acc(r, lam)
        if variant == "b_NH_Lambda":
            acc += H_L ** 2 * r
        elif variant == "c_LCDM_tidal":
            acc += addot_over_a(T0 - s) * r
        return [vr, acc]

    hit = lambda s, y: y[0] - 0.5 * KPC          # "r -> 0" event
    hit.terminal, hit.direction = True, -1
    sol = solve_ivp(rhs, (0, 1.4 * T0), [R0_LG, -VR_LG], events=hit,
                    rtol=1e-9, atol=(1e10, 1.0), max_step=0.05 * GYR)
    if sol.t_events[0].size:
        return float(sol.t_events[0][0])
    return np.inf                                  # never recollapses backward


def shoot_mass(variant):
    """Bisect lambda so that the backward solution hits r=0 at s = t0 (the big bang)."""
    lo, hi = 0.05, 50.0
    f = lambda lam: integrate_back(lam, variant) - T0
    flo, fhi = f(lo), f(hi)
    if not (np.isfinite(flo) and flo > 0):
        # too little mass: backward recollapse takes longer than t0 (or never) -> f>0 expected
        pass
    for _ in range(60):
        mid = np.sqrt(lo * hi)
        fm = f(mid)
        if not np.isfinite(fm) or fm > 0:
            lo = mid                                # needs more mass
        else:
            hi = mid
        if hi / lo < 1 + 1e-4:
            break
    return np.sqrt(lo * hi)


def part3():
    print("\n=== PART 3: Local Group timing argument (deep-MOND 2-body) ===")
    print(f"target: r0 = {R0_LG/MPC:.2f} Mpc, vr = {VR_LG/1e3:.0f} km/s at t0 = 13.8 Gyr")
    print(f"reference baryonic mass M31+MW = {M_REF/M_SUN:.2e} Msun\n")
    results = {}
    for variant, label in [("a_pure_MOND", "deep-MOND puro"),
                           ("b_NH_Lambda", "+ H_L^2 r  (termine SIC)"),
                           ("c_LCDM_tidal", "+ (addot/a)(t) r  (tidale LCDM)")]:
        lam = shoot_mass(variant)
        Mb = lam * M_REF / M_SUN
        results[variant] = (lam, Mb)
        print(f"  {label:<28s}: lambda = {lam:.3f}  =>  M_b richiesta = {Mb:.2e} Msun")
    la, lb, lc = results["a_pure_MOND"][0], results["b_NH_Lambda"][0], results["c_LCDM_tidal"][0]
    print(f"\n  shift di massa dal termine SIC (b vs a):   {100*(lb/la - 1):+.1f}%")
    print(f"  shift di massa dal tidale LCDM (c vs a):   {100*(lc/la - 1):+.1f}%")
    print(f"  (osservato baryonico LG ~ 1.4-2.0e11 Msun; caveat EFE ambientale non incluso)")

    rows = [{"variant": k, "lambda": v[0], "M_b_required_Msun": v[1],
             "shift_vs_pure_pct": 100 * (v[0] / la - 1)} for k, v in results.items()]
    pd.DataFrame(rows).to_csv(OUTPUTS / "sic_v3_lg_timing.csv", index=False)
    return results


def make_plot(df):
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.5), constrained_layout=True)

    # left: the three-acceleration map for a MW-like galaxy
    M = 5e10 * M_SUN
    v_flat = (G * M * A0) ** 0.25
    r = np.logspace(np.log10(1 * KPC), np.log10(10 * MPC), 400)
    a_int = np.sqrt(G * M * A0) / r
    a_NH = H_L ** 2 * r
    ax = axes[0]
    ax.loglog(r / KPC, a_int / A0, "C0", lw=1.8, label=r"$a_{\rm int}=\sqrt{GM_ba_0}/r$ (deep MOND)")
    ax.loglog(r / KPC, a_NH / A0, "C3", lw=1.8, label=r"$a_{\rm NH}=H_\Lambda^2 r$ (termine SIC)")
    ax.fill_between(r / KPC, 0.003, 0.03, color="C2", alpha=0.2,
                    label=r"$g_{\rm ext}$ ambientale (Chae+ band)")
    ax.axvline(v_flat / H_L / KPC, color="C3", ls=":", lw=1)
    ax.text(v_flat / H_L / KPC * 1.1, 3e-5, r"$r_{NH}=v_f/H_\Lambda$", color="C3", fontsize=8)
    ax.axvline(40, color="gray", ls="--", lw=0.8)
    ax.text(42, 1e0, "limite RC SPARC", color="gray", fontsize=8, rotation=90)
    ax.set_xlabel("r [kpc]"); ax.set_ylabel(r"a / $a_0$")
    ax.set_title(r"Mappa dei tre regimi ($M_b=5\times10^{10}M_\odot$):"
                 "\nl'EFE ambientale scherma il termine SIC ovunque")
    ax.legend(fontsize=8); ax.grid(True, which="both", alpha=0.3)
    ax.set_ylim(1e-6, 1e2)

    # right: the cosmological EFE floor vs mass
    ax = axes[1]
    Ms = df.M_b_Msun
    ax.loglog(Ms, df.e_floor, "C3o-", lw=1.8, label=r"$e_{\rm floor}=H_\Lambda v_f/a_0$ (SIC)")
    ax.fill_between([Ms.min(), Ms.max()], 0.003, 0.03, color="C2", alpha=0.2,
                    label="ambienti SPARC tipici")
    ax.axhline(0.003, color="C2", ls="--", lw=0.8)
    ax.text(2e8, 0.0033, "galassie SPARC piu' isolate (~0.003)", fontsize=8, color="C2")
    ax.set_xlabel(r"$M_b$ [$M_\odot$]"); ax.set_ylabel(r"$e_N$ equivalente")
    ax.set_title("Il pavimento cosmologico dell'EFE:\n"
                 r"$e_{\rm floor}\propto M_b^{1/4}$ — fattore 2-10 sotto gli ambienti attuali")
    ax.legend(fontsize=8); ax.grid(True, which="both", alpha=0.3)

    fig.savefig(OUTPUTS / "sic_v3_window_edge_test.png", dpi=120)
    plt.close(fig)
    print("\nwrote outputs/sic_v3_window_edge_test.png")


def main():
    df = part12()
    part3()
    make_plot(df)
    print("wrote outputs/sic_v3_window_edge_map.csv")
    print("wrote outputs/sic_v3_lg_timing.csv")


if __name__ == "__main__":
    main()
