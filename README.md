# Vetology Radiology Report Evaluation

A research and engineering project from the Vetology Free Training Program (October–November 2026). It evaluates how general-purpose large language models (LLMs) classify **written veterinary radiology reports** into binary condition labels, and how strongly the measured performance depends on the reference labels used for scoring.

> **Scope.** The models received report **text** only: the original radiologist's Findings, Conclusions and Recommendations. No radiographic images were supplied to or analysed by any model.
>
> This work does not evaluate image interpretation or clinical diagnosis. It does not establish clinical validity, clinical readiness or suitability for deployment.

> **Confidentiality.** Vetology source data is confidential and is not in this repository. That includes raw and encoded input workbooks, manually scored reference files, report text, case-level records, prediction files and evaluation workbooks. Only code, approved prompts, non-confidential run metadata and aggregate results are published. Never commit `.env` files, API keys, datasets or generated workbooks.

## Contents

1. [Research overview](#research-overview)
2. [Methodology summary](#methodology-summary)
3. [Key findings](#key-findings)
4. [Limitations and interpretation](#limitations-and-interpretation)
5. [Manuscript and publication status](#manuscript-and-publication-status)
6. [Repository structure](#repository-structure)
7. [Setup](#setup)
8. [Running the applications](#running-the-applications)
9. [Reproducing the statistics and manuscript documents](#reproducing-the-statistics-and-manuscript-documents)
10. [Tests](#tests)
11. [Documentation index](#documentation-index)
12. [Terminology](#terminology)

## Research overview

**Objective:** to describe how general-purpose LLMs perform at binary multi-condition classification of veterinary radiology report text, and how that performance depends on the reference-label workflow.

**Research questions:**
- **RQ1.** How does performance vary across three datasets? This is descriptive; the datasets do not form a controlled species or anatomical comparison.
- **RQ2.** How do results differ between two reference-label sets, and how far do those sets agree?
- **RQ3.** Which conditions show strong or weak performance?
- **RQ4.** On Canine Thorax only, how do an OpenAI model and a Gemini model differ?
- **RQ5.** On Canine Thorax only, how consistent are separate executions under nominally identical settings?

**The project has three connected strands:**
- **Research:** a pilot evaluation across three datasets and two reference workflows.
- **Engineering:**
  - versioned prompts pinned by SHA-256 digests;
  - strict validation of the JSON output;
  - run manifests;
  - deterministic offline scoring;
  - a registered statistical workflow.
- **Product:** a *proposed*, untested human-in-the-loop report-structuring concept. It is described in the manuscript as a hypothesis only. It has not been implemented, validated or commercially assessed.

The full methods, results and discussion are in the manuscript: [`paper/Research_Paper_Final_Candidate_v1.0.md`](paper/Research_Paper_Final_Candidate_v1.0.md).

## Methodology summary

**Input.** The model receives three fields of the original radiologist's report: Findings, Conclusions and Recommendations.
- An empty field is sent as `[Not provided]`.
- The following are excluded in code: CaseIDs, reference labels, the original-radiologist field and the AI-generated report fields.

**Output.** The model returns one JSON object with every condition key exactly once, each valued `Positive` or `Negative`. There is no "uncertain" class.
- Validation is strict: exactly one object, the exact key set, no duplicate keys and only the two permitted values.
- Invalid responses are retried, never repaired.

**Datasets.** Each dataset is the first 100 populated records supplied by the programme, a convenience sample rather than a random one.

| Dataset | Reports | Conditions | Report–condition pairs | Active prompt | Models evaluated |
|---|---:|---:|---:|---|---|
| Canine Thorax (CT) | 100 | 20 | 2,000 | Canine Thorax Master Prompt V1.3 | GPT-4.1 mini (Weeks 4 and 5); Gemini `gemini-3.8-flash` (Week 7) |
| Feline Thorax (FT) | 100 | 21 | 2,100 | Feline Thorax Master Prompt V1.2 | GPT-4.1 mini |
| Canine Abdomen (CA) | 100 | 10 | 1,000 | Canine Abdomen Master Prompt V1.4 | GPT-4.1 mini |

All runs used temperature 0. Model aliases were recorded, but provider snapshot identifiers were not.

**Two reference-label workflows.** Each was scored separately and never combined:

- **Matrix 1:** the original condition labels created by a Vetology radiologist. The labelling protocol was not available.
- **Matrix 2:** a three-reviewer, majority-vote research-team reference. Its project name, "Gold Standard", appears in code and workbook names.
  - Three reviewers (the author and two other research-team members) each labelled every condition independently; a label supported by at least two of them became final.
  - Reviewers were blinded to model outputs **but could see Matrix 1 labels**, so anchoring or incorporation bias cannot be excluded.
  - The individual reviewer files were not retained, so **inter-reviewer reliability was not calculated and cannot be**.
  - Reviewer qualifications were not available.
  - Matrix 2 is **not** clinical ground truth, radiologist adjudication or expert consensus.

**Evaluations.** There are ten reference-based evaluations:
- **Canine Thorax:** three experiments (Week 4 and Week 5 GPT-4.1 mini, Week 7 Gemini), each scored against both matrices, with a **separate prediction batch for each matrix**.
- **Feline Thorax and Canine Abdomen:** **one shared prediction batch each**, scored against both matrices.
- Canine Thorax also has an **exploratory common-batch rescoring**: each Week 5 batch was scored against the other reference. It is reported alongside the original separate-batch results and does not replace them.

**Metrics.** For each condition, the predictions give TP/FN/TN/FP counts, from which the following are calculated:
- accuracy, sensitivity, specificity and precision;
- F1, defined as 2TP/(2TP+FP+FN);
- micro and macro averages.

A zero denominator makes a metric undefined; it is never reported as 0.

**Statistics** (`analysis/week08_statistics.py`):
- Uncertainty intervals come from a report-level cluster bootstrap (B = 10,000, seed 20261128, percentile 95% intervals).
- Each condition's proportions get 95% Wilson intervals.
- Paired contrasts are computed only on shared predictions.
- Reference-set agreement is reported as positive and negative agreement plus Cohen's κ.
- Per-condition exact McNemar tests with Holm adjustment are exploratory.
- Some settings were finalised during the analysis rather than fully pre-specified.

## Key findings

The values below come from the manuscript tables, which were verified against `07_statistical_results.json`. M1 = Matrix 1; M2 = Matrix 2.

**Specificity.** At least 96.0% in all ten evaluations.

**Sensitivity against each reference:**

| Comparison | Sensitivity, M1 | Sensitivity, M2 |
|---|---:|---:|
| Feline Thorax (shared predictions) | 5.43% | 49.57% |
| Canine Abdomen (shared predictions) | 12.14% | 65.43% |
| Canine Thorax, Week 5 (separate batches) | 12.01% | 79.75% |
| Canine Thorax, Week 5 (exploratory common-batch rescoring) | 12.01% | 79.11% |

**Reference-set agreement.** The two reference sets disagreed substantially: positive agreement was 12–24%, and Cohen's κ was 0.03–0.13. Matrix 1 marked 3.5–6.6 times as many report–condition pairs Positive as Matrix 2.

**Canine Thorax only:**
- **Model comparison:** GPT-4.1 mini and Gemini agreed on about 97% of predictions, but balanced sensitivity and specificity differently.
- **Repeat runs:** separate executions at temperature 0 differed on 8–13 of 2,000 pairs.

**Interpretation.** Measured performance depended strongly on the reference-label workflow. Higher sensitivity against Matrix 2 does not show that Matrix 2 is more accurate; neither reference is established as clinical ground truth.

## Limitations and interpretation

- **Sample:** the first 100 populated records per dataset, from one source. This is a convenience sample, not a random one, and may not be representative.
- **Text only:** no images were used. Reference labels may encode information absent from the report text.
- **References are not independent:** Matrix 2 reviewers could see Matrix 1. Reviewer-level files and qualifications are unavailable, and neither reference is clinically validated.
- **Evaluation independence:**
  - prompt-development cases overlapped with evaluation cases, so the evaluation sets are not held out;
  - the prompt developer was also a Matrix 2 reviewer.
- **Confounding:** condition sets, prevalence, prompts, uncertainty rules and batch designs all differ between datasets, so no species, anatomical or prompt effect can be inferred.
- **Models:**
  - the model comparison covers Canine Thorax only, with one run per model;
  - snapshot identifiers were not recorded;
  - temperature 0 did not guarantee identical outputs;
  - the repeat evidence is incidental, not from designed repeat runs.
- **Statistics:** estimates for sparse conditions are imprecise or undefined, and the per-condition tests are exploratory.
- **No clinical validation** was performed.

## Manuscript and publication status

**Manuscript.** [`paper/Research_Paper_Final_Candidate_v1.0.md`](paper/Research_Paper_Final_Candidate_v1.0.md) is the canonical source.
- It is generated as an identified Word file and PDF (`.docx`, `.pdf`) and as an anonymised `_Blinded.docx` for double-anonymized review.
- Earlier drafts (v0.1–v0.9) are kept in `paper/` as history.

**Working target journal:** *Veterinary Radiology & Ultrasound*, Original Investigation. The manuscript has not been submitted or accepted.

**Status recorded on 2026-11-29:**
- The submission package is prepared.
- **The journal's Animal Use and Financial Disclosure Form remains outstanding** (see [`paper/REMINDER_PENDING_WILEY_FORM.md`](paper/REMINDER_PENDING_WILEY_FORM.md)).
- No separate institutional ethics approval or exemption was obtained. Vetology's permission to use the programme data is not ethics approval.
- The author reports that the journal editor was consulted about the ethics situation and advised proceeding.

**Publication documents:**

| Document | Purpose |
|---|---|
| [`paper/README.md`](paper/README.md) | Manuscript workspace guide and status |
| [`paper/FINAL_PRESUBMISSION_AUDIT.md`](paper/FINAL_PRESUBMISSION_AUDIT.md) | Final statistical, anonymisation, confidentiality and journal-format audit |
| [`paper/FINALISATION_REPORT.md`](paper/FINALISATION_REPORT.md) | Verification commands and results for the v1.0 build |
| [`paper/AUTHOR_CONFIRMATIONS_REQUIRED.md`](paper/AUTHOR_CONFIRMATIONS_REQUIRED.md) | Author declarations and confirmations |
| [`paper/JOURNAL_SELECTION_AND_SUBMISSION_GATE.md`](paper/JOURNAL_SELECTION_AND_SUBMISSION_GATE.md) | Journal requirements and submission gate |

## Repository structure

```text
vetology-radiology-evaluation/
├── README.md, requirements.txt, .env.example, .gitignore
├── .github/workflows/build-manuscript.yml   # CI: builds manuscript DOCX, PDF and blinded DOCX
├── src/
│   ├── week_02/          # historical scaffold and provider demonstration scripts
│   ├── week_04/          # first Canine Thorax application (historical; unchanged)
│   ├── week_05/          # independent rebuild of Week 4 (OpenAI); python -m week_05
│   ├── week_07/          # application-aware engine: Canine Thorax (Gemini),
│   │                     # Feline Thorax and Canine Abdomen (OpenAI); python -m week_07
│   └── common/, week_01/, week_03/, week_06/   # placeholders (.gitkeep only)
├── outputs/week_07/      # committed: run_manifest.json files only (execution metadata;
│                         # input-workbook names and digests redacted)
├── analysis/             # week08_statistics.py (statistics) and its unit tests
├── Vetology_Research_Knowledge_Base/
│   ├── 01_ChatGPT_Extractions/, 02_Claude_Extractions/   # source summaries (.docx)
│   ├── 03_Consolidated_Knowledge_Base/   # methodology, decisions, literature, FLAIR crosswalk
│   └── 04_Evidence_and_Artifacts/        # run register, confusion-matrix register,
│                                         # prompts index, statistical results (07_*)
├── paper/                # manuscript, generated documents, figures, build tools, status notes
│   ├── figures/          # SVG sources; PNG renderings (identified and blinded)
│   └── tools/            # render_figures.js, build_docx.py, build_blinded.py
└── docs/                 # project documentation (see Documentation index)
```

**What is and is not committed:**
- **Research artifacts in the repository:** code, prompts, the knowledge base, aggregate statistical results and the manuscript.
- **Generated outputs:** predictions, error logs and evaluation workbooks are written under `outputs/` and stay local, because `*.jsonl`, `*.xlsx` and `data/` are gitignored.
- **Local input data:** belongs in the gitignored `data/` folder; the default paths are `data/week_04_inputs/` and `data/week_07_inputs/`. It is never committed.

## Setup

Python 3 is required. The project has been run with Python 3.13 (Linux) and Python 3.14 (Windows 11). Run all commands from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate              # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

`requirements.txt` pins the packages for the Week 2–7 code. Two other tool sets are needed for specific tasks and are **not** in `requirements.txt`:
- **Statistics script:** `analysis/week08_statistics.py` also needs `numpy`; it was verified with numpy 2.5.3 and openpyxl 3.1.5.
- **Manuscript build:** needs pandoc, LibreOffice and `python-docx`, plus Node.js with Playwright to render the figures.

**Credentials.** Live model runs need API keys. Copy `.env.example` to `.env` and add your own keys. `.env` is gitignored; never commit it or put real keys in documentation.

| Variable | Used by | Default |
|---|---|---|
| `OPENAI_API_KEY` | Weeks 4/5; Week 7 Feline Thorax and Canine Abdomen | required for live runs |
| `OPENAI_MODEL`, `OPENAI_TEMPERATURE`, `OPENAI_TIMEOUT_SECONDS` | as above | `gpt-4.1-mini`, `0`, `90` |
| `OPENAI_MAX_RETRIES` | Weeks 4/5 only (ignored by Week 7, which fixes transport retries at 0) | `2` |
| `GOOGLE_API_KEY` | Week 7 Canine Thorax (Gemini) | required for live runs |
| `GEMINI_MODEL`, `GEMINI_TEMPERATURE`, `GEMINI_TIMEOUT_SECONDS` | as above | `gemini-3.8-flash`, `0`, `90` |

Week 7 refuses to run if `GEMINI_MAX_RETRIES` is set.

## Running the applications

Set `PYTHONPATH=src` first:
- PowerShell: `$env:PYTHONPATH = "src"`
- macOS/Linux: `export PYTHONPATH=src`

Each command takes `--workflow matrix1` or `--workflow matrix2`. Use `--help` on any command for its full options.

**Only `batch` contacts a model provider, and it makes billable API requests.** Every other command works offline on local files.

**Week 5 rebuild (Canine Thorax, OpenAI):**

```bash
python -m week_05 config --workflow matrix1              # show settings (offline)
python -m week_05 validate-data --workflow matrix2       # validate the input workbook (offline)
python -m week_05 compare-references --workflow matrix2  # compare the two reference loaders (offline)
python -m week_05 batch --workflow matrix1               # BILLABLE: classify with OpenAI
python -m week_05 evaluate --workflow matrix1            # score saved predictions; write the workbook
```

**Week 7 (Canine Thorax with Gemini; OpenAI-vs-Gemini comparison):**

```bash
python -m week_07 batch --workflow matrix1               # BILLABLE: classify with Gemini
python -m week_07 evaluate --workflow matrix1
python -m week_07 compare --workflow matrix1             # compare with Week 5 OpenAI predictions (offline)
```

**Week 7 (Feline Thorax and Canine Abdomen with OpenAI).** Add `--application feline_thorax` or `--application canine_abdomen`, and pass the input workbooks with `--input`. Predictions are generated once, from Matrix 1, and reused for the Matrix 2 evaluation:

```bash
python -m week_07 batch --application feline_thorax --workflow matrix1 --provider openai --input M1.xlsx --matrix2-input M2.xlsx   # BILLABLE
python -m week_07 evaluate --application feline_thorax --workflow matrix1 --input M1.xlsx
python -m week_07 evaluate --application feline_thorax --workflow matrix2 --input M2.xlsx --prediction-source-input M1.xlsx
```

**Safeguards and outputs:**
- Each workflow writes only to its own folder under `outputs/week_05/` or `outputs/week_07/`.
- Prompts are integrity-checked by SHA-256, and a modified prompt stops the run.
- Reference labels are never sent to the model.

Full command references, exit codes and safeguards are in [`docs/project_documentation.md`](docs/project_documentation.md) §§10–11 (Week 5) and §§17–18 (Week 7). The Week 4 application is historical; see §§6–8.

## Reproducing the statistics and manuscript documents

**Statistics.** The script needs the confidential case-level bundle, which is not in this repository and is available only with Vetology's permission. It aborts if any recomputed confusion count differs from the registered value.

```bash
python analysis/week08_statistics.py --bundle /path/to/files-bundle-01 --out-md <results.md> --out-json <results.json>
```

The committed outputs are `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_Statistical_Analysis_Results.md` and `07_statistical_results.json`.

**Manuscript documents.** The GitHub Actions workflow rebuilds these automatically when the manuscript or the build tools change. To build them locally:

```bash
node paper/tools/render_figures.js        # SVG -> PNG, identified and blinded
python paper/tools/build_docx.py paper/Research_Paper_Final_Candidate_v1.0.md --pdf
python paper/tools/build_blinded.py       # anonymised DOCX; fails if any identifier remains
```

## Tests

All automated tests run offline: they need no API key and make no network requests.

```bash
python -m unittest analysis/test_week08_statistics.py
PYTHONPATH=src python -m unittest discover -s src/week_05/tests -t src
PYTHONPATH=src python -m unittest discover -s src/week_07/tests -t src
python -m flake8 --max-line-length=100 src/week_05 src/week_07
```

Week 4 tests (historical):

```bash
python src/week_04/test_response_validator.py
python src/week_04/test_batch_processor.py
PYTHONPATH=src python -m unittest discover -s src/week_04/matrix_1 -p "test_*.py"
```

**Status verified on 2026-11-29** (Linux, Python 3.13, after installing `requirements.txt`):

| Suite | Result |
|---|---|
| `analysis/test_week08_statistics.py` | 9 run, all passed |
| Week 7 | 504 run: 499 passed, 5 skipped (opt-in tests that need local data) |
| Week 5 | 338 run: 326 passed, 9 skipped (baseline data absent), **3 errors** |
| Week 4 `test_response_validator.py` | **Fails** |
| Week 4 batch-processor and Matrix 1 tests | Pass |
| `flake8` | **1 finding:** line too long in `src/week_05/tests/test_reference_loader.py:39` |

**Why the errors occur.** The 3 Week 5 errors and the Week 4 failure come from case-level fixture files that the 2026-11-29 confidentiality cleanup removed:
- `src/week_04/case1_raw_response.json`
- `outputs/week_04/matrix_1/single_case_test.json`

The tests still reference these files. The code under test was not changed.

The results recorded at each project stage are in [`docs/testing_log.md`](docs/testing_log.md).

## Documentation index

| Document | Content |
|---|---|
| [`docs/project_documentation.md`](docs/project_documentation.md) | Technical record: data handling, architecture, workflows, evaluation methodology, results by week, limitations |
| [`docs/weekly_progress.md`](docs/weekly_progress.md) | Progress summary by programme week |
| [`docs/DECISION_LOG.md`](docs/DECISION_LOG.md) | Numbered technical, evaluation and research decisions (D-001 onward) |
| [`docs/testing_log.md`](docs/testing_log.md) | Test and verification records by stage |
| [`docs/CHANGELOG.md`](docs/CHANGELOG.md) | Dated change history |
| [`paper/README.md`](paper/README.md) | Manuscript workspace |
| [`Vetology_Research_Knowledge_Base/`](Vetology_Research_Knowledge_Base/) | Research evidence base: run register, metrics register, statistical results, literature matrix |

The documents under `docs/` are cumulative records. Entries written during earlier weeks describe the project state at that time; later entries and the manuscript take precedence.

## Terminology

| Term | Meaning |
|---|---|
| LLM | Large language model |
| CT, FT, CA | Canine Thorax, Feline Thorax, Canine Abdomen |
| Matrix 1 (M1) | Evaluation against the original Vetology radiologist-created labels |
| Matrix 2 (M2) | Evaluation against the three-reviewer majority-vote research reference ("Gold Standard" is its historical project name only) |
| TP / FN / TN / FP | True positive / false negative / true negative / false positive (Positive = condition labelled present) |
| PA / NA | Positive / negative agreement between the two reference sets |
| κ | Cohen's kappa |
| Week *n* | The programme week in which work or a model run was performed |

**Branches.** This branch, `week-08/research-paper-development`, holds the complete project record. Earlier work was developed on `week-05/claude-code-rebuild`, `week-07/gemini-model-evaluation` and `week-07/feline-thorax-and-canine-abdomen`.
