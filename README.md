# SIC — Scale-Invariance Completion

**The deep-MOND limit as a Newton–Hooke contraction of de Sitter spacetime.**

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.20686115.svg)](https://doi.org/10.5281/zenodo.20686115)

> **Paper & archive:** the letter (PDF + LaTeX source) and a frozen snapshot
> of this code are permanently archived on Zenodo:
> [10.5281/zenodo.20686115](https://doi.org/10.5281/zenodo.20686115).
> Please cite the DOI.

This repository contains the complete, reproducible analysis chain behind the
conjecture that Milgrom's deep-MOND scaling limit (G→0, a₀→∞, Ga₀ fixed)
coincides with the Inönü–Wigner contraction taking the de Sitter group to the
Newton–Hooke group (c→∞, 1/H fixed) — if and only if a₀ ∝ cH, the empirical
relation a₀ ≈ 0.18·cH₀.

## Results

| Step | Claim | Verification |
|---|---|---|
| **v1** | Selector theorem: within K ∝ \|∇φ\|^(2p), the contraction kills p<3/2, blows up p>3/2; **p=3/2 (MOND) is the unique marginal exponent** | numeric, slopes exact to 10⁻¹⁶ |
| **v2** | No-go: the contraction does **not** transport so(4,1) (abelian ideal). Resolution: dS Killing fields project onto conf(E³) ≅ so(4,1) at the conformal boundary — the invariance algebra of the deep-MOND operator ∇·(\|∇φ\|∇φ) | symbolic (sympy), exact |
| **v3** | Scale-invariance window per galaxy spans 2.3–3.2 decades; rotation-curve effects of the NH term unobservable (Δv/v ≤ 2×10⁻⁴) | numeric |
| **v4** | NH external-field floor e_floor = H_Λ·v_flat/a₀ ∝ M_b^(1/4): **screened** by measured environmental fields in 135/135 SPARC galaxies — testable only in deep voids | SPARC catalog, real data |
| **v5** | Local Group timing with EFE lands on the observed baryonic mass (first-infall branch); NH term shifts the required mass by +15% | backward shooting, scipy |
| **v6** | a₀(z): the two readings (SIC-Λ constant vs SIC-H ∝ cH(z)) diverge; decisive test = the shape of a₀(z) between z=1 and z=2.5 (ratio 1.0 vs 2.1) | predictions + literature confrontation |
| **v7a** | Fluctuation lemma: stability for p>1/2; anisotropy c∥²/c⊥² = 2p−1 = 1/γ (exactly 2 at the MOND point) | symbolic (sympy), exact |
| **v7b** | 2D timing with M31 proper motion: NH shift robust (+12–15%) across the measured v_tan band | backward shooting, scipy |

The full narrative, verdicts and declared kill conditions are in
[`docs/SIC_FINAL_synthesis.md`](docs/SIC_FINAL_synthesis.md) (Italian; the
companion letter draft is in English).

## Reproducing

```bash
pip install "numpy<2" scipy sympy pandas matplotlib
# SPARC catalog (Lelli, McGaugh & Schombert 2016), needed by v4 only:
curl -o data/sparc/SPARC_Lelli2016c.mrt http://astroweb.case.edu/SPARC/SPARC_Lelli2016c.mrt
python src/sic_v1_contraction_selector.py
python src/sic_v2_killing_brackets.py
# ... through sic_v7_*.py
```

Each script is standalone, writes its results to `outputs/`, and the committed
`outputs/` files are the exact products of the committed code. On Windows set
`PYTHONIOENCODING=utf-8`.

## Honesty notes

- The central identification (Newton–Hooke ↔ deep MOND) appears to be novel:
  no published work was found containing both structures. All ingredients are
  classical (Inönü–Wigner 1953; Bacry–Lévy-Leblond 1968; Gibbons–Patricot
  2003; Milgrom 1983–2017).
- The prefactor κ ≈ 0.18 is **not** derived. The dynamical mechanism
  connecting the boundary algebra to bulk dynamics is **not** derived. These
  are stated as open problems, not swept under the rug.
- The EFE treatment is the standard 1D prescription, not a full AQUAL solve.
- Symbolic and numerical verifications, literature checks and drafting were
  carried out with the assistance of Claude (Anthropic).

## License

MIT — see [LICENSE](LICENSE).
