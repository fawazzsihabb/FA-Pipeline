# Synthesis and Computational Evaluation of a Ferulic Acid Derivative (FA19)

**An end-to-end computational drug-discovery project — executed by a pharmacist.**
Virtual screening → molecular docking → molecular-dynamics validation → green-chemistry synthesis, run as a complete industry-style **DMTA (Design–Make–Test–Analyse)** cycle on a single lead candidate, **FA19**.

![Python](https://img.shields.io/badge/python-3.10%2B-blue) ![RDKit](https://img.shields.io/badge/cheminformatics-RDKit-2a9d8f) ![Docking](https://img.shields.io/badge/docking-AutoDock%20Vina-1f2d4d) ![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## TL;DR

I took a virtual library of ferulic acid derivatives, screened it computationally, identified a lead, simulated its complex by molecular dynamics, and synthesized it with a green-chemistry route — then packaged the whole thing as reproducible code. This repository is the computational core: **a screening pipeline you can clone and run, a docking notebook, and a screening report generated entirely from the code's own output.**

The lead, **FA19** (*4-(2-carboxyvinyl)-2-methoxyphenyl 4-methoxybenzoate*, C18H16O6), introduces a bulky 4-methoxybenzoyl group designed to occupy the hydrophobic accessory pocket that distinguishes COX-2 from COX-1, improving predicted binding from ~−5.5 kcal/mol (parent) to **−8.3 kcal/mol** (MOE). *That design argument does not survive the literature check — see* **Correction** *below, which supersedes this summary.*

📄 **Start with the Correction section below.** The two PDFs in this repository ([`FA19_portfolio_case_study.pdf`](FA19_portfolio_case_study.pdf), [`FA19_virtual_screening_report.pdf`](FA19_virtual_screening_report.pdf)) were generated **before** the prior-art check and still carry the withdrawn novelty and selectivity claims. They are kept only as a record of what the project claimed at submission.

---

## Correction: prior art, and what this project can and cannot claim

**Read this before the results.** Two claims in earlier versions of this README do not survive contact with the literature, including my own group's.

**1. FA19 is not novel, and it was first reported against COX-1.** The compound — 4-(4-methoxy)benzoyloxy-3-methoxycinnamic acid — was designed and computationally evaluated in [Tasha, Ekowati, Suzana & Maulana, *Pharmacy Education* **23**(4), 173–179 (2023)](https://pharmacyeducation.fip.org/pharmacyeducation/article/view/2276), from the same research group as this thesis. That paper docked it into **COX-1**, reported a binding energy of about **−8.28 kcal/mol**, and concluded it was a candidate **anti-thrombotic**. It predicted the compound and judged it feasible to synthesise; it did not make it.

**2. The COX-2 selectivity claim is therefore unsupported.** The two scores (COX-1 −8.28, COX-2 −8.3) come from different programs under different protocols, so they cannot be subtracted into a selectivity ratio — but neither do they evidence selectivity, and **COX-1 was never docked in this work**, so no selectivity comparison exists here at all.

The mechanistic argument fares worse. This project's own MD (`data/md_summary.json`) puts its three dominant hydrogen bonds at **Arg120 (95.2%)**, **Tyr355 (87.6%)** and **Ser530 (80.4%)**. All three are conserved between COX-1 and COX-2: Arg120 and Tyr355 form the constriction site at the channel mouth, and Ser530 sits partway up the shared hydrophobic channel. Meanwhile **Arg513 — the residue lining the COX-2-specific side pocket (His513 in COX-1) — is contacted 0.6% of the time.** The ligand spends the trajectory in the channel both isoforms share, not in the pocket the design argument was built on.

**What this project does contribute:** the **first synthesis** of a compound the group had only predicted, by a microwave-assisted green route, with structural confirmation by ¹H NMR and FTIR. That is a synthesis-and-characterisation result, not a potency or selectivity result.

**What is not established:**

| Claim | Status |
|---|---|
| FA19 binds COX-2 | Predicted by docking only. No measured affinity. |
| FA19 is COX-2 **selective** | **Unsupported.** COX-1 was never docked here, and the prior-art COX-1 score is not commensurable with this work's COX-2 score. |
| FA19 inhibits COX-2 | **No assay has ever been run.** No IC50, no enzyme data, no cell data. |
| FA19 is useful in breast cancer | Premise is weak: the REACT trial (n=2,639, adjuvant celecoxib vs placebo, ERBB2-negative breast cancer) found no disease-free survival benefit, HR 0.97, *P* = .75. |
| FA19 was synthesised and characterised | **Yes** — ¹H NMR and FTIR. ¹³C NMR, HRMS and an HPLC purity trace are still outstanding. |

The headline improvement (−5.5 → −8.3 kcal/mol) also reverses under size normalisation: the 4-methoxybenzoyl group adds ~134 Da of bulk, and docking scores scale with heavy-atom count. By **ligand efficiency**, which `data/docking_results.csv` already computes, FA19 ranks **23rd of 24** — the parent ferulic acid is the markedly more efficient binder.

---

## The DMTA pipeline

| Phase | What was done | Tools | Status in this repo |
|------|----------------|-------|---------------------|
| **Design** | Screen the real 24-compound library (FA1–FA24): properties, drug-likeness, synthesizability, chemical space | RDKit, scikit-learn | ✅ Code + report |
| **Predict (AI/ML)** | ADMET profile (41 endpoints) for all 24 + a COX-2 QSAR potency model | ADMET-AI, ChEMBL, scikit-learn | ✅ Notebooks + figures |
| **Test (dock)** | Dock the whole library into COX-2 (PDB 3LN1) + cross-check the MOE score | AutoDock Vina, Meeko | ⚠️ Results in `data/docking_results.csv`; notebooks committed unexecuted |
| **Analyse (MD)** | 50 ns MD of the FA19–COX-2 complex; RMSD, Rg, H-bond occupancy | YASARA, matplotlib | ✅ Analysis + figures |
| **Make** | Green-chemistry, microwave-assisted, one-pot synthesis; NMR + FTIR confirmation | Wet lab, NMR / FTIR | ✅ Documented + figure |

---

## What's in here

```
FA-Pipeline/
├── README.md
├── requirements.txt
├── FA19_portfolio_case_study.pdf       # ⭐ the full end-to-end case study
├── FA19_virtual_screening_report.pdf   # screening deep-dive (generated from output)
├── src/
│   ├── screen.py                 # library + descriptors + drug-likeness funnel + ranking
│   ├── plots.py                  # property figures + PCA chemical space + Butina clustering
│   ├── build_report.py           # assembles the screening-report PDF
│   ├── md_analysis.py            # parses YASARA trajectory -> RMSD/Rg/H-bond figures + stats
│   ├── synthesis_optimization.py # yield-optimization figure from wet-lab data
│   ├── build_portfolio.py        # assembles the full portfolio case-study PDF
│   └── qsar_template.py          # supervised ML scaffold (needs labelled ChEMBL data)
├── notebooks/
│   ├── Batch_Docking_Library_Vina.ipynb      # dock ALL 24 into COX-2, ranked  ⭐
│   ├── Molecular_Docking_Tutorial_OpenSource.ipynb  # learn docking from scratch
│   ├── ADMET_profiling_ADMET-AI.ipynb         # 41 ADMET endpoints (executed)
│   ├── QSAR_COX2_v2_PubChem_REST.ipynb        # COX-2 potency model (executed)
│   └── GROMACS_MD_simple.ipynb                # GROMACS reference run on lysozyme (1AKI) — NOT the FA19 system
├── data/
│   ├── library.csv               # the real FA1–FA24 SMILES
│   ├── screening_results.csv     # full descriptor + filter + score table
│   ├── chemical_space.csv        # PCA coordinates + cluster assignments
│   ├── summary.json
│   └── md_summary.json           # MD stability + H-bond statistics
└── figures/                      # all generated figures (screening, ADMET, MD, synthesis)
```

---

## Reproduce it

```bash
pip install -r requirements.txt
python src/screen.py        # -> data/screening_results.csv, summary.json  (reads data/library.csv)
python src/plots.py         # -> figures/*.png, chemical_space.csv
python src/build_report.py  # -> FA19_virtual_screening_report.pdf
python src/md_analysis.py   # -> MD figures + data/md_summary.json   (needs the YASARA .tab)
python src/synthesis_optimization.py  # -> figures/make1_yield_optimization.png
python src/build_portfolio.py         # -> FA19_portfolio_case_study.pdf
```

`screen.py` reads `data/library.csv` directly (columns `id, smiles`, optional `name, klass`), so swapping in a different library needs no code change. The ADMET, QSAR, and docking notebooks run in Google Colab.

---

## Results — Design & Test

The real 24-compound library (FA1–FA24): a hydrocinnamic acid (FA1), a series of cinnamic acid derivatives (FA2–FA19, including the parent acids, alkyl esters, and phenolic acylations), and benzoxazine-fused analogues (FA20–FA24). All were profiled and pushed through a transparent screening funnel.

**Headline finding:** **22 of 24 compounds clear the drug-likeness gate** (≤1 Lipinski violation, Veber-compliant, no PAINS alerts). The two exceptions — **FA2 (caffeic acid, whose catechol is a known PAINS motif) and FA24 (an N-aryl benzoxazine)** — are flagged by PAINS, *not* by physicochemical rules. The lead **FA19 ranks #15 of 24 on drug-likeness alone** (QED 0.50, SA score 1.85, 0 Lipinski violations); the benzoxazines (FA20–FA23) top the drug-likeness ranking.

> **Read this carefully.** FA19 is neither the most drug-like molecule (15th of 24 by DrugLikeScore) nor the strongest binder (8th of 24 by affinity in `data/docking_results.csv`); the top five of the drug-likeness ranking in `data/summary.json` — FA23, FA21, FA22, FA20, FA1 — does not include it. It was carried into synthesis because it was the compound this group had already predicted, not because the funnel selected it.

| Property | FA19 | Library context |
|---|---|---|
| Molecular weight | 328 Da | within Ro5 |
| cLogP | 3.0 | within Ro5 |
| QED (RDKit, default) | 0.50 | mid-pack (#15/24) |
| SA score (1 easy – 10 hard) | 1.85 | highly synthesizable |
| Lipinski violations | 0 | passes gate |
| PAINS / Brenk alerts | 0 / 2 | both Brenk hits are design features: the cinnamate Michael acceptor (`Michael_acceptor_1`) intrinsic to ferulic acid, and the `phenol_ester` deliberately introduced. The gate screens PAINS only. |

**Chemical space (PCA + Butina):** PC1+PC2 capture ~44% of variance; clustering resolves 5 chemotype families. Celecoxib (reference COX-2 inhibitor) lies far from every derivative — the ferulic series is **structurally distinct from the coxib chemotype**. Distance in a 2-component PCA of fingerprint space is not evidence of novelty in the patent or literature sense.

| | |
|:--:|:--:|
| ![properties](figures/fig1_property_distributions.png) | ![qed vs sa](figures/fig2_qed_vs_sa.png) |
| Property distributions (FA19 dashed) | Drug-likeness vs. synthesizability |
| ![pca](figures/fig3_chemical_space_pca.png) | ![ranking](figures/fig4_ranking.png) |
| Chemical space (PCA on Morgan FPs) | Candidate ranking (top 15) |

➡️ **Full write-up: [`FA19_virtual_screening_report.pdf`](FA19_virtual_screening_report.pdf)**

---

## Predicted properties (AI / ML)

Two machine-learning layers complement the physics-based screening and docking.

**ADMET profile — all 24 molecules** ([`notebooks/ADMET_profiling_ADMET-AI.ipynb`](notebooks/ADMET_profiling_ADMET-AI.ipynb)). ADMET-AI (Chemprop graph neural networks trained on the Therapeutics Data Commons) predicts 41 endpoints — solubility, permeability, BBB, CYP inhibition, hERG, AMES, DILI, clearance — each reported as a **percentile vs. approved drugs**. For FA19: good Caco-2 permeability and oral-bioavailability percentiles, low BBB (appropriate for a peripheral COX-2 target), with **low aqueous solubility (≈17th percentile)** as a developability flag; the full 41-endpoint profile, toxicity classifiers included, is in the notebook.

| | |
|:--:|:--:|
| ![admet heatmap](figures/admet_heatmap_library.png) | ![fa19 admet](figures/admet_fa19_profile.png) |
| Library-wide ADMET percentiles (all 24) | FA19 ADMET profile |

**COX-2 QSAR potency model** ([`notebooks/QSAR_COX2_v2_PubChem_REST.ipynb`](notebooks/QSAR_COX2_v2_PubChem_REST.ipynb)). A Random-Forest model trained on **4,211 unique ChEMBL COX-2 compounds** (Morgan fingerprints; 5,946 exact-IC50 records, of 8,504 ChEMBL matches, deduplicated to one median pIC50 per molecule) reaches **random-split 5-fold CV R² = 0.60 (RMSE 0.76 pIC50)** — a figure a congeneric training set inflates, because near-twins leak across the folds. It predicts FA19 at **pIC50 ≈ 5.1**, and places FA19 **inside the applicability domain** (max Tanimoto to training set 0.51), so the prediction is an interpolation rather than an extrapolation.

> Honest note: report the **scaffold-split** R² (not just the random-split 0.60) for any formal claim, and remember predictions prioritise experiments — they don't replace assays.

---

## Docking (Test)

**Whole-library batch docking** ([`notebooks/Batch_Docking_Library_Vina.ipynb`](notebooks/Batch_Docking_Library_Vina.ipynb)) docks **all 24 compounds** into COX-2 (PDB 3LN1) with AutoDock Vina in one pass, ranks them by affinity and ligand efficiency, and merges the result with the drug-likeness table to give the complete funnel (clean *and* binds). This is the practical, dependable workhorse — pure CPU, no fragile binary.

![docking ranking](figures/dock1_library_ranking.png)

**Real results (all 24 docked, no failures):** affinities span −6.85 to −9.14 kcal/mol. **FA19 docks at −8.2 kcal/mol (rank #8 of 24), 0.1 kcal/mol from the MOE −8.3.** Agreement between two scoring functions is reassuring, but it is not validation: without the celecoxib redock below, this protocol is unverified. The strongest binders are the benzoxazines (FA20–23) and the bulky benzoyl esters (FA16–18) — an ordering that tracks molecular size; see the Correction above. Ligand efficiency (affinity ÷ heavy atoms) reshuffles the order — the smaller acids (e.g. FA2) are most efficient per atom — which is why both metrics are reported in [`data/docking_results.csv`](data/docking_results.csv).

The batch notebook contains a **celecoxib redocking positive control** cell — but it has **not been executed**, so no redock RMSD exists in this repository. Until it is run, the docking protocol here is unverified, and the affinities above come from a run the committed notebook does not reproduce, because that notebook is committed unexecuted.

---

## Molecular dynamics (Analyse)

The FA19–COX-2 complex was simulated for **50 ns** in YASARA (501 frames). `src/md_analysis.py` parses the trajectory export and produces the stability and interaction analysis.

**The complex is stable across the simulated trajectory:**

| Metric (10–50 ns) | Value |
|---|---|
| Cα RMSD | 1.47 ± 0.17 Å |
| Backbone RMSD | 1.49 ± 0.16 Å |
| Ligand internal RMSD | 1.77 ± 0.17 Å |
| Ligand drift (vs receptor) | 3.17 ± 0.43 Å |
| Radius of gyration | 24.28 ± 0.16 Å |

FA19 maintains hydrogen bonds to the **canonical COX active-site triad**: **Arg120 (95%)**, **Tyr355 (88%)**, **Ser530 (80%)**. Arg120/Tyr355 are the constriction-site residues that anchor carboxylate inhibitors; Ser530 is the residue aspirin acetylates. FA19's own carboxylic acid is the anchor, and the contacts hold for the great majority of the trajectory. All three residues are conserved between COX-1 and COX-2, so this pattern does not distinguish the isoforms — and **Arg513**, which lines the COX-2-specific side pocket, is contacted **0.6%** of the time.

| | |
|:--:|:--:|
| ![md panel](figures/md1_stability_panel.png) | ![hbonds](figures/md2_hbond_occupancy.png) |
| 50 ns stability: RMSD, Rg, H-bond occupancy | Active-site H-bond triad |

*Per-residue RMSF was not in this trajectory export; it can be added from the residue-level YASARA output if needed.*

---

## Synthesis (Make)

The condensation route originated at **Hoshi University (Japan)** (pyrrolidine, conventional, ~82% crude) and was **transferred to Universitas Airlangga (Indonesia)** as a green, **microwave-assisted, one-pot Doebner condensation**. `src/synthesis_optimization.py` plots the optimization campaign.

**Key insight:** adding **pyridine** as a co-solvent drove the reaction to completion (eliminating residual 4-formyl starting material, tracked by TLC). Tuning time and a brief aqueous suspension pushed crude yield to **93% in a 20-minute reaction** — beating the conventional reference while cutting reaction time from hours to minutes.

![yield optimization](figures/make1_yield_optimization.png)

**Structural confirmation (¹H NMR, 399.78 MHz, CDCl₃):** the two vinyl doublets at δ 7.76 and 6.43 with **J = 16 Hz confirm the trans (E) configuration**; para-coupled aromatic doublets at 8.17 / 6.99 (J = 8 Hz) confirm the 4-methoxybenzoyl ring; two methoxy singlets (3.91 / 3.86) confirm both OMe groups. **FTIR** corroborates: ester C=O ~1724 cm⁻¹, conjugated acid C=O ~1685 cm⁻¹ with broad O–H, aromatic/conjugated C=C ~1602/1514 cm⁻¹, ester C–O–C ~1160–1260 cm⁻¹, and a trans-alkene band ~980 cm⁻¹.

*Note: 93% is crude yield; isolated/pure yield after recrystallization is lower (~17% in one entry) and is the main process-optimization target.*

---

## Methods & reproducibility

- **Descriptors:** RDKit — MW, cLogP, HBD/HBA, TPSA, rotatable bonds, aromatic rings, fraction Csp3, molar refractivity, QED.
- **Filters:** Lipinski Ro5, Veber, Egan; PAINS (480 filters) + Brenk via RDKit FilterCatalog.
- **Synthesizability:** Ertl–Schuffenhauer SA score.
- **Unsupervised ML:** 2048-bit Morgan fingerprints (radius 2) → PCA + Butina clustering (Tanimoto cutoff 0.45); Tanimoto similarity to celecoxib for novelty benchmarking.
- **Determinism:** fixed seeds (PCA `random_state=0`, fingerprint params, composite-score weights documented in code). Re-running reproduces the tabulated numbers; the committed figures and PDFs were rendered under different library versions, so they are not byte-identical to a fresh run.

---

## Honest limitations

- **QED method matters.** RDKit default QED for FA19 is ~0.50. A different tool/weighting can give other numbers (e.g. 0.74); always state the method behind any reported value.
- **No experimental bioactivity.** Predicted properties are not assays. `qsar_template.py` is a ready scaffold for a supervised COX-2 model but requires labelled data (e.g. ChEMBL IC50).
- **Docking ≠ proof of activity.** It prioritises; MD and, ultimately, wet-lab assays substantiate.

---

## Roadmap

- [x] Dock the full 24-compound library
- [ ] Run the celecoxib redocking control; confirm RMSD < 2 Å
- [x] Add YASARA MD analysis (RMSD, Rg, H-bond occupancy)
- [x] Document synthesis + NMR/FTIR confirmation
- [ ] Add per-residue RMSF from residue-level YASARA export
- [ ] In vitro COX-2 inhibition + selectivity assays; cytotoxicity in breast-cancer lines
- [ ] Process optimization to improve isolated (not just crude) yield
- [x] Train QSAR model on ChEMBL COX-2 data
- [ ] Re-train it with a scaffold split and report that R² instead

---

## About

Built by a pharmacist transitioning into computational medicinal chemistry, to demonstrate the ability to run a complete in-silico-to-wet-lab drug-discovery workflow. Computational stack: **Python, RDKit, scikit-learn, AutoDock Vina, YASARA, MOE.**

*License: MIT.*
