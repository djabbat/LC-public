# Grant-ready paragraph — centrosome amplification as an oncogenic readout and rationale

**Date:** 2026-11-26 · **Purpose:** ready-to-paste text blocks for CIRCBIO-07 / EIC Pathfinder / StemEntropy proposals and cover letters · **Language:** English (external-grant grade)
**Sources:** Sluder & Khodjakov 2010 (`10.1042/CBI20100612`, PMID 21067522); Song et al. 2008 (`10.1016/j.ceb.2008.09.001`, PMID 18840522); primary anchors within.
**Scientific honesty:** this is framework/mechanism evidence (reviews + verified primary refs), not our own experimental data — do not present as proof.

---

## Block A — Centrosome amplification as the failure mode of the replicative counter (Background/Rationale)

> Proper cell divisions require that the centrosome doubles **once and only once** per cell cycle. Recent work has moved beyond the classical "template" model: the single daughter centriole is assembled in the pericentriolar material (PCM) at the mother's wall, and its unique number is achieved by *analogue* control of protein concentration and activity (chiefly the levels and regulation of Plk4 and the cartwheel protein SAS-6) rather than by a digital switch (Sluder G, Khodjakov A. Cell Biol Int 2010;34:1239–45, doi:10.1042/CBI20100612; Song MH, et al. Curr Opin Cell Biol 2008;20:688–93, PMID 18840522). The balance is kept by the proteasomal, APC^Cdh1-mediated decay of SAS-6 at mitotic exit (Song et al., 2008, and refs therein). When this numerical control fails — e.g. transient over-accumulation of Plk4/SAS-6 — more than one daughter centriole can form at a single mother, producing **centrosome amplification** (Kleylein-Sohn J, et al. Nat Cell Biol 2007;9:140–7; Rodrigues-Martins A, et al. Science 2007). Amplified centrosomes promote multipolar and merotelic mitosis leading to unequal chromosome distribution and, in turn, genomic instability — a known driver of multistep carcinogenesis (Sluder & Khodjakov, 2010; Ganem NJ, et al. Nature 2009;460:278–82; Silkworth WT, et al. Cell Cycle 2009).

**Why this matters to the ARGUS platform (our framing):**
- It localises the "counter" to an experimentally tractable organelle: the centriole doubles as a *structural* recorder of replicative age (geometric persistence; Tqemaladze 2026, Cytoskeleton, doi:10.1002/cm.70222), and centrosome number is the failure readout of that counter.
- We therefore assay **Nmat** (centrosome copy number) as an output alongside lineage/pedigree, so that the transition from "digitally correct" (0→1) to "overly permissive" (1→n) duplication is directly measurable along the pedigree — a falsifiable, quantitative prediction.
- It provides an honest safety/biology lane: therapeutic manipulation of centriole number (eliminate/rebuild, our CEDAR track) must be monitored for inadvertent amplification, since over-duplication would be an oncogenic risk rather than a rejuvenating reset.

---

## Block B — Safety rationale (CIRCBIO-07 CEDAR/Eliminate lane)

> The physical and chemical methods by which centrioles are removed differ in what they test and in their residual risk. Physical elimination (microsurgical removal; laser ablation) removes the whole organelle together with the PCM and, in normal human cells, triggers a p38-dependent G1 arrest rather than uncontrolled division (Maniotis & Schliwa 1991, PMID 1934057; Uetake et al. 2007, J Cell Biol 176:173–82). However, because *de novo* centriole assembly is possible when no resident centriole is present (La Terra et al. 2005, J Cell Biol 168:713–22), any elimination protocol must be validated for the **absence of latent re-assembly** over the full monitoring window, not merely for the transient disappearance of the centriole. We therefore specify lineage- and endpoint-level verification (marker-selected imaging + EM) that the target cells remain genuinely acentriolar.

---

## Block C — Readout annex (AR for the methods/targets section)

| Readout | Marker/Qty | Basis | PMID |
|---------|-----------|-------|------|
| Assembly competence upstream of centriole duplication | ZYG-1/Plk4 kinase → SAS-5 phosphorylation | canonical 5-factor pathway; ZYG-1 phospho-SAS-5 (2024) | 38744971 |
| Numerical control of centriole number | SAS-6 / Plk4 levels; APC^Cdh1-mediated decay | Song et al. 2008 | 18840522 |
| Amplification output (counter failure) | Nmat (centrosome copy number) along pedigree | Sluder & Khodjakov 2010; Ganem 2009 | 21067522 |
| Centriole cohesion/disengagement licensing | sSgo1/Shugoshin + separase-cleaved cohesin (context) | Wang 2008; Schöckel 2011 | 18331714; 21743463 |

---

## Verified identifiers (all checked 2026-11-26 via PubMed esummary)
- **21067522** Sluder & Khodjakov 2010, Cell Biol Int
- **18840522** Song et al. 2008, Curr Opin Cell Biol
- **38744971** ZYG-1 → SAS-5, EMBO Rep 2024
- **18331714** Wang et al. 2008, Dev Cell (sSgo1, centriole cohesion)
- **21743463** Schöckel et al. 2011, Nat Cell Biol (separase + cohesin at centrioles)
- **22262168** Yamada et al. 2012, Cell Cycle (SGO1 haploinsufficiency → CIN, colon ca)

---
*Working file — reference this from the YAO2026 limitations checklist (grants lanes: CIRCBIO-07 / EIC Pathfinder). Companion analysis: `LC/MCARA/docs/ANALYSIS_2026-11-26_CentrioleDuplication_Controls_Sluder_Song.md`; evidence: `LC/MCARA/EVIDENCE.md` (block NEW 2026-11-26).*