# Claude Code task — manuscript v0.7 compression and quality pass

**Target branch:** `week-08/research-paper-development`  
**Source manuscript:** `paper/Research_Paper_Draft_v0.6.md`  
**Status document:** `paper/README.md`

## Objective

Complete one consolidated editorial and scientific-consistency pass. Produce v0.7 by reducing the main narrative to the agreed 6–10-page target while preserving all material methods, results, limitations and the distinctive **research + engineering + product/business** framing.

Three SVG figures have already been created and cited in v0.6:
- `paper/figures/figure_1_study_workflow.svg`
- `paper/figures/figure_2_three_dimensions.svg`
- `paper/figures/figure_3_proposed_vetology_service.svg`

Do not recreate them unless you find a substantive error. Check that captions, in-text citations and visual content agree.

## Non-negotiable scientific constraints

1. Do not invent data, credentials, affiliations, ethics metadata, clinical outcomes, customer demand, commercial value, regulatory status or product capabilities.
2. Do not alter any count, metric, interval, statistical result, model identifier, prompt version, date, sample size or reference definition unless a verified evidence file proves the manuscript is wrong. Report discrepancies; do not silently resolve them.
3. Matrix 1 is the original Vetology radiologist-created label set.
4. Matrix 2 is a three-reviewer majority-vote research-team reference. Reviewers annotated independently of one another, were blinded to model outputs, followed written guidance, **but could see Matrix 1 labels**. Preserve the resulting incorporation/anchoring risk.
5. Matrix 2 is not clinical truth, expert consensus, radiologist adjudication or independent of Matrix 1.
6. Individual reviewer files were deleted; inter-reviewer reliability cannot be calculated retrospectively.
7. Samples are the first 100 populated records per dataset, chosen for operational convenience, not random or representative.
8. Prompt-development cases overlapped with evaluation cases. The CA keyword analysis used CaseID and original Findings, Conclusions and Recommendations only, not reference labels.
9. CT separate-batch results and exploratory common-batch rescoring must remain distinct. No primary CT batch is designated; decision D-A remains open.
10. This is report-text classification only. No images were analysed. Do not imply image interpretation, diagnosis, clinical readiness or autonomous clinical use.
11. Product/business ideas are proposals, not measured outcomes. Retain the proposed human-in-the-loop report-structuring concept and staged validation pathway.
12. Sole author: Suyash Kishor Gore. Do not add co-authors.

## Editing requirements

- Target 3,500–4,000 words for the main narrative, excluding tables, references, appendices and Supplementary Table S1. State the exact counting method and word counts in the review notes.
- Abstract must remain 150–200 words (v0.6 is 189 words).
- Keep the three dataset-specific confusion matrix tables (3a–3c) and the key comparison tables.
- Keep the full per-condition Supplementary Table S1.
- Shorten background literature to the most relevant studies; retain the statement that the review is targeted/non-systematic and retain source-verification caveats.
- Consolidate methods without losing sample selection, report fields, excluded inputs, JSON validation, reference workflows, prompt uncertainty rules, prompt/evaluation overlap, batch design, metrics and statistical-setting chronology.
- Preserve reference-set agreement, model comparison and run-to-run results.
- Tighten discussion and limitations, removing repetition but not caveats.
- Retain distinct Research, Engineering and Product/Business subsections. Product section must explain potential Vetology value, a human-in-the-loop clinic-facing report-structuring service, evidence gaps, and a staged validation/commercial-assessment path.
- Keep observed results, interpretations, engineering recommendations, product hypotheses and future work clearly distinguished.
- Keep author–year references until a target journal is selected.

## Evidence checks

Before changing scientific claims or numbers, consult:
- `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_statistical_results.json`
- `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_Statistical_Analysis_Results.md`
- `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/03_Confusion_Matrix_and_Metrics_Register.md`
- `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/06_Per_Condition_Results.md`
- `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/09_Literature_Evidence_Matrix.md`
- `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/10_Research_Gap_Assessment.md`

Check table/figure numbering, captions and cross-references. Do not upgrade literature verification levels or invent DOI metadata. Search for stale or contradictory text, especially old confirmation checklists and any implication that Matrix 2 was blinded to Matrix 1.

## Deliverables

1. `paper/Research_Paper_Draft_v0.7.md` — complete revised manuscript, including appendices and supplementary material.
2. `paper/CLAUDE_REVIEW_NOTES_v0.7.md` — concise record of edits, exact word counts, unresolved issues, any evidence discrepancy and estimated page count if a Word export is possible.
3. Update `paper/README.md` to point to v0.7 and accurately record completed and outstanding work.

Do not overwrite v0.5 or v0.6. Do not commit confidential case-level data, prediction files or evaluation workbooks.

## Verification

If the environment supports it, run:
```bash
python -m unittest analysis/test_week08_statistics.py
```
Do not regenerate statistics unless the confidential input bundle is available and the registered script completes validation.

Finish with a concise summary of changed files, word counts, test results, unresolved author declarations and evidence discrepancies. Do not claim journal-submission readiness.
