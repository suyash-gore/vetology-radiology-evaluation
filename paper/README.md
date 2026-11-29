# Manuscript workspace

**Current manuscript:** `Research_Paper_Final_Candidate_v1.0.md` is the canonical source. It is a **final-content candidate, and author approval is required. It is not submission-ready.** v0.9 was the baseline, and all earlier drafts (v0.1–v0.9) are kept unchanged.

The manuscript uses a neutral, single-column scholarly layout. No target journal has been selected, so compliance with any publisher or journal is not claimed.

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

- **Abstract:** 189 words.
- **Main narrative:** 4,290 words, measured from Introduction to Conclusion with headings included. The count excludes tables, captions, declarations, references, appendices and S1.
- **Statistics:** reproduced from the confidential bundle with output identical to the committed values except for the timestamp. Every manuscript table and Supplementary Table S1 was checked against `07_statistical_results.json`: 150 automated checks, 0 mismatches. No number was changed.
- **Length:** the DOCX has 26 pages in total, with the main text through Acknowledgements on pages 1–19. The 6–10-page target is not met (decision D1 is still open).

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
- [ ] The author confirmations listed in `AUTHOR_CONFIRMATIONS_REQUIRED.md`: affiliation/ORCID, ethics particulars, funding, competing interests, AI-use wording, acknowledgement consent and permission to publish the prompts.
- [ ] D-A: the Canine Thorax primary-batch decision is open. Common-batch rescoring remains exploratory.
- [ ] Choice of target journal and application of its instructions (length, references, declarations, figure formats).
- [ ] D1: the length target.
- [ ] Model snapshot identifiers. These were not recorded and are probably unrecoverable.
- [ ] FLAIR Appendix S1 has not been retrieved, so no compliance claim is made. Seven sources are verified only at abstract or metadata level.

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
