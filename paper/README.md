# Manuscript workspace

**Latest audit:** `FINAL_PRESUBMISSION_AUDIT.md` (29 November 2026). Verdict: **MANUSCRIPT PACKAGE READY; ONE JOURNAL FORM ITEM PENDING**. The only currently identified outstanding administrative item is the journal's Animal Use and Financial Disclosure Form; see `REMINDER_PENDING_WILEY_FORM.md`.

**Current manuscript:** `Research_Paper_Final_Candidate_v1.0.md` is the canonical source. Author factual clarifications have been incorporated. Working target: *Veterinary Radiology & Ultrasound* — Original Investigation. The source Markdown now includes the supplied corresponding-author email and postal address, the Week 5 static-webpage presentation disclosure, and the author's report that the journal editor advised proceeding. The identified DOCX, review PDF and blinded DOCX have been regenerated and committed by successful GitHub Actions run `46237469270`.

The manuscript is a report-text classification pilot, not an image-interpretation or clinical validation study. It transparently states that no separate institutional ethics approval/exemption was obtained and distinguishes this from Vetology programme data-use/publication permission. The manuscript accurately reports that no separate institutional ethics approval/exemption was obtained and records the author's report that the journal editor advised proceeding. This is not represented as institutional approval. The remaining journal-form question is tracked separately.

## Current deliverables

| File | Purpose |
|---|---|
| `Research_Paper_Final_Candidate_v1.0.md` | Canonical manuscript source |
| `Research_Paper_Final_Candidate_v1.0.docx` | Editable Word manuscript, generated from the Markdown |
| `Research_Paper_Final_Candidate_v1.0.pdf` | Review PDF, rendered from the DOCX by LibreOffice: 26 A4 pages, with landscape pages for the wide tables |
| `AUTHOR_CONFIRMATIONS_REQUIRED.md` | Unresolved author decisions and declarations |
| `FINALISATION_REPORT.md` | Commands run, verification results, tool versions and the remaining blockers |
| `tools/render_figures.js`, `tools/build_docx.py` | Document toolchain: SVG to PNG conversion, then Markdown to DOCX (and optionally PDF) |

To rebuild the documents after editing the Markdown:

```bash
node paper/tools/render_figures.js
```

```bash
python paper/tools/build_docx.py paper/Research_Paper_Final_Candidate_v1.0.md --pdf
```

## Current manuscript status

- **Abstract:** unstructured; within the previously reviewed 250-word journal limit.
- **Main narrative:** approximately 4,700 words in the finalisation audit, within the 6,000-word Original Investigation limit.
- **Statistics:** 150 manuscript-to-statistical-output checks and 136 independent recomputations previously passed with zero mismatches. Subsequent changes were author metadata/disclosures and anonymisation tooling; no numerical results were changed.
- **Length:** apply the target journal's current word-count and table/supplement rules at submission.

### Completed
- [x] Evidence reconciliation: all ten evaluations; Tables 1–8 and S1; prompt SHA-256 digests; run manifests; reference metadata checked against Crossref.
- [x] Editorial finalisation:
  - internal revision notes and repository-internal paths removed;
  - run-week labels defined;
  - model access period, unset seed and drift stated;
  - unreported report characteristics stated;
  - potential harms added (FLAIR item 5.2).
- [x] Figures 1 and 3: layout overflow corrected (text was spilling past box borders; the Figure 3 feedback arrow overlapped another line). Wording is unchanged.
- [x] Formatted Word manuscript with embedded figures, native tables, page numbers, landscape sections for wide tables, and a visual check of the rendered PDF.

### Outstanding before external submission
- [x] Author factual clarifications incorporated; see `AUTHOR_CONFIRMATIONS_REQUIRED.md`.
- [x] Working target selected: Veterinary Radiology & Ultrasound — Original Investigation.
- [x] Canine Thorax separate-batch and common-batch analyses both retained and explained.
- [x] Rebuild identified DOCX, PDF and blinded DOCX from current Markdown; GitHub Actions run `46237469270` succeeded and committed the outputs.
- [x] Author email, supplied postal address, ORCID, acknowledgements permissions and prior-presentation disclosure incorporated.
- [x] Blinded-document builder removes author identifiers and ORCID; latest CI anonymisation check passed.
- [ ] **One outstanding journal administration item:** obtain and complete the Animal Use and Financial Disclosure Form, or obtain Wiley's confirmation that it may be omitted/not applicable. See `REMINDER_PENDING_WILEY_FORM.md`.
- Note: model snapshot identifiers were not recorded and may be unrecoverable. FLAIR Appendix S1 was not retrieved; no checklist-compliance claim is made. Some literature sources were checked only at abstract or metadata level.

## Evidence map

| Manuscript element | Evidence file (relative to repository root) |
|---|---|
| Study facts, datasets, prompts and runs | `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/` and `04_Evidence_and_Artifacts/` |
| Confusion counts | `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/03_Confusion_Matrix_and_Metrics_Register.md` |
| Intervals, paired contrasts, agreement and run-to-run analysis | `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_Statistical_Analysis_Results.md` and `07_statistical_results.json` |
| Condition-level tables | `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/06_Per_Condition_Results.md` and Section 8 of the statistical results |
| Literature | `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/09_Literature_Evidence_Matrix.md` and `10_Research_Gap_Assessment.md` |
| Reporting checklist | `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/11_FLAIR_Checklist_Crosswalk.md` |

## Statistical reproducibility

The case-level inputs are confidential and must **never** be committed. Supply the extracted `files-bundle-01` directory at run time:

```bash
python analysis/week08_statistics.py --bundle /path/to/files-bundle-01 --out-md Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_Statistical_Analysis_Results.md --out-json Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_statistical_results.json
python -m unittest analysis/test_week08_statistics.py
```

The script requires `numpy` and `openpyxl`, aborts if any recomputed count differs from the registered value, and uses deterministic seed 20261128.

## Product and business dimension

The paper's differentiating frame has three connected dimensions:

1. **Research:** the measured classification results and the effect of reference-label workflow.
2. **Engineering:** traceability, structured-output validation, reproducibility, reference governance, monitoring and human review.
3. **Product/business:** a potential Vetology service that structures existing report text into searchable condition tags, with a human reviewing and correcting proposed outputs.

The third dimension is a proposed direction only. Clinic workflow value, customer demand, willingness to pay, financial return, regulatory suitability and commercial viability have not been measured. Clearly distinguish demonstrated project outputs, evidence-based implications, proposed product requirements and future validation/commercial assessment.


## Manuscript revision notes

- **v0.7:** consolidation (`CLAUDE_REVIEW_NOTES_v0.7.md`).
- **v0.8:** focused revisions (`CLAUDE_REVIEW_NOTES_v0.8.md`).
- **v1.0:** finalisation pass (`FINALISATION_REPORT.md`).

## Current figures

- `figures/figure_1_study_workflow.svg` — study and evaluation workflow.
- `figures/figure_2_three_dimensions.svg` — research, engineering and product/business framework.
- `figures/figure_3_proposed_vetology_service.svg` — proposed human-in-the-loop Vetology workflow with independent AI verification and governed feedback.

The SVG files are the editable originals. The `.png` files are 2× renderings used in the Word document; regenerate them with `paper/tools/render_figures.js`.
