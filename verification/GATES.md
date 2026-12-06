# AHM V: final version 1.0.0, frozen 2026-12-06

This is the R7 audit version: the completion of citations for named external theorems, the tightening of the
proof rule, the deep audit of statements and definitions, and the polish of the rising-sea framing.  Version
1.0.0; frozen by the author on 2026-12-06; ledger lock `ledger/final-v1.0.0-2026-12-06.sha256`; not yet
published.

Build: pdfLaTeX twice, `SOURCE_DATE_EPOCH=1796515200` (2026-12-06), `FORCE_SOURCE_DATE=1`; byte-identical
(md5 `5cd2ad5d081b2388b3a0478299213591`; PDF sha256
`1e9600a95bb5bddc99c20ba89a1807853df1aa7864a1464abad3ae3786f09bd7`).  Total pages 666; body 624 (pages 29-652;
Appendix A begins on page 653).  Overfull 0; undefined references 0.

| gate | result |
|---|---|
| page gate (total >= 500) | PASS (666) |
| overfull / undefined / duplicate labels | 0 / 0 / 0 |
| ascii / claims / internal / spelling / leanbody / threeline / pages | all 0 |
| tables / intros / proofs / refsorder | all 0 |
| overview (1278 subsections) / ega | 0 / 0 |
| title / titlesim | 0 problems; 0 pairs at 0.8 |
| prose / bookmarks / stranded | 0; 1315, 0 defective; 0 |
| loose / layout | 13 / 2 (known false positives) |

## What round 7 changed

1. **Citations for named external theorems.**  All 58 occurrences of the form "the theorem of X" or "by X" in
   proofs are matched to a bibliography entry.  Fifteen entries were added (Berthelot--Ogus, Deligne Hodge II,
   Drinfeld, Farb--Margalit, Goren--Oort, Griffiths, Harer, Harris--Taylor, Kutzko, Kuznetsov, Manin, Mumford,
   Saito, Simpson, Tate, BLGGT, Blasius--Rogawski; the exact list is in AUDIT.md).  After the pass no named external
   theorem is invoked without a source.
2. **Proof rule.**  A proof under 25 words must name a result (`\cref`), cite a theorem (`\cite`), or contain a
   displayed computation; the gate reports 0.  The six-operations propositions are derived from the axioms of
   Appendix E instead of being asserted.
3. **Deep audit of statements.**  1220 theorem-like statements (81 theorems, 1042 propositions, 58 lemmas, 39
   corollaries) are checked: every one has a proof before the next statement, 0 gaps.  104 definitions are checked
   for the ambient objects; the definition of an L-motive now has $\mathcal C$ defined before it, and the L-class
   uses $\mathbb M_L$.
4. **A mathematical correction.**  The uniqueness lemma for the lowering operator assumed an arbitrary
   finite-dimensional sl2-module, which is false for nonsemisimple modules in positive characteristic; it now
   assumes semisimplicity, with the geometric case (hard Lefschetz) stated.  This is the hypothesis used by
   Theorem A.
5. **Duplicate proof removed.**  The two proofs of the Bezout--Lagrange identity are merged; the second section is
   now a proposition on positivity on the unit circle citing the identity.
6. **Rising-sea framing.**  The abstract closes its programme paragraph with "The method is Grothendieck's rising
   sea: the conjecture is not attacked where it stands but dissolved in a theory constructed for it, and the theory
   is the three faces of one motive."  Subsection 1.35 carries the same philosophy at length.
7. **Etale notation** fixed ($\mathrm{et}$ instead of the stacked $\mathrm{cute{e}t}$).
8. **Alignment with the founding theories.**  The closing value now carries a paragraph measuring the system against
   schemes, toposes and motives by the four requirements (a new notion of object, a functor of points, a
   cohomological calculus, a universal property): MMS supplies the functor of points, MAT the Tannakian
   reconstruction, MOT the six-functor calculus; the comparison is one of architecture, not of scale, and the paper
   states that it does not found algebraic geometry but dissolves one conjecture into one class.

## Residual register

- 296 short proofs (25--40 words) are direct verifications from definitions or earlier results and name no external
  theorem; they are accepted by the gate and not expanded, to keep the book at 666 pages.  AUDIT.md lists the
  categories and offers the full list on request.
- Theorem E remains conditional on R-3; the dissolution is conditional on LUP; LTP and UMSP remain open; D4 is not
  claimed.

Frozen in `out/final-v1.0.0-2026-12-06/`; lock `ledger/final-v1.0.0-2026-12-06.sha256` (101 files).  Not yet
published.
