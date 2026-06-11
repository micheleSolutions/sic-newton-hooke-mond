# SIC — Sintesi finale del ramo (v1→v7)

**Scale-Invariance Completion**: la congettura che il limite deep-MOND di
Milgrom (a₀→∞, G→0, Ga₀ fisso) sia la contrazione di Inönü-Wigner di de
Sitter a Newton-Hooke (c→∞, τ=1/H fisso), se e solo se a₀ = κ·cH
(κ ≈ 0.1832 empirico). Nono ramo del progetto, aperto dopo otto rami chiusi
come risultati nulli/di vincolo. Questo documento è il punto di arrivo:
cosa è dimostrato, cosa è predetto, cosa è morto, cosa resta aperto.

---

## 1. Cosa è DIMOSTRATO (verificato a macchina o simbolicamente)

### 1.1 Il teorema del selettore (v1)
Per la famiglia cinetica K(Y) = |Y|^p, la legge di forza è a = a₀(a_N/a₀)^γ
con γ = 1/(2p−1). Sotto la contrazione (c→∞, Ga₀ fisso) l'accelerazione
scala come a_p ∝ ε^(2γ−1):

- p = 1 (Newton): muore (ε¹ → 0)
- p > 3/2: diverge
- **p = 3/2 (MOND): esattamente marginale — l'unico esponente che
  sopravvive finito alla contrazione**

Verifica numerica: fit delle pendenze = 2γ−1 esatto a 10⁻¹⁶
(`outputs/sic_v1_contraction_selector.csv`). Il termine |∇φ|³ non è una
scelta fenomenologica: è il punto fisso della contrazione.

### 1.2 Il no-go e la via del bordo (v2)
**Finding A (no-go)**: la contrazione IW di so(4,1) NON trasporta la
simmetria — i boost contratti K̃ᵢ → H²η²∂ᵢ formano un ideale abeliano,
l'algebra risultante non è semisimple. La versione ingenua della congettura
("la contrazione trasporta SO(4,1) sulla dinamica galattica") è **falsa**,
dimostrato con sympy (10 vettori di Killing esatti, bracket verificati).

**Finding B (la via che funziona)**: i vettori di Killing di dS₄ proiettati
sulle slice statiche spannano conf(E³) per ogni β = c²η₀², con isomorfismo
di Lie esatto al bordo η₀ → 0 (la struttura dS/CFT). E il termine deep-MOND
|∇φ|³ è il 3-Laplaciano conforme (p = d), con gruppo di simmetria SO(4,1) —
**lo stesso gruppo astratto delle isometrie di dS₄**, realizzato sul bordo
anziché trasportato dalla contrazione.

Il triangolo SIC: *la contrazione seleziona la dinamica (1.1), il bordo
fornisce la simmetria (1.2), ed entrambi convergono sullo stesso termine
|∇φ|³.*

### 1.3 Il lemma di fluttuazione (v7a)
L₂ = p·g^(2p−2)·[|∇⊥δ|² + (2p−1)(∂_zδ)²] (sympy, verificato). Stabilità
statica per p > 1/2 (la marginalità non si paga con instabilità), e
identità di anisotropia **c∥²/c⊥² = 2p−1 = 1/γ**: lo stesso numero appare
come (i) esponente della legge di forza, (ii) peso di scaling sotto
contrazione, (iii) anisotropia fononica. A p = 3/2: anisotropia
esattamente 2.

### 1.4 Ancoraggi di letteratura (verificati da agenti, full-text)
- Milgrom 0810.4065: scale invariance del deep-MOND, SO(4,1) come gruppo,
  e la frase chiave "in an exact de Sitter cosmos, deep-MOND physics would
  exactly apply to local systems". Gli ingredienti c'erano.
- Gibbons-Patricot hep-th/0308200: la contrazione dS → Newton-Hooke,
  esattamente quella usata qui. **MOND mai menzionato.**
- Nessun paper contiene sia "Newton-Hooke" sia "MOND": **l'identificazione
  centrale è inedita** (due agenti indipendenti, stesso verdetto).

---

## 2. Cosa è PREDETTO e dove stanno i dati

### 2.1 Il pavimento EFE cosmologico (v3-v4) — SCHERMATO
Il termine NH impone un campo esterno efficace minimo
e_floor = H_Λ·v_flat/a₀ ∝ M_b^(1/4), range 2.8×10⁻⁴ – 5.0×10⁻³ sul
catalogo SPARC reale (175 galassie, parser dedicato). Confrontato con la
banda ambientale verificata di Chae+ (e_env ∈ [0.01, 0.1]): **0/135
galassie esposte** — il pavimento è schermato dall'ambiente ovunque nel
campione attuale. Non un kill, un rinvio: il test vive solo in galassie di
vuoto profondo (e_env < qualche 10⁻³), target per survey di vuoti.
(Correzione dichiarata: un placeholder iniziale e_iso = 0.003 dava 29/135
esposte; il valore verificato 0.01 la cancella.)

### 2.2 Il timing del Gruppo Locale (v5, v7b)
Forza EFE-corretta g = g_N·[1 + f₂b·(ν(y+e_N)−1)], f₂b = 0.786, e_N = 10⁻³.

- **La sorpresa fisica (v5)**: col ramo di prima caduta il timing MOND+EFE
  richiede M_b = 1.93×10¹¹ M⊙ — entro ~20% dal baryonico osservato del LG
  (~1.6-1.8×10¹¹ verificato: MW ≈ 0.6-0.7, M31 ≈ 1.1×10¹¹). Il ramo
  incontro-passato è sfavorito (servirebbero 4× i baryoni).
- **Il discriminante cosmologico**: termine SIC (+H_Λ²r) ⟹ +15% sulla
  massa richiesta; termine tidale ΛCDM ((ä/a)r) ⟹ −4%. Spread 20%.
- **Cross-validazione di letteratura** (agente, full-text): nel timing
  Newtoniano standard, includere Λ alza la massa del **+13%** (Partridge+
  2013; Peñarrubia+ 2014). Il nostro +15% nella versione MOND-EFE è
  consistente in segno e grandezza. Nota strutturale importante: **il
  termine Λ del timing standard (Λc²r/3 = Ω_Λ H₀²r) È il termine
  Newton-Hooke** — al livello del timing, SIC-Λ coincide con la pratica
  standard GR+Λ; ciò che discrimina è il termine in era materia (costante
  H_Λ² per SIC vs ä/a < 0 per GR), che vale il ~20% di cui sopra ma è
  parzialmente assorbibile nelle condizioni iniziali. Onestamente: il
  timing valida la *consistenza* SIC, non la *distingue* ancora.
- **v7b (orbita 2D con momento angolare)**: condizione = primo pericentro
  dell'orbita all'indietro a s = t₀ (criterio corretto dopo un bug
  diagnosticato e dichiarato: la versione iniziale convergeva su una
  discontinuità spuria della finestra di integrazione). Risultati
  (`outputs/sic_v7_lg_timing_3d.csv`):

  | v_tan [km/s] | nessun termine | +SIC (H_Λ²r) | tidale ΛCDM | r_peri |
  |---:|---:|---:|---:|---:|
  | 17 (HST) | 1.95×10¹¹ | +14.7% | −3.0% | ~20 kpc |
  | 57 (Gaia DR2) | 2.19×10¹¹ | +13.3% | −0.5% | ~100 kpc |
  | 90 (~eDR3 alto) | 2.58×10¹¹ | +11.8% | +1.5% | ~180 kpc |

  Tre letture: (i) il limite v_tan→17 riproduce il run radiale v5
  (1.95 vs 1.93×10¹¹ ✓ — consistenza interna); (ii) **lo shift SIC è
  robusto al momento angolare**: +12-15% su tutta la banda osservativa
  di v_tan, contro −3/+2% del tidale ΛCDM — il discriminante ~15%
  sopravvive all'orbita 2D; (iii) il momento angolare alza la massa
  richiesta (2.2-2.5×10¹¹ per v_tan Gaia 57-82) portandola un ~25-40%
  sopra il baryonico osservato (~1.8×10¹¹) — ancora dentro le
  sistematiche combinate (baryoni ±20-30%, prescrizione EFE, bias
  cosmico del TA ~0.63 secondo Sawala/Benisty), ma la tendenza va
  monitorata: v_tan grande stressa il timing MOND-EFE.
- Valori orbitali verificati (agente): v_tan = 17±17 (HST 2012, limite 1σ
  34), 57+35/−31 (Gaia DR2), 82±31 (eDR3 Salomon+21); v_rad = −109.3±4.4;
  d = 761±11 kpc (Cefeidi NIR). Lo scan 17-90 km/s copre l'intera banda.

### 2.3 Il test a₀(z) (v6) — IL CANALE DECISIVO
Le due varianti della congettura divergono qui:

- **SIC-Λ** (a₀ ∝ c²√Λ, l'invariante asintotico di dS, favorita dalla
  struttura gruppale v2): a₀(z) = costante.
- **SIC-H** (a₀ ∝ cH(z)): a₀(z) = a₀·E(z) ⟹ shift bTFR +0.063 dex (z=1),
  +0.135 dex (z=2.3), crescenti con z.

Verdetto sui dati verificati (dettaglio in `SIC_v6_a0z_verdict.md`):
**i dataset si contraddicono tra loro.** Übler+17: offset velocità +0.117
dex a z≈0.9 ma trend in z OPPOSTO a SIC-H; Milgrom 2017 esclude a₀ 3-4× a
z~1-2.4 (contro SIC-H a z≳2); Limbach+08 favorisce marginalmente la
costante; MA Ciocan+ 2026 (MUSE-DARK III, forward-model 3D, il dato più
recente e meglio modellato) misura **a₀(z~1) = 2.38±0.10×10⁻¹⁰ = +0.30
dex** — sorprendentemente vicino a SIC-H (+0.26 dex) e a ~11σ da SIC-Λ.

**Il test risolutivo è la forma di a₀(z) tra z=1 e z=2.5**: SIC-H prevede
rapporto 2.1, SIC-Λ 1.0, il fit lineare di Ciocan 1.86. Misurabile con le
precisioni già dimostrate (±0.1×10⁻¹⁰) estendendo il forward-modeling a
z~2. **Per la prima volta nel progetto una predizione è a contatto diretto
con misure pubblicate che possono ucciderla.**

---

## 3. Cosa è MORTO (dichiarato senza ambiguità)

1. **Il trasporto di simmetria per contrazione** (versione ingenua della
   congettura): falso, Finding A. La simmetria arriva dal bordo, non dalla
   contrazione.
2. **Il pavimento EFE come test sul campione SPARC attuale**: schermato
   (0/135). Vivo solo in vuoti profondi.
3. **Il timing v3 in regime deep-MOND puro**: era il regime sbagliato —
   l'orbita LG è EFE-troncata oltre ~0.4 Mpc; v5 lo corregge.
4. **(Se Ciocan+26 regge)** SIC-Λ è esclusa a ~11σ a z~1.
   **(Se Milgrom 2017 + trend Übler reggono)** SIC-H è esclusa a z ≳ 2.
   Almeno una delle due varianti morirà con i prossimi dati high-z — è la
   situazione epistemicamente migliore mai raggiunta dal progetto.

---

## 4. Cosa resta APERTO (i fronti teorici)

1. **Il salto olografico**: Finding B dà l'isomorfismo conf(E³) ≅ so(4,1)
   al bordo, ma manca il meccanismo dinamico che trasferisce la simmetria
   del bordo alla dinamica di bulk a basse accelerazioni (perché proprio
   il 3-Laplaciano conforme governa il regime a < a₀?). È il salto
   dS/CFT → galassie: suggestivo, non derivato.
2. **Il prefattore κ ≈ 0.18**: a₀ = κcH con κ = 1/(2π)·1.15. Il famoso
   "a₀ ≈ cH₀/2π" resta numerologia finché κ non esce da un calcolo.
3. **L'RG di |∇φ|³**: la marginalità (1.1) è classica; la domanda quantum
   (il termine è marginale anche sotto RG? attrattore IR?) è aperta — la
   stabilità (1.3) è il primo passo, non l'ultimo.
4. **La prescrizione EFE completa**: tutti i risultati v4-v7 usano la
   prescrizione 1D ν(y+e_N); il solver AQUAL/QUMOND 3D cambierebbe i
   numeri al livello ~10-20% (non le conclusioni strutturali).

---

## 5. Giudizio onesto: teoria o programma di ricerca?

**Programma di ricerca con un teorema dentro.** La catena
contrazione→selettore→bordo→anisotropia è matematica verificata e (per
quanto accertabile con due agenti di letteratura) inedita nella sua
identificazione centrale. Ma: il meccanismo dinamico del bordo manca, κ
non è derivato, e la fenomenologia (timing, pavimento EFE) per ora
*coincide* con MOND+ambiente senza distinguersene. Il valore falsificabile
netto è concentrato nel test a₀(z) — dove le due varianti SIC sono
entrambe sotto tiro di dati pubblicati e in conflitto tra loro.

Criteri di kill totale del ramo, dichiarati ora:
- a₀(z) misurato costante con precisione ±0.05 dex fino a z=2.5 **e**
  nessuna galassia di vuoto con e_env < 10⁻³ che mostri il pavimento ⟹
  SIC-H morta e SIC-Λ indistinguibile da MOND statico: il ramo resta
  matematica senza fisica nuova.
- Una derivazione di γ = 1/2 (p = 3/2) da un principio NON di scala
  pubblicata da altri renderebbe il selettore ridondante.

## 6. Mappa dei file

| Pezzo | Codice | Output | Doc |
|---|---|---|---|
| v1 selettore | `src/sic_v1_contraction_selector.py` | `outputs/sic_v1_*` | `docs/SIC_v1_contraction_conjecture.md`, `SIC_v1_literature_check.md` |
| v2 Killing/bordo | `src/sic_v2_killing_brackets.py` | `outputs/sic_v2_bracket_verification.md` | `docs/SIC_v2_generator_map.md` |
| v3 finestra/bordo | `src/sic_v3_window_edge_test.py` | `outputs/sic_v3_*` | `docs/SIC_v3_window_edge_test.md` |
| v4 pavimento EFE | `src/sic_v4_efloor_sparc.py` | `outputs/sic_v4_*` | `docs/SIC_v4_efloor_vs_data.md` |
| v5 timing EFE | `src/sic_v5_lg_timing_efe.py` | `outputs/sic_v5_*` | `docs/SIC_v5_lg_timing_efe.md` |
| v6 a₀(z) | `src/sic_v6_a0z_test.py` | `outputs/sic_v6_*` | `docs/SIC_v6_a0z_verdict.md` |
| v7a lemma | `src/sic_v7_fluctuation_lemma.py` | `outputs/sic_v7_fluctuation_lemma.md` | `docs/SIC_v7_fluctuation_lemma.md` |
| v7b timing 2D | `src/sic_v7_lg_timing_3d.py` | `outputs/sic_v7_lg_timing_3d.csv` | (questo doc, §2.2) |
