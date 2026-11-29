# Research manuscript update report

**Date:** 29 November 2026  
**Branch:** week-08/research-paper-development  
**Canonical source:** Research_Paper_Final_Candidate_v1.0.md

## Author-confirmed changes incorporated

- Independent researcher; no current institutional affiliation.
- Ethics statement corrected: Vetology programme permission for research use and publication is disclosed separately from institutional ethics approval. No separate institutional ethics approval or exemption was obtained.
- Funding statement records no grant/stipend/financial research funding; one-week Claude Code guest pass was in-kind programme support; later subscription costs were paid by the author.
- Competing-interests statement records no employment, consulting, financial interest or formal affiliation with Vetology/BetterLogic, while disclosing programme participation, data permission and guest pass.
- AI tools statement now covers ChatGPT, NotebookLM and Claude Code and differentiates evaluated models from writing/development tools.
- Acknowledgements updated to Zach Tungate, Akshay Rathod and Atharva Rajadhyaksha; Dr. Parin Candy removed.
- Vetology publication permission for prompts, methodology and supplementary research material is recorded, subject to the data confidentiality exclusions.
- Data availability expressly excludes raw inputs, encoded inputs, manually scored/reference input datasets, case-level records, report text, prediction-level outputs and evaluation workbooks from the manuscript, supplements and public repository.
- Abstract converted to unstructured format for the working journal target.
- Canine Thorax separate-batch and common-batch analyses are both retained and described as complementary; no single analysis is selected to the exclusion of the other.

## Programme confidentiality evidence

The author supplied vetology-free-training-program.html. Its relevant provisions:
- lines 368, 505 and 815: do not upload Vetology data to GitHub; keep data files local;
- line 387: protect Vetology data confidentiality at all times;
- lines 771–774: no patient/clinic identifiers in the paper and no Vetology data files in the repository;
- lines 815–818: confidentiality reiterated in programme rules.

The author's clarification applies the restriction to all source input formats, including raw, encoded and manually scored/reference input files. Only aggregate, non-identifying results are reported.

## Repository confidentiality cleanup

The research branch and all four other visible repository branches (`main`, `week-05/claude-code-rebuild`, `week-07/feline-thorax-and-canine-abdomen`, `week-07/gemini-model-evaluation`) were rewritten as clean snapshot commits parented before the Week 4 commits that introduced case-level prediction artifacts. The case-level prediction JSON and raw case response JSON were removed from all five current branch trees. Week 7 run manifests had source workbook filename/hash metadata removed on branches where those manifests existed. A recursive current-tree check of all five branch heads confirmed that neither case-level JSON file nor any XLSX/XLS/Parquet source dataset file remains in those trees. This does not purge external forks, caches, already-downloaded copies or direct access to unreferenced Git objects retained by GitHub; the repository owner may need GitHub Support if cached historical objects remain accessible.

## Verification and limitations

This update is a disclosure/editorial change. No numerical results, confidence intervals, p-values, run identifiers or prompt hashes were changed. The previously recorded statistical checks (150 manuscript-to-statistical-output checks and 136 independent recomputations) passed with zero mismatches. The later changes were limited to author metadata/disclosures and anonymisation; no numeric table or result text was altered.

The previous v1.0 DOCX/PDF were stale. GitHub Actions successfully regenerated and committed the updated deanonymized DOCX, review PDF and anonymized peer-review DOCX. The workflow reported 27 PDF pages, 10 wide tables arranged across 3 landscape sections, required ethics/AI-use/Supplementary Table S1 text present, and no author-confirmation placeholders. Continuous line numbering is added by the document builder. Automated checks do not replace visual page-by-page inspection.

A limited current-tree audit identified a tracked Week 4 single-case prediction artifact containing a case identifier and case-level model predictions, plus Week 7 run manifests containing source workbook filenames and hashes. The case-level artifact was deleted from the current branch, and source workbook filename/hash fields were removed from the four current Week 7 manifests. The current output directories now retain only run metadata. However, the single-case artifact is still present in an earlier public Git commit (bdb9952c6294), and the GitHub contents API cannot rewrite/purge that historical object. A full history rewrite and verification are therefore required before claiming the public repository is free of previously committed Vetology-derived material.

## Status

**Research manuscript content and declarations: updated.**  
**DOCX, PDF and anonymized DOCX: regenerated and committed by successful GitHub Actions run `46237469270` (29 November 2026); all workflow steps passed, including anonymisation and output verification.**  
**Visible repository branches: current-tree confidentiality scan passed after history rewrites.**  
**Manuscript package: ready.** Author email, supplied postal address and ORCID are included in the identified manuscript; acknowledgements permissions and prior-presentation disclosure are confirmed; editor's reported advice to proceed is recorded without claiming ethics approval. The blinded manuscript build passed its automated leak check. **One journal administration item remains pending:** the Animal Use and Financial Disclosure Form, to be clarified with Wiley when the author returns.

Remaining task: when the author is ready, ask Wiley whether the Animal Use and Financial Disclosure Form should be completed as not applicable for this report-text-only study or may be omitted. Do not claim the journal has waived it before confirmation.