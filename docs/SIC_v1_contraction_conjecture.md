# SIC v1 — La congettura di contrazione: deep-MOND come limite di Newton-Hooke di de Sitter

**Ramo nuovo: SIC (Scale-Invariance Completion).** Origine: il target di ricerca #2
del verdetto IRG v3 — *"mostrare se l'invarianza di scala di Milgrom 2009 possa
essere derivata dalla simmetria di de Sitter"* — mai eseguito (v4 chiuse solo il
target entropico). Questo documento lo esegue al livello di setup formale e
ottiene un risultato più forte del previsto: **un criterio di selezione
dell'esponente 3/2 indipendente sia dall'entropia sia dall'assunzione a priori
di μ(x)=x.**

---

## 1. La congettura (forma precisa)

> **Congettura SIC.** Il limite deep-MOND di Milgrom
> (`a₀ → ∞, G → 0, A₀ ≡ G·a₀ fissato`; arXiv:0810.4065) coincide con la
> contrazione di Inönü-Wigner del gruppo di de Sitter SO(4,1) al gruppo di
> **Newton-Hooke** (`c → ∞, τ = 1/H fissato`), **se e solo se** `a₀ = κ·c·H`
> con `κ` costante adimensionale (empiricamente κ ≈ 0.18).
>
> Sotto questa identificazione: `a₀ ∝ c → ∞` automaticamente, e
> `G·a₀ fissato ⟺ G ∝ 1/c → 0`.

La coincidenza empirica `a₀ ≈ cH₀/6` smette di essere numerologia e diventa
l'affermazione strutturale: *il regime deep-MOND è il limite non-relativistico
della gravità in de Sitter*.

## 2. Background gruppale minimo

**Classificazione di Bacry–Lévy-Leblond (1968).** Il limite non-relativistico
(`c → ∞`) del gruppo di Poincaré è Galilei. Il limite non-relativistico di
**de Sitter** (tenendo fisso `τ = R_dS/c = 1/H`) **non è Galilei: è
Newton-Hooke** NH₋, la cui algebra differisce da Galilei per il commutatore

```
[H, P_i] = (1/τ²) K_i        (zero in Galilei)
```

(convenzioni di segno variano in letteratura). La particella libera in NH₋
obbedisce a

```
ẍ = H² x        (repulsione cosmologica intrinseca)
```

e la contrazione di GR+Λ dà la gravità di Newton-Hooke:

```
ẍ = −GM/r² r̂  +  H² x .
```

**Punto chiave**: in NH la velocità della luce **non esiste più** come invariante
(è stata contratta via); l'invariante superstite è il tempo `τ = 1/H`. Quindi la
domanda v1 del progetto — *"perché c appare nella dinamica galattica
non-relativistica?"* — è mal posta nella forma ingenua: nella cinematica
contratta, `c` non può apparire da solo. Può sopravvivere **solo dentro
combinazioni che restano finite nella contrazione**. Vedi §4.

## 3. Il teorema di selezione (risultato nuovo di questo turno)

Per un cinetico a singolo scalare `K(Y) = |Y|^p` (`Y = |∇φ|²/a₀²`), la legge di
forza nel regime profondo (verificata a precisione macchina nel toy v2 del
progetto) è:

```
a_p(r) = a₀ · (a_N/a₀)^γ ,      γ = 1/(2p − 1) .
```

Inserisci le scalature della contrazione, con parametro `ε = 1/c → 0`:
`a₀ ∝ 1/ε`, `G ∝ ε` ⟹ `a_N ∝ ε`, `a_N/a₀ ∝ ε²`:

```
a_p  ∝  ε^(2γ − 1)
```

| p | γ | esponente in ε | destino nella contrazione |
|---|---|---|---|
| 1 (Newton) | 1 | +1 | **muore** (→ 0) |
| 1.25 | 2/3 | +1/3 | muore |
| **3/2** | **1/2** | **0** | **MARGINALE — sopravvive finito** |
| 1.75 | 2/5 | −1/5 | **diverge** (limite mal definito) |
| 2 | 1/3 | −1/3 | diverge |

Verificato numericamente a precisione macchina:
`outputs/sic_v1_contraction_selector.csv`, slope fit = slope teorico a 10⁻¹⁵.

> **Teorema di selezione (enunciato).** Nella famiglia `K(Y) = |Y|^p`,
> `p = 3/2` è l'**unico** esponente per cui la dinamica gravitazionale ha un
> limite di Newton-Hooke ben definito e non banale sotto `a₀ ∝ cH`,
> `G ∝ 1/c`. Per `p < 3/2` il settore muore; per `p > 3/2` il limite non
> esiste. In linguaggio RG: **il cinetico deep-MOND è l'operatore marginale
> della contrazione di Newton-Hooke**; Newton è irrilevante.

Per un `K(Y)` generale: nella contrazione `Y = |∇φ|²/a₀² → 0` (perché
`|∇φ| = a` resta finito e `a₀ → ∞`), quindi la contrazione sonda
l'asintotica `Y → 0` di `K` e **l'esistenza del limite richiede
`K(Y) ~ Y^{3/2}` su quel ramo**.

**Conseguenza per AeST**: la condizione che Skordis-Złośnik impongono a mano —
*"emergence of MOND is ensured **if** J → (...)·Y^{3/2} as ∇φ → 0"* — diventa
un **requisito di esistenza del limite**: una teoria relativistica possiede una
contrazione NH finita e non banale con `a₀ ∝ cH` *se e solo se* il suo cinetico
scalare ha il ramo profondo 3/2. La condizione fenomenologica di AeST acquista
un significato cinematico di principio.

**Onestà sul contenuto del teorema**: la scalatura `G ∝ 1/c` non è derivata
indipendentemente — è *la definizione* del limite di Milgrom una volta posta
`a₀ ∝ cH` (è l'unica scalatura di G che tiene fisso `G·a₀`). Il contenuto nuovo
non è la selezione in sé (equivalente al teorema di scala di Milgrom per altra
via), ma: (i) l'identificazione del limite di Milgrom con una **contrazione
cinematica standard** della relatività in de Sitter; (ii) lo status
**strutturale** (non coincidentale) di `a₀ ∝ cH` che ne segue; (iii) la
riformulazione della condizione AeST come esistenza del limite.

## 3b. Il fatto gruppale che chiude il cerchio: SO(4,1) ↔ SO(4,1)

*(Aggiunto dopo il primo check di letteratura.)* C'è un fatto matematico noto
che rende la congettura molto più stringente di una semplice analogia:

- Il Lagrangiano deep-MOND `L ∝ |∇φ|³` in **3 dimensioni spaziali** è il
  caso `p = d` del p-Laplaciano — che è **conformemente invariante** (fatto
  matematico standard: il d-Laplaciano è l'operatore conformemente invariante
  in d dimensioni). Il suo gruppo di simmetria è il gruppo conforme di E³:
  **SO(4,1)**. Milgrom lo notò esplicitamente (arXiv:0810.4065) e *speculò*
  che il deep-MOND potesse essere il limite classico di una QFT conforme —
  speculazione mai seguita da un calcolo.
- Il gruppo di isometrie di **de Sitter dS₄** è... **SO(4,1)**. Lo stesso
  gruppo astratto.

**[CORRETTO IN v2 — vedi `SIC_v2_generator_map.md`.]** La formulazione
originale di questa sezione diceva che "la contrazione trasporta SO(4,1) da
una realizzazione all'altra". Il calcolo v2 (verificato simbolicamente in
`src/sic_v2_killing_brackets.py`) mostra che questo è **impossibile come
enunciato algebrico**: la contrazione di Inönü-Wigner produce un'algebra con
ideale abeliano (i K̃ᵢ contratti), quindi non-semisemplice, quindi mai ≅
so(4,1). La versione corretta, dimostrata in v2:

> La simmetria conforme SO(4,1) del deep-MOND è la **realizzazione di bordo**
> (dS/CFT) delle isometrie di dS — proiettate su configurazioni statiche, i
> vettori di Killing spannano esattamente conf(E³) a ogni slice, con
> isomorfismo esatto al bordo η→0. La **contrazione** fa il lavoro
> complementare: **seleziona la dinamica** (l'unico settore marginale
> p = 3/2 = l'unica teoria scalare conformemente invariante in 3d).
> Due mappe distinte dalla stessa sorgente, convergenti su `|∇φ|³`.

## 4. La risoluzione del puzzle dimensionale

`A₀ = G·a₀` ha dimensioni `m⁴ kg⁻¹ s⁻⁴` = **velocità⁴ / massa**. Sotto la
dilatazione di Milgrom `(t,x) → (λt, λx)` le velocità sono invarianti, quindi
**`A₀` è l'accoppiamento dilatazione-invariante** — l'unico che la contrazione
lascia finito. La BTFR è la sua manifestazione diretta:

```
v_flat⁴ = G·M·a₀ = A₀·M      (velocità⁴ = invariante × massa)
```

Risposta al puzzle v1 (*"perché c nelle galassie?"*): **c non appare mai da
solo**. Appare soltanto dentro l'invariante di contrazione
`A₀ = κ·G·c·H`, cioè dentro `v_flat = (A₀ M)^{1/4}`. La dinamica galattica
non vede né `c` né `H` separatamente — vede solo la velocità invariante.

## 5. La finestra di invarianza approssimata

La cinematica contratta contiene il termine cosmologico NH `H²x`, che **rompe**
la dilatazione di Milgrom (`ẍ → ẍ/λ` ma `H²x → λH²x`). L'invarianza di scala è
quindi una **simmetria asintotica approssimata**, valida nella finestra dove sia
il termine newtoniano sia quello cosmologico sono trascurabili:

```
r_t = √(GM/a₀)   <   r   <   r_cosmo = (GMa₀)^{1/4}/H = v_flat/H
```

Il bordo superiore ha lettura fisica pulita: la finestra si chiude dove la
velocità di rotazione eguaglia il flusso di Hubble `H·r` — cioè dove l'ambiente
cosmologico (e l'External Field Effect della fenomenologia MOND) prende il
sopravvento.

Da `outputs/sic_v1_scale_window.csv`:

| M_b (M⊙) | r_t (kpc) | r_cosmo (Mpc) | decadi di finestra | v_flat (km/s) |
|---:|---:|---:|---:|---:|
| 10⁸ | 0.34 | 0.53 | **3.19** | 35.5 |
| 10⁹ | 1.08 | 0.94 | 2.94 | 63.2 |
| 10¹⁰ | 3.41 | 1.67 | 2.69 | 112.3 |
| 5×10¹⁰ | 7.62 | 2.49 | 2.51 | 168.0 |
| 10¹¹ | 10.78 | 2.96 | 2.44 | 199.8 |
| 5×10¹¹ | 24.10 | 4.43 | 2.26 | 298.7 |

2.3–3.2 decadi di invarianza approssimata per galassia — ampia, e più ampia per
i dwarf (∝ M^{−1/4}), coerente col fatto che i dwarf sono i sistemi più
"MONDiani".

## 6. Predizione falsificabile: a₀(z)

L'identificazione ha due varianti con predizioni diverse:

- **SIC-Λ**: `a₀ ∝ c²√(Λ/3)` — agganciata all'invariante asintotico di dS.
  ⟹ **a₀ costante** in z (a tutte le epoche tarde).
- **SIC-H**: `a₀ ∝ c·H(z)` — agganciata all'orizzonte di Hubble istantaneo.
  ⟹ **a₀ crescente col redshift** (a₀(z=1) ≈ 1.8×a₀(0) per ΛCDM-like H(z)).

La RAR / le curve di rotazione ad alto z (KMOS, ALMA, JWST) discriminano:
SIC-H predice una RAR spostata ad alto z, SIC-Λ no. La contrazione gruppale
"pura" (che usa l'invariante di spacetime, non l'orizzonte istantaneo)
favorisce **SIC-Λ** — il che è anche la variante più falsificabile, perché
qualunque evoluzione misurata di a₀ la uccide. *(Nota: esiste letteratura
sulla RAR ad alto z con claim contrastanti — da verificare nel check di
letteratura prima di pesare questa predizione.)*

## 7. Cosa questo NON fa (onestà da referee ostile)

1. **Non deriva il prefattore κ** (1/6 di Verlinde, 1/2π, 0.183 empirico):
   la cinematica fissa la combinazione, non il numero puro.
2. **Non costruisce la teoria relativistica madre**: la contrazione è un
   *selettore* (uccide Newton, tiene il 3/2), non un generatore. GR pura in dS
   contrae a Newton-Hooke + Newton, senza settore MOND: serve comunque un grado
   di libertà aggiuntivo (lo scalare AQUAL/AeST). Il guadagno è che la *forma*
   del suo cinetico profondo è ora forzata dall'esistenza del limite, non
   imposta.
3. **Non tocca i gate osservativi**: CMB (dust-mimic necessario), cluster
   (gap m²/f_G), restano esattamente dove erano.
4. **Il termine `H²x`** rompe la dilatazione fuori finestra — la simmetria è
   asintotica/approssimata, mai esatta. (Questo è un *pregio* fenomenologico:
   prevede dove MOND deve degradare — bordo EFE — ma va quantificato contro i
   dati EFE di Chae+.)

## 8. Condizioni di kill

- **K1 (priorità)**: **SUPERATA** *(check completato, vedi
  `SIC_v1_literature_check.md`)*. L'identificazione contrazione⟺limite-di-
  Milgrom, il selettore di marginalità e la dissoluzione del puzzle-c non
  risultano pubblicati. Gli ingredienti hanno anchor citabili: Milgrom
  0810.4065 (SO(4,1) conforme, *"in an exact de Sitter cosmos, deep-MOND
  physics would exactly apply to local systems"*), Gibbons-Patricot
  hep-th/0308200 (la contrazione esatta c→∞, c²Λ fisso — MOND mai
  menzionato). Concorrenza adiacente: Singh arXiv:2601.04290 (scala da vuoto
  dS, niente contrazione né marginalità).
- **K2 (algebra)**: se la dilatazione di Milgrom non è ottenibile nemmeno come
  simmetria asintotica dell'algebra contratta (calcolo da fare in v2 a livello
  di generatori, non solo di EOM), la parte simmetrica della congettura cade —
  resta il teorema di selezione, che è indipendente.
- **K3 (osservativo)**: misura robusta di evoluzione di a₀(z) incompatibile con
  entrambe le varianti.
- **K4 (consistenza)**: se la contrazione non commuta col limite di campo
  debole nella teoria madre (da verificare su AQUAL relativistico in v2).

## 9. Prossimi passi (v2)

1. Incorporare l'esito del check di letteratura (K1).
2. Il calcolo algebrico: generatori espliciti di so(4,1) in flat slicing,
   contrazione, e costruzione del generatore di dilatazione emergente nella
   finestra — il punto dove la congettura può fallire in modo pulito (K2).
3. Check di contrazione-covarianza di AQUAL relativistico / AeST (K4).
4. Quantificare la rottura `H²r` contro i dati EFE (Chae+ 2020/2021).

## File associati

- `src/sic_v1_contraction_selector.py` — esibizione numerica del selettore +
  finestra.
- `outputs/sic_v1_contraction_selector.csv` (1000 righe), `outputs/sic_v1_scale_window.csv`,
  `outputs/sic_v1_contraction_selector.png`.
- Eredita: `docs/IRG_v3_verdict.md` (target #2), `docs/IRG_cH0_in_galaxies_problem_v2.md`
  (il puzzle che §4 risolve), `src/irg_entropy_kinetic_scaling_v2.py` (la
  formula γ = 1/(2p−1) verificata).
