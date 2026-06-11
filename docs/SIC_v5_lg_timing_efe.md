# SIC v5 — Timing del Gruppo Locale con EFE: il canale vivo consegna

Upgrade del timing v3 con i tre ingredienti promessi: (1) EFE ambientale con i
valori Newtoniani **verificati** da Chae+ (e_N ~ 10⁻³ ⟹ e MOND ~ 0.032, in
mezzo alla banda verificata 0.01-0.1), (2) ramo incontro-passato alla
Zhao+ 2013 (coordinata pass-through con core morbido a 30 kpc), (3) confronto
pulito dei termini cosmologici: nessuno / `+H_Λ²r` (SIC-Λ) / `(ä/a)(t)r`
(tidale ΛCDM).

Forza relativa MW-M31 con EFE (prescrizione 1D dichiarata):

```
g(r) = g_N(r) · [1 + f₂b·(ν(y + e_N) − 1)] ,   y = g_N/a₀ ,  f₂b = 0.786
```

(f₂b = fattore a due corpi di Milgrom 1994 per lo split 0.625/0.375;
ν semplice). Limiti corretti: deep-MOND isolato a piccolo r, quasi-Newtoniano
con `G_eff ≈ 25G` oltre ~0.4 Mpc — **l'orbita LG vive in regime EFE-troncato
per quasi tutta la sua storia**, non nel deep-MOND puro usato in v3.

## Risultati (`outputs/sic_v5_lg_timing_efe.csv`)

| Forza | Termine cosmo | Ramo | M_b richiesta | t_incontro |
|---|---|---|---:|---:|
| pure (v3-like) | — | prima caduta | 4.3×10¹⁰ | — |
| **EFE** | **—** | **prima caduta** | **1.93×10¹¹** | — |
| **EFE** | **+H_Λ²r (SIC)** | **prima caduta** | **2.21×10¹¹ (+15%)** | — |
| **EFE** | **tidale ΛCDM** | **prima caduta** | **1.85×10¹¹ (−4%)** | — |
| EFE | — | incontro-passato | 6.7×10¹¹ | 5.6 Gyr fa |
| EFE | +SIC | incontro-passato | 7.0×10¹¹ (+4%) | 5.6 |
| EFE | tidale ΛCDM | incontro-passato | 5.6×10¹¹ (−17%) | 6.3 |

Sensibilità a e_N (ramo incontro, scan 0.5-2×10⁻³): shift SIC stabile a +4%,
tidale ΛCDM −16/−18% — gli shift relativi sono robusti rispetto all'ambiente.

## Le tre letture

**1. La sorpresa fisica: il timing MOND+EFE atterra sulla massa baryonica
osservata.** Con la forza EFE-corretta, il ramo di **prima caduta** richiede
`M_b = 1.9×10¹¹ M⊙` — entro ~20% dal baryonico osservato del Gruppo Locale
(~1.6×10¹¹: MW ≈ 0.6, M31 ≈ 1.0). Il risultato v3 (4.4×10¹⁰, fattore 3.7
sotto) era un artefatto del regime di forza sbagliato (deep-MOND puro dove
l'orbita è in realtà EFE-troncata). Conseguenza interna: **con l'EFE, il ramo
incontro-passato è sfavorito** (richiederebbe 7×10¹¹, 4× i baryoni osservati)
— il quadro coerente è la prima caduta. *(La consistenza timing-baryoni in
MOND è nota in letteratura — Zhao+ 2013, Banik-Zhao — qui emerge nella
versione EFE-troncata; il contributo nostro è solo il confronto dei termini
cosmologici.)*

**2. Il discriminante SIC sopravvive all'EFE.** Sul ramo realistico (prima
caduta): SIC `+15%`, tidale ΛCDM `−4%` — **spread del 20%** tra le due ipotesi
sul termine cosmologico che entra nella dinamica NH. Più piccolo del 40%
visto in v3 (la forza EFE più intensa riduce il peso relativo del termine
cosmologico), ma ancora ben sopra la precisione potenziale del timing
(le masse baryoniche di MW e M31 sono note al ~20-30%; e_N, velocità
tangenziale e Υ* sono le sistematiche dominanti).

**3. Stato attuale: nessun kill, consistenza notevole.** Con λ_oss ≈ 1.0-1.3
(a seconda dei baryoni adottati), tutte e tre le varianti sono compatibili
entro le sistematiche — il timing oggi non distingue SIC da ΛCDM-tidale. Ma
la catena è ora quantitativa: per discriminare servono (i) e_N del LG
stimato indipendentemente a ±30%, (ii) baryoni MW/M31 a ±15%, (iii) l'orbita
3D (moto proprio di M31, ora misurato da Gaia/HST). Tutti ingredienti che
esistono o stanno arrivando.

## Caveat dichiarati

1. Prescrizione EFE 1D (ν ad argomento shiftato) — standard nei toy ma non
   AQUAL completo; f₂b applicato anche nel regime EFE (approssimazione).
2. Orbita radiale (v_tan ~ 30-60 km/s trascurata); niente attrito dinamico
   all'incontro (rilevante solo per il ramo encounter, già sfavorito).
3. e_N costante lungo l'orbita e lungo la storia cosmica.
4. t₀ = 13.8 Gyr fisso; vr = −110 km/s.

## La catena SIC dopo v5

| Pezzo | Stato |
|---|---|
| Selettore p=3/2 (v1) + bordo conf(E³) (v2) | dimostrati, verificati |
| Pavimento EFE (v4) | intatto, rinviato a survey di vuoti |
| **Timing LG (v5)** | **MOND+EFE consistente coi baryoni osservati; spread SIC/ΛCDM-tidale = 20%, sotto le sistematiche attuali ma sopra quelle prospettiche** |
| Costanza a₀(z) | il prossimo canale dati (RAR alto-z) |
| Salto olografico + RG di \|∇φ\|³ | i fronti teorici aperti |

## File

- `src/sic_v5_lg_timing_efe.py`
- `outputs/sic_v5_lg_timing_efe.csv` (21 varianti), `outputs/sic_v5_lg_timing_efe.png`
  (traiettorie all'indietro per i tre termini cosmologici)
