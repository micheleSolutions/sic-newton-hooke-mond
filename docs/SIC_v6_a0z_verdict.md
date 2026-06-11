# SIC v6 — Verdetto a₀(z): SIC-H contro SIC-Λ sui dati high-z verificati

Predizioni (`outputs/sic_v6_a0z_predictions.csv`): SIC-H (`a₀ ∝ cH(z)`)
prevede shift dello zero-point bTFR di **+0.063 dex a z=1** e **+0.135 dex a
z=2.3** (in velocità a M_b fissa: +16%, +36%), **crescenti con z**; offset
RAR nel tail profondo +0.13/+0.27 dex, soppressi dalla funzione di
sensibilità S(g_N) nel regime baryon-dominated (S ≈ 0.17 a g_N = 3a₀).
SIC-Λ (`a₀ ∝ c²√Λ`): **zero evoluzione ovunque**.

## I dati verificati (full text, agente)

| Misura | Valore | vs SIC-H | vs SIC-Λ |
|---|---|---|---|
| **Übler+ 2017** bTFR, offset velocità vs locale | **+0.117 dex (z≈0.9)**, **+0.072 dex (z≈2.3)** (±0.013 form., sistematiche dominanti) | segno ✓ a z~1 (anzi 2× la predizione), **trend in z OPPOSTO** (cala invece di crescere) | offset ≠ 0 in tensione, ma "hostage to local calibration" (caveat di Übler) |
| **Ciocan+ 2026** (MUSE-DARK III, 79 SFG 0.33<z<1.44, forward-model 3D + correzione pressione) | **a₀(z~1) = 2.38±0.10×10⁻¹⁰** = **+0.30 dex**; fit lineare a₁ = 1.59±0.1×10⁻¹⁰/z | **sorprendentemente vicino**: SIC-H predice 2.15×10⁻¹⁰ (+0.26 dex) — a 2.3σ | **escluso a ~11σ** se il dato regge |
| **Milgrom 2017** su Genzel/Lang (g = 3-11 a₀) | a₀ canonico fitta; **a₀→4a₀ escluso** | esclude SIC-H a z≳2 (E(2.3)=3.5) | ✓ consistente |
| **Limbach-Psaltis-Özel 2008** (TF a z≤1.2) | esclude formalmente sia a₀∝cH sia a₀∝√ρ_Λ; con sistematiche, **costante marginalmente favorito** | sfavorita | favorita (marginalmente) |
| **Genzel/Lang/RC100** | curve declinanti, f_DM basso a z~2, baryon-dominated | — (regime g>a₀, sensibilità soppressa ✓ come da S(g_N)) | — |
| **Sharma+ 2021** (KROSS z≈0.9) | >72% DM-dominated nei dischi esterni — **disputa diretta con Genzel** | la guerra delle sistematiche è aperta | idem |

## Il verdetto onesto

**Nessuna delle due varianti sopravvive pulita a TUTTI i dataset — perché i
dataset si contraddicono tra loro.**

- **SIC-H è sfavorita a z ≳ 2**: il trend Übler va nella direzione opposta
  (offset che *cala* da z 0.9 → 2.3 dove SIC-H lo vuole *crescente*), e
  Milgrom 2017 esclude a₀ 3-4× a quelle epoche. Questo è il pezzo più solido
  del verdetto.
- **Ma a z ~ 1 il dato più recente e meglio modellato (Ciocan+ 2026, forward
  model 3D con correzione di pressione) misura esattamente il tipo di
  incremento che SIC-H predice** — +0.30 dex misurato vs +0.26 predetto.
  Paper giovane (2026, vetting minimo), interpretazione dichiarata degenere
  tra MOND e aloni ΛCDM; da pesare con cautela. Se regge, **uccide SIC-Λ**
  (11σ) e quasi-conferma SIC-H a z~1.
- **SIC-Λ sopravvive** a Milgrom 2017 e Limbach+ 2008 (che la favorisce
  marginalmente), ma è in tensione con Ciocan+ 2026 e con gli offset bTFR di
  Übler presi al valore facciale.

**Il test risolutivo, formulato con precisione**: la *forma* di a₀(z) tra
z=1 e z=2.5. SIC-H: a₀(2.5)/a₀(1) = E(2.5)/E(1) = 2.1. SIC-Λ: 1.0. Ciocan
lineare: (1.2+1.59·2.5)/(1.2+1.59) = 1.86. Un'estensione MUSE-DARK-style
forward-modeled a z~2-2.5 separa le tre curve a >5σ con le precisioni già
dimostrate (±0.1×10⁻¹⁰). **Questa è la misura che decide.** Curiosamente, il
trend Übler (offset calante a z=2.3) è incompatibile sia con SIC-H sia col
fit lineare di Ciocan — uno dei due dataset ha le sistematiche sbagliate, e
scoprire quale è esattamente il tipo di lavoro che la collaborazione
MUSE-DARK/KMOS può fare.

## Cosa significa per la catena SIC

La variante teoricamente favorita dalla struttura v2 (SIC-Λ: l'invariante
asintotico di dS, il bordo conforme) è quella **osservativamente più
falsificabile**: o Ciocan+ 2026 viene smontato dalle sistematiche, o SIC-Λ è
morta. La variante SIC-H richiederebbe invece di ripensare la contrazione
con l'orizzonte istantaneo di Hubble al posto dell'invariante Λ — meno
elegante gruppalmente, ma con un dato giovane a favore a z~1 e un trend
contro a z~2.3.

In entrambi i casi: **per la prima volta nel progetto, una predizione SIC è
direttamente a contatto con una misura pubblicata che la può uccidere** —
non rinviata a survey future. È il punto più avanzato raggiunto da tutto il
programma.

## File

- `src/sic_v6_a0z_test.py`, `outputs/sic_v6_a0z_predictions.csv`,
  `outputs/sic_v6_a0z_test.png`
- Fonti verificate: arXiv:1703.04321 (Übler), 1703.04310 (Genzel),
  1703.05491 (Lang), 2006.03046 (Genzel20), 2209.12199 (RC100),
  1703.06110 (Milgrom17), 0809.2790 (Limbach+), 2105.13684 (Sharma),
  2604.22613 (Ciocan, MUSE-DARK III — recente, vetting minimo).
