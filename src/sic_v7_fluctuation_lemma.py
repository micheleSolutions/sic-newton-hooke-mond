"""SIC v7a -- fluctuation stability + anisotropy lemma around a deep-MOND background.

Setup: static scalar with L = Y^p, Y = |grad phi|^2, expanded around a uniform
background gradient grad phi = g e_z. Quadratic action for the fluctuation delta:

CLAIM (Lemma): L_2  ∝  p g^{2p-2} [ |grad_perp delta|^2  +  (2p-1) (d_z delta)^2 ]

i.e. (i) the quadratic form is positive definite for p > 1/2  ->  NO static
gradient instability for the whole exponent family scanned in v1;
(ii) the anisotropy ratio between fluctuations along/perpendicular to the
background gradient is exactly

        c_par^2 / c_perp^2  =  2p - 1  =  1 / gamma

-- the SAME combination 2p-1 that controls the force-law exponent
gamma = 1/(2p-1) from the v1 selector theorem. At the MOND point p = 3/2 the
anisotropy is exactly 2. The fluctuation spectrum around a deep-MOND background
"measures" the kinetic exponent.

This script verifies the lemma symbolically with sympy.

Output: outputs/sic_v7_fluctuation_lemma.md
"""

from __future__ import annotations

from pathlib import Path

import sympy as sp


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = PROJECT_ROOT / "outputs"

# symbols
g, p, eps = sp.symbols("g p epsilon", positive=True)
dx, dy, dz = sp.symbols("d_x d_y d_z", real=True)   # components of grad(delta)

# Y around the background: grad phi = (eps*dx, eps*dy, g + eps*dz)
Y = (eps * dx) ** 2 + (eps * dy) ** 2 + (g + eps * dz) ** 2

L = Y ** p

# expand to second order in eps
L2 = sp.series(L, eps, 0, 3).removeO()
quad = sp.simplify(sp.expand(L2).coeff(eps, 2))

print("Quadratic-in-fluctuation Lagrangian density (coefficient of eps^2):")
print(" ", sp.simplify(quad))

# claimed form: p g^{2p-2} [ dx^2 + dy^2 + (2p-1) dz^2 ]
claim = p * g ** (2 * p - 2) * (dx ** 2 + dy ** 2 + (2 * p - 1) * dz ** 2)
diff = sp.simplify(quad - claim)
ok = diff == 0
print(f"\nLemma  L2 = p g^(2p-2) [dperp^2 + (2p-1) dz^2]  verified: {ok}")

aniso = sp.simplify((2 * p - 1))
print(f"anisotropy c_par^2/c_perp^2 = 2p-1; at p=3/2: {aniso.subs(p, sp.Rational(3,2))}")
print("positivity: requires p > 1/2  ->  static stability for the whole v1 family")
print("identity:   anisotropy = 2p-1 = 1/gamma  (the v1 force-law exponent)")

rep = [
    "# SIC v7a -- fluctuation lemma (machine-verified)\n",
    "Static L = Y^p, Y = |grad phi|^2, background grad phi = g e_z.",
    "",
    "```",
    f"L_2 = {sp.simplify(quad)}",
    "```",
    f"- Lemma L2 = p g^(2p-2) [ |grad_perp d|^2 + (2p-1)(d_z d)^2 ]: **{ok}**",
    "- Positive definite for p > 1/2: **no static gradient instability** across",
    "  the entire exponent family of the v1 selector scan.",
    "- **Anisotropy identity**: c_par^2/c_perp^2 = 2p-1 = 1/gamma -- the same",
    "  combination that sets the force law a ~ a_N^gamma. At the MOND point",
    "  p = 3/2 the fluctuation anisotropy is exactly 2.",
    "- Reading: the phonon-like spectrum around a deep-MOND background is a",
    "  DIRECT probe of the kinetic exponent, independent of the force law.",
    "  (Known structure in the AQUAL literature -- Bekenstein-Milgrom 1984",
    "  discussed perturbation stability; the compact 2p-1 = 1/gamma identity",
    "  tying it to the contraction-marginality exponent is the SIC framing.)",
]
(OUTPUTS / "sic_v7_fluctuation_lemma.md").write_text("\n".join(rep), encoding="utf-8")
print("\nwrote outputs/sic_v7_fluctuation_lemma.md")
