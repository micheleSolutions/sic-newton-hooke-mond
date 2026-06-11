# SIC v1 — Priority Check di Letteratura

Due agenti di ricerca indipendenti, con web search, sui due assi della
congettura SIC. Esito sintetico: **K1 superata** — il nucleo della congettura
non risulta pubblicato; gli ingredienti hanno anchor citabili su entrambi i
lati del ponte.

## Check A — Contrazione dS → Newton-Hooke ⟺ limite deep-MOND

**Verdetto: PARZIALMENTE ANTICIPATO negli ingredienti, NUOVO
nell'identificazione centrale.**

### Già pubblicato (gli ingredienti)

| Ingrediente | Dove | Note |
|---|---|---|
| Deep-MOND ↔ simmetria conforme SO(4,1) | Milgrom arXiv:0810.4065 | Esplicito: il gruppo conforme 3d è "isomorphic to SO(4,1)"; conjettura dS/CFT |
| *"In an exact de Sitter cosmos, deep-MOND physics would exactly apply to local systems"* | Milgrom 0810.4065 (verbatim) | Quasi un endorsement ante litteram della congettura — ma mai sviluppato |
| a₀ ~ cH₀ ~ c²√Λ | Milgrom 2005, FUNDAMOND arXiv:2001.09729 | "proxy for c²Λ^{1/2}"; rassegna di route (Unruh, brane M5) |
| Unicità del 3/2 | Milgrom 0810.4065 | Via invarianza di scala + analisi dimensionale (route diversa dalla nostra) |
| **La contrazione esatta** c→∞, Λ→0, c²Λ fisso | **Gibbons & Patricot hep-th/0308200** | Definita formalmente, gruppo Newton-Hooke — **MOND mai menzionato** (verificato su full PDF) |
| dS-kinematics → curve di rotazione | Araujo-López-Pereira arXiv:1706.06443 | Forza modificata da dS-SR, NON di forma deep-MOND, niente limite Ga₀-fisso |

### Non pubblicato da nessuno (il nucleo SIC)

1. **(a)** L'identificazione: limite deep-MOND (a₀→∞, G→0, Ga₀ fisso) =
   contrazione di Inönü-Wigner SO(4,1) → Newton-Hooke via c→∞ a H fisso con
   G ∝ 1/c. Rivelatore: nel footnote 5 di 0810.4065 Milgrom tratta le costanti
   con dimensioni di velocità (c inclusa) come *spettatori* scale-invarianti —
   non usa mai c come parametro di contrazione.
2. **(b)** La selezione di marginalità: p = 3/2 unico esponente finito sotto la
   contrazione (p<3/2 muore, p>3/2 diverge). Non trovata da nessuna parte.
3. **(c)** La dissoluzione del puzzle "perché c nelle galassie" tramite
   l'invariante di contrazione Ga₀ ~ GcH (dimensioni velocità⁴/massa).

**Nessun articolo contenente sia "Newton-Hooke" sia "MOND" risulta esistere.**

### Warning di concorrenza

Singh, *"A Relativistic MOND"* (arXiv:2601.04290, gen 2026, proceedings 4pp):
usa la SO(4,1)-invarianza conforme di Milgrom come principio di selezione e
fissa a₀ = c²/(ξℓ_dS) da un vuoto dS selezionato in IR. Niente contrazione,
niente marginalità — ma è la linea di lavoro più vicina e recente. **Qualcuno
sta circolando intorno a questo territorio: muoversi.**

## Check B — Il 3/2 come esponente critico / IR stocastico

**Verdetto: OPEN.** Nessuno ha mai fatto il calcolo.

| Pista | Stato | Riferimento |
|---|---|---|
| Risommazione IR stocastica su funzionali di gradiente | Macchinario esiste, calcolo MAI fatto | Kitamoto arXiv:1811.01830 (kinetic non canonici → Langevin, niente potenze frazionarie); Briaud-Kawaguchi-Vennin arXiv:2509.05124 (gradienti perturbativi) |
| MOND come fenomeno critico con 3/2 calcolabile | Non esiste (1410.3433 lo inserisce a mano; circolare) | Smolin arXiv:1704.00780 il più vicino *in spirito* (regime sub-T_dS), nessun calcolo di esponente |
| RG dell'operatore \|∇φ\|³ in d=3 | **Mai studiato** (nessuna beta function in letteratura) | Power counting gaussiano: dimensione 9/2, fortemente irrilevante; marginale solo sotto il proprio scaling auto-definito |
| Asymptotic safety / RG-improved G(r) | Esiste ma non deriva l'esponente | Reuter-Weyer hep-th/0410117 (IR fixed point, "could mimic MOND", cutoff assunto); RGGR Rodrigues+ 0911.4967 (running logaritmico — forma sbagliata; vivo fenomenologicamente: arXiv:2403.00531 su 93 galassie SPARC, ma fitta, non deriva); Bagchi-Sen 2205.15724 **ritirato** per equazioni inconsistenti |
| Criticità di orizzonte dS → dinamica galattica (2023-26) | Essenzialmente nulla | Solo Singh 2601.04290 (scala, non esponente) |

Nota preziosa dal check: **Milgrom speculò esplicitamente che il deep-MOND
potesse essere il limite classico di una QFT conforme** — speculazione mai
seguita da alcun calcolo RG in 17 anni.

## Conseguenze per SIC

1. **K1 superata.** Il nucleo (a)+(b)+(c) è territorio non pubblicato.
2. **Entrambi gli endpoint del calcolo v2 esistono in letteratura**: i
   generatori della contrazione sono in Gibbons-Patricot hep-th/0308200; i
   generatori conformi del deep-MOND sono in Milgrom 0810.4065. Il lavoro v2 è
   *costruire la mappa* — un calcolo ben definito con entrambe le sponde già
   formalizzate da altri.
3. **La citazione-chiave per il framing**: la frase di Milgrom *"in an exact de
   Sitter cosmos, deep-MOND physics would exactly apply to local systems"* è
   l'intuizione; SIC fornisce il meccanismo (contrazione) e il selettore
   (marginalità) che la rendono un programma calcolabile.
4. **Urgenza**: la linea Singh 2026 è adiacente. Il vantaggio SIC è il
   contenuto tecnico specifico (contrazione + marginalità), non la visione
   generale.

## File associati

- `docs/SIC_v1_contraction_conjecture.md` — la congettura, il teorema di
  selezione, la finestra.
- `src/sic_v1_contraction_selector.py` + `outputs/sic_v1_*.{csv,png}`.
