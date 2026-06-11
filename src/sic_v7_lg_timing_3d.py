"""SIC v7b -- Local Group timing in 2D (radial + tangential) with EFE and the SIC term.

Extends sic_v5_lg_timing_efe.py by including the measured M31 transverse velocity.
The orbit is integrated in the relative-coordinate plane; all force terms are
central (EFE-MOND gravity) or linear (cosmological terms), so angular momentum
is conserved along the orbit.

Timing condition with angular momentum: the orbit cannot reach r = 0 exactly;
the standard requirement is that the backward orbit reaches its minimum
separation (near-pericenter ~< 100 kpc) at the epoch of the big bang. We shoot
on lambda = M_b/1.6e11 Msun so that the closest approach occurs at s = t0.

Observational inputs (placeholders -- updated from the verification agent when
it lands; values noted in the doc):
    r0     = 0.78 Mpc
    v_rad  = -110 km/s        (approaching)
    v_tan  = +57  km/s        (Gaia DR2-era; HST 2012 gave ~17, large errors)

Variants: cosmo term in {none, SIC (+H_L^2 r), LCDM tidal ((addot/a) r)}
          v_tan in {17, 57, 90} km/s  (spanning HST low to Gaia high)

Outputs:
    outputs/sic_v7_lg_timing_3d.csv
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = PROJECT_ROOT / "outputs"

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

M31_FR, MW_FR = 0.625, 0.375
M_REF = 1.6e11 * M_SUN
R0 = 0.78 * MPC
VRAD = 110e3
R_SOFT = 30 * KPC
F_2B = (2 / 3) * (1 - M31_FR ** 1.5 - MW_FR ** 1.5) / (M31_FR * MW_FR)
E_N = 1.0e-3


def nu_simple(y):
    return 0.5 + np.sqrt(0.25 + 1.0 / np.maximum(y, 1e-12))


def g_rel(r, lam):
    M = lam * M_REF
    r_eff = max(r, R_SOFT)
    gN = G * M / r_eff ** 2
    y = gN / A0
    g = gN * (1.0 + F_2B * (nu_simple(y + E_N) - 1.0))
    if r < R_SOFT:
        g *= r / R_SOFT
    return g


def a_LCDM(t):
    return (OM_M / OM_L) ** (1 / 3) * np.sinh(
        1.5 * H0 * np.sqrt(OM_L) * max(t, 1e-3 * GYR)) ** (2 / 3)


def addot_over_a(t):
    return H0 ** 2 * (OM_L - 0.5 * OM_M / a_LCDM(t) ** 3)


def first_pericenter_time(lam, cosmo, v_tan):
    """Backward integration in the orbital plane.

    Returns (s_peri, r_peri) of the FIRST true pericenter (interior local
    minimum of r(s)) of the backward orbit; (inf, nan) if none within 3 t0.
    The previous criterion (argmin of r over a fixed window) converged on the
    spurious edge-flip discontinuity, not on the pericenter."""
    def rhs(s, y):
        x, yy, vx, vy = y
        r = np.hypot(x, yy)
        g = g_rel(r, lam)
        ax = -g * x / max(r, 1.0)
        ay = -g * yy / max(r, 1.0)
        if cosmo == "sic":
            ax += H_L ** 2 * x
            ay += H_L ** 2 * yy
        elif cosmo == "lcdm":
            f = addot_over_a(T0 - s)
            ax += f * x
            ay += f * yy
        return [vx, vy, ax, ay]

    # today: separation along x; backward velocities are reversed
    y0 = [R0, 0.0, +VRAD, -v_tan]
    sol = solve_ivp(rhs, (0, 3.0 * T0), y0, rtol=1e-9,
                    atol=(1e8, 1e8, 1e-4, 1e-4), max_step=0.02 * GYR,
                    dense_output=True)
    s = np.linspace(0.01 * T0, 3.0 * T0, 12000)
    r = np.hypot(sol.sol(s)[0], sol.sol(s)[1])
    interior = (r[1:-1] < r[:-2]) & (r[1:-1] <= r[2:])
    idx = np.flatnonzero(interior) + 1
    if len(idx) == 0:
        return np.inf, np.nan
    i = int(idx[0])
    return s[i], r[i]


def shoot(cosmo, v_tan):
    """lambda such that the first backward pericenter occurs at s = t0."""
    f = lambda lam: first_pericenter_time(lam, cosmo, v_tan)[0] - T0
    lo, hi = 0.1, 30.0
    flo, fhi = f(lo), f(hi)
    if not (flo > 0 > fhi or flo < 0 < fhi):
        # scan to bracket
        grid = np.logspace(np.log10(lo), np.log10(hi), 25)
        vals = [f(x) for x in grid]
        br = None
        for i in range(len(grid) - 1):
            if vals[i] > 0 >= vals[i + 1] or vals[i] < 0 <= vals[i + 1]:
                br = (grid[i], grid[i + 1])
                break
        if br is None:
            return np.nan, np.nan
        lo, hi = br
        flo = f(lo)
    for _ in range(40):
        mid = np.sqrt(lo * hi)
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo = mid
        else:
            hi = mid
    lam = np.sqrt(lo * hi)
    _, rmin = first_pericenter_time(lam, cosmo, v_tan)
    return lam, rmin / KPC


def main():
    print("=== SIC v7b: LG timing in 2D (con momento angolare) ===")
    print(f"EFE: e_N = {E_N}; condizione: primo pericentro a s = t0\n")
    rows = []
    print(f"{'v_tan':>6} {'cosmo':>6} {'lambda':>8} {'M_b[Msun]':>10} {'r_min[kpc]':>11}")
    for v_tan_kms in [17, 57, 90]:
        lam_none = None
        for cosmo in ["none", "sic", "lcdm"]:
            lam, rmin = shoot(cosmo, v_tan_kms * 1e3)
            if cosmo == "none":
                lam_none = lam
            Mb = lam * M_REF / M_SUN if np.isfinite(lam) else np.nan
            shift = 100 * (lam / lam_none - 1) if (lam_none and np.isfinite(lam)) else np.nan
            rows.append({"v_tan_kms": v_tan_kms, "cosmo": cosmo, "lambda": lam,
                         "M_b_Msun": Mb, "r_min_kpc": rmin,
                         "shift_vs_none_pct": shift})
            lm = f"{lam:8.3f}" if np.isfinite(lam) else f"{'--':>8}"
            mb = f"{Mb:10.2e}" if np.isfinite(Mb) else f"{'--':>10}"
            rm = f"{rmin:11.0f}" if np.isfinite(rmin) else f"{'--':>11}"
            print(f"{v_tan_kms:>6} {cosmo:>6} {lm} {mb} {rm}")
        print()
    df = pd.DataFrame(rows)
    df.to_csv(OUTPUTS / "sic_v7_lg_timing_3d.csv", index=False)
    print("wrote outputs/sic_v7_lg_timing_3d.csv")


if __name__ == "__main__":
    main()
