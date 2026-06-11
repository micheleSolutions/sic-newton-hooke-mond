# SIC v2 -- bracket verification report (machine-generated)

Metric: ds^2 = a(eta)^2 (-c^2 deta^2 + dx^2),  a = -1/(H eta)

## (1) Killing equation check

- P1: Lie_xi g = 0 ?  **YES**
- P2: Lie_xi g = 0 ?  **YES**
- P3: Lie_xi g = 0 ?  **YES**
- J12: Lie_xi g = 0 ?  **YES**
- J13: Lie_xi g = 0 ?  **YES**
- J23: Lie_xi g = 0 ?  **YES**
- D: Lie_xi g = 0 ?  **YES**
- K1: Lie_xi g = 0 ?  **YES**
- K2: Lie_xi g = 0 ?  **YES**
- K3: Lie_xi g = 0 ?  **YES**
- control P0 (time transl.): Killing? no (expected)
- control Boost eta-x: Killing? no (expected)

**All 10 candidates are Killing: True**

## (2) Bracket closure (key brackets)

- [D, P1] = -P1 : **True**
- [D, K1] = +K1 : **True**
- [P1, K1] = 2 D : **True**

## (3) Finding A: the IW contraction has an abelian ideal

- K~_1 = (H^2/c^2) K_1, limit c->oo: components = [0, H**2*eta**2, 0, 0]
- equals H^2*eta^2 * P_1 (pure time-dependent translation): **True**
- [K~_1, K~_2] = 0 after contraction (abelian): **True**
- [P_1, K~_1] = 0: **True**;  [D, K~_1] = K~_1 (stays in span): **True**
- => K~_i span an ABELIAN IDEAL of the contracted algebra;
  a Lie algebra with a nontrivial abelian ideal is NOT semisimple,
  hence NOT isomorphic to so(4,1). **Symmetry transport by contraction: IMPOSSIBLE.**

## (4) Finding B: slice projection and boundary limit

- pi(K_1) = k_1 + beta p_1 with beta = c^2 eta_0^2 : **True**
- pi(D) = d (pure spatial dilatation): **True**
- span{p, j, d, k + beta p} = span{p, j, d, k} = conf(E3) for ANY beta
  (the divergent term lies entirely in the translations).
- bracket mismatch [pi(D),pi(K_1)] - pi([D,K_1]) = -2 beta p_1 : **True**
- boundary limit eta_0 -> 0 => beta -> 0 => mismatch -> 0:
  the projection becomes an EXACT Lie-algebra isomorphism onto conf(E3).
  (This is the dS/CFT statement: SO(4,1) acts on the future conformal
  boundary E3 as the 3d Euclidean conformal group.)

## Verdict

- The deep-MOND conformal symmetry SO(4,1) is NOT the contraction of dS
  isometries (Finding A) -- it is their BOUNDARY REALIZATION (Finding B).
- The contraction's role is purely DYNAMICAL: it selects the unique
  marginal sector p = 3/2 (SIC v1 selector theorem), which is precisely
  the conformally invariant scalar theory in 3d (p = d Laplacian).
- Together: the NH contraction selects the unique dynamics that carries
  the boundary realization of the bulk de Sitter group.