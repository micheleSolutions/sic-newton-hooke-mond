"""SIC v6 -- the a0(z) test: SIC-Lambda (constant) vs SIC-H (a0 ∝ c H(z)).

The two variants of the SIC identification:

  SIC-L :  a0 = kappa c^2 sqrt(Lambda/3) = kappa c H_L     ->  a0(z) = CONST
           (the contraction/boundary story uses the asymptotic-dS invariant;
            this is the variant favored by the v2 group-theoretic structure)
  SIC-H :  a0 = kappa c H(z)                                ->  a0(z) = a0 * E(z)
           E(z) = sqrt(Om_m (1+z)^3 + Om_L);  E(1)=1.79, E(2)=3.03, E(2.3)=3.47

Observable predictions computed here:

  1. BARYONIC Tully-Fisher zero-point evolution (deep-MOND limit):
         v_flat^4 = G M_b a0(z)   =>   Delta log v(z) |_{M_b} = (1/4) log E(z)
     SIC-H: +0.063 dex at z=1 (+16% velocity), +0.135 dex at z=2.3 (+36%).
     SIC-L: zero evolution.

  2. RAR offset in the low-acceleration tail:
         g_obs = sqrt(g_N a0)   =>   Delta log g_obs = (1/2) log E(z)
     SIC-H: +0.126 dex at z=1, +0.24 dex at z=2.
     SIC-L: zero.

  3. THE SENSITIVITY FUNCTION (the honest part): high-z samples are largely
     baryon-dominated (g_N >~ a0), where sensitivity to a0 is suppressed.
     With the simple nu(y) = 1/2 + sqrt(1/4 + 1/y):

         S(g_N) := d log g_obs / d log a0 = (1/y) / (2 sqrt(1/4 + 1/y) * nu(y))

     S -> 1/2 in the deep regime (y << 1), S -> 1/y -> 0 in the Newtonian
     regime. The PREDICTED observable offset at a given probed acceleration is
         Delta log g_obs (z, g_N) = S(g_N) * log E(z).
     This is what the data must be compared against -- NOT the deep-limit number.

Outputs:
  outputs/sic_v6_a0z_predictions.csv
  outputs/sic_v6_a0z_test.png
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

A0 = 1.2e-10
OM_M, OM_L = 0.315, 0.685


def E_of_z(z):
    return np.sqrt(OM_M * (1 + z) ** 3 + OM_L)


def nu_simple(y):
    return 0.5 + np.sqrt(0.25 + 1.0 / y)


def sensitivity(y):
    """S = d log g_obs / d log a0 for g_obs = nu(g_N/a0) g_N."""
    return (1.0 / y) / (2.0 * np.sqrt(0.25 + 1.0 / y) * nu_simple(y))


def main():
    print("=== SIC v6: a0(z) -- predizioni SIC-H vs SIC-L ===\n")
    Z_LIST = [0.5, 0.9, 1.0, 1.5, 2.0, 2.3]

    rows = []
    print(f"{'z':>4} {'E(z)':>6} {'dlogv bTFR (SIC-H)':>19} {'dv/v':>7} "
          f"{'dlog g_obs tail':>16}")
    for z in Z_LIST:
        E = E_of_z(z)
        dlogv = 0.25 * np.log10(E)
        dlogg = 0.5 * np.log10(E)
        rows.append({"z": z, "E_z": E,
                     "SICH_dlogv_bTFR_dex": dlogv,
                     "SICH_dv_over_v_pct": 100 * (10 ** dlogv - 1),
                     "SICH_dlog_gobs_deep_dex": dlogg,
                     "SICL_all_shifts": 0.0})
        print(f"{z:>4.1f} {E:>6.2f} {dlogv:>19.3f} {100*(10**dlogv-1):>6.1f}% "
              f"{dlogg:>16.3f}")
    print("\nSIC-L: tutti gli shift = 0 (a0 costante).")

    # sensitivity suppression at the accelerations actually probed at high z
    print("\n--- funzione di sensibilita' S(g_N) = dlog g_obs/dlog a0 ---")
    print(f"{'g_N/a0':>8} {'S':>7}   regime")
    for y, regime in [(0.05, "deep-MOND (outskirt LSB locale)"),
                      (0.3, "transizione"),
                      (1.0, "g_N = a0"),
                      (3.0, "baryon-dominated (tipico inner high-z)"),
                      (10.0, "fortemente Newtoniano (compact SFG)")]:
        s = sensitivity(y)
        print(f"{y:>8.2f} {s:>7.3f}   {regime}")
        rows_s = {"z": np.nan, "E_z": np.nan, "y_gN_over_a0": y, "S_sensitivity": s}

    # predicted observable RAR offset vs probed acceleration, per z (SIC-H)
    y_grid = np.logspace(-2, 1.5, 200)
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.5), constrained_layout=True)

    ax = axes[0]
    for z, col in [(1.0, "C0"), (2.0, "C3"), (2.3, "C5")]:
        E = E_of_z(z)
        offset = sensitivity(y_grid) * np.log10(E)
        ax.semilogx(y_grid, offset, color=col, lw=1.8,
                    label=fr"SIC-H, z={z}  (deep limit: {0.5*np.log10(E):.2f} dex)")
    ax.axhline(0, color="k", lw=1.2, ls="--", label="SIC-L (a0 costante): 0 ovunque")
    ax.axvspan(1.0, 30, color="gray", alpha=0.15)
    ax.text(3.5, 0.21, "regime tipico\ncampioni high-z\n(baryon-dom.)",
            fontsize=8, color="gray", ha="center")
    ax.axvspan(0.01, 0.3, color="C2", alpha=0.12)
    ax.text(0.05, 0.21, "regime deep-MOND\n(dove il test e' pieno)",
            fontsize=8, color="C2", ha="center")
    ax.set_xlabel(r"$g_N / a_0$ (accelerazione sondata)")
    ax.set_ylabel(r"$\Delta \log g_{\rm obs}$ predetto [dex]")
    ax.set_title("Offset RAR predetto vs accelerazione sondata:\n"
                 "la sensibilita' crolla nel regime baryon-dominated")
    ax.legend(fontsize=8); ax.grid(True, which="both", alpha=0.3)

    ax = axes[1]
    zz = np.linspace(0, 3, 100)
    ax.plot(zz, 0.25 * np.log10(E_of_z(zz)), "C3-", lw=2,
            label=r"SIC-H: $\Delta\log v = \frac{1}{4}\log E(z)$")
    ax.axhline(0, color="k", lw=1.5, ls="--", label="SIC-L: zero evoluzione")
    ax.set_xlabel("z")
    ax.set_ylabel(r"shift zero-point bTFR, $\Delta \log v$ a $M_b$ fissa [dex]")
    ax.set_title("Evoluzione predetta dello zero-point Tully-Fisher baryonico\n"
                 "(banda dati: in attesa verifica Übler+ 2017 / Petersen-Lelli)")
    ax.legend(fontsize=9); ax.grid(True, alpha=0.3)

    fig.savefig(OUTPUTS / "sic_v6_a0z_test.png", dpi=120)
    plt.close(fig)

    pd.DataFrame(rows).to_csv(OUTPUTS / "sic_v6_a0z_predictions.csv", index=False)
    print("\nwrote outputs/sic_v6_a0z_predictions.csv")
    print("wrote outputs/sic_v6_a0z_test.png")


if __name__ == "__main__":
    main()
