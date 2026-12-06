# AHM V: deep audit of R7 (2026-12-06, version 1.0.0, not frozen)

## 1. What was audited

The audit covers the whole build: 26 sections, 1283 subsections, 81 theorems, 1042 propositions, 58 lemmas,
39 corollaries (1220 theorem-like statements), 104 definitions and 686 remarks, in the R7 source (38 files).

## 2. Structural guarantees (machine-checked)

1. **Every theorem-like statement has a proof.**  For each of the 1220 statements, a `proof` environment occurs
   before the next statement or heading; there are 0 gaps.  This is checked by scanning each statement and the text
   up to the next statement.
2. **No short proof is a bare assertion.**  The `proofs` gate now requires every proof under 25 words to contain
   `\cref`, `\cite`, or a displayed computation; it reports 0.  The former escape hatches (the words "by the", an
   inline formula, keyword lists) are removed.
3. **Every reference resolves.**  Undefined references and citations: 0.  Duplicate labels in the build: 0.
   Every citation key has a bibliography entry; the bibliography is the last item of the document.
4. **Every subsection opens with prose** (overview gate 0, 1278 subsections) and every part and section carries its
   roadmap (ega gate 0).  Titles are unique, non-interrogative, at most eight words, and no two titles are
   synonymous at the 0.8 Jaccard level (titlesim gate 0, with self-test).
5. **The three-line table rule** (tables 0), the bookmark tree (1315, 0 defective), and the page structure
   (layout 2 known false positives) are unchanged.

## 3. Named external results: citations completed

Every occurrence in a proof of the form "the theorem of X" or "by X" has been matched to a bibliography entry.
Fifty-eight occurrences were processed; the entries added or used include:

- de Rham, Grothendieck, Berthelot--Ogus (comparison isomorphisms): [Gro69], [BO78];
- Deligne (Weil II, Hodge II, Tannaka): [Del80], [Del71], [DM82];
- classical Lefschetz and standard conjectures: [Kle68], [Kli94], [Lie68], [Mil02];
- Kapranov/Manin (motive of a curve): [Man68];
- Simpson (nonabelian Hodge): [Sim92];
- Harer and Mumford (mapping class group): [Har85], [Mum83];
- Teichmuller contractibility: [FM12];
- Hain, Chen, Morgan, Quillen (unipotent completion, iterated integrals, formality): [Hai87], [Che77], [Mor78], [Qu69];
- Drinfeld (GT action): [Dri90]; Saito (Hodge modules): [Sai88];
- Tamagawa (anabelian reconstruction): [Tam97];
- Faltings, Kutzko, Blasius--Rogawski, Barnet-Lamb--Gee--Geraghty--Taylor, Arthur, Ngo, Harris--Taylor,
  Mirkovic--Vilonen (arithmetic and Langlands inputs): [Fal83], [Kut80], [BR89], [BGGT14], [Art13], [Ngo10],
  [HT01], [MV07];
- Beauville--Donagi, Altman--Kleiman, Kuznetsov, Goren--Oort, Voisin, Charles--Markman (geometry of the examples):
  [BD85], [AK77], [Kuz10], [GO00], [Voi86], [Voi22], [CM13].

After the pass, a scan of all proofs finds no remaining "theorem of X" or "by X" without a citation, apart from
two occurrences where the name is followed by the citation on the same line (the scan's sentence window is
conservative).  Every external theorem invoked by name now has a bibliographic source.

## 4. Mathematical findings and corrections

1. **Uniqueness of the lowering operator (Lemma 2.2).**  The lemma asserted uniqueness for an arbitrary
   finite-dimensional sl2-module.  This is false in positive characteristic for a nonsemisimple module: extensions
   can carry several sl2-triples with the same e and h.  The hypothesis is now "semisimple module", with the
   geometric case (the Lefschetz triple of a smooth projective variety, semisimple by hard Lefschetz) stated
   explicitly.  This is the hypothesis under which the proof by decomposition into irreducibles is valid, and it is
   the case used in Theorem A.
2. **Duplicate Bezout proof.**  "Bezout--Lagrange identity: the proof" and "...: a complete proof" proved the same
   identity twice.  The second is replaced by a proposition on positivity on the unit circle, with the identity
   cited; one identity, one proof.
3. **Six operations.**  Propositions 2.175--2.179 invoked proper base change and the six operations without a
   source.  They are now derived in three or four sentences from the axioms of Appendix E, which are the internal
   reference for the formalism.
4. **Ambient category and notation.**  The definition of an L-motive used an object of $\mathcal C$ before
   $\mathcal C$ was defined; a paragraph now defines it before Definition 2.1.  All L-motives are written with the
   macro $\mathbb M_L$, never with a bare $\mathbb M$; the L-class definition is corrected accordingly.
5. **Etale notation.**  The stacked subscript produced by $\mathrm{cute{e}t}$ is replaced by $\mathrm{et}$.

## 5. Innovation and the rising-sea framing

The abstract now closes its programme paragraph with the method: "The method is Grothendieck's rising sea: the
conjecture is not attacked where it stands but dissolved in a theory constructed for it, and the theory is the
three faces of one motive."  Subsection 1.35 states the same philosophy at length: the three theories as three
faces of one construction toward the category of motives, the five papers as five risings of the same sea, the
descent through the torsor, the coincidence and the residue.  The claim of novelty is confined to what is proved or
cited: the Tate-class reduction, the transfer, the model, the criterion, the coincidence under R-3, the dissolution
under LUP, and the residue LTP; the paper does not claim the standard conjectures.

## 6. Residual register (what a referee should still check)

- **Short computational proofs.**  Besides the 58 named-theorem occurrences, 296 proofs of 25--40 words are direct
  verifications from definitions, linear algebra, or earlier results; they name no external theorem.  They are
  accepted by the gate and are not expanded, to keep the book at 666 pages and to avoid padding.  A referee may
  still wish to see some of them expanded; the list can be generated on request.
- **Conditional statements.**  Theorem E is conditional on R-3; the dissolution is conditional on LUP; LTP and
  UMSP are open; D4 is not claimed.  These boundaries are stated in the abstract, the introduction and the affected
  sections.
- **Positive characteristic.**  Where semisimplicity or (SS) is used, the hypothesis is now explicit at the
  uniqueness lemma; other uses should be read with the same hypothesis.

## 7. Status

The audit is machine-checked where structure is concerned and source-checked where citations are concerned.  It is
not a substitute for a human referee's line-by-line verification of the mathematics; the residual register above
names the places where that reading matters most.  No freeze, no publication, version 1.0.0.
