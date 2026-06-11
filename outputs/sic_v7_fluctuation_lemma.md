# SIC v7a -- fluctuation lemma (machine-verified)

Static L = Y^p, Y = |grad phi|^2, background grad phi = g e_z.

```
L_2 = g**(2*p - 2)*p*(d_x**2 + d_y**2 + 2*d_z**2*p - d_z**2)
```
- Lemma L2 = p g^(2p-2) [ |grad_perp d|^2 + (2p-1)(d_z d)^2 ]: **True**
- Positive definite for p > 1/2: **no static gradient instability** across
  the entire exponent family of the v1 selector scan.
- **Anisotropy identity**: c_par^2/c_perp^2 = 2p-1 = 1/gamma -- the same
  combination that sets the force law a ~ a_N^gamma. At the MOND point
  p = 3/2 the fluctuation anisotropy is exactly 2.
- Reading: the phonon-like spectrum around a deep-MOND background is a
  DIRECT probe of the kinetic exponent, independent of the force law.
  (Known structure in the AQUAL literature -- Bekenstein-Milgrom 1984
  discussed perturbation stability; the compact 2p-1 = 1/gamma identity
  tying it to the contraction-marginality exponent is the SIC framing.)