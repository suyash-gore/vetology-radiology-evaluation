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

The research branch history was rewritten to a new snapshot commit `cd48d4be16ae996d1291fb44e1b318e87fe311b8` parented before the Week 4 commit that introduced the case-level prediction JSON. The case-level JSON was removed from the current tree, and source workbook filenames/hashes were removed from Week 7 run manifests. The rewritten research branch history now starts from `7c9e1ec1f6668bdbdb47967b3826c28f036a4b14`, before the Week 4 case-level artifact was introduced. This does not rewrite other repository branches or external forks/caches; other branches still need a confidentiality scan.

## Verification and limitations

This update is a disclosure/editorial change. No numerical results, confidence intervals, p-values, run identifiers or prompt hashes were intentionally changed. However, the previously reported 150 manuscript-to-statistical-output checks have not yet been rerun against this revised text. They must be rerun after document production.

The previous v1.0 DOCX/PDF were stale. A GitHub Actions build workflow was added to regenerate the editable Word manuscript and review PDF from the canonical Markdown, generate an anonymized peer-review Word copy, and verify required sections/absence of author placeholders. The workflow build and push must be confirmed before claiming the generated files are current. Automated PDF text checks do not replace visual page-by-page inspection.

A limited current-tree audit identified a tracked Week 4 single-case prediction artifact containing a case identifier and case-level model predictions, plus Week 7 run manifests containing source workbook filenames and hashes. The case-level artifact was deleted from the current branch, and source workbook filename/hash fields were removed from the four current Week 7 manifests. The current output directories now retain only run metadata. However, the single-case artifact is still present in an earlier public Git commit (bdb9952c6294), and the GitHub contents API cannot rewrite/purge that historical object. A full history rewrite and verification are therefore required before claiming the public repository is free of previously committed Vetology-derived material.

## Status

**Research manuscript content: updated from the author's confirmations.**  
**Formal submission readiness: not yet certified.**

Remaining tasks: regenerate DOCX/PDF from this canonical Markdown; re-run statistical/text consistency tests; inspect rendered pages; audit current repository and Git history for prohibited data; complete the target journal's forms and obtain editorial determination about ethics requirements.