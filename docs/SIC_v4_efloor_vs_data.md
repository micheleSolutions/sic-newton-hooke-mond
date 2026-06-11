# SIC v4 — Il pavimento cosmologico dell'EFE contro i dati reali (SPARC + Chae+ verificati)

Confronto della predizione SIC `e_floor = H_Λ·V_flat/a₀ ∝ M_b^{1/4}` con:
(i) il catalogo **SPARC** reale (Lelli, McGaugh, Schombert 2016, AJ 152, 157;
scaricato da astroweb.case.edu/SPARC/, 175 galassie, 135 con V_flat), e
(ii) i valori ambientali e di fit **verificati sul full text** di Chae+ 2020
(ApJ 904, 51) e Chae+ 2021 (ApJ 921, 104).

**Avviso di storia interna**: la prima stesura di questo documento usava un
placeholder `e_iso ≈ 0.003` che dava "29/135 galassie floor-exposed". La
verifica di letteratura ha mostrato che il placeholder era **sbagliato di un
fattore ~3**. Questo documento riporta i numeri corretti e la conclusione
corretta — che è diversa e meno comoda.

## I numeri verificati (Chae+ 2020 §2.4, Chae+ 2021)

| Quantità | Valore verificato |
|---|---|
| Banda ambientale SPARC `e_env = g_ext/a₀` | **0.01 – 0.1**, media **0.033** |
| Galassie golden più isolate (NGC 1090, NGC 6674) | `e_env ≈ 0.01` |
| Fit subsample sottodenso (Chae+ 21) | `ẽ = 0.016 (+0.015/−0.027)` — consistente con zero |
| Fit NGC 1090 (la più isolata golden) | `e = −0.085 ± 0.017` — **negativo**, dagli autori stessi flaggato "unphysical" |
| Rilevazione EFE | >4σ statistica; 8-11σ nelle golden ad alto campo |
| Tabella machine-readable | Appendix B di Chae+ 2021 (IOP/arXiv source); **nessun catalogo VizieR** |

Critiche pubblicate rilevanti: Paranjape-Sheth 2022 (ΛCDM produce correlazioni
EFE-simili), Freundlich+ 2022 (UDG di Coma seguono la predizione *isolata*
nonostante campi esterni forti — tensione con l'EFE), Sargent+ 2025
(correlazioni morfologia-ambiente possono mimare il segnale). **Il campo EFE è
più contestato di quanto i paper 2020-21 suggeriscano.**

## Risultato sul catalogo SPARC con i numeri corretti

- `e_floor` spazia da **2.8×10⁻⁴** (dwarf) a **5.0×10⁻³** (UGC 2487, V_flat = 332 km/s).
- Ambiente più isolato verificato: `e_env ≈ 0.01`.
- **Galassie floor-exposed: 0/135.** Il pavimento SIC è **schermato dall'EFE
  ambientale in tutto il catalogo SPARC**, con un gap minimo di un fattore
  **2.0** anche per la galassia più massiccia.
- Per esporre il pavimento servirebbe `V_flat ≈ 664 km/s` a `e_env = 0.01` —
  nessun disco esiste a quella velocità. (I cluster, σ ~ 1000 km/s,
  supererebbero la soglia — ma sono il settore notoriamente problematico di
  MOND, quindi non un test pulito.)
- Cross-check BTFR: mediana `e_floor(V_flat)/e_floor(M_b) = 1.06` (scatter
  0.19) — consistenza interna delle due definizioni ✓ (questo sopravvive).

## La doppia barriera di testabilità

1. **Schermatura ambientale**: `e_env ≥ 0.01 > e_floor ≤ 0.005` ovunque in
   SPARC. Servono giganti in **vuoti profondi** (`e_env < 0.005`) — oltre il
   campione SPARC attuale.
2. **Precisione dei fit**: gli errori sui fit di `e` sono σ ~ 0.01-0.03
   (subsample) — il segnale-pavimento (≤ 0.005) è **dentro la barra
   d'errore** del benchmark sottodenso `ẽ = 0.016 (+0.015/−0.027)`. Serve
   `σ_e ≲ 0.002` per-galassia: 5-10× meglio dei fit attuali.

> **Conclusione onesta v4**: il pavimento cosmologico resta una predizione
> falsificabile *in linea di principio* — nessun dato attuale lo viola né lo
> conferma — ma **non è testabile con SPARC + Chae+**: schermato dagli
> ambienti e sepolto dagli errori di fit. Il test richiede survey future di
> giganti in vuoti profondi con curve HI di qualità (WALLABY/SKA-era).

## Il caso NGC 1090 (nota, non risultato)

Il fit pubblicato `e = −0.085 ± 0.017` della golden più isolata è
nominalmente ~5σ **sotto** il suo pavimento (`e_floor ≈ 2.5×10⁻³`) — ma un
`e` negativo viola qualunque EFE non-negativo (anche MOND ambientale
standard con `e_env = 0.01`), e gli autori stessi lo flaggano come
unphysical/sistematico (distanza/inclinazione). Non è evidenza contro SIC più
di quanto sia evidenza contro MOND: è la misura della **soglia di
sistematiche** (|Δe| ~ 0.01-0.09) che oggi domina questo tipo di test.

## Dove va il programma SIC dopo questo risultato

Dei tre canali osservativi v3:

| Canale | Stato dopo v4 |
|---|---|
| Declino RC dal termine NH | invisibile (10⁻⁴) — chiuso (v3) |
| **Pavimento EFE** | predizione intatta, **non testabile con dati attuali** — rinviato a survey di vuoti |
| **Timing argument LG** (+27%) | **il canale vivo** — prossimo passo naturale |
| Costanza a₀(z) (SIC-Λ) | in attesa (RAR alto-z) |

Il v5 naturale è il timing argument fatto bene: ramo incontro-passato alla
Zhao+ 2013, EFE ambientale del Gruppo Locale incluso, confronto pulito
SIC-Λ (`+H_Λ²r`) vs tidale ΛCDM (`(ä/a)r`) — dove v3 ha mostrato uno spread
del 40% sulla massa richiesta, ben sopra le sistematiche di quel problema.

## File

- `src/sic_v4_efloor_sparc.py` — parser MRT + analisi (parametri verificati).
- `data/sparc/SPARC_Lelli2016c.mrt` — catalogo originale.
- `outputs/sic_v4_efloor_sparc.csv` (135 righe), `outputs/sic_v4_efloor_sparc.png`.
- Fonti verificate: arXiv:2009.11525 (ApJ 904, 51); arXiv:2109.04745
  (ApJ 921, 104); critiche: arXiv:2207.11069 (Freundlich+), Paranjape-Sheth
  2022, arXiv:2511.03839 (Sargent+ — recente, da pesare con cautela).
