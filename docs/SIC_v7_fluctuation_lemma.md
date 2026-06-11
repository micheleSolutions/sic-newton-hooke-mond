# SIC v7a — Lemma di fluttuazione: lo spettro misura l'esponente cinetico

Verifica simbolica (sympy, `src/sic_v7_fluctuation_lemma.py`): per la
Lagrangiana statica L = Y^p con Y = |∇φ|², espansa al secondo ordine attorno
a un gradiente di fondo uniforme ∇φ = g·ê_z,

```
L₂ = p·g^(2p−2) · [ |∇⊥δ|² + (2p−1)(∂_z δ)² ]        (verificato: True)
```

## I due contenuti

**1. Stabilità statica per tutta la famiglia v1.** La forma quadratica è
definita positiva per p > 1/2 — nessuna instabilità di gradiente statica per
l'intera famiglia di esponenti scansionata dal teorema del selettore v1
(incluso il punto MOND p = 3/2). La marginalità sotto contrazione non si paga
con un'instabilità delle fluttuazioni.

**2. L'identità di anisotropia.** Il rapporto tra le rigidità lungo/
perpendicolare al gradiente di fondo è esattamente

```
c∥²/c⊥² = 2p − 1 = 1/γ
```

— **la stessa combinazione 2p−1 che fissa l'esponente della legge di forza**
γ = 1/(2p−1) nel teorema v1. Al punto MOND p = 3/2 l'anisotropia è
esattamente **2**. Lo spettro fononico attorno a un fondo deep-MOND è quindi
una sonda *diretta* dell'esponente cinetico, indipendente dalla legge di
forza: misurare l'anisotropia delle fluttuazioni equivale a misurare γ.

## Collocazione

La stabilità perturbativa di AQUAL è discussa fin da Bekenstein-Milgrom 1984;
il contributo SIC è l'identità compatta 2p−1 = 1/γ che lega l'anisotropia
dello spettro all'esponente di marginalità della contrazione — lo stesso
numero appare in tre vesti: (i) potenza della legge di forza, (ii) peso di
scaling sotto la contrazione c→∞, (iii) anisotropia fononica. Una conferma
strutturale interna che il punto p = 3/2 è speciale in modi convergenti.

Osservabile in pratica? Le "fluttuazioni" del campo MOND non sono
direttamente accessibili; il canale realistico sarebbe la risposta mareale
anisotropa di sistemi immersi in un campo esterno (cluster di galassie nel
campo del vicino) — anisotropia 2:1 delle funzioni di risposta. Rinviato:
richiede il calcolo della funzione di Green EFE completa.

## File

- `src/sic_v7_fluctuation_lemma.py`, `outputs/sic_v7_fluctuation_lemma.md`
