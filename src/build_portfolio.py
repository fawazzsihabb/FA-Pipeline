#!/usr/bin/env python3
"""Comprehensive portfolio case study: FA19 end-to-end computational + wet-lab drug discovery."""
import json, datetime, os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, Table,
                                TableStyle, PageBreak, HRFlowable, KeepTogether)
from reportlab.lib.utils import ImageReader

import os as _os
R = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
scr = json.load(open(f"{R}/data/summary.json"))
md  = json.load(open(f"{R}/data/md_summary.json"))

NAVY=colors.HexColor("#1f2d4d"); TEAL=colors.HexColor("#2a9d8f")
AMBER=colors.HexColor("#e9a522"); RED=colors.HexColor("#c44536")
LGREY=colors.HexColor("#eef1f5"); DGREY=colors.HexColor("#444")

ss=getSampleStyleSheet()
def St(n,**k):
    p=k.pop("parent",ss["Normal"]); return ParagraphStyle(n,parent=p,**k)
cover_t = St("ct",fontName="Helvetica-Bold",fontSize=24,textColor=NAVY,leading=29,alignment=TA_CENTER)
cover_s = St("cs",fontName="Helvetica",fontSize=12.5,textColor=DGREY,leading=18,alignment=TA_CENTER)
h1 = St("h1",fontName="Helvetica-Bold",fontSize=15,textColor=colors.white,leading=18,
        backColor=NAVY,borderPadding=(6,8,6,8),spaceBefore=16,spaceAfter=9)
h2 = St("h2",fontName="Helvetica-Bold",fontSize=11.5,textColor=TEAL,spaceBefore=9,spaceAfter=3)
body = St("b",fontSize=9.8,leading=14.2,alignment=TA_JUSTIFY,spaceAfter=5)
bullet = St("bu",fontSize=9.8,leading=13.8,leftIndent=12,spaceAfter=2)
cap = St("c",fontSize=8,textColor=colors.grey,alignment=TA_CENTER,spaceBefore=2,spaceAfter=11)
small = St("sm",fontSize=8,leading=10.8,textColor=colors.grey)
kbox = St("kb",fontSize=9.5,leading=13.5,textColor=DGREY,backColor=colors.HexColor("#e9f5f3"),
          borderColor=TEAL,borderWidth=0.8,borderPadding=8,spaceBefore=4,spaceAfter=8)
note = St("n",fontSize=8.8,leading=12.3,textColor=DGREY,backColor=colors.HexColor("#fdf6e7"),
          borderPadding=7,spaceAfter=8)

st=[]
def rule(c=TEAL,w=0.8): st.append(HRFlowable(width="100%",thickness=w,color=c,spaceBefore=3,spaceAfter=8))
def img(p,w):
    iw,ih=ImageReader(p).getSize(); return Image(p,width=w,height=w*ih/iw)

# ============ COVER ============
st.append(Spacer(1,3.2*cm))
st.append(Paragraph("Rational Design, First Synthesis &amp; Computational Evaluation of a Ferulic Acid Derivative Targeting COX-2",cover_t))
st.append(Spacer(1,0.5*cm))
st.append(Paragraph("An end-to-end computational and wet-lab drug-discovery case study",cover_s))
st.append(Spacer(1,0.3*cm))
st.append(Paragraph("Design &nbsp;&rarr;&nbsp; Dock &nbsp;&rarr;&nbsp; Molecular Dynamics &nbsp;&rarr;&nbsp; Green Synthesis &nbsp;&rarr;&nbsp; Characterisation",cover_s))
st.append(Spacer(1,1.4*cm))
box=[["Lead candidate","FA19 — 4-(2-carboxyvinyl)-2-methoxyphenyl 4-methoxybenzoate (C18H16O6)"],
     ["Target","Cyclooxygenase-2 (COX-2), PDB 3LN1"],
     ["Predicted affinity (MOE)","-8.3 kcal/mol  (vs -5.5 parent control); predicted, never measured"],
     ["MD stability (50 ns)",f"Ca RMSD {md['RMSD_Ca_mean_sd'][0]:.2f} A; key H-bonds >80% occupancy"],
     ["Synthesis","Microwave-assisted, one-pot; up to 93% crude yield"],
     ["Author","Pharmacist | Computational Medicinal Chemistry"]]
t=Table(box,colWidths=[4.2*cm,11.3*cm])
t.setStyle(TableStyle([("FONTNAME",(0,0),(0,-1),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),9.5),
    ("TEXTCOLOR",(0,0),(0,-1),NAVY),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("ROWBACKGROUNDS",(0,0),(-1,-1),[LGREY,colors.white]),("TOPPADDING",(0,0),(-1,-1),6),
    ("BOTTOMPADDING",(0,0),(-1,-1),6),("LEFTPADDING",(0,0),(-1,-1),8),
    ("LINEBELOW",(0,0),(-1,-1),0.3,colors.HexColor("#dde3ea"))]))
st.append(t)
st.append(Spacer(1,1.0*cm))
st.append(Paragraph(datetime.date.today().strftime("%B %Y"),cover_s))
st.append(PageBreak())

# ============ EXEC SUMMARY ============
st.append(Paragraph("Executive summary",h1))
st.append(Paragraph(
 "This case study documents the discovery cycle for <b>FA19</b>, a ferulic acid derivative designed to inhibit "
 "cyclooxygenase-2 (COX-2). FA19 is not a new compound: it was designed and computationally evaluated against "
 "COX-1 by this same research group (Tasha, Ekowati, Suzana &amp; Maulana, <i>Pharmacy Education</i> 23(4), "
 "173-179, 2023), which docked it at about -8.28 kcal/mol and proposed it as an anti-thrombotic candidate. That "
 "paper predicted the molecule; it did not make it. <b>The contribution here is the first synthesis of it</b> — "
 "by a green, microwave-assisted route, with the structure confirmed by 1H NMR and FTIR — set inside a complete "
 "computational workflow: a 24-compound library screened in silico, the compound docked into COX-2, and its "
 "complex followed over a 50-nanosecond molecular-dynamics simulation. The project demonstrates a pharmacist "
 "executing a full Design-Test-Analyse-Make (DMTA) workflow end to end. It is a synthesis-and-characterisation "
 "result, not a potency or selectivity result.",body))
st.append(Paragraph(
 f"<b>Key result.</b> FA19 carries a bulky 4-methoxybenzoyl group, introduced with the design intent of occupying "
 f"the COX-2 hydrophobic accessory pocket, and its predicted binding improves from -5.5 to <b>-8.3 kcal/mol</b> "
 f"relative to the parent. Across a 50 ns simulation the protein "
 f"backbone is stable (C-alpha RMSD {md['RMSD_Ca_mean_sd'][0]:.2f} +/- {md['RMSD_Ca_mean_sd'][1]:.2f} A) and the "
 f"ligand maintains hydrogen bonds to the canonical COX active-site residues "
 f"<b>Arg120 ({md['hbond_occupancy_pct'].get('R120','-')}%), Tyr355 ({md['hbond_occupancy_pct'].get('Y355','-')}%) "
 f"and Ser530 ({md['hbond_occupancy_pct'].get('S530','-')}%)</b> — all three conserved between COX-1 and COX-2 — "
 f"while <b>Arg513</b>, the residue lining the COX-2-specific side pocket, is contacted "
 f"{md['hbond_occupancy_pct'].get('R513','-')}% of the time. The trajectory therefore places the ligand in the "
 f"channel both isoforms share, not in the accessory pocket. The molecule is highly synthesizable "
 f"(SA score {scr['lead_SAscore']:.2f}, 0 Lipinski violations) and was prepared at up to <b>93% crude yield</b> "
 f"in a one-pot microwave reaction, establishing wet-lab feasibility for scale-up.",body))

# workflow status table
st.append(Paragraph("Workflow at a glance",h2))
wf=[["Phase","What was done","Headline outcome"],
    ["Design","Virtual screen of 24 derivatives; properties, drug-likeness, chemical space",
     f"{scr['n_pass_prefilter']}/{scr['n_library']} pass drug-likeness gate; FA19 clean + synthesizable"],
    ["Test","Dock into COX-2 (MOE; reproducible AutoDock Vina cross-check)",
     "-8.3 kcal/mol (MOE), -8.2 (Vina, rank 8 of 24); predicted only"],
    ["Analyse","50 ns molecular dynamics of the FA19-COX2 complex (YASARA)",
     "Stable complex; active-site H-bonds held >80% of trajectory"],
    ["Make","Green, microwave-assisted one-pot synthesis; NMR + FTIR",
     "Up to 93% crude; (E)-configuration confirmed by NMR/FTIR"]]
t=Table(wf,colWidths=[2.0*cm,7.0*cm,6.5*cm])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTNAME",(0,1),(0,-1),"Helvetica-Bold"),
    ("TEXTCOLOR",(0,1),(0,-1),TEAL),("FONTSIZE",(0,0),(-1,-1),8.5),("VALIGN",(0,0),(-1,-1),"TOP"),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LGREY]),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#ccd3dc")),
    ("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5),("LEFTPADDING",(0,0),(-1,-1),6)]))
st.append(t)
st.append(PageBreak())

# ============ PHASE 1 DESIGN ============
st.append(Paragraph("Phase 1 &nbsp;|&nbsp; Design — virtual screening",h1))
st.append(Paragraph(
 f"A focused library of {scr['n_library']} ferulic acid derivatives (alkyl/aralkyl esters, amides, phenolic "
 "acylations, bulky aroyl esters, ring-fused analogues) was profiled with RDKit: molecular weight, lipophilicity, "
 "polar surface area, hydrogen-bond counts, drug-likeness (QED), synthetic accessibility, and PAINS/Brenk "
 "structural alerts. Candidates were pushed through a transparent funnel, and 2048-bit Morgan fingerprints "
 "were used for PCA and Butina clustering to map chemical-space diversity.",body))
st.append(Paragraph(
 f"<b>{scr['n_pass_prefilter']} of {scr['n_library']} compounds cleared the drug-likeness gate</b> (&le;1 Lipinski violation, "
 f"Veber-compliant, no PAINS alerts). The lead <b>FA19 ranks #{scr['lead_rank_by_druglikeness']} of "
 f"{scr['n_library']}</b> on drug-likeness alone (QED {scr['lead_QED']:.2f}, SA score {scr['lead_SAscore']:.2f}, "
 f"{scr['lead_Lipinski_violations']} Lipinski violations).",body))
st.append(Paragraph(
 f"<b>FA19 is neither the most drug-like compound in the library nor the strongest binder.</b> It ranks "
 f"8th of {scr['n_library']} by docked affinity, and the top five of the drug-likeness ranking "
 f"(FA23, FA21, FA22, FA20, FA1) does not include it. "
 f"It was carried into synthesis because it was the compound this group had already predicted, not because the "
 f"funnel selected it. In chemical space the ferulic series sits far from celecoxib, so it is structurally "
 f"distinct from the coxib chemotype; distance in a two-component PCA of fingerprints is not, on its own, "
 f"evidence of novelty.",kbox))
st.append(KeepTogether([
    Table([[img(f"{R}/figures/fig2_qed_vs_sa.png",7.4*cm),
            img(f"{R}/figures/fig3_chemical_space_pca.png",7.4*cm)]],
          colWidths=[7.6*cm,7.6*cm]),
    Paragraph("Left: drug-likeness vs. synthesizability (FA19 starred). "
              "Right: PCA chemical space; FA19 (star) clusters with bulky aroyl esters, far from celecoxib (diamond).",cap)]))
st.append(Paragraph("Full screening methodology and the complete ranked table are in the companion "
                    "<font face='Courier'>FA19_virtual_screening_report.pdf</font>.",small))

# ============ PHASE 2 TEST ============
st.append(Paragraph("Phase 2 &nbsp;|&nbsp; Test — molecular docking",h1))
st.append(Paragraph(
 "COX-2 selectivity is conventionally attributed to a hydrophobic accessory pocket that COX-1 lacks, and FA19 was "
 "designed so that its 4-methoxybenzoyl group would reach into that pocket. That was the design intent; it is not "
 "a result. Docking in MOE (Molecular Operating Environment) lowered the "
 "predicted binding energy from approximately <b>-5.5 kcal/mol</b> for the parent control to <b>-8.3 kcal/mol</b> "
 "for FA19 — a substantial gain, consistent with the added bulk as much as with any specific pocket contact. "
 "<b>No selectivity evidence exists in this work: COX-1 was never docked here.</b> The group's earlier COX-1 "
 "score for the same compound (about -8.28 kcal/mol) came from a different program under a different protocol, "
 "so the two values cannot be subtracted into a selectivity ratio.",body))
st.append(Paragraph(
 "To avoid depending on a single commercial score, the binding was cross-checked with a reproducible, "
 "open-source <b>AutoDock Vina</b> pipeline (PDB 3LN1; grid box defined from the co-crystallised celecoxib). "
 "The protocol embeds a <b>celecoxib redocking positive control</b> — recovering the crystallographic pose "
 "(RMSD &lt; 2 A) would be the evidence that the docking set-up is trustworthy before any FA19 number is "
 "interpreted — but <b>that control has never been executed, so no redock RMSD exists in this repository and the "
 "protocol remains unverified</b>. Because Vina and MOE use different scoring functions, agreement within roughly "
 "1 kcal/mol is the meaningful criterion, not an identical value. Run across the full 24-compound library, the "
 "open-source pipeline placed "
 "<b>FA19 at -8.2 kcal/mol (rank 8 of 24)</b> &mdash; within 0.1 kcal/mol of the MOE -8.3 &mdash; with the "
 "benzoxazines and bulky benzoyl esters as the strongest binders. Agreement between two scoring functions is "
 "reassuring, but it is not validation. The batch notebook "
 "(<font face='Courier'>Batch_Docking_Library_Vina.ipynb</font>) is committed unexecuted and "
 "runs end to end on Google Colab.",body))

# ============ PHASE 3 ANALYSE (MD) ============
st.append(PageBreak())
st.append(Paragraph("Phase 3 &nbsp;|&nbsp; Analyse — molecular dynamics",h1))
st.append(Paragraph(
 f"The FA19-COX2 complex was simulated for <b>{md['sim_length_ns']:.0f} ns</b> in YASARA "
 f"({md['frames']} frames, {md['frame_spacing_ps']:.0f} ps spacing). Docking gives a static snapshot; molecular "
 "dynamics tests whether the predicted binding survives thermal motion and solvation. The complex stayed intact over the run.",body))
mtab=[["Metric","Mean +/- SD (10-50 ns)","Interpretation"],
      ["C-alpha RMSD",f"{md['RMSD_Ca_mean_sd'][0]:.2f} +/- {md['RMSD_Ca_mean_sd'][1]:.2f} A","stable protein fold"],
      ["Backbone RMSD",f"{md['RMSD_backbone_mean_sd'][0]:.2f} +/- {md['RMSD_backbone_mean_sd'][1]:.2f} A","no large conformational drift"],
      ["Ligand internal RMSD",f"{md['ligand_conf_mean_sd'][0]:.2f} +/- {md['ligand_conf_mean_sd'][1]:.2f} A","ligand conformation stable"],
      ["Ligand drift (vs receptor)",f"{md['ligand_drift_mean_sd'][0]:.2f} +/- {md['ligand_drift_mean_sd'][1]:.2f} A","settles into a stable pose"],
      ["Radius of gyration",f"{md['RadGyration_mean_sd'][0]:.2f} +/- {md['RadGyration_mean_sd'][1]:.2f} A","compact, no unfolding"]]
t=Table(mtab,colWidths=[4.5*cm,4.8*cm,6.2*cm])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),TEAL),("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),9),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LGREY]),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#ccd3dc")),
    ("TOPPADDING",(0,0),(-1,-1),4),("BOTTOMPADDING",(0,0),(-1,-1),4),("LEFTPADDING",(0,0),(-1,-1),6)]))
st.append(t); st.append(Spacer(1,6))
st.append(Paragraph(
 f"<b>The hydrogen-bond pattern places FA19 in the channel both isoforms share.</b> It maintains hydrogen bonds to "
 f"<b>Arg120 ({md['hbond_occupancy_pct'].get('R120','-')}%)</b> and <b>Tyr355 ({md['hbond_occupancy_pct'].get('Y355','-')}%)</b> "
 f"— the constriction-site residues that anchor carboxylate-bearing inhibitors — and to <b>Ser530 "
 f"({md['hbond_occupancy_pct'].get('S530','-')}%)</b>, the catalytic serine acetylated by aspirin. FA19's own "
 "carboxylic acid is the anchor, recapitulating the canonical COX binding mode and holding it for the great "
 f"majority of the trajectory. All three residues are conserved between COX-1 and COX-2, and <b>Arg513</b> — "
 f"which lines the COX-2-specific side pocket (His513 in COX-1) — is contacted "
 f"{md['hbond_occupancy_pct'].get('R513','-')}% of the time, so this trajectory does not support the "
 f"accessory-pocket rationale behind the design.",kbox))
st.append(img(f"{R}/figures/md1_stability_panel.png",15.5*cm))
st.append(Paragraph("Molecular-dynamics summary: (a) protein backbone RMSD, (b) ligand drift vs. internal "
                    "conformation, (c) radius of gyration, (d) protein-ligand hydrogen-bond occupancy.",cap))
st.append(Paragraph("Note: per-residue RMSF was not part of this trajectory export; it can be added from the "
                    "residue-level YASARA output if a flexibility profile is required.",small))

# ============ PHASE 4 MAKE ============
st.append(PageBreak())
st.append(Paragraph("Phase 4 &nbsp;|&nbsp; Make — green synthesis &amp; characterisation",h1))
st.append(Paragraph(
 "The condensation route was originally established at <b>Hoshi University (Japan)</b> using pyrrolidine under "
 "conventional conditions (about 82% crude). The chemistry was <b>transferred to Universitas Airlangga "
 "(Indonesia)</b> and re-developed as a green, <b>microwave-assisted, one-pot Doebner condensation</b> of the "
 "4-methoxybenzoyloxy-methoxybenzaldehyde with malonic acid.",body))
st.append(Paragraph(
 "<b>The key optimisation insight</b> was that adding <b>pyridine</b> as a co-solvent drove the reaction to "
 "completion, eliminating residual 4-formyl starting material (tracked by TLC). Tuning time, base equivalents, "
 "and a brief aqueous suspension then pushed the crude yield to <b>93% in a 20-minute reaction</b> — exceeding "
 "the conventional reference while cutting reaction time from hours to minutes.",body))
st.append(img(f"{R}/figures/make1_yield_optimization.png",13.5*cm))
st.append(Paragraph("Crude-yield optimisation across the microwave campaign. E2 (morpholine only, des-methoxy "
                    "analogue) left starting material unreacted; pyridine addition (E3 onward) drove completion. "
                    "E3 also gave 17.1% pure material after recrystallisation. Dashed line: Hoshi conventional route.",cap))

st.append(Paragraph("Structural confirmation",h2))
st.append(Paragraph(
 "The product structure and (E)-geometry were confirmed by <super>1</super>H NMR (399.78 MHz) and FTIR. "
 "The diagnostic signals below are taken from the purified material (CDCl3); coupling constants are calculated "
 "directly from the spectrum.",body))
nmr=[["Chemical shift (ppm)","Multiplicity / J","Assignment"],
     ["8.17","d, J = 8 Hz (2H)","benzoyl ArH ortho to C=O"],
     ["7.76","d, J = 16 Hz (1H)","-CH=CH-Ar (trans)"],
     ["7.17-7.19","m","methoxyphenyl ring H"],
     ["6.99","d, J = 8 Hz (2H)","benzoyl ArH ortho to OCH3"],
     ["6.43","d, J = 16 Hz (1H)","=CH-COOH (trans)"],
     ["3.91 / 3.86","s, s (3H each)","two OCH3 groups"]]
t=Table(nmr,colWidths=[3.6*cm,4.4*cm,7.5*cm])
t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTSIZE",(0,0),(-1,-1),8.8),
    ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,LGREY]),("GRID",(0,0),(-1,-1),0.4,colors.HexColor("#ccd3dc")),
    ("TOPPADDING",(0,0),(-1,-1),3.5),("BOTTOMPADDING",(0,0),(-1,-1),3.5),("LEFTPADDING",(0,0),(-1,-1),6)]))
st.append(t); st.append(Spacer(1,5))
st.append(Paragraph(
 "<b>The two vinyl doublets with J = 16 Hz are decisive: they confirm the trans (E) configuration of the "
 "cinnamoyl double bond.</b> The two para-coupled aromatic doublets (J = 8 Hz) confirm the 1,4-disubstituted "
 "4-methoxybenzoyl ring, and the two methoxy singlets confirm both methoxy groups. (The CDCl3 sample also showed "
 "minor aliphatic impurity peaks, consistent with the lab notes on purification; the DMSO-d6 spectrum gave a "
 "matching aromatic/vinyl pattern.)",body))
st.append(Paragraph(
 "<b>FTIR (purified material)</b> corroborates the structure: an ester carbonyl near <b>1724 cm-1</b>, a "
 "conjugated carboxylic-acid carbonyl near <b>1685 cm-1</b> with a broad O-H envelope (2500-3300 cm-1), "
 "conjugated and aromatic C=C around <b>1602 and 1514 cm-1</b>, ester C-O-C stretches at <b>1160-1260 cm-1</b>, "
 "and a trans-alkene out-of-plane band near <b>980 cm-1</b> — independently consistent with the (E)-configured "
 "aryl-ester product.",body))

# ============ COMMERCIALISATION ============
st.append(PageBreak())
st.append(Paragraph("From bench to pilot — feasibility &amp; scale-up case",h1))
st.append(Paragraph(
 "Taken together, the work supports taking the synthesis to pilot scale and running the first assays; it does not "
 "support a potency or selectivity claim, because neither has been measured. The case rests on three pillars:",body))
for txt in [
 "<b>Developability.</b> FA19 is drug-like by construction: molecular weight 328, cLogP 3.0, zero Lipinski "
 "violations, no PAINS alerts, and a favourable synthetic-accessibility score (1.85). It does carry two Brenk "
 "alerts, both design features: the Michael acceptor intrinsic to the cinnamate (Michael_acceptor_1) and the "
 "deliberately introduced phenol ester (phenol_ester).",
 "<b>Predicted target engagement.</b> The predicted binding is strong (-8.3 kcal/mol in MOE, -8.2 in Vina) and a "
 "50 ns molecular-dynamics simulation shows a stable complex with persistent hydrogen bonds to the canonical COX "
 "active-site residues. Every one of those numbers is computed; no binding, inhibition or cell activity has been "
 "measured.",
 "<b>Manufacturability.</b> The synthesis is green and scalable: a one-pot, microwave-assisted condensation "
 "reaching 93% crude yield in 20 minutes, with a simple aqueous work-up (filtration/washing) and recrystallisation "
 "for purification. Reaction times in minutes (vs. hours by reflux) translate into throughput and energy savings, "
 "and the route has already survived a successful technology transfer between two institutions.",
]:
    st.append(Paragraph("&bull;&nbsp; "+txt,bullet))
st.append(Paragraph(
 "<b>Next development steps</b> would be in vitro COX-2 inhibition and selectivity assays (COX-2 vs COX-1), "
 "cytotoxicity in breast-cancer cell lines, purity/stability characterisation for the pilot batch, and a "
 "process-optimisation study to improve isolated (not just crude) yield through purification.",body))

# ============ LIMITATIONS + METHODS ============
st.append(Paragraph("Honest limitations",h1))
for txt in [
 "<b>No experimental bioactivity.</b> Binding is predicted (docking) and the complex is dynamically stable (MD), "
 "but no IC50, enzyme assay or cell data exist anywhere in this project. These are the necessary next experiments.",
 "<b>QED reporting.</b> The RDKit default QED for FA19 is ~0.50; a different tool/weighting can give other values. "
 "Any reported figure should state its method.",
 "<b>The redock control has not been run.</b> The whole-library Vina docking is done (FA19 -8.2 vs MOE -8.3), but "
 "the celecoxib redocking positive control (RMSD &lt; 2 A) has never been executed, so the docking protocol here "
 "is unverified and its FA19 number must be read with that caveat.",
 "<b>Yield is crude.</b> The headline 93% is crude yield; isolated/pure yield after recrystallisation is lower "
 "(e.g. 17.1% in one entry) and is a clear process-optimisation target.",
 "<b>The affinity gain does not survive size normalisation.</b> The 4-methoxybenzoyl group adds about 134 Da of "
 "bulk and docking scores scale with heavy-atom count; by ligand efficiency FA19 ranks 23rd of 24 in this library, "
 "behind the parent ferulic acid.",
]:
    st.append(Paragraph("&bull;&nbsp; "+txt,bullet))

st.append(Paragraph("Methods &amp; reproducibility",h1))
st.append(Paragraph(
 "<b>Design:</b> RDKit descriptors, QED, Ertl-Schuffenhauer SA score, Lipinski/Veber/Egan filters, PAINS+Brenk "
 "catalogues; Morgan fingerprints (radius 2, 2048 bits) with PCA and Butina clustering (scikit-learn). "
 "<b>Test:</b> MOE docking; reproducible AutoDock Vina + Meeko pipeline on PDB 3LN1 with a celecoxib positive "
 "control cell that has not been executed. <b>Analyse:</b> 50 ns YASARA molecular dynamics; RMSD/Rg/H-bond analysis in Python. "
 "<b>Make:</b> microwave-assisted one-pot Doebner condensation; structure by 1H NMR (399.78 MHz) and FTIR. "
 "All computational code, data, figures, and the (unexecuted) docking notebook are provided in the project "
 "repository. Re-running reproduces the tabulated numbers; the committed figures were rendered under different library versions.",body))
rule(NAVY,1.0)
st.append(Paragraph("Project repository: virtual-screening pipeline (screen.py, plots.py), MD analysis "
 "(md_analysis.py), synthesis figure (synthesis_optimization.py), QSAR scaffold (qsar_template.py), docking "
 "notebook (notebooks/), data/ and figures/. Generated with RDKit, scikit-learn, AutoDock Vina, YASARA, MOE.",small))

doc=SimpleDocTemplate(f"{R}/FA19_portfolio_case_study.pdf",pagesize=A4,
    topMargin=1.5*cm,bottomMargin=1.4*cm,leftMargin=1.7*cm,rightMargin=1.7*cm,
    title="FA19 Drug Discovery Portfolio Case Study",author="")
doc.build(st)
print("Portfolio PDF written.")
