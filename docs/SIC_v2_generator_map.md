# SIC v2 — Il calcolo dei generatori: come SO(4,1) arriva davvero al deep-MOND

Esecuzione del passo v2 ("costruire la mappa tra i 10 generatori di
so(4,1)-isometrie e i 10 generatori conformi della teoria |∇φ|³"). Il calcolo è
completo, verificato simbolicamente in `src/sic_v2_killing_brackets.py`
(report macchina: `outputs/sic_v2_bracket_verification.md`), e produce **una
correzione importante alla formulazione v1** più la versione rigorosa della
congettura.

**Risultato in una riga**: la simmetria conforme del deep-MOND **non** è la
contrazione delle isometrie di de Sitter (la contrazione è un no-go algebrico
secco) — è la loro **realizzazione di bordo** (dS/CFT); la contrazione fa un
lavoro diverso e complementare: **seleziona la dinamica** (il settore marginale
p = 3/2). I due meccanismi insieme formano la versione corretta della
congettura SIC.

---

## 1. Setup: i vettori di Killing di dS₄ in slicing piatto

Coordinate conformi-planari, `ds² = a(η)²(−c²dη² + dx²)`, `a = −1/(Hη)`,
`η ∈ (−∞, 0)` (patch in espansione; `η → 0⁻` è il futuro asintotico,
`t → +∞`).

I 10 vettori di Killing (verificati: equazione di Killing soddisfatta
esattamente; i controlli `∂_η` puro e il boost η–x **non** sono Killing, come
deve essere):

```
P_i  =  ∂_i                                        (3 traslazioni spaziali)
J_ij =  x_i ∂_j − x_j ∂_i                           (3 rotazioni)
D    =  η ∂_η + x·∂                                 (1 "dilatazione" di (η,x))
K_i  =  2x_i (η ∂_η + x·∂) − (|x|² − c²η²) ∂_i      (3 conformi-speciali spaziali)
```

In tempo cosmico (`η = −e^{−Ht}/H`, quindi `η∂_η = −(1/H)∂_t`):

```
D    =  −(1/H) ∂_t  +  x·∂          (traslazione temporale + riscalamento: l'isometria dS)
K_i  =  −(2x_i/H) ∂_t + 2x_i(x·∂) − |x|²∂_i  +  c²η(t)² ∂_i
```

Il termine `c²η(t)² = (c²/H²)e^{−2Ht}` è il protagonista di tutto ciò che
segue.

Parentesi chiave (verificate): `[D, P_i] = −P_i`, `[D, K_i] = +K_i`,
`[P_i, K_i] = 2D` — la struttura graduata standard di so(4,1).

## 2. Finding A — Il no-go: la contrazione NON trasporta la simmetria

Contrazione di Inönü-Wigner `c → ∞` (H fisso). Il generatore `K_i` diverge come
`c²`; la procedura standard impone il riscalamento `K̃_i = (H²/c²) K_i`. Limite
(verificato simbolicamente):

```
K̃_i  →  H²η² ∂_i  =  e^{−2Ht} ∂_i        (traslazione spaziale dipendente dal tempo)
```

L'algebra contratta `{P, J, D, K̃}` ha (verificato):

```
[K̃_i, K̃_j] = 0 ,     [P_j, K̃_i] = 0 ,     [D, K̃_i] = +K̃_i
```

⟹ **i K̃_i generano un ideale abeliano**. Un'algebra di Lie con un ideale
abeliano non banale **non è semisemplice**, quindi **non è isomorfa a
so(4,1)** (che è semplice). Questo è il comportamento atteso di ogni
contrazione non banale — la contrazione *degrada* l'algebra (qui: verso il
settore Newton-Hooke/parabolico), non può restituirla.

> **Conseguenza onesta**: la frase del doc v1 §3b — *"la contrazione non
> distrugge SO(4,1): lo trasporta da una realizzazione all'altra"* — è
> **sbagliata come enunciato algebrico**. La simmetria conforme del deep-MOND
> (SO(4,1) semplice) non può emergere come contrazione delle isometrie dS.
> Corretta in v1 con puntatore a questo documento.

## 3. Finding B — La mappa corretta: realizzazione di bordo

Proietta i vettori di Killing su configurazioni **statiche** (l'arena
dell'equazione deep-MOND di Milgrom: `∂_t φ = 0`), a slice fissata `η = η₀`,
tenendo le sole componenti spaziali. Risultato (verificato):

```
π(P_i)  =  p_i                       (traslazioni di E³)
π(J_ij) =  j_ij                      (rotazioni)
π(D)    =  d  =  x·∂                 (dilatazione spaziale PURA: la parte temporale
                                      annichila i campi statici)
π(K_i)  =  k_i + β p_i ,             k_i = 2x_i(x·∂) − |x|²∂_i ,   β = c²η₀²
```

dove `{p, j, d, k}` è il gruppo conforme di E³ ≅ SO(4,1) — la simmetria che
Milgrom (0810.4065) dimostrò per l'equazione deep-MOND statica
(`L ∝ |∇φ|³` è il p-Laplaciano conforme, `p = d = 3`).

Tre fatti, in ordine di finezza:

1. **Lo span è esatto per ogni β**: `span{p, j, d, k + βp} = span{p, j, d, k}
   = conf(E³)`, perché il termine divergente `β p_i` giace interamente nelle
   traslazioni, già presenti nel set. Il gruppo generato è il gruppo conforme
   completo, a qualunque slice.

2. **La mappa non è un omomorfismo a slice finita**: il mismatch calcolato è

   ```
   [π(D), π(K_i)] − π([D, K_i])  =  −2β p_i
   ```

   — di nuovo puramente traslazionale, ma non nullo. La proiezione a slice
   fissa è un isomorfismo *lineare*, non di algebre di Lie.

3. **Al bordo è un isomorfismo esatto**: `η₀ → 0⁻` ⟹ `β = c²η₀² → 0` ⟹ il
   mismatch svanisce e `π` diventa l'isomorfismo standard
   `{P,J,D,K} → {p,j,d,k}`. Questo è esattamente l'enunciato cinematico
   **dS/CFT**: SO(4,1) agisce sul bordo conforme futuro E³ di dS₄ come gruppo
   conforme euclideo 3d.

**Lettura fisica del parametro β**: a tempo cosmico finito,
`β = (c/H)²e^{−2Ht}` = (raggio comovente dell'orizzonte)². La "contaminazione
traslazionale" del generatore conforme-speciale su scala galattica r è
`β/r² = (r_orizzonte/r)²` — enorme. La realizzazione conforme pulita vive al
bordo; a scale sub-orizzonte ne sopravvive lo *span* (fatto 1), che è ciò che
serve perché il gruppo di simmetria dell'equazione statica sia l'intero
conf(E³).

## 4. La sintesi corretta: due mappe, un triangolo

```
                    isometrie di dS₄  =  so(4,1)
                       /                     \
        (contrazione IW,                 (realizzazione di bordo,
         c→∞, G∝1/c, H fisso)              η₀ → 0, dS/CFT)
                     /                         \
        SELEZIONE DINAMICA:              SIMMETRIA:
        unico settore marginale          conf(E³) ≅ SO(4,1)
        p = 3/2  (Teorema v1)            (Milgrom 0810.4065)
                     \                         /
                      \                       /
                  L ∝ |∇φ|³ : l'UNICA teoria scalare
                  conformemente invariante in 3d (p = d)
```

I due rami sono indipendenti e **convergono sullo stesso oggetto**:

- la contrazione (ramo dinamico) uccide Newton e ogni `p ≠ 3/2`, lasciando
  `|∇φ|³` come unico settore con limite finito;
- la realizzazione di bordo (ramo simmetrico) dice che il gruppo di de Sitter,
  visto da configurazioni statiche al bordo, è il gruppo conforme di E³ — e
  `|∇φ|³` è *l'unica* dinamica scalare che ha quella simmetria piena (unicità
  del p-Laplaciano conforme).

**Congettura SIC v2 (forma corretta e dimostrata nei suoi due lati):**

> Il settore gravitazionale che sopravvive al limite non-relativistico di
> de Sitter (contrazione NH con `a₀ ∝ cH`) è l'unico marginale, `p = 3/2`
> [Teorema v1, verificato]. Quel settore è esattamente la teoria che realizza,
> come simmetria interna della dinamica statica, il gruppo di de Sitter nella
> sua azione di bordo [Finding B, verificato]. Il deep-MOND non *eredita* la
> simmetria di dS per contrazione [impossibile: Finding A] — è la dinamica
> **selezionata dalla compatibilità** tra il limite non-relativistico e la
> struttura conforme di bordo di dS.

## 5. Cosa resta aperto (il salto olografico)

Il pezzo non dimostrato — ed è IL problema, da non nascondere:

**Perché la dinamica sub-orizzonte quasi-statica delle galassie dovrebbe
essere governata dalla realizzazione di bordo?** Il calcolo mostra che la
struttura c'è (lo span a ogni slice, l'isomorfismo al bordo); non mostra che
la fisica locale la *usi*. Questo è un salto di tipo olografico (dS/CFT
applicato alla dinamica interna, non alle correlazioni cosmologiche), ed è
qui che la congettura può ancora morire o diventare una teoria.

Tre vie d'attacco per v3, in ordine di concretezza:

1. **Quantificare la rottura**: il termine NH `H²x` rompe la simmetria fuori
   dalla finestra `[r_t, v_flat/H]` (v1). La fenomenologia EFE (Chae+
   2020/2021, rilevata a ~3σ in SPARC) vive esattamente al bordo della
   finestra: confrontare la *forma* della rottura predetta (`H²r/a`) con i
   dati EFE è il primo test quantitativo della catena SIC. Calcolabile col
   toolkit già nel repo.
2. **Il calcolo RG mai fatto** (check B: territorio vergine): beta function
   dell'operatore `|∇φ|³` in 3d attorno al punto conforme — se il punto fisso
   è IR-attrattivo, il "salto olografico" si ammorbidisce in "flusso verso il
   punto fisso conforme nella finestra".
3. **Il genitore relativistico** (K4): verificare che AQUAL relativistico /
   AeST con ramo profondo `Y^{3/2}` sia contrazione-covariante — cioè che il
   diagramma (teoria relativistica → campo debole → contrazione) commuti.

## File

- `src/sic_v2_killing_brackets.py` — verifica simbolica completa (sympy):
  Killing, chiusura, Finding A, Finding B.
- `outputs/sic_v2_bracket_verification.md` — report macchina.
- Corregge: `docs/SIC_v1_contraction_conjecture.md` §3b.
- Eredita: Teorema di selezione v1 (`sic_v1_contraction_selector.py`),
  Milgrom 0810.4065 (conf(E³)), Gibbons-Patricot hep-th/0308200 (contrazione).
