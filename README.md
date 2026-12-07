<p align="center"><img src="assets/banner.png" alt="Alien Hodge Motives V: The Lefschetz Tide"></p>

# Alien Hodge Motives V: The Lefschetz Tide

<p align="center"><b>The Lefschetz class is a Tate class. Motivic moduli stacks, motivic anabelian geometry, and the Lefschetz standard conjecture.</b></p>

<p align="center">
<a href="https://doi.org/24893228"><img src="https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24893228-1E5A88?style=flat" alt="DOI 24893228"></a>
<a href="https://hexagonmath.org/2612.00586"><img src="https://img.shields.io/badge/Hexagon-2612.00586-1E5A88?style=flat" alt="Hexagon 2612.00586"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/paper-CC%20BY%204.0-0A131E?style=flat" alt="Paper: CC BY 4.0"></a>
<a href="LICENSE-APACHE"><img src="https://img.shields.io/badge/Lean%20code-Apache%202.0-0A131E?style=flat" alt="Lean code: Apache 2.0"></a>
<img src="https://img.shields.io/badge/Lean%204-18%20theorems%2C%203%20axioms-536372?style=flat" alt="Lean 4: 18 theorems, three standard axioms">
<img src="https://img.shields.io/badge/pages-666-536372?style=flat" alt="666 pages">
<img src="https://img.shields.io/badge/statements-1220-536372?style=flat" alt="1220 theorem-like statements">
<img src="https://img.shields.io/badge/version-1.0.0-536372?style=flat" alt="Version 1.0.0">
<a href="https://orcid.org/0009-0000-8718-222X"><img src="https://img.shields.io/badge/ORCID-0009--0000--8718--222X-A6CE39?style=flat" alt="ORCID 0009-0000-8718-222X"></a>
<a href="https://github.com/gai-mua/alien-hodge-motives-v/releases/tag/v1.0.0"><img src="https://img.shields.io/badge/release-v1.0.0-0A131E?style=flat" alt="Release v1.0.0"></a>
<a href="https://grothendiecklab.com/"><img src="https://img.shields.io/badge/GAI--MUA-research-1E5A88?style=flat" alt="GAI-MUA research"></a>
</p>

## What the paper proves

Let $X$ be a smooth projective variety over an algebraically closed field, with an ample class $L$, and let
$(L,\Theta,\Lambda)$ be the Lefschetz $\mathfrak{sl}_2$ on its cohomology. The Hodge standard conjecture concerns
the *sign* of a form; the Lefschetz standard conjecture $\mathrm{Lef}(X)$ concerns the *existence* of an algebraic
correspondence inducing $\Lambda$. The paper reads the two as two faces of the algebraicity of one Tate class.

The first result is that the Lefschetz class is a Tate class: Frobenius commutes with $L$ and $\Theta$, hence with
the unique lowering operator $\Lambda$, so that $\mathrm{Lef}(X)$ is the Tate conjecture for the single class
$[\Lambda]$. The paper then develops three theories in which this class is studied.

**Motivic moduli stack theory (MMS)** expresses the algebraicity of $\Lambda$ as the existence of a rational point
of a torsor $\mathcal{L}(X)$ under the kernel of the cycle class map, with obstruction in $H^1(k,\mathcal{K}(X))$.
It shows that $\mathrm{Lef}$ is stable under Lefschetz-compatible retracts, and that on the targets of the earlier
papers of the series the Lefschetz structure is the integral combinatorial $\mathfrak{sl}_2$ of a polynomial model.

**Motivic anabelian theory (MAT)** observes that $\Lambda$ is nilpotent, so $\exp(\Lambda)$ is unipotent and
defines a canonical section of the unipotent completion of the fundamental group; the unipotent motivic section
principle then gives an algebraic representative.

**Motivic obstruction theory (MOT)** proves, under the comparison R-3, that the two obstructions coincide: the kernel
is an ideal acting trivially on cohomology, the comparison embeds it in the Lie algebra of the unipotent completion,
and the two obstruction classes are equal. Consequently $\mathrm{Lef}(X)$ holds if and only if the canonical section
is algebraic. A Lefschetz-compatible uniformization principle implies the Hodge standard conjecture,
$\mathrm{Lef}$, and the equality of homological and numerical equivalence.

## The results at a glance

| Result | Statement |
|---|---|
| The tide | The Lefschetz class $[\Lambda]$ is a Tate class; $\mathrm{Lef}(X)$ is the Tate conjecture for it. |
| MMS | $\mathrm{Lef}$ = existence of a rational point of the torsor $\mathcal{L}(X)$, obstruction in $H^1(k,\mathcal{K}(X))$. |
| MAT | $\Lambda$ nilpotent ⇒ $\exp(\Lambda)$ unipotent ⇒ a canonical section of the unipotent completion. |
| MOT | The unipotent section is algebraic ⇔ $\mathrm{Lef}$; the two obstructions coincide. |
| LUP | A Lefschetz-compatible uniformization principle implies Hodge, $\mathrm{Lef}$ and $\equiv_{\mathrm{hom}}=\equiv_{\mathrm{num}}$. |
| Formal core | 18 theorems at the linear-algebraic heart, three standard axioms only. |

## The architecture of the argument

The paper proceeds in three movements, each a theory with its own object. In MMS the object is a stack: the
algebraicity of $\Lambda$ becomes the existence of a rational point of a torsor, and the obstruction is a class in
the first cohomology of the kernel of the cycle class map. In MAT the object is a group: $\Lambda$ is nilpotent, so
its exponential is unipotent and produces a canonical section of a unipotent completion. In MOT the two are compared:
the kernel sits inside the Lie algebra, the two obstructions are the same class, and the algebraicity of the section
is exactly the Lefschetz conjecture.

The paper keeps the three theories separate and states at each step what is proved and what is assumed. The
finite cores — the combinatorial $\mathfrak{sl}_2$, the transposition lemmas, the Hodge–Riemann pairing, and the
nilpotent-to-unipotent step — are formalised in Lean 4.

## What is in this repository

| Path | Contents |
|---|---|
| `paper/` | the paper as published (666 pages, body 624) |
| `lean/` | the Lean 4 companion: the finite cores, with `lakefile`, `lake-manifest`, `run_verify.sh` |
| `computations/` | the exact computations: the Lefschetz model, R-1 compatibility, deficit parity, rank-seven kappa |
| `verification/` | the gate table, the deep audit of statements, and the freeze record |
| `ledger/` | the metadata, the title map, the A-ledger and the final lock of the frozen version |
| `README.md`, `CITATION.cff`, `LICENSE`, `LICENSE-APACHE`, `NOTICE`, `SHA256SUMS` | citation, licences, digests |

The LaTeX source is not part of this repository; it is deposited with Hexagon, which compiles the paper.

## The Lean companion

The companion formalises what the paper calls its finite cores: the combinatorial Lefschetz $\mathfrak{sl}_2$, the
transposition lemmas in their torsor and operator forms, the Hodge–Riemann typing with its adjunction, and the step
from nilpotent to unipotent. The geometric inputs — the commutation of $\Theta$ with the $\mathfrak{sl}_2$, the
unipotent section principle and the uniformization principle — are stated as hypotheses, not modelled.

```sh
cd lean
lake exe cache get
lake build
bash run_verify.sh
```

Every theorem is checked with only the three standard axioms.

## Computations and verification

`computations/` holds the scripts and outputs of every exact computation quoted in the paper: the integral
combinatorial $\mathfrak{sl}_2$ of the polynomial model, the R-1 compatibility checks, the deficit parity, and the
rank-seven kappa. `verification/` holds the gate table of the frozen build and the deep audit: 1,220 theorem-like
statements, each with a proof, every named external theorem with a bibliographic source, and the residual list.

## Reproducing the paper

Three independent checks support the claims. The Lean companion decides the finite cores. The computations
recompute every arithmetic table. The audit verifies, mechanically, that every theorem-like statement has a proof
and every named external result is cited; the gate table records a build with no overfull box and no undefined
reference, reproduced twice to the byte. The final lock in `ledger/` covers the frozen version.

## Relation to the other papers

This is the fifth of the Alien Hodge Motives papers. The first constructs the motive and proves the fixed-point
theorem; the second proves the Shimura-variety positivity; the third develops Motivic Unification and the Hasse
barrier; the fourth proves the standard conjectures for cubic fourfolds and Fano complete intersections in positive
characteristic; this paper treats the Lefschetz standard conjecture as the algebraicity of one Tate class. Each paper
is deposited and released on its own.

## Citation

```bibtex
@misc{ahm5,
  author       = {Vincent Liu},
  title        = {Alien Hodge Motives V: The Lefschetz Tide},
  version      = {1.0.0},
  year         = {2026},
  month        = dec,
  publisher    = {Zenodo},
  doi          = {24893228},
  url          = {https://doi.org/24893228}
}
```

## Licence

The text of the paper is licensed under the Creative Commons Attribution 4.0 International licence (`LICENSE`). The
Lean code and the scripts are licensed under the Apache License, Version 2.0 (`LICENSE-APACHE`). Mathlib is
distributed under Apache 2.0 by its authors and is not included here.

## Authorship and the use of AI

WiseMotif.ai is an AI-native company, and the work reported here was carried out throughout with AI assistance,
including the GAI-MUA engine itself. The architecture, the ideas and the theory of the engine originate with the
author, who is responsible for the work. The work is protected by copyright.
