# Week 9 Presentation: Evidence Map

This map lists every numerical claim in the presentation (`presentation/week_09/index.html`) and the spoken script (`presentation/week_09/scripts/presentation_script.md`), with its source and verification status.

**Status key**
- **V-QA**: checked automatically during the Week 9 QA, against the committed manuscript and evidence registers and by recomputation (for example, sensitivity = TP/(TP+FN)).
- **VW**: the register records that the value was verified in Week 8 against the original evaluation workbooks and prediction files in `files-bundle-01.zip`. That bundle is **not** in the repository, so this could not be re-checked against the original workbooks in Week 9.
- **V-REPO**: measured directly from repository files in Week 9 (line counts, test-function counts).
- **D**: documented in project records only, not independently re-verified.
- **AUTH**: author clarification given to the project director (Week 9 Phase 1B).

**Source abbreviations**
- **MS**: `paper/Research_Paper_Final_Candidate_v1.0.md`
- **R02 / R03 / R05 / R06 / R07**: `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/` registers 02 (runs), 03 (confusion matrices), 05 (gaps and provenance), 06 (per-condition results) and 07 (statistics: `.md` and `07_statistical_results.json`)
- **TL**: `docs/testing_log.md`
- **PD**: `docs/project_documentation.md`
- **KB04**: `Vetology_Research_Knowledge_Base/01_ChatGPT_Extractions/KB_04_Week_05_Assignment_Review.docx`
- **KB-TA**: `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/04_Technical_Architecture_and_Reproducibility.md`

## Slide 1: Research question

| Claim | Value | Source | Status |
|---|---|---|---|
| Datasets | 3 (Canine Thorax, Feline Thorax, Canine Abdomen) | MS §4.1, Table 1 | V-QA |
| Reports | 300 (100 per dataset) | MS Table 1 | V-QA |
| Report–condition pairs per reference | 5,100 = 2,000 + 2,100 + 1,000 | MS Table 1 (arithmetic) | V-QA |
| Reference-based evaluations | 10 | MS §4.5; R03 summary count | V-QA; VW |
| Text only, no images analysed | — | MS Scope statement, §4.1, Fig. 1 | V-QA |

## Slide 2: Project evolution

| Claim | Value | Source | Status |
|---|---|---|---|
| Week 4: Canine Thorax, gpt-4.1-mini, CT Master Prompt V1.3, built by hand | — | MS Table 2; PD §6; Phase 1B author chronology | V-QA; AUTH |
| Week 5: Claude Code rebuild, same data, model and prompt (V1.3 byte-identical) | — | PD §10.1, §10.4; DECISION_LOG D-020–D-022 | D (prompt SHA-256 matches MS Appendix A: V-REPO) |
| Week 7 App 1: Canine Thorax, gemini-3.8-flash, V1.3 | — | MS Table 2; R02 RUN-05/06 manifests | V-QA; VW |
| Week 7 App 2: Feline Thorax, gpt-4.1-mini, FT Master V1.2 | — | MS Table 2, Table 1; R02 RUN-07 | V-QA; VW |
| Week 7 App 3: Canine Abdomen, gpt-4.1-mini, CA Master V1.4 | — | MS Table 2, Table 1; R02 RUN-08 | V-QA; VW |
| Five stages | 5 | Phase 1B authoritative chronology | AUTH |
| Prediction batches | 8 (RUN-01 to RUN-08) | R02 summary | VW |
| Canine Thorax: 6 batches, 6 evaluations; Feline Thorax and Canine Abdomen: 1 shared batch, 2 evaluations each | 6 + 1 + 1 = 8 batches; 6 + 2 + 2 = 10 evaluations | MS Table 2; R02 | V-QA |
| Week 8: statistics and manuscript | — | PD §19 | D |

## Slide 3: Methodology

| Claim | Value | Source | Status |
|---|---|---|---|
| First 100 populated records; convenience sample | 100 | MS §4.1 | V-QA |
| Input fields: Findings, Conclusions, Recommendations; IDs, labels and AI-generated fields excluded | — | MS §4.1; PD §2.2 | V-QA |
| Temperature 0; prompts pinned by SHA-256 | 0 | MS §4.4–4.5, Appendix A, C | V-QA |
| Strict JSON, Positive/Negative only; invalid responses retried, never repaired | — | MS §4.2 | V-QA |
| Conditions per report | Canine Thorax 20 · Feline Thorax 21 · Canine Abdomen 10 | MS Table 1, Appendix B | V-QA |
| Canine Thorax used separate batches per reference; Feline Thorax and Canine Abdomen used one shared batch | — | MS §4.5, Fig. 1 | V-QA |
| Slide 3 heading: "Predictions evaluated against two reference workflows." | — | MS §4.3, §4.5 | V-QA (corrected wording; see Change record) |
| Spoken: Feline Thorax and Canine Abdomen scored the same prediction batch against both references; Canine Thorax used separate batches in its primary evaluations, plus an exploratory cross-scoring exercise | RUN-07 → EVAL-11/12; RUN-08 → EVAL-13/14; Canine Thorax RUN-01/02, 03/04, 05/06 separate, with exploratory common-batch rescoring of RUN-03/04 | MS Table 2, §4.5, §5.5; R02; R07 §7 | V-QA |
| Matrix 1 = LLM predictions vs Vetology's original radiologist-derived labels | — | MS §4.3; Phase 1B author clarification | V-QA; AUTH |
| Normal → Negative, Abnormal → Positive | — | Author clarification; MS §4.3 documents the mapping for three Feline Thorax columns only | AUTH (see Limitation 3) |
| Matrix 2: Gore, Tungate and Rathod labelled independently; two-of-three majority | 3 reviewers | MS §4.3; author clarification | V-QA; AUTH (R03 header uses different wording; see Limitation 2) |
| Caveats: reviewers saw Matrix 1; individual files deleted; not radiologist adjudication | — | MS §4.3, §7 | V-QA |
| Sensitivity = TP/(TP+FN); Specificity = TN/(TN+FP); report-level bootstrap 95% intervals | — | MS §4.6 | V-QA |

## Slide 4: Results across three datasets (confusion matrices)

Cell order on the slide is TP, FN / FP, TN: rows are the reference label and columns the model prediction.

| Dataset · reference | Eval | TP | FN | FP | TN | Sensitivity | Specificity | Source | Status |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Canine Thorax · M1 (Week 5) | EVAL-05 | 126 | 923 | 35 | 916 | 12.01% | 96.32% | MS Table 3a; R03; R07 §1 | V-QA; VW |
| Canine Thorax · M2 (Week 5) | EVAL-06 | 126 | 32 | 36 | 1,806 | 79.75% | 98.05% | MS Table 3a; R03; R07 §1 | V-QA; VW |
| Feline Thorax · M1 | EVAL-11 | 29 | 505 | 37 | 1,529 | 5.43% | 97.64% | MS Table 3b; R03; R07 §1 | V-QA; VW |
| Feline Thorax · M2 | EVAL-12 | 58 | 59 | 8 | 1,975 | 49.57% | 99.60% | MS Table 3b; R03; R07 §1 | V-QA; VW |
| Canine Abdomen · M1 | EVAL-13 | 34 | 246 | 23 | 697 | 12.14% | 96.81% | MS Table 3c; R03; R07 §1 | V-QA; VW |
| Canine Abdomen · M2 | EVAL-14 | 53 | 28 | 4 | 915 | 65.43% | 99.56% | MS Table 3c; R03; R07 §1 | V-QA; VW |

For all six rows, Week 9 QA checked that the counts match MS and R03, that they sum to the stated pairs (2,000 / 2,100 / 1,000), and that sensitivity and specificity recompute exactly.

| Claim | Value | Source | Status |
|---|---|---|---|
| Specificity at least 96% (six shown; also all ten evaluations) | 96.32–99.60% shown; ≥ 96.00% across all ten | MS §5.1 | V-QA |
| Matrix 1 sensitivity 5–12% (spoken) | 5.43–12.14% for the six shown | MS Table 3 | V-QA |
| Matrix 2 sensitivity about 50–80% (spoken) | 49.57–79.75% | MS Table 3 | V-QA |
| Paired Matrix 2 − Matrix 1 sensitivity, Feline Thorax (shared batch RUN-07) | +44.1 pp (+44.14; 95% CI +33.45 to +54.38) | MS Table 4; R07 §3 | V-QA |
| Paired Matrix 2 − Matrix 1 sensitivity, Canine Abdomen (shared batch RUN-08) | +53.3 pp (+53.29; 95% CI +43.82 to +62.76) | MS Table 4; R07 §3 | V-QA |
| Canine Thorax, **exploratory** cross-scoring of one Week 5 batch (RUN-03) | +67.1 pp (+67.10; 95% CI +60.62 to +73.30) | MS Table 4, §5.5; R07 §7 | V-QA (labelled exploratory on the slide and in the script) |
| Matrix 1 marks 3.5–6.6× as many pairs Positive | 1,049/158 = 6.64; 534/117 = 4.56; 280/81 = 3.46 | MS Table 1, §5.2 | V-QA |
| Cohen's κ between references | 0.03–0.13 (0.069 / 0.031 / 0.129) | MS Table 5; R07 §4 | V-QA |
| Positive agreement between references | 12–24% (19.72 / 11.98 / 23.82%) | MS Table 5; R07 §4 | V-QA |

## Slide 5: Model failures

| Claim | Value | Source | Status |
|---|---|---|---|
| Matrix 1 FN vs FP, Canine Thorax | 923 vs 35 | MS Table 3a (EVAL-05) | V-QA; VW |
| Matrix 1 FN vs FP, Feline Thorax | 505 vs 37 | MS Table 3b (EVAL-11) | V-QA; VW |
| Matrix 1 FN vs FP, Canine Abdomen | 246 vs 23 | MS Table 3c (EVAL-13) | V-QA; VW |
| Matrix 2 FN 32 · 59 · 28; FP 36 · 8 · 4 | — | MS Table 3 (EVAL-06/12/14) | V-QA; VW |
| Feline Thorax esophagitis detected | 0 of 59 reference positives | MS Table S1 (EVAL-11); R06; MS Table 6 | V-QA; VW |
| Feline Thorax pneumonia detected | 0 of 51 | MS Table S1 (EVAL-11); R06; MS Table 6 | V-QA; VW |
| Canine Abdomen pancreatitis detected | 2 of 75 (2.7%) | MS Table S1 (EVAL-13); R06; MS Table 6 | V-QA; VW |
| Feline Thorax: 66 Positive predictions in 2,100 pairs; 10 of 21 conditions never predicted Positive | 66; 10 | MS §5.1 ("66 positive predictions, covering 11 of 21 conditions"); S1 Pred+ column summed in QA | V-QA |
| Possible explanations (information not in the text, threshold differences, Feline Thorax uncertainty rule confounded, errors in either reference) | — | MS §6.1, §6.3, §7 | V-QA (presented as hypotheses) |

## Slide 6: Manual coding vs Claude Code

| Claim | Value | Source | Status |
|---|---|---|---|
| Week 4 source modules / lines | 12 / 1,535 | Counted in `src/week_04` (non-test `.py` files); matches KB-TA §1.1 | V-REPO |
| Week 4 test functions | 21 | `def test_` count in `src/week_04`; matches KB-TA §1 | V-REPO |
| Week 5 source modules / lines | 20 / 3,173 | Counted in `src/week_05`; matches KB-TA §1.1 | V-REPO |
| Week 5 test functions | 338 | `def test_` count in `src/week_05`; TL 2026-11-10 | V-REPO (count of definitions, not a pass claim) |
| Week 4: near-duplicate loaders; separate code paths; prompt not integrity-pinned; Matrix 2 evaluator source never in the repository | — | KB-TA §1; PD §6, §7.1; KB04 | D |
| Week 5: shared loader; SHA-256 prompt checks; fail-fast configuration; strict validation; network-blocked tests | — | PD §10; DECISION_LOG D-021, D-023, D-025; TL 2026-11-10 | D |
| Replay of Week 4 predictions reproduced both delivered matrices | Exact match (two approved Matrix 2 workbook differences) | TL 2026-11-10; PD §11.5 | D: original replay workbooks not available for re-verification |
| 8 corrections to Claude Code's initial plan; 9 approval points (P1–P9) | 8; 9 | KB04 §9.4; KB-TA / KB 02 §6 | D |
| Author challenged the Matrix 2 loader assumption; Matrix 1 case-limit option removed; author ran Windows tests and live batches | — | KB04 Table 17, §9.4 | D |
| Latest Week 5 test log | 338 run: 326 passed, 9 skipped, 3 errors (deleted fixtures) | TL "Automated test suites (documentation review, 2026-11-29)" | D (log record; suite not re-run, per instructions) |
| No claim of better model accuracy or measured time savings | — | R05 §4; KB04 final conclusion | — |

## Slide 7: Business relevance and next steps

| Claim | Value | Source | Status |
|---|---|---|---|
| Human-in-the-loop report-structuring concept (propose → verify → human decides; governed feedback; no automatic retraining) | — | MS §8.3, Figure 3 | V-QA (concept only, labelled as such) |
| "Proposed concept — not implemented, clinically validated or commercially assessed." | — | MS Figure 3 caption | V-QA |
| Applications: retrieval and tagging, caseload analysis, audit and quality dashboards, human-reviewed exports | — | MS §8.3 | V-QA (hypotheses; not measured) |
| Model found only 5–12% of positive conditions against Vetology labels; specificity at least 96% | Matrix 1 sensitivity 5.43–12.20% across all Matrix 1 evaluations; specificity ≥ 96.00% | MS Table 3, §5.1 | V-QA |
| Five priorities | — | MS §8.1, §8.2, §9; director brief | V-QA |

## Spoken-only claims (presenter notes and Q&A)

| Claim | Value | Source | Status |
|---|---|---|---|
| Gemini vs GPT agreement (Canine Thorax only; not accuracy) | 97.0% (M1), 97.2% (M2) | MS Table 7; R03 AGR-01/02 | V-QA; VW |
| Gemini sensitivity lower against Matrix 2 | −15.19 pp | MS Table 7 | V-QA |
| No per-condition McNemar test significant after Holm | 0 of 13 / 0 of 14 | MS Table 7 | V-QA |
| Temperature-0 runs differed | 8–13 of 2,000 pairs | MS Table 8; R07 §6 | V-QA; VW |

## Limitations of this evidence map

1. **Original workbooks are not available.** All confusion counts trace to the manuscript and the Week 8 registers, which record verification against `files-bundle-01.zip`. That bundle is not committed, so the original workbooks could not be re-opened in Week 9.
2. **Matrix 2 wording.** Register 03 describes the Gold Standard as "peer-reviewed and agreed upon after discussion". The presentation follows the manuscript and the author's clarification: independent labelling with a two-of-three majority. The repository documents should be reconciled later.
3. **Normal/Abnormal encoding for Canine Thorax.** This comes from the author's clarification. The repository documents the mapping only for three Feline Thorax columns, and the Canine Thorax source workbooks already contain Positive/Negative values.
4. **Week 4 → Week 5 parity and test results** are documented records (TL, PD, KB04). The test suites and pipeline were not run in Week 9, per instructions.
5. **Rebuild commit hashes** cited in the documentation are not in the current branch history (it was rebuilt in commit `cd48d4b`). No commit hash is shown in the presentation.

## Change record

| Date | Slide | Change | Reason |
|---|---|---|---|
| 2026-11-30 | 3 (heading) | "One set of predictions, scored against two references." → "Predictions evaluated against two reference workflows." | The old heading implied that all three datasets used one shared prediction batch. Only Feline Thorax and Canine Abdomen did; Canine Thorax used separate batches in its primary evaluations (MS §4.5). |
| 2026-11-30 | 3 (presenter notes and script) | Replaced "We scored those predictions twice" with an explicit batch-design statement for each dataset (Feline Thorax and Canine Abdomen shared; Canine Thorax separate, plus exploratory cross-scoring). The spoken list of condition counts was removed, since it is shown on screen, and the remaining sentences were tightened to keep within the 0:50 slot. | Factual precision. No numerical value changed. |
