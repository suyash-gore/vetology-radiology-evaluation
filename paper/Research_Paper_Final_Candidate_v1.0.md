# Structured Multi-Condition Classification of Veterinary Radiology Report Text with General-Purpose Large Language Models: A Retrospective Comparison Across Three Datasets and Two Reference-Label Workflows

**Author:** Suyash Kishor Gore

**ORCID:** https://orcid.org/0009-0003-0093-9528

**Affiliation:** Independent researcher (no institutional affiliation).

**Corresponding author:** Suyash Kishor Gore; suyashgore.23@gmail.com; Lower Parel, Mumbai, Maharashtra, India, 400013.

**Previous presentation:** A preliminary version of this work was presented as a static webpage during Week 5 of the Vetology Free Training Program.

**Running title:** LLMs for Veterinary Report Text

**Study context:** Vetology Free Training Program.

**Scope.** This study evaluates the **classification of written radiology reports**. The models received report text only. No radiographic images were supplied or analysed, and the work does not evaluate image interpretation, clinical diagnosis or clinical readiness.

---

## Abstract

General-purpose large language models (LLMs) may help structure clinical text, but their performance on veterinary radiology reports is not well characterised. This retrospective pilot evaluated binary multi-condition classification of written veterinary radiology reports and examined dependence on reference-label workflow. GPT-4.1 mini classified 100 reports in each of three task cohorts: Canine Thorax (20 conditions), Feline Thorax (21) and Canine Abdomen (10). Models received only the Findings, Conclusions and Recommendations text; no images were analysed. Predictions were evaluated against original Vetology radiologist-created labels (Matrix 1) and a three-reviewer majority-vote research reference (Matrix 2). Reviewers were blinded to model outputs but could see Matrix 1 labels. Gemini was evaluated on Canine Thorax only. Specificity was at least 96.0% in all ten evaluations. With shared predictions, sensitivity was 5.43% versus 49.57% for Feline Thorax and 12.14% versus 65.43% for Canine Abdomen (Matrix 1 versus Matrix 2). Canine Thorax sensitivity was 12.01% versus 79.75% in separate batches; complementary common-batch rescoring yielded 12.01% versus 79.11%. Reference positive agreement was 12–24% (κ 0.03–0.13). Measured performance depended strongly on the reference-label workflow. Neither reference is established as clinical ground truth, and no clinical validity is implied.

**Keywords:** information extraction; annotation workflow; diagnostic imaging informatics; artificial intelligence; model evaluation

---

## 1. Introduction

Much veterinary clinical information is held in free text, which limits secondary use for research, surveillance and quality assurance (Chang and Chu, 2026). Radiology reports are information-dense, use specialist language and often hedge ("possible", "cannot be excluded"). Converting them into structured condition labels could support case retrieval, audit and dataset construction, but requires handling co-occurring conditions, negation and uncertainty. General-purpose LLMs can be instructed to do this without task-specific training, but their measured performance depends on the reference labels they are compared with.

This pilot examines three connected questions across three veterinary datasets:

- how general-purpose LLMs classify radiology report text;
- how strongly reported performance depends on the reference-label workflow;
- which engineering controls and product implications follow for a possible Vetology report-structuring service.

The product implications are proposals for future validation, not measured outcomes (Figure 2).

## 2. Background and related literature

The literature was identified through a **targeted, preliminary review** of a seed set of publications, with bibliographic metadata checked against DOI records. It is **not a systematic review**. The 23 veterinary studies included by Chang and Chu (2026) have not been screened individually, so the absence of a study below is not evidence that none exists. Verification levels differ by source: four sources were reviewed in full text (relevant sections), five at abstract level and two at metadata level only (see the source-verification table after the References).

**Veterinary clinical text.** A scoping review of information extraction from health records (23 veterinary and 31 human studies) noted that veterinary work more often trained supervised models, whereas human studies increasingly used prompt-based LLMs (Chang and Chu, 2026). Prompt-based veterinary applications include body-condition-score extraction (Fins et al., 2024) and prescription-attribute extraction (Hur et al., 2024). A fine-tuned model, which differs from the prompting studied here, predicted diagnoses from veterinary notes (Jiang et al., 2024). The closest analogue is Wulcan et al. (2025): GPT-4o classified six clinical signs in 250 feline records against the majority of five blinded respondents, with a separate tuning set and designed repeat runs. It reported a median sensitivity of 96.9%, specificity of 97.6% and inter-run κ of 0.98. A veterinary free-text benchmark exists but does not cover radiology reports (Farrell et al., 2025).

**Human radiology reports.** A meta-analysis of 28 studies reported pooled NLP extraction sensitivity of 91% and specificity of 96% (Yang et al., 2026). LLM report classification was sensitive to prompt design and data perturbations (Sorin et al., 2025). Two further sources are cited for their stated topic only, at metadata level: a review of LLM extraction from radiology reports (Reichenpfader et al., 2024) and a study of model size and prompting (Khosravi et al., 2026).

**Image-based work and reporting guidance.** AI applied to veterinary **radiographic images** is a different task and is not used as comparative evidence. The FLAIR guideline for LLM studies in radiology (Kottlors et al., 2026) was used as voluntary guidance only. Its checklist appendix could not be retrieved, and compliance is not claimed.

**Provisional gap.** Within the literature reviewed, general-purpose LLM classification of multiple conditions from **veterinary radiology report text** has not been established. This applies in particular to evaluation across canine and feline thoracic and canine abdominal datasets under distinct reference-label workflows. **This is a provisional observation from a non-systematic review, not a claim of novelty.**

## 3. Objectives and research questions

The objective was to describe LLM performance in binary classification of veterinary radiology report text and its dependence on the reference-label workflow.

- **RQ1.** How does performance vary across the three datasets? (Descriptive; not a controlled species or region comparison.)
- **RQ2.** How do results differ between Matrix 1 and Matrix 2, and how far do the reference sets agree?
- **RQ3.** Which conditions show strong or weak performance?
- **RQ4.** On Canine Thorax only, how do an OpenAI and a Gemini model differ?
- **RQ5.** On Canine Thorax only, how consistent are separate executions under nominally identical settings?

Prompt uncertainty rules are discussed as an exploratory topic only, because no experiment varied the prompt within a dataset.

## 4. Materials and methods

### 4.1 Design and datasets

This was a retrospective, multi-dataset pilot evaluation of LLM-based text classification, conducted in November 2026 within the Vetology Free Training Program (Figure 1). Each dataset comprised the **first 100 populated records** of the raw data supplied for the programme. They were chosen for operational simplicity and to ease record matching while constructing Matrix 2. This is a convenience sample, not a random one, and it should not be considered representative. The source period and clinic mix were not available.

The model input was the original radiologist's report in three fields: *Findings*, *Conclusions* and *Recommendations*, with an empty field sent as `[Not provided]`. Case identifiers, reference labels and AI-generated report fields were excluded by code. Within each dataset, the Matrix 1 and Matrix 2 workbooks contain identical case identifiers, order and report text.

Table 1 summarises the datasets; condition keys are in Appendix B. All 20 Canine Thorax condition names recur in Feline Thorax, which adds `Fe_Alveolar`, but shared names do not imply identical definitions, because the prompts define conditions differently. The Canine Abdomen conditions overlap with neither thoracic set. The datasets are **not** a controlled comparison of species or anatomical regions.

**Table 1. Dataset characteristics.** Positive-label prevalence is the share of report–condition pairs labelled Positive.

| | Canine Thorax (CT) | Feline Thorax (FT) | Canine Abdomen (CA) |
|---|---|---|---|
| Reports | 100 | 100 | 100 |
| Binary conditions | 20 | 21 | 10 |
| Report–condition pairs | 2,000 | 2,100 | 1,000 |
| Matrix 1 Positive / Negative pairs | 1,049 / 951 | 534 / 1,566 | 280 / 720 |
| Matrix 1 positive prevalence | 52.45% | 25.43% | 28.00% |
| Matrix 2 Positive / Negative pairs | 158 / 1,842 | 117 / 1,983 | 81 / 919 |
| Matrix 2 positive prevalence | 7.90% | 5.57% | 8.10% |
| Matrix 2 conditions with 0 positives | 4 | 10 | 0 |
| Matrix 2 conditions with 1–4 positives | 8 | 6 | 4 |
| Active prompt | Canine Thorax Master Prompt V1.3 | Feline Thorax Master Prompt V1.2 | Canine Abdomen Master Prompt V1.4 |

### 4.2 Classification task

For each report the model returned one JSON object containing every configured condition key exactly once, each valued `Positive` or `Negative`. There was no "uncertain" category. Responses were validated strictly: exactly one object, the exact key set, no duplicate keys and only the two permitted values. Invalid responses were retried and never repaired.

### 4.3 Reference-label workflows

**Matrix 1** is the original condition labels in the encoded source workbooks, created by a Vetology radiologist. Three Feline Thorax Normal/Abnormal columns were mapped to Negative/Positive; nothing else was transformed. The workbooks' "GS Positive/Negative" headings are legacy terminology. The labelling protocol and encoding history were not available.

**Matrix 2** (project name "Gold Standard", retained only as a historical label) is a **three-reviewer, independent manual, majority-vote research-team reference**. Three research-team members (the author, Zach Tungate and Akshay Rathod) each independently labelled every condition in the first 100 records as Positive or Negative. They worked from the same selected source columns, excluding AI-generated fields, followed written guidance and did not see model outputs. A label supported by at least two reviewers became final.

Reviewers **could see the Matrix 1 labels**, so Matrix 2 is not independent of Matrix 1, and incorporation or anchoring effects cannot be excluded. The author, one of the reviewers, also developed the prompts. The individual annotation files were later deleted, so inter-reviewer agreement cannot be calculated retrospectively. Reviewer qualifications were not available. The Feline Thorax and Canine Abdomen files named "draft" were confirmed as final. How an earlier record of 21 differences between a Canine Thorax manual-scoring draft and the approved reference relates to this process is undocumented. Matrix 2 is not radiologist adjudication, formal expert consensus or clinically validated ground truth.

**Comparing the reference sets.** Over the same report–condition pairs, the following were computed:

- the counts both Positive (n₁₁), both Negative (n₀₀), Matrix 1 Positive/Matrix 2 Negative (n₁₀) and the reverse (n₀₁);
- raw agreement;
- positive agreement, PA = 2n₁₁/(2n₁₁ + n₁₀ + n₀₁);
- negative agreement, NA = 2n₀₀/(2n₀₀ + n₁₀ + n₀₁);
- Cohen's κ, interpreted alongside these measures because it depends on prevalence.

These describe disagreement between two labelling workflows, not which, if either, is clinically correct.

### 4.4 Prompt development

Each dataset had one master prompt specifying the model's role, the permitted evidence (the three report fields), shared rules, condition definitions and the output contract.

Development proceeded in stages:

- **Week 3:** V1.0 baseline, followed by V1.1.
- **Canine Thorax V1.3** (3 November 2026), incorporating Tech Advisor clarifications:
  - `rtm` denotes redundant tracheal membrane;
  - `diseased_lungs` is an independent condition;
  - explicitly possible or suspected conditions are Positive.
- **Feline Thorax V1.2** only corrected quotation marks in V1.1's JSON example.
- **Canine Abdomen V1.3** made contradictory uncertainty rules consistent, and **V1.4** narrowed one differential-diagnosis clause.

The interpretation of `Fe_Alveolar` as *Feline Alveolar Pattern* was not advisor-confirmed. The active prompts were registered byte for byte with SHA-256 digests (Appendix A).

For Canine Thorax V1.3, the author queried ten veterinary imaging texts (Appendix A.3) with NotebookLM, consolidated the material with ChatGPT and received guidance from Dr. Parin Candy. Editions, source-to-rule mapping and the scope of expert input are undocumented, and there is no record that this informed the other prompts. Domain knowledge shaped the rule wording; it was not supplied at inference.

The active prompts encode **different uncertainty policies**:

- **Canine Thorax:** possible or suspected → Positive.
- **Feline Thorax:** possible or suspected → Negative unless confirmed.
- **Canine Abdomen:** Positive only when named in the primary impression and supported by findings.

**Overlap with evaluation.** Selected evaluation cases were reviewed during prompt development:

- Canine and Feline Thorax: cases 3, 4, 5, 7 and 8;
- Canine Abdomen: cases 13–17.

This review used report text and model predictions, not reference labels, and a Canine Abdomen keyword analysis used only CaseID and the three original report fields. The evaluation sets are nevertheless **not held out**, and adaptive refinement on evaluation cases may have influenced results.

### 4.5 Models, runs and experimental design

Runs are labelled by the programme week in which they were executed (Week 4, 5 or 7); all were performed between 3 and 21 November 2026 through the providers' application programming interfaces (Table 2). All runs used temperature 0, a 90-second timeout, up to two application-level attempts per case, and the same input boundary, validator and metric engine.

- **OpenAI** runs used `gpt-4.1-mini` through LangChain `ChatOpenAI`.
- **Gemini** used `gemini-3.8-flash` through `ChatGoogleGenerativeAI`, with JSON MIME output and no schema.
- Transport-retry settings differed between versions (Appendix C).
- Model aliases were recorded, but **provider snapshot identifiers were not** and could not be recovered. No sampling seed was set.
- Failed attempts never contributed predictions (an aborted Week 5 attempt with an expired key; one Gemini case that failed three times before succeeding).

**Table 2. Evaluation runs.** Dates are 2026, UTC. Evaluation identifiers follow the project register and are not consecutive; EVAL-03/04 were software-parity replays of the Week 4 predictions and are not reported separately.

| Run(s) | Dataset | Model (alias) | Prompt | Date | Batch design | Evaluations |
|---|---|---|---|---|---|---|
| RUN-02 / RUN-01 | CT | gpt-4.1-mini (Week 4 application) | V1.3 | 7 Nov / 3 Nov | Separate batch per matrix | EVAL-01 (M1) / EVAL-02 (M2) |
| RUN-03 / RUN-04 | CT | gpt-4.1-mini (Week 5 rebuild) | V1.3 | 12 Nov | Separate batch per matrix | EVAL-05 (M1) / EVAL-06 (M2) |
| RUN-05 / RUN-06 | CT | gemini-3.8-flash | V1.3 | 20 Nov | Separate batch per matrix | EVAL-07 (M1) / EVAL-08 (M2) |
| RUN-07 | FT | gpt-4.1-mini | V1.2 | 21 Nov | One batch, scored against both | EVAL-11 (M1), EVAL-12 (M2) |
| RUN-08 | CA | gpt-4.1-mini | V1.4 | 21 Nov | One batch, scored against both | EVAL-13 (M1), EVAL-14 (M2) |

There were ten reference-based evaluations (Table 2):

- three Canine Thorax experiments (Week 4 and Week 5 GPT-4.1 mini, Week 7 Gemini), each scored against both matrices;
- one Feline Thorax experiment and one Canine Abdomen experiment, each scored against both matrices.

The batch designs differ:

- **Feline Thorax and Canine Abdomen** used one prediction batch scored against both references, a paired design.
- **Canine Thorax** originally used a separate batch for each reference. In addition, both Week 5 prediction batches were rescored offline against both references to provide common-batch comparisons.

Both Canine Thorax views are retained and reported: the separate-batch results preserve the original execution workflows, while the common-batch rescoring provides a complementary paired comparison on identical predictions. The common-batch analysis is identified as an additional exploratory analysis because it was performed after the original runs; it does not replace the original evaluations. The manuscript does not suppress either analysis or select one to the exclusion of the other.

RQ4 compares the Week 5 and Week 7 runs on the same Canine Thorax reports; RQ5 compares separate Canine Thorax batches over identical text. Week 7 run manifests record model, settings, prompt and input digests and package versions. Evaluation and metric scoring were performed offline; scoring was deterministic for fixed prediction and reference inputs. Model inference itself was not perfectly reproducible, as shown by the run-to-run differences in Table 8.

### 4.6 Metrics and statistical analysis

Per condition, predictions were cross-tabulated with the reference (TP, FN, TN, FP). The metrics were:

- accuracy = (TP + TN)/N;
- sensitivity = TP/(TP + FN);
- specificity = TN/(TN + FP);
- precision = TP/(TP + FP);
- F1 = 2TP/(2TP + FP + FN).

A zero denominator makes a metric undefined, never 0% or 100%; with no reference positives, precision and F1 are 0 if positives were predicted and undefined otherwise. Micro averages pool counts; macro averages are unweighted means over conditions where the metric is defined, with the number of conditions reported. The original workbooks left F1 blank when precision or sensitivity was undefined; micro F1 is identical under both conventions.

**What the plan fixed and what was finalised later.**

- **Fixed in the written plan:** the metrics, report-level resampling as the unit of uncertainty, Wilson intervals for condition-level proportions, and paired comparisons only on shared predictions.
- **Proposed in the plan as candidates:** 10,000 resamples, a fixed seed, percentile or BCa intervals, and Holm adjustment.
- **Finalised during analysis and then approved by the study owner, so not all pre-specified:** the seed (20261128), percentile intervals, the rule of summarising over defined replicates while recording undefined ones, a 2,000-resample subset for agreement intervals, and confirmation of B = 10,000 and Holm.

**Methods.**

- **Micro and macro metrics:** a report-level cluster bootstrap resampled the 100 reports, keeping each report's labels together.
- **Per-condition proportions:** 95% Wilson intervals.
- **Paired contrasts**, only on shared predictions and the same resamples:
  - Matrix 2 minus Matrix 1 for RUN-07, RUN-08 and the exploratory RUN-03 rescoring;
  - Gemini minus GPT-4.1 mini on the same Canine Thorax cases.

  Separate-batch Canine Thorax evaluations are not treated as paired.
- **Agreement:** Cohen's κ between models and repeated runs, plus the reference-set measures (Section 4.3).
- **Exploratory test:** exact per-condition McNemar tests, Holm-adjusted within each matrix.

Pooled pairs were never treated as independent. Intervals are conditional on these non-random cases, labels, prompts and runs, and exclude reference uncertainty, run-to-run variation and model drift.

### 4.7 Reproducibility

The code, digest-pinned prompts, run manifests and analysis script (`analysis/week08_statistics.py`, with unit tests) are version-controlled. The script reproduces every confusion count from the retained case-level files and stops on any discrepancy. Data availability, ethics and other declarations are given after the Conclusion.

![Figure 1. Study and evaluation workflow](figures/figure_1_study_workflow.svg)

**Figure 1. Study and evaluation workflow.** Three report-text datasets were classified into binary condition predictions and scored against the original Vetology labels (Matrix 1) and the three-reviewer majority-vote reference (Matrix 2). No radiographic images were analysed. Feline Thorax and Canine Abdomen used shared prediction batches; Canine Thorax used separate batches, with common-batch rescoring treated as exploratory.

## 5. Results

### 5.1 Overview and results by dataset (RQ1)

All ten evaluations used 100 validated predictions per run (Tables 3a–3c). Specificity was at least 96.00% throughout. Sensitivity was low against Matrix 1 (5.43–12.20%) and higher against Matrix 2 (49.57–80.38%); only the Feline Thorax and Canine Abdomen pairs and the exploratory Canine Thorax rescoring share predictions between references.

**Table 3a. Canine Thorax confusion matrices and micro metrics.** Counts are report–condition pairs; percentages are point estimates with 95% report-level bootstrap intervals.

| Evaluation | Ref. | TP | FN | FP | TN | Accuracy | Sensitivity | Specificity | Precision | F1 |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Week 4 GPT-4.1 mini (EVAL-01) | M1 | 128 | 921 | 38 | 913 | 52.05 (47.15–57.05) | 12.20 (9.50–14.88) | 96.00 (94.10–97.66) | 77.11 (67.11–86.06) | 21.07 (16.75–25.13) |
| Week 4 GPT-4.1 mini (EVAL-02) | M2 | 127 | 31 | 39 | 1,803 | 96.50 (95.55–97.40) | 80.38 (73.24–86.67) | 97.88 (97.12–98.57) | 76.51 (70.15–82.39) | 78.40 (72.84–82.97) |
| Week 5 GPT-4.1 mini (EVAL-05) | M1 | 126 | 923 | 35 | 916 | 52.10 (47.20–57.15) | 12.01 (9.28–14.67) | 96.32 (94.48–97.88) | 78.26 (68.45–87.15) | 20.83 (16.46–24.88) |
| Week 5 GPT-4.1 mini (EVAL-06) | M2 | 126 | 32 | 36 | 1,806 | 96.60 (95.65–97.50) | 79.75 (72.53–86.14) | 98.05 (97.29–98.73) | 77.78 (71.34–83.89) | 78.75 (73.15–83.47) |
| Week 7 Gemini (EVAL-07) | M1 | 96 | 953 | 27 | 924 | 51.00 (45.90–56.30) | 9.15 (7.06–11.30) | 97.16 (95.61–98.47) | 78.05 (67.29–87.62) | 16.38 (12.86–19.85) |
| Week 7 Gemini (EVAL-08) | M2 | 102 | 56 | 20 | 1,822 | 96.20 (95.15–97.20) | 64.56 (56.73–72.44) | 98.91 (98.43–99.35) | 83.61 (76.86–89.57) | 72.86 (66.19–78.91) |

**Table 3b. Feline Thorax confusion matrices and micro metrics.**

| Evaluation | Ref. | TP | FN | FP | TN | Accuracy | Sensitivity | Specificity | Precision | F1 |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Week 7 GPT-4.1 mini (EVAL-11) | M1 | 29 | 505 | 37 | 1,529 | 74.19 (70.48–77.71) | 5.43 (2.85–7.99) | 97.64 (96.69–98.49) | 43.94 (25.40–60.87) | 9.67 (5.15–13.96) |
| Week 7 GPT-4.1 mini (EVAL-12) | M2 | 58 | 59 | 8 | 1,975 | 96.81 (95.95–97.62) | 49.57 (37.27–61.16) | 99.60 (99.29–99.85) | 87.88 (78.66–95.59) | 63.39 (51.66–72.63) |

**Table 3c. Canine Abdomen confusion matrices and micro metrics.**

| Evaluation | Ref. | TP | FN | FP | TN | Accuracy | Sensitivity | Specificity | Precision | F1 |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| Week 7 GPT-4.1 mini (EVAL-13) | M1 | 34 | 246 | 23 | 697 | 73.10 (69.60–76.40) | 12.14 (8.41–16.05) | 96.81 (95.28–98.15) | 59.65 (45.76–73.33) | 20.18 (14.46–25.77) |
| Week 7 GPT-4.1 mini (EVAL-14) | M2 | 53 | 28 | 4 | 915 | 96.80 (95.70–97.90) | 65.43 (54.55–75.61) | 99.56 (99.12–99.89) | 92.98 (86.49–98.31) | 76.81 (68.42–83.93) |

M1 = Matrix 1; M2 = Matrix 2. The EVAL-02 F1 is 0.78395, displayed as 78.40%.

- **Canine Thorax.** Against Matrix 1, the three runs had sensitivity of 9.15–12.20% and accuracy of about 51–52%; against Matrix 2, sensitivity was 64.56–80.38% and accuracy 96.20–96.60%.
- **Feline Thorax.** The model made 66 positive predictions, covering 11 of 21 conditions; sensitivity was 5.43% (Matrix 1) and 49.57% (Matrix 2).
- **Canine Abdomen.** Sensitivity was 12.14% and 65.43%; precision against Matrix 2 was 92.98%.

These cross-dataset differences are descriptive.

### 5.2 Reference-label workflow and reference-set agreement (RQ2)

With identical predictions, sensitivity was 44.14 percentage points higher against Matrix 2 than Matrix 1 for Feline Thorax and 53.29 points higher for Canine Abdomen. It was 67.10 points higher in the exploratory Canine Thorax rescoring (Table 4). Specificity differed by less than 3 points in each case.

**Table 4. Matrix 2 minus Matrix 1 on identical predictions (percentage points; paired report-level bootstrap 95% intervals).**

| Dataset (prediction set) | Sensitivity | Specificity | Precision | F1 | Accuracy |
|---|---|---|---|---|---|
| FT (RUN-07) | +44.14 (+33.45 to +54.38) | +1.96 (+1.15 to +2.86) | +43.94 (+26.15 to +63.16) | +53.72 (+44.41 to +61.59) | +22.62 (+18.95 to +26.38) |
| CA (RUN-08) | +53.29 (+43.82 to +62.76) | +2.76 (+1.43 to +4.27) | +33.33 (+17.74 to +49.02) | +56.63 (+48.57 to +64.80) | +23.70 (+20.20 to +27.30) |
| CT (RUN-03; exploratory rescoring) | +67.10 (+60.62 to +73.30) | +1.73 (+0.14 to +3.48) | −0.62 (−12.24 to +11.52) | +57.54 (+51.84 to +63.07) | +44.45 (+39.45 to +49.35) |

The reference sets labelled the same pairs very differently (Table 5). Matrix 1 marked 3.5–6.6 times as many pairs Positive as Matrix 2. Most disagreements were Matrix 1 Positive / Matrix 2 Negative: 930 of 969 in Canine Thorax, 495 of 573 in Feline Thorax and 237 of 275 in Canine Abdomen. Positive agreement was low (12–24%); negative agreement was higher (65–84%), partly because many pairs were Negative in both sets. Raw agreement was higher outside Canine Thorax, mainly because Matrix 1 prevalence was lower there. Cohen's κ was low in all datasets.

**Table 5. Agreement between the two reference-label sets on the same report–condition pairs.**

| Dataset | Pairs | M1 Positive / Negative prevalence | M2 Positive / Negative prevalence | Both Positive | Both Negative | M1 Pos / M2 Neg | M1 Neg / M2 Pos | Raw agreement | Positive agreement (95% CI) | Negative agreement (95% CI) | Cohen's κ (95% CI) |
|---|---:|---|---|---:|---:|---:|---:|---|---|---|---|
| CT | 2,000 | 52.45% / 47.55% | 7.90% / 92.10% | 119 | 912 | 930 | 39 | 51.55% | 19.72% (15.80–23.55) | 65.31% (59.98–70.24) | 0.069 (0.041 to 0.097) |
| FT | 2,100 | 25.43% / 74.57% | 5.57% / 94.43% | 39 | 1,488 | 495 | 78 | 72.71% | 11.98% (7.82–15.91) | 83.85% (81.09–86.29) | 0.031 (−0.008 to 0.067) |
| CA | 1,000 | 28.00% / 72.00% | 8.10% / 91.90% | 43 | 682 | 237 | 38 | 72.50% | 23.82% (17.98–29.47) | 83.22% (80.75–85.50) | 0.129 (0.077 to 0.183) |

### 5.3 Condition-level performance (RQ3)

Table 6 summarises conditions with at least 10 reference positives; full results are in Supplementary Table S1. Many Matrix 2 conditions had very few positives:

- Canine Thorax: 12 of 20 conditions with 0–4 positives;
- Feline Thorax: 16 of 21;
- Canine Abdomen: 4 of 10.

Their sensitivity was undefined or highly uncertain (for example, 50–100% with wide intervals for the four Canine Abdomen conditions with 2–4 positives). Macro averages rest on different condition subsets (Canine Thorax Matrix 2 macro sensitivity includes 16 of 20 conditions; Feline Thorax 11 of 21) and are not directly comparable across references.

**Table 6. Selected condition-level sensitivity (conditions with ≥ 10 reference positives; 95% Wilson intervals).**

| Dataset / reference | Lowest sensitivity | Highest sensitivity |
|---|---|---|
| CT M1 (EVAL-05) | bronchiectasis 0/67 (0.0–5.4); focal_perihilar 0/58 (0.0–6.2); hypo_plastic_trachea 0/35 (0.0–9.9) | diseased_lungs 28/63, 44.4% (32.8–56.7); cardiomegaly 12/29, 41.4% (25.5–59.3) |
| CT M2 (EVAL-06; 5 eligible) | bronchitis 9/15, 60.0% (35.7–80.2); diseased_lungs 33/48, 68.8% (54.7–80.1) | interstitial 28/28, 100% (87.9–100); left_sided_cardiomegaly 13/15, 86.7% (62.1–96.3) |
| FT M1 (EVAL-11) | esophagitis 0/59 (0.0–6.1); pneumonia 0/51 (0.0–7.0); 11 of 21 conditions with TP = 0 | diseased_lungs 10/33, 30.3% (17.4–47.3); bronchitis 4/14, 28.6% (11.7–54.6) |
| FT M2 (EVAL-12; 3 eligible) | bronchitis 11/38, 28.9% (17.0–44.8); diseased_lungs 18/46, 39.1% (26.4–53.5) | cardiomegaly 9/10, 90.0% (59.6–98.2) |
| CA M1 (EVAL-13) | pancreatitis 2/75, 2.7% (0.7–9.2); splenomegaly 1/19, 5.3% (0.9–24.6) | hepatomegaly 11/47, 23.4% (13.6–37.2); gastritis 6/29, 20.7% (9.8–38.4) |
| CA M2 (EVAL-14; 3 eligible) | colitis 8/24, 33.3% (18.0–53.3) | hepatomegaly 10/10, 100% (72.2–100) |

### 5.4 Model comparison and run-to-run consistency on Canine Thorax only (RQ4, RQ5)

On the same 100 reports, GPT-4.1 mini (Week 5) and gemini-3.8-flash (Week 7) agreed on 97.00% (Matrix 1) and 97.20% (Matrix 2) of predictions (Table 7); agreement is not accuracy.

- Gemini had lower sensitivity and F1 against both references, and higher specificity and precision against Matrix 2.
- Discordance concentrated in `bronchitis`, `diseased_lungs` and `cardiomegaly`.
- No per-condition McNemar test was significant after Holm adjustment; the smallest unadjusted p values were about 0.013.

Separate temperature-0 executions over identical text differed on 8–13 of 2,000 pairs (Table 8); these repeats were incidental, and the other datasets were run once.

**Table 7. Week 5 GPT-4.1 mini compared with Week 7 gemini-3.8-flash on the same 100 Canine Thorax reports.**

| | Matrix 1 | Matrix 2 |
|---|---|---|
| Prediction agreement (not accuracy) | 1,940/2,000 (97.00%) | 1,944/2,000 (97.20%) |
| Cohen's κ between models (95% CI) | 0.773 (0.716–0.822) | 0.788 (0.735–0.839) |
| Δ Sensitivity, Gemini − OpenAI (pp) | −2.86 (−4.22 to −1.55) | −15.19 (−23.17 to −7.14) |
| Δ Specificity (pp) | +0.84 (−0.13 to +1.96) | +0.87 (+0.38 to +1.41) |
| Δ Precision (pp) | −0.21 (−5.95 to +5.87) | +5.83 (+0.85 to +10.52) |
| Δ F1 (pp) | −4.44 (−6.53 to −2.38) | −5.89 (−11.79 to −0.20) |
| Conditions testable by McNemar / significant after Holm | 13 / 0 | 14 / 0 |

**Table 8. Differences between separate executions at temperature 0 over identical report text.**

| Comparison | Differing pairs | Reports affected | κ |
|---|---|---|---|
| Week 4 GPT-4.1 mini: Matrix 1 batch vs Matrix 2 batch | 8/2,000 | 6 | 0.974 |
| Week 5 GPT-4.1 mini: Matrix 1 batch vs Matrix 2 batch | 11/2,000 | 8 | 0.963 |
| Week 7 Gemini: Matrix 1 batch vs Matrix 2 batch | 13/2,000 | 11 | 0.943 |
| Week 4 vs Week 5 application, Matrix 1 inputs | 13/2,000 | 10 | 0.957 |
| Week 4 vs Week 5 application, Matrix 2 inputs | 8/2,000 | 6 | 0.973 |

### 5.5 Complementary common-batch rescoring (Canine Thorax)

The Canine Thorax workbooks share identical case identifiers, order, report text and condition keys, and both Week 5 batches contain 100 valid records. Rescoring each batch against the other reference gave:

- RUN-03 against Matrix 2: sensitivity 79.11%, specificity 98.05%, F1 78.37%;
- RUN-04 against Matrix 1: sensitivity 11.82%, specificity 96.00%, F1 20.48%.

Both are close to the original separate-batch evaluations. These common-batch results are reported alongside the original separate-batch results as a complementary exploratory analysis. EVAL-05 and EVAL-06 remain the recorded original Week 5 evaluations.

## 6. Discussion

### 6.1 Dependence on the reference-label workflow

Measured performance depended strongly on the reference workflow: with identical predictions, sensitivity rose by 44.1 and 53.3 percentage points from Matrix 1 to Matrix 2 (and by 67.1 points in the exploratory Canine Thorax rescoring). The reference sets disagreed almost entirely in one direction. The reason is not established; candidate explanations are different labelling conventions or thresholds, information available to the original labeller but absent from the report text, and error in either set.

Higher sensitivity against Matrix 2 does **not** show that Matrix 2 is more accurate, only that the model's labelling is closer to the research-team majority vote. Matrix 2 reviewers could see Matrix 1, and the prompt developer was a reviewer; either may have influenced alignment in undeterminable directions. Without retained annotations, independent adjudication or a documented Matrix 1 protocol, neither reference can be treated as clinical truth.

### 6.2 Specificity, sensitivity and accuracy

High specificity is not, by itself, evidence of useful performance. Most labels are Negative, especially in Matrix 2 (5.6–8.1% Positive), so a classifier that rarely predicts Positive achieves high specificity and, against Matrix 2, accuracy of about 96–97% while missing reference positives. Against Matrix 1, accuracy of 51–74% coexisted with sensitivity of 5–12%. Sensitivity, precision, F1 and support counts are needed; aggregate accuracy alone is misleading.

### 6.3 Prompt uncertainty rules (exploratory)

The Feline Thorax prompt's conservative rule coincided with the lowest sensitivity under both references and the lowest Matrix 1 precision. However, uncertainty policy, dataset, condition set and prevalence are fully confounded, so the association is not causal evidence. A controlled prompt ablation would be required.

### 6.4 Relation to previous work and model comparison

Wulcan et al. (2025) reported much higher sensitivity (median 96.9%), but differ in text type, task size and reference design, so results are not directly comparable; their separate tuning set and designed repeats are strengths this study lacks. The emphasis of Chang and Chu (2026) on ground-truth definition and annotation protocols is consistent with our observation that the reference can dominate the measured result. Pooled human radiology figures (Yang et al., 2026) come from heterogeneous systems and are not a benchmark here. Prompt and perturbation sensitivity (Sorin et al., 2025) is consistent with the variation between temperature-0 executions observed here (0.4–0.65% of pairs), a magnitude that applies only to these runs.

On Canine Thorax, the two models agreed on about 97% of predictions but balanced sensitivity and specificity differently. With one dataset, one run per model and different dates and client configurations, this cannot be generalised to other datasets or model families.

## 7. Limitations

- **Sample.** First 100 populated records per dataset from one source, chosen for convenience; not necessarily representative.
- **Text only.** No images were supplied; reference labels may encode information absent from the report text. Report length, structure and authorship (for example, the number of radiologists) were not characterised.
- **Reference standards.** Matrix 1 followed an undocumented protocol. Matrix 2 reviewers could see Matrix 1, so the references are not independent and incorporation or anchoring cannot be excluded. Reviewer qualifications are unavailable, and deleted annotations prevent assessment of inter-reviewer reliability. Neither reference is clinically validated ground truth.
- **Evaluation independence.** Prompt-development cases overlapped with evaluation cases, and the prompt developer was a Matrix 2 reviewer; although reference labels were not used in that work, the evaluation is not held out.
- **Confounding.** Condition sets, prevalence, prompts, uncertainty policies and batch designs differ between datasets; no species, anatomical or prompt effect can be inferred.
- **Models and repeatability.** The model comparison covers Canine Thorax only, with one run per model and no recorded snapshot identifiers. Runs spanned 3–21 November 2026, and whether each alias resolved to the same snapshot throughout is unknown; no drift assessment was made. Temperature 0 did not guarantee identical outputs; repeat evidence is incidental.
- **Statistics.** Sparse-condition estimates are imprecise or undefined; per-condition tests are exploratory; some settings were finalised during analysis. Both separate-batch and common-batch Canine Thorax analyses are reported, with their different roles made explicit.
- **No clinical validation** was performed.

## 8. Implications

Figure 2 summarises the three connected dimensions: observed findings lead to engineering implications and then product hypotheses, each requiring further evidence. The results do not support clinical or autonomous use.

![Figure 2. Three-dimensional contribution framework](figures/figure_2_three_dimensions.svg)

**Figure 2. Three-dimensional contribution framework.** Research findings, implemented evaluation-engineering controls and proposed product/business implications are shown as connected but distinct dimensions. The figure distinguishes demonstrated project outputs from future requirements and untested product hypotheses.

### 8.1 Research

**Demonstrated.** A pilot-scale evaluation across three veterinary datasets with explicit comparison of two reference workflows, showing that the measured sensitivity of an unchanged prediction set varied substantially with the evaluation labels (not that either reference is correct).

**Recommended for future studies:** document reference provenance and annotation independence; retain reviewer-level annotations; report prevalence, directional disagreement and positive/negative agreement, not κ or accuracy alone; report condition-level results with support counts; hold out evaluation cases; design repeat executions; and record model snapshot identifiers.

### 8.2 Engineering

**Implemented.** Digest-pinned prompts, input boundaries excluding identifiers, labels and AI-generated fields, strict output validation without repair, run manifests, deterministic offline scoring and a registered statistical workflow that reproduces every count. These make the experiments traceable; they do not establish clinical reliability.

**Proposed requirements before any operational use:**

- an independent, documented reference process with retained annotations;
- evaluation on prospectively collected, held-out cases from multiple clinics and report sources;
- explicit handling of uncertain and equivocal findings instead of forced binary output;
- traceability from each suggested tag to supporting report text, with versioned model and prompt identifiers;
- monitoring of report style, condition prevalence, model behaviour and error rates;
- secure integration with human review and a clear route to correct or reject outputs.

### 8.3 Product and business opportunity for Vetology

**Product hypothesis.** The task suggests a possible Vetology service for clinics or imaging providers: converting existing radiology-report text into structured, searchable condition tags. Potential uses include:

- case retrieval;
- caseload analysis;
- audit;
- quality-improvement dashboards;
- structured data export.

These hypotheses were not tested with clinics; **customer demand, workflow savings, clinical benefit, financial return, willingness to pay, regulatory suitability and commercial viability were not measured**.

**Proposed concept.** The defensible concept is not an autonomous diagnostic system but a **human-in-the-loop report-structuring service** (Figure 3). The primary model proposes tags with supporting report text. A separately evaluated verification model could then check whether proposed tags are supported by the source report, identify possible omissions or contradictions, and flag uncertainty. Agreement between models would not establish correctness; disagreement or low confidence would trigger additional scrutiny. A qualified user remains responsible for confirming, editing or rejecting suggestions. The original report is preserved, model and prompt versions recorded and corrections captured for quality monitoring. Clinical users would need to define which errors matter and what performance is acceptable for each use. The results imply that reference definition would be a core product-governance task.

**Future direction: governed feedback and improvement.** Corrections approved by qualified reviewers could be retained in a governed feedback repository. These records could inform controlled prompt revisions or future model updates, each evaluated against held-out cases before release. Corrections should not automatically retrain or alter a live model. The incremental value of a second model, independence of its errors, reliability of its checks and effect on review workload would require prospective evaluation.

![Figure 3. Proposed human-in-the-loop Vetology report-structuring workflow with independent verification](figures/figure_3_proposed_vetology_service.svg)

**Figure 3. Proposed human-in-the-loop Vetology report-structuring workflow (concept only).** The diagram shows a possible pathway from report ingestion and primary model suggestions to independent AI-assisted verification, qualified human review, approved structured output and governed feedback. Verification, feedback-driven improvement and the service itself are proposed only: they have not been implemented, clinically validated or commercially assessed, and the workflow involves no image analysis or diagnosis.

**Proposed staged pathway.**

1. **Internal validation:** an independent reference process, retained reviewer-level annotations, harmonised label definitions and held-out testing.
2. **Workflow prototype:** report ingestion, tagging, evidence traceability, human review, correction capture and export with a small number of consenting clinical partners.
3. **Operational evaluation:** condition-level performance, review time, correction rates, usability, integration effort, privacy, security and cross-site performance.
4. **Commercial assessment:** only after clinical and workflow evidence exists, the service model, support and governance costs, pricing assumptions and value for clinics and Vetology.

**Potential harms.** If deployed without the safeguards above, low sensitivity could cause conditions to be missed in retrieval, audit or caseload statistics; reviewers could over-rely on suggested tags (automation bias); and performance claims could rest on unvalidated reference labels. These risks are why human review, uncertainty flags and an independent reference process are treated as prerequisites rather than options.

The commercial opportunity is therefore conditional. This study provides an evaluation foundation and identifies product requirements and validation risks. It does not demonstrate a market-ready product.

## 9. Conclusion

General-purpose LLMs classified veterinary radiology report text, not images, with high specificity across three pilot datasets. Sensitivity depended strongly on the reference-label workflow, and the two references disagreed substantially. The principal conclusion is methodological: reference provenance and reliability must be established before LLM report-labelling performance can be interpreted. The project also demonstrates a traceable evaluation workflow and a possible human-in-the-loop report-structuring direction for Vetology; these are foundations, not evidence of clinical validity, product readiness or commercial viability. Future work should preserve independent annotations, use held-out and larger representative samples, test uncertainty rules experimentally and run designed repeats and further models across all datasets.

## Declarations

**Data and code availability.** The public repository contains research code, approved prompt text and non-confidential run metadata only. No Vetology input data or dataset files are included. In accordance with the Vetology Free Training Program requirements, raw inputs, encoded inputs, manually scored or majority-vote reference input files, case-level records, report text, prediction-level outputs and evaluation workbooks are not included in this manuscript, supplementary files or public repository. Only aggregate, non-identifying results are reported. Vetology granted permission for the programme data to be used for research and for publication of findings, prompts, methodology and supplementary research materials, subject to the exclusion of confidential input data and report text.

**Ethics.** No separate institutional ethics committee approval or exemption was obtained. The work was conducted using existing report-text material supplied through the Vetology Free Training Program; Vetology granted permission for research use and publication of derived findings. This study involved no animal contact, intervention or prospective data collection. Programme data-use permission is not represented as institutional ethics approval. The author reports that, after being consulted about the absence of separate institutional approval or exemption, the journal editor advised the author to proceed with submission. This communication does not constitute institutional ethics approval or exemption.

**Funding.** No financial grant, stipend or research funding was received. Vetology provided a one-week Claude Code guest pass through the programme Tech Advisor to support the Week 5 application rebuild. After the guest pass expired, the author personally paid the Claude subscription costs.

**Competing interests.** The author declares no employment, consulting engagement, financial interest or formal organisational affiliation with Vetology or BetterLogic. The author participated in the Vetology Free Training Program, through which Vetology supplied the research material and publication permission and provided the one-week Claude Code guest pass described above. These programme-related relationships are disclosed for transparency.

**Use of AI tools.** ChatGPT was used during prompt development and to assist with manuscript drafting and editing. NotebookLM was used to organise and synthesise domain-reference material during Canine Thorax prompt development. Claude Code was used to rebuild the Week 4 application during Week 5 and assisted with software development, analysis-code work, statistical verification, document generation and manuscript editing. OpenAI GPT-4.1 mini and Google Gemini were the evaluated models and were used only to classify the report text under the documented prompts. The author reviewed the analyses and manuscript, takes responsibility for the reported work and conclusions, and did not treat AI tools as authors.

**Reporting guideline.** The FLAIR reporting guideline for large language model studies in radiology was consulted as voluntary guidance only. Its checklist appendix could not be retrieved, and no checklist compliance is claimed.

## Acknowledgements

The author thanks Zach Tungate and Akshay Rathod for their contributions to the independent Matrix 2 annotation process, and Atharva Rajadhyaksha for technical guidance and feedback as the programme Tech Advisor. The author also thanks Vetology for the Free Training Program and for granting permission to use the programme material for research and to publish the resulting findings, subject to the stated confidentiality restrictions.

## References

Chang Y, Chu CP. 2026. Applying artificial intelligence to automate clinical data extraction from veterinary electronic health records: A practical guidance and comparative scoping review. *Veterinary Pathology*. Advance online publication 16 July 2026. https://doi.org/10.1177/03009858261461761. Abstract-level content was checked; final volume and page details were not available in the source record used.

Farrell S, Radford A, Al Moubayed N, Noble PJ. 2025. PetEVAL: A veterinary free text electronic health records benchmark. In: *Proceedings of the 24th Workshop on Biomedical Language Processing*, pp. 341–353. https://doi.org/10.18653/v1/2025.bionlp-1.29

Fins IS, Davies H, Farrell S, Torres JR, Pinchbeck G, Radford AD, Noble P. 2024. Evaluating ChatGPT text mining of clinical records for companion animal obesity monitoring. *Veterinary Record* 194(3): e3669 (published online 6 December 2023). https://doi.org/10.1002/vetr.3669

Hur B, Wang LL, Hardefeldt L, Yetisgen M. 2024. Is That the Right Dose? Investigating Generative Language Model Performance on Veterinary Prescription Text Analysis. In: *Proceedings of the 23rd Workshop on Biomedical Natural Language Processing*, pp. 390–397. https://doi.org/10.18653/v1/2024.bionlp-1.30

Jiang Y, Irvin JA, Ng AY, Zou J. 2024. VetLLM: Large Language Model for Predicting Diagnosis from Veterinary Notes. In: *Biocomputing 2024: Proceedings of the Pacific Symposium*, pp. 120–133 (published online December 2023). https://doi.org/10.1142/9789811286421_0010

Khosravi B, Dapamede T, Li F, Chisango Z, Bikmal A, Garg S, Owosela B, Khosravi A, Chavoshi M, Trivedi HM, Wyles CC, Purkayastha S, Erickson BJ, Gichoya JW. 2026. Role of Model Size and Prompting Strategies in Extracting Labels from Free-Text Radiology Reports with Open-Source Large Language Models. *Journal of Imaging Informatics in Medicine* 39(1): 995–1004 (published online 5 May 2025). https://doi.org/10.1007/s10278-025-01505-7 (metadata-level verification only)

Kottlors J, Iuga AI, Bluethgen C, Bressem K, Kather JN, et al. 2026. Guidelines for Reporting Studies on Large Language Models in Radiology: An International Delphi Expert Survey. *Radiology* 318(2): e250913. https://doi.org/10.1148/radiol.250913

Reichenpfader D, Müller H, Denecke K. 2024. A scoping review of large language model based approaches for information extraction from radiology reports. *npj Digital Medicine* 7: 222. https://doi.org/10.1038/s41746-024-01219-0 (metadata-level verification only)

Sorin V, Collins JD, Bratt AK, Kusmirek JE, Mugu VK, Kline TL, Butler CL, Wood NG, Cook CJ, Korfiatis P. 2025. Evaluating prompt and data perturbation sensitivity in large language models for radiology reports classification. *JAMIA Open* 8(4): ooaf073. https://doi.org/10.1093/jamiaopen/ooaf073

Wulcan JM, Jacques KL, Lee MA, Kovacs SL, Dausend N, Prince LE, Wulcan J, Marsilio S, Keller SM. 2025. Classification performance and reproducibility of GPT-4 omni for information extraction from veterinary electronic health records. *Frontiers in Veterinary Science* 11: 1490030. https://doi.org/10.3389/fvets.2024.1490030

Yang Q, Jiang J, Dong X, Yang H, Wang Q, Yang Z, Yang D, Liu P. 2026. Performance of Natural Language Processing Model in Extracting Information from Free-Text Radiology Reports: A Systematic Review and Meta-Analysis. *Journal of Imaging Informatics in Medicine* 39(4): 3639–3653 (published online 28 October 2025). https://doi.org/10.1007/s10278-025-01728-8

---

**Source-verification level** (targeted, non-systematic review). Bibliographic metadata for all eleven sources was checked against DOI (Crossref) records.

| Level | Sources | Note |
|---|---|---|
| Full text (relevant sections) | Farrell et al. 2025; Hur et al. 2024; Jiang et al. 2024; Wulcan et al. 2025 | |
| Abstract | Chang and Chu 2026; Fins et al. 2024; Sorin et al. 2025; Yang et al. 2026 | |
| Abstract (one sentence) and metadata | Kottlors et al. 2026 | FLAIR Appendix S1 not retrieved |
| Metadata only | Khosravi et al. 2026; Reichenpfader et al. 2024 | |

Claims attributed to abstract-level and metadata-level sources are limited to what those records state.

## Appendix A. Prompts, repository and outputs

**A.1 Active prompts** (full texts version-controlled in the project repository; Vetology confirmed that publication of the prompt texts is permitted, provided confidential input data and report text are excluded).

| Dataset | Prompt | Path | File SHA-256 |
|---|---|---|---|
| CT | Canine Thorax Master Prompt V1.3 | `src/week_07/prompts/canine_thorax_master_prompt_v1_3.txt` | `31a7dab6e535e6f0af6a54106cf449ecadfe3644c7b3c805710309f0e85ab7b1` |
| FT | Feline Thorax Master Prompt V1.2 | `src/week_07/prompts/feline_thorax_master_prompt_v1_2.txt` | `9bbd36c4a1d9ac15cb24c39b3e9d0ad5af9106a9bddb3adf3401098e1c418f25` |
| CA | Canine Abdomen Master Prompt V1.4 | `src/week_07/prompts/canine_abdomen_master_prompt_v1_4.txt` | `9336be3fa463be14bdfd71d93e2709b4bad70c626d0533d8e4f887809b2a254c` |

User message: "Classify the following {canine thorax | feline thorax | canine abdomen} radiology report according to the system instructions.", followed by the three labelled report sections.

**A.2 Repository and outputs.**

- Repository: https://github.com/suyash-gore/vetology-radiology-evaluation. The code and prompt files are maintained in the repository; the evaluated data and prediction outputs are not public.
- A versioned, citable release of the code has not yet been created. The repository does not contain any source input files, encoded inputs, manual-scoring/reference workbooks, report text, prediction-level outputs or evaluation workbooks.
- Output files are confidential and are not in the repository: per-run `predictions.jsonl`, the Matrix 1/Matrix 2 evaluation workbooks, and the comparison workbooks. The Week 7 run manifests are committed.

**A.3 Domain texts consulted for the Canine Thorax V1.3 prompt.** The edition details were not recorded for most titles; the one recorded edition is shown where available. These are domain references for prompt writing, not evidence for the results:

1. Thrall's Textbook of Veterinary Diagnostic Radiology (8th ed.).
2. BSAVA Manual of Canine and Feline Radiography and Radiology.
3. Practical Veterinary Diagnostic Imaging.
4. BSAVA Manual of Canine and Feline Thoracic Imaging.
5. BSAVA Manual of Canine and Feline Abdominal Imaging.
6. Small Animal Diagnostic Ultrasound.
7. Lavin's Radiography for Veterinary Technicians.
8. Veterinary Radiology: Basic Principles and Radiographic Positioning.
9. Kealy, McAllister and Graham, Diagnostic Radiology and Ultrasonography of the Dog and Cat.
10. Thrall and Robertson, Atlas of Normal Radiographic Anatomy and Anatomic Variants in the Dog and Cat.

## Appendix B. Condition keys

- **CT (20):** perihilar_infiltrate, pneumonia, bronchitis, interstitial, diseased_lungs, hypo_plastic_trachea, cardiomegaly, pulmonary_nodules, pleural_effusion, rtm, focal_caudodorsal_lung, focal_perihilar, pulmonary_hypoinflation, right_sided_cardiomegaly, pericardial_effusion, bronchiectasis, pulmonary_vessel_enlargement, left_sided_cardiomegaly, thoracic_lymphadenopathy, esophagitis.
- **FT (21):** pulmonary_nodules, esophagitis, pneumonia, bronchitis, interstitial, diseased_lungs, hypo_plastic_trachea, cardiomegaly, pleural_effusion, perihilar_infiltrate, rtm, focal_caudodorsal_lung, right_sided_cardiomegaly, focal_perihilar, left_sided_cardiomegaly, bronchiectasis, pulmonary_vessel_enlargement, thoracic_lymphadenopathy, pulmonary_hypoinflation, pericardial_effusion, Fe_Alveolar.
- **CA (10):** gastritis, ascites, colitis, liver_mass, pancreatitis, microhepatia, small_intestinal_obstruction, splenic_mass, splenomegaly, hepatomegaly.

## Appendix C. Run configuration details

| Setting | Week 4 (CT) | Week 5 (CT) | Week 7 Gemini (CT) | Week 7 (FT, CA) |
|---|---|---|---|---|
| Temperature | 0 | 0 | 0.0 | 0.0 |
| Timeout | 90 s | 90 s | 90 s | 90 s |
| Transport retries | LangChain `max_retries=2` | 2 | 1 attempt | 0 |
| Application attempts | 2 | 2 | 2, with bounded backoff | 2, with bounded backoff |
| Response format | none | none | JSON MIME, no schema | none |
| Run manifest | no | no | yes | yes |
| Runtime (from manifests) | — | — | Python 3.14.6; langchain-google-genai 4.4.2; google-genai 2.31.0 | Python 3.14.6; langchain-openai 1.7.2; openai 3.49.0 |

## Supplementary Table S1. Per-condition results (95% Wilson intervals)

Generated from the registered statistical output of the analysis script (Section 4.7). The table shows the GPT-4.1 mini core evaluations for each dataset: CT Week 5 (EVAL-05/06, separate batches), FT (EVAL-11/12) and CA (EVAL-13/14). Per-condition results for the other Canine Thorax evaluations are held in the same registered output.

- F1 uses the manuscript definition 2TP/(2TP + FP + FN) (Section 4.6). Where the original evaluation workbooks left F1 blank, this table may show 0.0%.
- "undef." = zero denominator.
- Ref + = reference positives; Pred + = model positive predictions.

**EVAL-05 — CT Week 5 OpenAI M1**

| Condition | Ref + / Ref − | Pred + | TP | FN | TN | FP | Sensitivity (Wilson) | Specificity (Wilson) | Precision (Wilson) | F1 |
|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| perihilar_infiltrate | 57 / 43 | 2 | 1 | 56 | 42 | 1 | 1.8% (0.3–9.3) | 97.7% (87.9–99.6) | 50.0% (9.5–90.5) | 3.4% |
| pneumonia | 47 / 53 | 8 | 7 | 40 | 52 | 1 | 14.9% (7.4–27.7) | 98.1% (90.1–99.7) | 87.5% (52.9–97.8) | 25.5% |
| bronchitis | 63 / 37 | 19 | 15 | 48 | 33 | 4 | 23.8% (15.0–35.6) | 89.2% (75.3–95.7) | 78.9% (56.7–91.5) | 36.6% |
| interstitial | 59 / 41 | 28 | 19 | 40 | 32 | 9 | 32.2% (21.7–44.9) | 78.0% (63.3–88.0) | 67.9% (49.3–82.1) | 43.7% |
| diseased_lungs | 63 / 37 | 34 | 28 | 35 | 31 | 6 | 44.4% (32.8–56.7) | 83.8% (68.9–92.3) | 82.4% (66.5–91.7) | 57.7% |
| hypo_plastic_trachea | 35 / 65 | 0 | 0 | 35 | 65 | 0 | 0.0% (0.0–9.9) | 100.0% (94.4–100.0) | undef. | 0.0% |
| cardiomegaly | 29 / 71 | 16 | 12 | 17 | 67 | 4 | 41.4% (25.5–59.3) | 94.4% (86.4–97.8) | 75.0% (50.5–89.8) | 53.3% |
| pulmonary_nodules | 62 / 38 | 8 | 7 | 55 | 37 | 1 | 11.3% (5.6–21.5) | 97.4% (86.5–99.5) | 87.5% (52.9–97.8) | 20.0% |
| pleural_effusion | 60 / 40 | 1 | 1 | 59 | 40 | 0 | 1.7% (0.3–8.9) | 100.0% (91.2–100.0) | 100.0% (20.7–100.0) | 3.3% |
| rtm | 55 / 45 | 6 | 4 | 51 | 43 | 2 | 7.3% (2.9–17.3) | 95.6% (85.2–98.8) | 66.7% (30.0–90.3) | 13.1% |
| focal_caudodorsal_lung | 47 / 53 | 3 | 3 | 44 | 53 | 0 | 6.4% (2.2–17.2) | 100.0% (93.2–100.0) | 100.0% (43.9–100.0) | 12.0% |
| focal_perihilar | 58 / 42 | 0 | 0 | 58 | 42 | 0 | 0.0% (0.0–6.2) | 100.0% (91.6–100.0) | undef. | 0.0% |
| pulmonary_hypoinflation | 72 / 28 | 11 | 10 | 62 | 27 | 1 | 13.9% (7.7–23.7) | 96.4% (82.3–99.4) | 90.9% (62.3–98.4) | 24.1% |
| right_sided_cardiomegaly | 32 / 68 | 3 | 2 | 30 | 67 | 1 | 6.2% (1.7–20.1) | 98.5% (92.1–99.7) | 66.7% (20.8–93.9) | 11.4% |
| pericardial_effusion | 24 / 76 | 1 | 1 | 23 | 76 | 0 | 4.2% (0.7–20.2) | 100.0% (95.2–100.0) | 100.0% (20.7–100.0) | 8.0% |
| bronchiectasis | 67 / 33 | 0 | 0 | 67 | 33 | 0 | 0.0% (0.0–5.4) | 100.0% (89.6–100.0) | undef. | 0.0% |
| pulmonary_vessel_enlargement | 52 / 48 | 2 | 2 | 50 | 48 | 0 | 3.8% (1.1–13.0) | 100.0% (92.6–100.0) | 100.0% (34.2–100.0) | 7.4% |
| left_sided_cardiomegaly | 28 / 72 | 14 | 10 | 18 | 68 | 4 | 35.7% (20.7–54.2) | 94.4% (86.6–97.8) | 71.4% (45.4–88.3) | 47.6% |
| thoracic_lymphadenopathy | 82 / 18 | 3 | 3 | 79 | 18 | 0 | 3.7% (1.3–10.2) | 100.0% (82.4–100.0) | 100.0% (43.9–100.0) | 7.1% |
| esophagitis | 57 / 43 | 2 | 1 | 56 | 42 | 1 | 1.8% (0.3–9.3) | 97.7% (87.9–99.6) | 50.0% (9.5–90.5) | 3.4% |

**EVAL-06 — CT Week 5 OpenAI M2**

| Condition | Ref + / Ref − | Pred + | TP | FN | TN | FP | Sensitivity (Wilson) | Specificity (Wilson) | Precision (Wilson) | F1 |
|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| perihilar_infiltrate | 2 / 98 | 3 | 1 | 1 | 96 | 2 | 50.0% (9.5–90.5) | 98.0% (92.9–99.4) | 33.3% (6.1–79.2) | 40.0% |
| pneumonia | 6 / 94 | 8 | 6 | 0 | 92 | 2 | 100.0% (61.0–100.0) | 97.9% (92.6–99.4) | 75.0% (40.9–92.9) | 85.7% |
| bronchitis | 15 / 85 | 18 | 9 | 6 | 76 | 9 | 60.0% (35.7–80.2) | 89.4% (81.1–94.3) | 50.0% (29.0–71.0) | 54.5% |
| interstitial | 28 / 72 | 30 | 28 | 0 | 70 | 2 | 100.0% (87.9–100.0) | 97.2% (90.4–99.2) | 93.3% (78.7–98.2) | 96.6% |
| diseased_lungs | 48 / 52 | 33 | 33 | 15 | 52 | 0 | 68.8% (54.7–80.1) | 100.0% (93.1–100.0) | 100.0% (89.6–100.0) | 81.5% |
| hypo_plastic_trachea | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| cardiomegaly | 19 / 81 | 15 | 14 | 5 | 80 | 1 | 73.7% (51.2–88.2) | 98.8% (93.3–99.8) | 93.3% (70.2–98.8) | 82.4% |
| pulmonary_nodules | 6 / 94 | 8 | 5 | 1 | 91 | 3 | 83.3% (43.6–97.0) | 96.8% (91.0–98.9) | 62.5% (30.6–86.3) | 71.4% |
| pleural_effusion | 1 / 99 | 1 | 1 | 0 | 99 | 0 | 100.0% (20.7–100.0) | 100.0% (96.3–100.0) | 100.0% (20.7–100.0) | 100.0% |
| rtm | 2 / 98 | 6 | 2 | 0 | 94 | 4 | 100.0% (34.2–100.0) | 95.9% (90.0–98.4) | 33.3% (9.7–70.0) | 50.0% |
| focal_caudodorsal_lung | 1 / 99 | 3 | 1 | 0 | 97 | 2 | 100.0% (20.7–100.0) | 98.0% (92.9–99.4) | 33.3% (6.1–79.2) | 50.0% |
| focal_perihilar | 2 / 98 | 0 | 0 | 2 | 98 | 0 | 0.0% (0.0–65.8) | 100.0% (96.2–100.0) | undef. | 0.0% |
| pulmonary_hypoinflation | 9 / 91 | 11 | 9 | 0 | 89 | 2 | 100.0% (70.1–100.0) | 97.8% (92.3–99.4) | 81.8% (52.3–94.9) | 90.0% |
| right_sided_cardiomegaly | 1 / 99 | 3 | 1 | 0 | 97 | 2 | 100.0% (20.7–100.0) | 98.0% (92.9–99.4) | 33.3% (6.1–79.2) | 50.0% |
| pericardial_effusion | 0 / 100 | 1 | 0 | 0 | 99 | 1 | undef. | 99.0% (94.6–99.8) | 0.0% (0.0–79.3) | 0.0% |
| bronchiectasis | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| pulmonary_vessel_enlargement | 1 / 99 | 2 | 1 | 0 | 98 | 1 | 100.0% (20.7–100.0) | 99.0% (94.5–99.8) | 50.0% (9.5–90.5) | 66.7% |
| left_sided_cardiomegaly | 15 / 85 | 15 | 13 | 2 | 83 | 2 | 86.7% (62.1–96.3) | 97.6% (91.8–99.4) | 86.7% (62.1–96.3) | 86.7% |
| thoracic_lymphadenopathy | 2 / 98 | 3 | 2 | 0 | 97 | 1 | 100.0% (34.2–100.0) | 99.0% (94.4–99.8) | 66.7% (20.8–93.9) | 80.0% |
| esophagitis | 0 / 100 | 2 | 0 | 0 | 98 | 2 | undef. | 98.0% (93.0–99.4) | 0.0% (0.0–65.8) | 0.0% |

**EVAL-11 — FT Week 7 OpenAI M1**

| Condition | Ref + / Ref − | Pred + | TP | FN | TN | FP | Sensitivity (Wilson) | Specificity (Wilson) | Precision (Wilson) | F1 |
|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| pulmonary_nodules | 6 / 94 | 5 | 1 | 5 | 90 | 4 | 16.7% (3.0–56.4) | 95.7% (89.6–98.3) | 20.0% (3.6–62.4) | 18.2% |
| esophagitis | 59 / 41 | 0 | 0 | 59 | 41 | 0 | 0.0% (0.0–6.1) | 100.0% (91.4–100.0) | undef. | 0.0% |
| pneumonia | 51 / 49 | 0 | 0 | 51 | 49 | 0 | 0.0% (0.0–7.0) | 100.0% (92.7–100.0) | undef. | 0.0% |
| bronchitis | 14 / 86 | 11 | 4 | 10 | 79 | 7 | 28.6% (11.7–54.6) | 91.9% (84.1–96.0) | 36.4% (15.2–64.6) | 32.0% |
| interstitial | 19 / 81 | 9 | 3 | 16 | 75 | 6 | 15.8% (5.5–37.6) | 92.6% (84.8–96.6) | 33.3% (12.1–64.6) | 21.4% |
| diseased_lungs | 33 / 67 | 19 | 10 | 23 | 58 | 9 | 30.3% (17.4–47.3) | 86.6% (76.4–92.8) | 52.6% (31.7–72.7) | 38.5% |
| hypo_plastic_trachea | 12 / 88 | 0 | 0 | 12 | 88 | 0 | 0.0% (0.0–24.2) | 100.0% (95.8–100.0) | undef. | 0.0% |
| cardiomegaly | 4 / 96 | 11 | 3 | 1 | 88 | 8 | 75.0% (30.1–95.4) | 91.7% (84.4–95.7) | 27.3% (9.7–56.6) | 40.0% |
| pleural_effusion | 28 / 72 | 3 | 3 | 25 | 72 | 0 | 10.7% (3.7–27.2) | 100.0% (94.9–100.0) | 100.0% (43.9–100.0) | 19.4% |
| perihilar_infiltrate | 54 / 46 | 0 | 0 | 54 | 46 | 0 | 0.0% (0.0–6.6) | 100.0% (92.3–100.0) | undef. | 0.0% |
| rtm | 21 / 79 | 0 | 0 | 21 | 79 | 0 | 0.0% (0.0–15.5) | 100.0% (95.4–100.0) | undef. | 0.0% |
| focal_caudodorsal_lung | 38 / 62 | 1 | 0 | 38 | 61 | 1 | 0.0% (0.0–9.2) | 98.4% (91.4–99.7) | 0.0% (0.0–79.3) | 0.0% |
| right_sided_cardiomegaly | 5 / 95 | 0 | 0 | 5 | 95 | 0 | 0.0% (0.0–43.4) | 100.0% (96.1–100.0) | undef. | 0.0% |
| focal_perihilar | 52 / 48 | 0 | 0 | 52 | 48 | 0 | 0.0% (0.0–6.9) | 100.0% (92.6–100.0) | undef. | 0.0% |
| left_sided_cardiomegaly | 5 / 95 | 0 | 0 | 5 | 95 | 0 | 0.0% (0.0–43.4) | 100.0% (96.1–100.0) | undef. | 0.0% |
| bronchiectasis | 26 / 74 | 0 | 0 | 26 | 74 | 0 | 0.0% (0.0–12.9) | 100.0% (95.1–100.0) | undef. | 0.0% |
| pulmonary_vessel_enlargement | 5 / 95 | 3 | 2 | 3 | 94 | 1 | 40.0% (11.8–76.9) | 98.9% (94.3–99.8) | 66.7% (20.8–93.9) | 50.0% |
| thoracic_lymphadenopathy | 46 / 54 | 1 | 1 | 45 | 54 | 0 | 2.2% (0.4–11.3) | 100.0% (93.4–100.0) | 100.0% (20.7–100.0) | 4.3% |
| pulmonary_hypoinflation | 32 / 68 | 1 | 1 | 31 | 68 | 0 | 3.1% (0.6–15.7) | 100.0% (94.7–100.0) | 100.0% (20.7–100.0) | 6.1% |
| pericardial_effusion | 2 / 98 | 0 | 0 | 2 | 98 | 0 | 0.0% (0.0–65.8) | 100.0% (96.2–100.0) | undef. | 0.0% |
| Fe_Alveolar | 22 / 78 | 2 | 1 | 21 | 77 | 1 | 4.5% (0.8–21.8) | 98.7% (93.1–99.8) | 50.0% (9.5–90.5) | 8.3% |

**EVAL-12 — FT Week 7 OpenAI M2**

| Condition | Ref + / Ref − | Pred + | TP | FN | TN | FP | Sensitivity (Wilson) | Specificity (Wilson) | Precision (Wilson) | F1 |
|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| pulmonary_nodules | 5 / 95 | 5 | 4 | 1 | 94 | 1 | 80.0% (37.6–96.4) | 98.9% (94.3–99.8) | 80.0% (37.6–96.4) | 80.0% |
| esophagitis | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| pneumonia | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| bronchitis | 38 / 62 | 11 | 11 | 27 | 62 | 0 | 28.9% (17.0–44.8) | 100.0% (94.2–100.0) | 100.0% (74.1–100.0) | 44.9% |
| interstitial | 6 / 94 | 9 | 6 | 0 | 91 | 3 | 100.0% (61.0–100.0) | 96.8% (91.0–98.9) | 66.7% (35.4–87.9) | 80.0% |
| diseased_lungs | 46 / 54 | 19 | 18 | 28 | 53 | 1 | 39.1% (26.4–53.5) | 98.1% (90.2–99.7) | 94.7% (75.4–99.1) | 55.4% |
| hypo_plastic_trachea | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| cardiomegaly | 10 / 90 | 11 | 9 | 1 | 88 | 2 | 90.0% (59.6–98.2) | 97.8% (92.3–99.4) | 81.8% (52.3–94.9) | 85.7% |
| pleural_effusion | 3 / 97 | 3 | 3 | 0 | 97 | 0 | 100.0% (43.9–100.0) | 100.0% (96.2–100.0) | 100.0% (43.9–100.0) | 100.0% |
| perihilar_infiltrate | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| rtm | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| focal_caudodorsal_lung | 1 / 99 | 1 | 0 | 1 | 98 | 1 | 0.0% (0.0–79.3) | 99.0% (94.5–99.8) | 0.0% (0.0–79.3) | 0.0% |
| right_sided_cardiomegaly | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| focal_perihilar | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| left_sided_cardiomegaly | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| bronchiectasis | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| pulmonary_vessel_enlargement | 3 / 97 | 3 | 3 | 0 | 97 | 0 | 100.0% (43.9–100.0) | 100.0% (96.2–100.0) | 100.0% (43.9–100.0) | 100.0% |
| thoracic_lymphadenopathy | 1 / 99 | 1 | 1 | 0 | 99 | 0 | 100.0% (20.7–100.0) | 100.0% (96.3–100.0) | 100.0% (20.7–100.0) | 100.0% |
| pulmonary_hypoinflation | 1 / 99 | 1 | 1 | 0 | 99 | 0 | 100.0% (20.7–100.0) | 100.0% (96.3–100.0) | 100.0% (20.7–100.0) | 100.0% |
| pericardial_effusion | 0 / 100 | 0 | 0 | 0 | 100 | 0 | undef. | 100.0% (96.3–100.0) | undef. | undef. |
| Fe_Alveolar | 3 / 97 | 2 | 2 | 1 | 97 | 0 | 66.7% (20.8–93.9) | 100.0% (96.2–100.0) | 100.0% (34.2–100.0) | 80.0% |

**EVAL-13 — CA Week 7 OpenAI M1**

| Condition | Ref + / Ref − | Pred + | TP | FN | TN | FP | Sensitivity (Wilson) | Specificity (Wilson) | Precision (Wilson) | F1 |
|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| gastritis | 29 / 71 | 9 | 6 | 23 | 68 | 3 | 20.7% (9.8–38.4) | 95.8% (88.3–98.6) | 66.7% (35.4–87.9) | 31.6% |
| ascites | 19 / 81 | 4 | 3 | 16 | 80 | 1 | 15.8% (5.5–37.6) | 98.8% (93.3–99.8) | 75.0% (30.1–95.4) | 26.1% |
| colitis | 25 / 75 | 8 | 3 | 22 | 70 | 5 | 12.0% (4.2–30.0) | 93.3% (85.3–97.1) | 37.5% (13.7–69.4) | 18.2% |
| liver_mass | 13 / 87 | 2 | 2 | 11 | 87 | 0 | 15.4% (4.3–42.2) | 100.0% (95.8–100.0) | 100.0% (34.2–100.0) | 26.7% |
| pancreatitis | 75 / 25 | 3 | 2 | 73 | 24 | 1 | 2.7% (0.7–9.2) | 96.0% (80.5–99.3) | 66.7% (20.8–93.9) | 5.1% |
| microhepatia | 14 / 86 | 6 | 1 | 13 | 81 | 5 | 7.1% (1.3–31.5) | 94.2% (87.1–97.5) | 16.7% (3.0–56.4) | 10.0% |
| small_intestinal_obstruction | 21 / 79 | 8 | 4 | 17 | 75 | 4 | 19.0% (7.7–40.0) | 94.9% (87.7–98.0) | 50.0% (21.5–78.5) | 27.6% |
| splenic_mass | 18 / 82 | 3 | 1 | 17 | 80 | 2 | 5.6% (1.0–25.8) | 97.6% (91.5–99.3) | 33.3% (6.1–79.2) | 9.5% |
| splenomegaly | 19 / 81 | 3 | 1 | 18 | 79 | 2 | 5.3% (0.9–24.6) | 97.5% (91.4–99.3) | 33.3% (6.1–79.2) | 9.1% |
| hepatomegaly | 47 / 53 | 11 | 11 | 36 | 53 | 0 | 23.4% (13.6–37.2) | 100.0% (93.2–100.0) | 100.0% (74.1–100.0) | 37.9% |

**EVAL-14 — CA Week 7 OpenAI M2**

| Condition | Ref + / Ref − | Pred + | TP | FN | TN | FP | Sensitivity (Wilson) | Specificity (Wilson) | Precision (Wilson) | F1 |
|---|---|---:|---:|---:|---:|---:|---|---|---|---|
| gastritis | 16 / 84 | 9 | 9 | 7 | 84 | 0 | 56.2% (33.2–76.9) | 100.0% (95.6–100.0) | 100.0% (70.1–100.0) | 72.0% |
| ascites | 5 / 95 | 4 | 4 | 1 | 95 | 0 | 80.0% (37.6–96.4) | 100.0% (96.1–100.0) | 100.0% (51.0–100.0) | 88.9% |
| colitis | 24 / 76 | 8 | 8 | 16 | 76 | 0 | 33.3% (18.0–53.3) | 100.0% (95.2–100.0) | 100.0% (67.6–100.0) | 50.0% |
| liver_mass | 2 / 98 | 2 | 2 | 0 | 98 | 0 | 100.0% (34.2–100.0) | 100.0% (96.2–100.0) | 100.0% (34.2–100.0) | 100.0% |
| pancreatitis | 4 / 96 | 3 | 2 | 2 | 95 | 1 | 50.0% (15.0–85.0) | 99.0% (94.3–99.8) | 66.7% (20.8–93.9) | 57.1% |
| microhepatia | 6 / 94 | 6 | 6 | 0 | 94 | 0 | 100.0% (61.0–100.0) | 100.0% (96.1–100.0) | 100.0% (61.0–100.0) | 100.0% |
| small_intestinal_obstruction | 8 / 92 | 8 | 6 | 2 | 90 | 2 | 75.0% (40.9–92.9) | 97.8% (92.4–99.4) | 75.0% (40.9–92.9) | 75.0% |
| splenic_mass | 3 / 97 | 3 | 3 | 0 | 97 | 0 | 100.0% (43.9–100.0) | 100.0% (96.2–100.0) | 100.0% (43.9–100.0) | 100.0% |
| splenomegaly | 3 / 97 | 3 | 3 | 0 | 97 | 0 | 100.0% (43.9–100.0) | 100.0% (96.2–100.0) | 100.0% (43.9–100.0) | 100.0% |
| hepatomegaly | 10 / 90 | 11 | 10 | 0 | 89 | 1 | 100.0% (72.2–100.0) | 98.9% (94.0–99.8) | 90.9% (62.3–98.4) | 95.2% |


