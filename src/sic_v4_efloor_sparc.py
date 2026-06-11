"""SIC v4 -- the cosmological EFE floor vs the REAL SPARC catalog.

Data: SPARC Table 1 (Lelli, McGaugh, Schombert 2016, AJ 152, 157), downloaded from
astroweb.case.edu/SPARC/ -> data/sparc/SPARC_Lelli2016c.mrt (175 galaxies).

For every SPARC galaxy with a measured Vflat:

  e_floor = H_L * Vflat / a0          (the SIC cosmological EFE floor, from v3)

where H_L = H0 sqrt(Omega_L). Compare with the ENVIRONMENTAL external-field band
of Chae+ 2020/2021 (values being independently verified by a background agent;
placeholder band e_N in [0.003, 0.05], most-isolated ~ 0.003 -- the script
parametrizes the band so it can be updated when the verification lands).

Secondary quantities:
  M_b = Upsilon_star * L[3.6] + 1.33 * M_HI     (Upsilon_star = 0.5 Msun/Lsun,
                                                  standard SPARC normalization)
  BTFR cross-check: v_BTFR = (G M_b a0)^{1/4} vs measured Vflat
  e_floor(BTFR) = H_L * (G M_b a0)^{1/4} / a0   (mass-based floor, ind. of Vflat)

THE TEST POPULATION: "floor-exposed" galaxies = those whose SIC floor exceeds the
most-isolated environmental level (e_floor > e_iso). For them, SIC predicts
EFE-like phenomenology AT LEAST at the floor level even in the emptiest
environment -- standard environmental MOND does not.

Outputs:
  outputs/sic_v4_efloor_sparc.csv      per-galaxy table
  outputs/sic_v4_efloor_sparc.png      the money plot
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
MRT = PROJECT_ROOT / "data" / "sparc" / "SPARC_Lelli2016c.mrt"
OUTPUTS = PROJECT_ROOT / "outputs"

# constants (SI)
G = 6.6743e-11
A0 = 1.2e-10
H0 = 67.4 * 1e3 / 3.0857e22
H_L = H0 * np.sqrt(0.685)              # 1.808e-18 1/s
M_SUN = 1.989e30
UPSILON_STAR = 0.5                      # Msun/Lsun at [3.6], SPARC standard

# environmental band -- VERIFIED against Chae+ 2020 (ApJ 904,51) sec 2.4 and
# Chae+ 2021 (ApJ 921,104): e_env in [0.01, 0.1], mean 0.033; most isolated
# golden galaxies (NGC1090, NGC6674) e_env ~ 0.01.
EN_ISO = 0.01                           # most-isolated environmental level (verified)
EN_MAX = 0.10
# Verified fitted benchmarks (Chae+ 2021): underdense-region subsample fitted
# median e~ = 0.016 (+0.015/-0.027) (consistent with zero); NGC 1090 fitted
# e = -0.085 +/- 0.017 (flagged "unphysical" by the authors themselves).
E_FIT_UNDERDENSE = (0.016, +0.015, -0.027)


def parse_mrt(path: Path) -> pd.DataFrame:
    """Token-based parse: every data row has >= 18 whitespace-separated fields
    (Galaxy T D e_D f_D Inc e_Inc L36 e_L36 Reff SBeff Rdisk SBdisk MHI RHI
     Vflat e_Vflat Q [Ref]); the Galaxy name contains no spaces in SPARC."""
    rows = []
    for line in path.read_text().splitlines():
        tok = line.split()
        if len(tok) < 18:
            continue
        try:
            rows.append({
                "Galaxy": tok[0],
                "T": int(tok[1]),
                "D_Mpc": float(tok[2]),
                "Inc_deg": float(tok[5]),
                "L36_1e9Lsun": float(tok[7]),
                "MHI_1e9Msun": float(tok[13]),
                "Vflat_kms": float(tok[15]),
                "e_Vflat_kms": float(tok[16]),
                "Q": int(tok[17]),
            })
        except (ValueError, IndexError):
            continue
    return pd.DataFrame(rows)


def main():
    df = parse_mrt(MRT)
    print(f"parsed {len(df)} SPARC galaxies from {MRT.name}")

    # keep galaxies with a measured flat velocity (Vflat > 0)
    df = df[df.Vflat_kms > 0].copy()
    print(f"with measured Vflat: {len(df)}")

    # baryonic mass and floors
    df["M_b_Msun"] = UPSILON_STAR * df.L36_1e9Lsun * 1e9 + 1.33 * df.MHI_1e9Msun * 1e9
    df["e_floor"] = H_L * (df.Vflat_kms * 1e3) / A0
    df["v_BTFR_kms"] = (G * df.M_b_Msun * M_SUN * A0) ** 0.25 / 1e3
    df["e_floor_BTFR"] = H_L * (df.v_BTFR_kms * 1e3) / A0
    df["floor_exposed"] = df.e_floor > EN_ISO

    n_exp = int(df.floor_exposed.sum())
    print(f"\ne_floor range: {df.e_floor.min():.2e} .. {df.e_floor.max():.2e}")
    print(f"floor-exposed galaxies (e_floor > e_iso={EN_ISO}): {n_exp} / {len(df)}"
          f"  ({100*n_exp/len(df):.0f}%)")

    exp = df[df.floor_exposed].sort_values("e_floor", ascending=False)
    print("\nTop floor-exposed galaxies (the SIC test bed):")
    print(f"{'Galaxy':<12} {'Vflat':>6} {'M_b[Msun]':>10} {'e_floor':>9} {'e_floor/e_iso':>13} {'Q':>2}")
    for _, r in exp.head(15).iterrows():
        print(f"{r.Galaxy:<12} {r.Vflat_kms:>6.0f} {r.M_b_Msun:>10.2e} "
              f"{r.e_floor:>9.2e} {r.e_floor/EN_ISO:>13.2f} {r.Q:>2d}")

    # BTFR sanity: how close is the floor from Vflat to the floor from M_b?
    ratio = (df.e_floor / df.e_floor_BTFR).replace([np.inf, -np.inf], np.nan).dropna()
    print(f"\nBTFR cross-check: median e_floor(Vflat)/e_floor(M_b) = {ratio.median():.3f} "
          f"(scatter {ratio.std():.3f}) -- consistency of the two floor definitions")

    # honest screening / detectability summary against the VERIFIED numbers
    print("\n=== confronto coi numeri verificati di Chae+ ===")
    vmax = df.Vflat_kms.max()
    print(f"pavimento massimo nel catalogo: {df.e_floor.max():.2e} (Vflat={vmax:.0f} km/s)")
    print(f"ambiente piu' isolato verificato: e_env ~ {EN_ISO}  =>  gap = "
          f"{EN_ISO/df.e_floor.max():.1f}x  (il pavimento e' SCHERMATO ovunque in SPARC)")
    v_needed = EN_ISO * A0 / H_L / 1e3
    print(f"Vflat necessaria perche' e_floor = e_iso: {v_needed:.0f} km/s "
          f"(nessun disco la raggiunge; i cluster ~1000 km/s si', ma sono il settore"
          f" problematico di MOND)")
    e0, ep, em = E_FIT_UNDERDENSE
    print(f"benchmark fit sottodensi (Chae+21): e~ = {e0} (+{ep}/{em}) -- la banda copre"
          f" [0, {e0+ep:.3f}]: il pavimento (<= {df.e_floor.max():.3f}) e' DENTRO l'errore.")
    print("=> il test del pavimento richiede: sigma_e ~ 0.002 per-galassia (5-10x meglio"
          " dei fit attuali) su giganti con e_env < 0.005 (ambienti di vuoto profondo).")

    df.to_csv(OUTPUTS / "sic_v4_efloor_sparc.csv", index=False)
    print(f"\nwrote outputs/sic_v4_efloor_sparc.csv ({len(df)} rows)")

    # ---- the money plot ----
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.6), constrained_layout=True)

    ax = axes[0]
    q1 = df[df.Q == 1]
    q23 = df[df.Q > 1]
    ax.scatter(q1.Vflat_kms, q1.e_floor, s=22, c="C3", label="SPARC Q=1 (e_floor)")
    ax.scatter(q23.Vflat_kms, q23.e_floor, s=14, c="C3", alpha=0.35, label="SPARC Q=2,3")
    v = np.linspace(15, 350, 100)
    ax.plot(v, H_L * v * 1e3 / A0, "C3-", lw=1, alpha=0.6)
    ax.axhspan(EN_ISO, EN_MAX, color="C2", alpha=0.18, label="banda ambientale Chae+ (da verificare)")
    ax.axhline(EN_ISO, color="C2", ls="--", lw=1)
    ax.text(18, EN_ISO * 1.07, "ambienti piu' isolati (~0.003)", fontsize=8, color="C2")
    ax.set_xlabel(r"$V_{\rm flat}$ [km/s]"); ax.set_ylabel(r"$e_N$ equivalente")
    ax.set_yscale("log")
    ax.set_title("Il pavimento cosmologico SIC sul catalogo SPARC reale:\n"
                 r"$e_{\rm floor}=H_\Lambda V_{\rm flat}/a_0$ per 175 galassie")
    ax.legend(fontsize=8); ax.grid(True, which="both", alpha=0.3)

    ax = axes[1]
    ax.scatter(df.M_b_Msun, df.e_floor, s=18, c=np.where(df.floor_exposed, "C3", "C0"))
    Ms = np.logspace(7.5, 12, 60)
    ax.plot(Ms, H_L * (G * Ms * M_SUN * A0) ** 0.25 / A0, "k--", lw=1,
            label=r"$e_{\rm floor}\propto M_b^{1/4}$ (BTFR)")
    ax.axhline(EN_ISO, color="C2", ls="--", lw=1)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"$M_b$ [$M_\odot$]"); ax.set_ylabel(r"$e_{\rm floor}$")
    ax.set_title(f"Galassie floor-exposed (rosse): {n_exp}/{len(df)}\n"
                 "il banco di prova dove SIC e MOND ambientale divergono")
    ax.legend(fontsize=8); ax.grid(True, which="both", alpha=0.3)

    fig.savefig(OUTPUTS / "sic_v4_efloor_sparc.png", dpi=120)
    plt.close(fig)
    print("wrote outputs/sic_v4_efloor_sparc.png")


if __name__ == "__main__":
    main()
