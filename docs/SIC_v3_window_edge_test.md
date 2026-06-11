# SIC v3 — Il test del bordo-finestra: dove morde davvero il termine H²r

Primo contatto della catena SIC con osservabili reali. Tre calcoli
(`src/sic_v3_window_edge_test.py`), tre conclusioni oneste — una negativa,
una nuova e falsificabile, una sorprendentemente grande.

**Convenzione**: il termine di rottura SIC è la repulsione di Newton-Hooke
`a_NH = H_Λ² r` con `H_Λ = H₀√Ω_Λ = 1.808×10⁻¹⁸ s⁻¹` (il valore asintotico
di de Sitter, coerente con la variante SIC-Λ della congettura).

---

## Conclusione 1 (negativa, onesta): il termine SIC è invisibile nelle curve di rotazione

La predizione SIC per il declino esterno: `v²(r) = v_flat² − H_Λ²r²`, cioè

```
Δv/v = ½ (H_Λ r / v_flat)²
```

Ai raggi esterni tipo SPARC (calcolato):

| v_flat | r_out | Δv/v |
|---:|---:|---:|
| 80 km/s | 15 kpc | 5.5×10⁻⁵ |
| 150 km/s | 40 kpc | 1.1×10⁻⁴ |
| 200 km/s | 60 kpc | 1.4×10⁻⁴ |
| 300 km/s | 100 kpc | 1.7×10⁻⁴ |

Il declino EFE rilevato da Chae+ 2020/2021 è ~2-5% — **due ordini di
grandezza sopra**. L'EFE osservato è ambientale (`g_ext ~ 0.003-0.03 a₀`),
mentre l'accelerazione-equivalente del termine SIC ai raggi osservati è
`e_equiv = H_Λ²r/a₀ ≈ 2.5×10⁻⁵` a 30 kpc. Quindi:

> **Il termine SIC non spiega l'EFE di Chae, e l'EFE di Chae non testa il
> termine SIC.** La speranza ingenua di v2 ("confrontare la forma della
> rottura coi dati EFE") muore qui — correttamente.

## Conclusione 2 (nuova, falsificabile): il pavimento cosmologico dell'EFE

Il termine NH agisce come un campo pseudo-esterno irriducibile che raggiunge
il livello del campo interno esattamente al bordo finestra `r_NH = v_flat/H_Λ`.
Tradotto nel linguaggio EFE: **esiste un pavimento sotto cui nessuna galassia
può comportarsi come isolata**, con scaling di massa specifico:

```
e_floor(M_b)  =  H_Λ · v_flat / a₀  =  (H_Λ/a₀) (G M_b a₀)^{1/4}   ∝  M_b^{1/4}
```

Valori calcolati (`outputs/sic_v3_window_edge_map.csv`):

| M_b (M⊙) | v_flat (km/s) | r_NH (Mpc) | **e_floor** |
|---:|---:|---:|---:|
| 10⁸ | 35.5 | 0.64 | 5.4×10⁻⁴ |
| 10⁹ | 63.2 | 1.13 | 9.5×10⁻⁴ |
| 10¹⁰ | 112.3 | 2.01 | 1.7×10⁻³ |
| 5×10¹⁰ | 168.0 | 3.01 | 2.5×10⁻³ |
| 10¹¹ | 199.8 | 3.58 | **3.0×10⁻³** |
| 5×10¹¹ | 298.7 | 5.36 | **4.5×10⁻³** |

**Il punto interessante**: gli ambienti SPARC più isolati hanno
`e_N ≈ 0.003` (valore di letteratura, da verificare su Chae+ 2021). Per le
galassie massicce (`M_b ≳ 10¹¹`), **il pavimento SIC è già al livello degli
ambienti più isolati osservati** — non è una predizione remota.

Test futuro concreto: galassie massicce ultra-isolate. SIC predice che
*nessuna* galassia con `M_b ~ 10¹¹ M⊙` potrà mai esibire fenomenologia da
isolamento migliore di `e_N ≈ 0.003`, per quanto vuoto sia il suo ambiente —
e che il limite scala come `M_b^{1/4}` (i dwarf possono essere "più isolati"
delle giganti). Lo standard MOND ambientale non ha questo pavimento né questo
scaling. Una singola gigante ultra-isolata che violi il pavimento uccide la
variante SIC-Λ.

## Conclusione 3 (grande, inattesa): il timing argument del Gruppo Locale

Il problema a due corpi MW–M31 in deep-MOND (forza a due corpi di Milgrom
1994, come in Zhao-Famaey-Lüghausen-Kroupa 2013), con shooting all'indietro:
da oggi (`r₀ = 0.78 Mpc, v_r = −110 km/s, t₀ = 13.8 Gyr`) fino a `r → 0` al
big bang. Bisezione sulla massa baryonica totale richiesta (ramo di prima
caduta). Tre varianti (`outputs/sic_v3_lg_timing.csv`):

| Variante | M_b richiesta | shift |
|---|---:|---:|
| (a) deep-MOND puro | 4.4×10¹⁰ M⊙ | — |
| (b) **+ H_Λ²r (termine SIC)** | 5.6×10¹⁰ M⊙ | **+27%** |
| (c) + (ä/a)(t)·r (tidale ΛCDM) | 3.8×10¹⁰ M⊙ | −13% |

Tre letture:

1. **Il termine SIC è un effetto al 27%** sulla massa di timing — *due ordini
   di grandezza sopra* il suo effetto sulle curve di rotazione. La ragione:
   la traiettoria MW-M31 passa la maggior parte della sua storia ad apocentro
   `r ~ 2-3 Mpc`, dove `(H_Λr/v)²` non è più piccolo. **Il timing argument è
   il primo osservabile dinamico reale in cui il termine SIC entra a livello
   O(10%).**
2. **Il segno discrimina**: il termine SIC puro-Λ (repulsivo sempre) richiede
   *più* massa; il tidale ΛCDM realistico (attrattivo nell'era della materia)
   ne richiede *meno*. Spread totale (b)-(c): 40 punti percentuali. Un timing
   argument di precisione (orbite locali, Karachentsev, NAM) può in linea di
   principio distinguere quale termine cosmologico entra nella dinamica NH —
   cioè testare SIC-Λ contro il background standard.
3. **Caveat onesti**: (i) ramo di prima caduta — Zhao+2013 trovarono che in
   MOND il sistema MW-M31 ha plausibilmente avuto un incontro ravvicinato
   passato (ramo diverso, masse maggiori); il nostro M_b assoluto (4-6×10¹⁰,
   sotto l'osservato ~1.6×10¹¹) riflette questa nota tensione di ramo, non un
   risultato nuovo; (ii) EFE ambientale del Gruppo Locale (~0.01-0.03 a₀ da
   Virgo/grande struttura) non incluso — al Mpc è comparabile al campo
   interno e va aggiunto in v4; (iii) condizioni iniziali crude (big-bang
   condition classica). **Il numero robusto è lo shift relativo (b)/(a),
   non le masse assolute.**

## La mappa dei tre regimi (figura)

`outputs/sic_v3_window_edge_test.png`: per una galassia MW-like, il campo
interno deep-MOND incrocia la banda ambientale a ~250-2500 kpc (truncation
EFE standard), mentre incrocia il termine SIC a `r_NH ≈ 3 Mpc`. **L'EFE
ambientale scherma il termine SIC quasi ovunque** — il termine SIC emerge
solo (i) nel pavimento `e_floor` per i sistemi più isolati e massicci, e
(ii) nella dinamica di bordo dei gruppi (timing, turnaround), dove è un
effetto O(10-30%).

Nota sulla fisica di turnaround: il raggio statico di forza-zero SIC è
`r_NH = v_flat/H_Λ ∝ M_b^{1/4}` contro il ΛCDM `(3GM/Λc²)^{1/3} ∝ M_tot^{1/3}`
— scaling diversi, ma il confronto statico è debole (il turnaround è
dinamico); il canale giusto è il timing/NAM, come sopra.

## Stato della catena SIC dopo v3

| Pezzo | Stato |
|---|---|
| Teorema di selezione (p=3/2 marginale) | dimostrato + verificato (v1) |
| No-go contrazione simmetrica | dimostrato + verificato (v2-A) |
| Realizzazione di bordo conf(E³) | dimostrato + verificato (v2-B) |
| Salto olografico (perché il bordo governa la dinamica locale) | **aperto** |
| Test RC del termine NH | fatto: invisibile (v3, onesto) |
| **Pavimento cosmologico EFE** `e_floor ∝ M_b^{1/4}` | **nuova predizione falsificabile (v3)** |
| **Timing argument LG: termine SIC = +27%** | **primo osservabile O(10%) (v3)** |
| Costanza di a₀(z) (SIC-Λ) | predizione in attesa (v1, RAR alto-z) |

Prossimi candidati v4 (in ordine di leva): (1) timing con EFE ambientale +
ramo incontro-passato alla Zhao+2013 → confronto pulito (b) vs (c);
(2) e_floor contro il catalogo ambienti di Chae+ 2021 (i valori e_N reali,
galassia per galassia); (3) il calcolo RG di |∇φ|³ (territorio vergine
confermato dal check B).

## File

- `src/sic_v3_window_edge_test.py`
- `outputs/sic_v3_window_edge_map.csv`, `outputs/sic_v3_lg_timing.csv`,
  `outputs/sic_v3_window_edge_test.png`
