# Testing Log

This log distinguishes user-reported live tests, offline tests, and work that has not yet been verified. Do not infer a successful test from the existence of a script or output file.

Entries are dated records of the state at the time. The most recent verification is the final record at the end of this file.

| Week / Block | Component | Test / evidence | Result | Notes |
|---|---|---|---|---|
| 2 | `main.py` | Run against canine thorax workbook | Passed (user-reported) | Detected 20 condition columns and generated output workbook. |
| 2 | `main.py` | Inspect output layout | Passed (user-reported) | Visually matched the example structure. |
| 2 | `main.py` | `python main.py --help` | Passed (user-reported) | Input and optional output arguments displayed. |
| 2 | Week 2 scripts | Flake8 | Passed (user-reported) | Reported after line-length corrections. |
| 3 | V1.3 prompt loader | Load prompt and inspect condition keys | Passed (user-reported) | Prompt loaded; 20 conditions detected. |
| 4 / Block 1 | Data loader | Validate first 100 cases and Gold Standard | Passed (user-reported) | 100 cases, 20 conditions, 2,000 labels; LLM payload restricted to original report fields. |
| 4 / Block 2 | Prompt integration | Load V1.3 prompt | Passed (user-reported) | Prompt length reported as 8,710 characters; 20 condition keys. |
| 4 / Block 3 | LangChain/OpenAI | Single-case live API request (CaseID 1) | Passed (user-reported) | HTTP 200 and response returned. This was a billable API call. |
| 4 / Block 4 | Response validator | Valid response and invalid-format test cases | Passed (user-reported) | Checked exact keys, canonical order, missing/unexpected keys, invalid labels, markdown fences, non-object JSON, and duplicate keys. |
| 4 / Block 5 | Batch processor | Offline tests for checkpoint, restart, retry, and error logging | Passed (assistant-run offline tests) | No API request in these tests. |
| 4 / Block 5 | Live batch | Process first 100 cases | Passed (user-reported) | 100 successful predictions, zero final failures; one case needed a second application attempt. Transport-level retries may add HTTP attempts. |
| 4 / Block 6 | Matrix 2 evaluation | Compare 100-case predictions with approved Gold Standard | Completed (user-reported deliverable) | 2,000 labels; accuracy 96.50%, sensitivity 80.38%, specificity 97.88%; TP 127, FN 31, TN 1,803, FP 39. |
| 4 | Mismatch review | Review and reconcile all mismatches | Completed provisionally | 70 unique mismatches: 31 FN and 39 FP. Authorized adjudication is still pending. |
| 4 | Matrix 1 evaluation | Evaluate 100 cases × 20 conditions against the maintained reference labels | Completed | TP 128, FN 921, TN 913, FP 38; accuracy 52.05%, sensitivity 12.20%, specificity 96.00%, precision 77.11%, F1 21.07%. |
| 4 | Matrix 1 mismatch screening | Screen mismatch report text across all 20 conditions | Completed (text screening) | 959 mismatches: 921 FN and 38 FP. Screening is not veterinary adjudication. |
| 4 | JSON prompt configuration | `python -m unittest -v test_prompt_config_loader.py` from `src/week_04/optional_json_config` | Passed (user-reported) | Five tests passed locally; no API calls or LLM execution. |
| 4 | Authorized adjudication | Veterinary review of Matrix 1 and Matrix 2 mismatch registers | Pending | Do not revise baseline Gold Standard or predictions without approval. |

## Week 4 evaluation details (Matrix 2: Gold Standard vs LLM)

- Dataset: first 100 canine thorax cases (CaseID 1–100).
- Conditions: 20.
- Total binary labels: 2,000.
- Evaluation reference: approved Gold Standard.
- Confusion counts: TP 127, FN 31, TN 1,803, FP 39.
- Aggregate accuracy: 96.50%.
- Aggregate sensitivity: 80.38%.
- Aggregate specificity: 97.88%.
- Aggregate precision: 76.51%; F1: 78.40% (as recorded in the delivered Matrix 2 workbook, together with a Balanced Accuracy row of 89.13%).

These are aggregate pilot metrics. The label distribution is imbalanced, and sensitivity is not meaningful for conditions with no positive Gold Standard cases. The results do not establish clinical readiness.

## Test recording template

For each new test, record:
- Date:
- Component:
- Command / procedure:
- Expected result:
- Actual result:
- Status: Passed / Failed / Not tested:
- Error and resolution:
- Evidence / output filename:
- Related commit/tag:


## Week 4 optional JSON configuration — detailed test evidence

**Component:** `src/week_04/optional_json_config/prompt_config_loader.py`

**User-reported command (run from the optional task directory):**

```powershell
python -m unittest -v test_prompt_config_loader.py
```

**Actual result:** 5 tests passed, 0 failures.

| Test | Expected behavior | Result |
|---|---|---|
| `test_loads_v13_configuration` | Load metadata, V1.3 version, 20 condition keys, valid labels, and non-empty prompt | Passed |
| `test_load_system_prompt_returns_prompt_text` | Return the prompt string from JSON | Passed |
| `test_missing_configuration_raises_file_not_found` | Raise `FileNotFoundError` for a missing file | Passed |
| `test_invalid_json_raises_value_error` | Raise `ValueError` for malformed JSON | Passed |
| `test_missing_required_field_raises_value_error` | Reject configuration missing required fields | Passed |

**Scope limitation:** These tests verify local JSON configuration loading and validation only. They do not test API connectivity, LLM behavior, classification quality, or dataset processing.


## Week 5 — Claude Code rebuild: verification record (2026-11-10)

The Week 5 development and regression test suites recorded below are offline and make no API requests. At the 2026-11-10 development closeout, live testing had not been approved and no live OpenAI API request had been made. The cloud-environment results below were run on Python 3.13.18 (Linux). Separate live batch executions were later approved and completed on 2026-11-12; see the local Windows execution record.

### Final test suite (authoritative)

| Check | Command | Result |
|---|---|---|
| Week 5 unit and integration tests | `PYTHONPATH=src python -m unittest discover -s src/week_05/tests -t src` | **338 tests passed**: 0 failures, 0 errors, 0 skipped |
| Network isolation | Same suite with socket connections blocked | 338 passed; **0 network connection attempts** |
| Code style | `python -m flake8 --max-line-length=100 src/week_05` | Clean |
| Real-data tests without data | `test_baseline_artifacts.py` with the baseline files absent | All 9 skipped with an explanatory message (no failure); the 338-pass result above was run with the baseline files present |

The suite covers configuration and fail-fast checks; prompt integrity and byte-identical message construction (compared with Week 4 and with the request body LangChain would send); dataset loading and reference-label separation; response validation (outcomes and error messages identical to Week 4 on curated and randomised inputs); batch retries, checkpoints, interrupted runs and byte-identical JSONL output (compared with the Week 4 batch processor); metric calculations (identical to Week 4, including undefined values); both workbook layouts; and real-data verification.

Deliberate-deviation checks were run at each phase: known faults were injected at runtime (for example, changing the F1 edge case, reintroducing the Balanced Accuracy row, disabling the Matrix 2 ambiguity guard, reverting a Matrix 1 workbook wording) and the tests failed each time, confirming they detect regressions.

### Week 4 regression tests (unchanged code)

| Test | Result |
|---|---|
| `python src/week_04/test_response_validator.py` | Passed |
| `python src/week_04/test_batch_processor.py` | Passed |
| `src/week_04/matrix_1` unittest discovery (13 tests) | Passed |
| `src/week_04/matrix_1/tests` evaluator tests | Passed |
| `optional_json_config` loader tests (5 tests) | Passed |

### Real-data baseline verification

Performed on the delivered Week 4 artifacts held locally in the gitignored `data/` folder (never committed): the two input workbooks, the two Week 4 `predictions.jsonl` files and the two delivered evaluation workbooks. Their SHA-256 digests are checked before and after the tests to confirm they are unchanged. No artifact content is reproduced here.

| Workflow | Reproduced counts | Rates | Workbook comparison |
|---|---|---|---|
| Matrix 1 (original Vetology scores vs LLM) | TP 128, FN 921, TN 913, FP 38 | Accuracy 52.05%, sensitivity 12.20%, specificity 96.00%, precision 77.11%, F1 21.07% | Identical to the delivered Matrix 1 workbook in every value and format; excluded run-dependent cells: Execution Log B3, B4, B14 (input file names, generation time) |
| Matrix 2 (Gold Standard vs LLM) | TP 127, FN 31, TN 1,803, FP 39 | Accuracy 96.50%, sensitivity 80.38%, specificity 97.88%, precision 76.51%, F1 78.40% | Identical to the delivered Matrix 2 workbook except the two approved differences below; excluded run-dependent cells: Execution Log B3, B4 (input file names) |

Approved Matrix 2 workbook differences:
1. The Overall Summary "Balanced Accuracy" row is not produced (balanced accuracy is not part of the methodology). The comparison removes that row from an in-memory copy of the delivered workbook; the file itself is not changed.
2. Execution Log cell C8 states the failure-count source: "Source: prediction records only. No errors.jsonl was supplied, so failures recorded only in an errors file are not counted."

Further checks:
- Matrix 1 per-condition metrics are identical to the Week 4 `calculate_condition_metrics` output.
- Both reference-loading approaches select identical cases and labels on both input workbooks.
- The F1 edge case (TP = 0 with FP > 0 and FN > 0) occurs once in Matrix 2 (perihilar_infiltrate); F1 is blank, as in the delivered workbook.
- The Matrix 1 and Matrix 2 prediction files differ on 8 of 2,000 case-condition pairs (6 cases; 4 Positive→Negative and 4 Negative→Positive; both files contain 166 positive predictions). This is recorded as observed run-to-run variation; neither file was altered.

### Limitations of the Week 5 verification
- At the 2026-11-10 development verification stage, no live API run had been performed; classification behavior was verified by comparing the exact request content with Week 4. Live Matrix 1 and Matrix 2 executions were subsequently completed on 2026-11-12, as recorded below.
- No `errors.jsonl` was supplied for either Week 4 run; failure counts are derived from prediction records only.
- JSONL writes use platform-native text newline translation, matching Week 4 on the same operating system (LF on Linux; CRLF on Windows). The Windows-specific compatibility correction was verified by the completed local Windows suite dated 2026-11-12.
- Real-data tests require the gitignored baseline files and are skipped elsewhere.

## Week 5 — Local Windows execution record (2026-11-12)

**Environment:** Windows 11, Python 3.14.6, project virtual environment (`.venv`).

### Automated tests

| Check | Result | Notes |
|---|---|---|
| Week 5 unit and integration tests | 338 tests run; 329 passed, 9 skipped; 0 failures and 0 errors | Full local Windows test suite completed successfully. |
| Skipped tests | 9 | Real-artifact tests requiring baseline files not available in the local test location. |
| JSONL compatibility tests | Passed | Platform-native newline handling verified through the test suite. |
| Flake8 on local Windows | Not rerun | The previously recorded clean flake8 result is from the Linux development environment. |

### Live batch execution and evaluation

| Workflow | Batch result | TP | FN | TN | FP | Accuracy | Sensitivity | Specificity | Precision | F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Matrix 1 — Original Vetology | 100 succeeded, 0 failed | 126 | 923 | 916 | 35 | 52.10% | 12.01% | 96.32% | 78.26% | 20.83% |
| Matrix 2 — Gold Standard | 100 succeeded, 0 failed | 126 | 32 | 1,806 | 36 | 96.60% | 79.75% | 98.05% | 77.78% | 78.75% |

Each workflow evaluated 100 cases across 20 conditions (2,000 paired labels).

Both live batch runs completed successfully using the OpenAI API. Reference labels were not sent to the model; model input was restricted to original Findings, Conclusions and Recommendations.

### Reference-loading comparison

| Workflow | Result |
|---|---|
| Matrix 1 | Passed — batch and evaluation loaders selected identical cases, order and labels. |
| Matrix 2 | Passed — batch and evaluation loaders selected identical cases, order and labels. |

No API requests were made during either reference comparison.

### Evaluation workbook review

Both generated evaluation workbooks were opened and visually reviewed. The generated Matrix 1 and Matrix 2 workbooks were confirmed as available in their respective Week 5 output directories.

### Generated artifacts

- Matrix 1 predictions: `outputs/week_05/matrix_1/predictions.jsonl` — 100 records.
- Matrix 1 evaluation workbook: `outputs/week_05/matrix_1/matrix1_evaluation_workbook.xlsx`.
- Matrix 2 predictions: `outputs/week_05/matrix_2/predictions.jsonl` — 100 records.
- Matrix 2 evaluation workbook: `outputs/week_05/matrix_2/Evaluation Workbook v2.xlsx`.

**Scope note:** This execution record documents batch completion, aggregate evaluation, reference-loader consistency and workbook review. Detailed prediction error analysis and veterinary adjudication were outside the scope of this Week 5 closeout.

## Week 7 — Gemini model evaluation: verification record (closeout 2026-11-21)

**Environment:** local Windows machine, project virtual environment, `google-genai` 2.31.0 with `langchain-google-genai` 4.4.2. The automated tests, local artifact tests, lint and configuration checks are offline. Only the live `batch` runs made Gemini API requests, and they were billable.

### Automated tests

| Check | Command | Result |
|---|---|---|
| Week 7 unit and integration tests | `python -m unittest discover -s src/week_07/tests -t src -v` | **288 tests run: 282 passed, 6 skipped**, 0 failures, 0 errors |
| Skipped tests (6) | — | 1 symlink-escape isolation test (symlink creation needs privileges on Windows). 5 opt-in local artifact tests (`test_local_artifacts.py`), which skip unless `WEEK07_RUN_LOCAL_ARTIFACTS=1` is set. These are skips, not failures. |
| Week 7 local artifact tests (opt-in) | `python -m unittest week_07.tests.test_local_artifacts -v` | **6 tests run: 4 passed, 2 skipped**, 0 failures, 0 errors. The 2 skips are conditional tests whose preconditions were not met in that run, not failures. |
| Week 5 regression | Week 5 test suite | 338 tests run: 329 passed, 9 skipped, 0 failures, 0 errors. The 9 skips require baseline artifacts absent from the local test location. |
| Lint | `python -m flake8 --max-line-length=100 src/week_07` | Clean (no output) |
| CLI help | `python -m week_07 --help` | Completed successfully |
| Configuration | `python -m week_07 config --workflow matrix1`; `python -m week_07 config --workflow matrix2` | Completed successfully (no API request) |

Local artifact test findings (real confidential files, read-only and SHA-256-checked; nothing written; no API request):
- Matrix 1 real error log (Week 5 OpenAI run): 100 historical failure records, all superseded by a later successful prediction for the same CaseID. Zero unresolved failures.
- The batch and evaluation reference loaders agreed on the real inputs.
- The Week 7 evaluation stack replayed the Week 5 OpenAI predictions and reproduced the recorded Week 5 counts for both workflows (Matrix 1 TP 126, FN 923, TN 916, FP 35; Matrix 2 TP 126, FN 32, TN 1,806, FP 36).

### Live Gemini execution and evaluation

Each matrix processed 100 cases × 20 conditions (2,000 paired labels). Historical failed attempts in the error logs were superseded by later successful predictions. Neither matrix had an unresolved final failure. Reference labels were not sent to the model; model input was restricted to the original Findings, Conclusions and Recommendations.

| Workflow (reference labels) | Model | TP | FN | TN | FP | Accuracy | Sensitivity | Specificity | Precision | F1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Matrix 1 — Original Vetology | Gemini (`gemini-3.8-flash`) | 96 | 953 | 924 | 27 | 51.00% | 9.15% | 97.16% | 78.05% | 16.38% |
| Matrix 1 — Original Vetology | OpenAI GPT-4.1 mini (Week 5) | 126 | 923 | 916 | 35 | 52.10% | 12.01% | 96.32% | 78.26% | 20.83% |
| Matrix 2 — Gold Standard | Gemini (`gemini-3.8-flash`) | 102 | 56 | 1,822 | 20 | 96.20% | 64.56% | 98.91% | 83.61% | 72.86% |
| Matrix 2 — Gold Standard | OpenAI GPT-4.1 mini (Week 5) | 126 | 32 | 1,806 | 36 | 96.60% | 79.75% | 98.05% | 77.78% | 78.75% |

| Workflow | Model agreement (OpenAI vs Gemini; reference not used) | Disagreements |
|---|---|---:|
| Matrix 1 | 1,940 / 2,000 = 97.00% | 60 |
| Matrix 2 | 1,944 / 2,000 = 97.20% | 56 |

**Interpretation:**
- In both matrices Gemini had higher specificity and fewer false positives. OpenAI had higher sensitivity, accuracy and F1.
- High model agreement does not imply high accuracy against the reference labels.
- Matrix 1 and Matrix 2 use different reference-label sets. Their results must never be combined or presented as interchangeable ground truth.
- These are pilot results, not evidence of clinical readiness.

### Comparison workbooks

- `outputs/week_07/comparison/matrix_1/matrix1_openai_vs_gemini_comparison.xlsx`
- `outputs/week_07/comparison/matrix_2/matrix2_openai_vs_gemini_comparison.xlsx`

Each workbook has six sheets: (1) Overall Comparison, (2) Condition Comparison, (3) Model Agreement, (4) Case Disagreements, (5) Execution Log, (6) Metric Definitions.

Both workbooks were opened and inspected, and their aggregates reconciled with the CLI results:
- Condition Comparison lists the 20 conditions plus a MICRO TOTAL row.
- Case Disagreements lists 60 case-condition pairs for Matrix 1 and 56 for Matrix 2.
- Sensitivity is blank, not 0, where the reference has zero positive cases.
- The Execution Log reports zero unresolved final failures in either matrix.

### Generated artifacts

- Run manifests (execution metadata; intended for commit after review): `outputs/week_07/matrix_1/run_manifest.json`, `outputs/week_07/matrix_2/run_manifest.json`.
- Predictions, error logs and workbooks under `outputs/week_07/` are local-only and gitignored.

**Limitations:** single 100-case sample per workflow; class imbalance affects aggregate accuracy; no veterinary adjudication of the disagreements was undertaken in this closeout.

## Week 7 extension — Feline Thorax and Canine Abdomen: verification record (2026-11-21)

**Environment:** Linux development container (Python 3.13), packages installed from the unchanged `requirements.txt`. All checks were offline: no API key was configured, and no model request was made.

### Automated tests

| Check | Command | Result |
|---|---|---|
| Week 7 suite | `PYTHONPATH=src python -m unittest discover -s src/week_07/tests -t src` | **484 run: 479 passed, 5 skipped**, 0 failures, 0 errors (the 5 skips are the opt-in local artifact tests) |
| Week 5 parity | `PYTHONPATH=src python -m unittest week_07.tests.test_week05_parity` | 16 run, all passed: the verbatim modules, the Canine workbooks and the loaders are unchanged |
| Isolation | `test_isolation` + `test_app_isolation` | 62 run, all passed |
| Week 5 regression | `PYTHONPATH=src python -m unittest discover -s src/week_05/tests -t src` | 338 run: 329 passed, 9 skipped (baseline artifacts absent), 0 failures, 0 errors |
| Lint | `python -m flake8 --max-line-length=100 src/week_07` | Clean |
| Whitespace | `git diff --check` | Clean |

The 196 new tests (fake model responses, synthetic workbooks, temporary trees) cover these areas:

| Area | Test module |
|---|---|
| Registry, 20/21/10 condition order | `test_applications` |
| Prompt pinning and pending refusal | `test_app_prompts` |
| Strict validation for all applications, plus Canine parity with the verbatim validator | `test_app_validator` |
| Loaders and normalisation of exactly the three Feline Matrix 1 columns; no normalisation for Feline Matrix 2 or Abdomen; payload boundary; CaseID uniqueness; cross-matrix check | `test_app_dataset_loader` |
| OpenAI config, credential independence, client construction with `max_retries=0`, error classification with real `openai` exception classes | `test_openai_provider` |
| Shared batch, checkpoint/resume, identity mismatch, explicit-spec and pending-prompt refusal, retry policy | `test_app_batch` |
| Isolation across applications | `test_app_isolation` |
| Matrix 1 / Matrix 2 workbooks for both applications, manifest checks | `test_app_evaluation` |
| CLI end to end and backward compatibility | `test_app_cli` |

### Real-data validation (four supplied workbooks, read-only)

| Workbook | Sheet | Rows | Populated CaseIDs | Loaders agree | Notes |
|---|---|---:|---|---|---|
| `2_feline_thorax_raw_data_encoded.xlsx` (M1) | Sheet1 | 100 | 1–100, unique | Yes | Normalised: `pulmonary_nodules` 94 Normal / 6 Abnormal; `esophagitis` 41 / 59; `pneumonia` 49 / 51. All other columns Positive/Negative. |
| `2_feline_thorax_gold_standard_score_draft.xlsx` (M2) | Sheet1 | 1,891 | 1–100, unique | Yes (guardrail passes) | 1,791 fully blank rows skipped; no normalisation |
| `3_canine_abdomen_raw_data_encoded.xlsx` (M1) | Sheet1 | 100 | 1–100, unique | Yes | Positive/Negative only |
| `3_canine_abdomen_gold_standard_score_draft.xlsx` (M2) | Sheet1 | 3,768 | 1–100, unique | Yes (guardrail passes) | 3,668 fully blank rows skipped |

- **Cross-matrix:** identical CaseIDs, order and original report text between M1 and M2 for both applications, so the shared predictions are valid for both reference tracks.
- **Columns:** the headers include the 21 / 10 condition columns (with `Fe_Alveolar`), the three original report fields, `Original Radiologist` and the AI report fields. Only the three original report fields are read for the model.
- **Workbooks unchanged:** the workbooks were not modified, and their SHA-256 digests are unchanged.

### Offline end-to-end run (not a model result)
The real Matrix 1 / Matrix 2 workbooks went through the full pipeline in a temporary directory:
- batch with a deterministic fake classifier and a temporary stand-in prompt, then a resume;
- evaluation of both matrices, and workbook generation.

Results:
- **Batch:** 100 succeeded, and the resume skipped all 100.
- **Workbooks:**
  - Feline: 21 condition rows and 64 Case Predictions columns per workbook.
  - Abdomen: 10 rows and 31 columns.
  - Matrix 1 workbooks have six sheets; Matrix 2 workbooks have five.
  - The prompt, model and dataset records were correct.
- **Classifier input:** in 200 calls it only ever received `findings`, `conclusions` and `recommendations`.

These numbers measure the pipeline, not model quality.

### Not executed
- **Live OpenAI batch runs for Feline Thorax and Canine Abdomen:** at the time of this record the approved prompts were pending, so the CLI refused with exit 2 before writing anything, as verified. No `OPENAI_API_KEY` was available in the container either. (The prompts were registered later the same day; see the next record.)
- *Later status:* the live Feline Thorax and Canine Abdomen OpenAI runs were executed locally on 2026-11-21 and evaluated against both matrices (`docs/project_documentation.md` §18.9). This entry records the state at the time it was written.

## Week 7 extension — approved prompt registration: verification record (2026-11-21)

**Environment:** Linux development container, offline (no API key, no model request).

### Prompt integrity
The owner-supplied files were copied byte-for-byte into `src/week_07/prompts/`, and `cmp` confirmed they are identical to the uploads. They are UTF-8 with LF line endings and no BOM.

| Prompt | Bytes | File SHA-256 | Stripped-text SHA-256 | Text length |
|---|---:|---|---|---:|
| Feline Thorax Master Prompt V1.1 | 26,060 | `7696598eda2faa39ef44df3e9c260ca7870d487094df40ae6e05c4b0c2665d27` | `bf9142f7b753e3bfdf67d64869332672082796859e02aaafac0c11e202eeb103` | 25,833 |
| Canine Abdomen Master Prompt V1.2 | 17,216 | `f25b56fb0fbd2a7e697be287ef51357a8e911243523464d860eff7726a5e17aa` | `1156c72a6ceaed5f466a77e5490add36ec25214bd3ccb1b785a0bef205402305` | 17,081 |

### Tests

| Check | Result |
|---|---|
| Week 7 suite | **492 run: 487 passed, 5 skipped** (opt-in local artifact tests), 0 failures, 0 errors |
| Prompt, provider, batch, CLI, isolation and evaluation modules | 181 run, all passed |
| `test_week05_parity` | 16 run, all passed |
| Week 5 suite | 338 run: 329 passed, 9 skipped, 0 failures, 0 errors |
| flake8 `src/week_07`, `git diff --check` | clean |

New and updated tests:
- **Loading:** both approved prompts load, and their pins, identity and stored bytes match.
- **Tampering:** trailing whitespace, an extra newline, a one-character change, CRLF, an added BOM and truncation each make verification and identity fail; an unchanged copy still loads.
- **Output contract:** each prompt lists exactly its application's keys, in order.
- **Pending mechanism:** still enforced, tested on a synthetic pending spec.
- **Execution path:** the real `OpenAIClassifier` (chat model faked) sends each application's own approved prompt and region instruction. Its predictions carry the application's keys, and the run manifest records the approved prompt digests.
- **Without `OPENAI_API_KEY`:** a CLI batch for the real application stops before any write.

## Week 7 extension — corrected prompts Feline Thorax V1.2 and Canine Abdomen V1.3: verification record (2026-11-21)

**Environment:** Linux development container, offline (no API key, no model request). The original V1.1 and V1.2 files and their pinned hashes are unchanged, and so is the Canine Thorax V1.3 prompt.

| Prompt | Status | Bytes | File SHA-256 | Stripped-text SHA-256 | Text length |
|---|---|---:|---|---|---:|
| Feline Thorax Master Prompt V1.2 | active | 25,892 | `9bbd36c4a1d9ac15cb24c39b3e9d0ad5af9106a9bddb3adf3401098e1c418f25` | `a7adb7078bc50df891f23110d6c4de9046db779b118e39201b4923f96f9c81c3` | 25,833 |
| Canine Abdomen Master Prompt V1.3 | active | 17,913 | `142d8e532fcd851dda98c3982e4ece1f4561c1f844c0232dc2ef1b312e654e93` | `4a0ee63a855853b0b9a931618affb6e1987ee244e502244ec755cfa60fdd9549` | 17,776 |
| Feline Thorax Master Prompt V1.1 | superseded | 26,060 | `7696598e…2665d27` (unchanged) | `bf9142f7…2eeb103` | 25,833 |
| Canine Abdomen Master Prompt V1.2 | superseded | 17,216 | `f25b56fb…5e17aa` (unchanged) | `1156c72a…402305` | 17,081 |

| Check | Result |
|---|---|
| Week 7 suite | **501 run: 496 passed, 5 skipped** (opt-in local artifact tests), 0 failures, 0 errors |
| Prompt, provider, batch, CLI, isolation and evaluation modules | 190 run, all passed |
| `test_week05_parity` | 16 run, all passed |
| Week 5 suite | 338 run: 329 passed, 9 skipped, 0 failures, 0 errors |
| flake8 `src/week_07`, `git diff --check` | clean |

New tests:
- **Versions:** the applications use V1.2 / V1.3, with their pins, identity, header version and stored bytes checked.
- **JSON examples:** both active examples are valid JSON with the application keys in order. The V1.1 example fails JSON parsing, which documents the defect.
- **Feline diff:** V1.2 differs from V1.1 only on line 2 (version label) and lines 563–573 (exactly 84 quotes replaced); the 24 prose curly quotes are untouched.
- **Abdomen diff:** V1.3 changes only the approved V1.2 lines, and Sections 4, 4.1 and 6 to 8 are byte-identical.
  - The three contradictory statements are absent, and the inclusive policy appears in rule 2, rule 6 and checklist item 5.
  - The general rules are numbered 1–10, and the top-level headings appear once each, in order 1–9.
- **Tampering:** any modification, including restoring one curly quote, fails verification.
- **Originals:** the superseded originals still verify, and no application uses them.
- **Execution path:** the real OpenAI path sends V1.2 / V1.3 and records their name, version and digests in the run manifest.

Live OpenAI runs were not executed.

## Week 7 extension — Canine Abdomen V1.4: verification record (2026-11-21)

**Environment:** Linux development container, offline (no API key, no model request). All retained prompt files are unchanged: Feline V1.1/V1.2, Abdomen V1.2/V1.3 and Canine Thorax V1.3.

| Prompt | Status | Bytes | File SHA-256 | Stripped-text SHA-256 | Text length |
|---|---|---:|---|---|---:|
| Canine Abdomen Master Prompt V1.4 | active | 18,133 | `9336be3fa463be14bdfd71d93e2709b4bad70c626d0533d8e4f887809b2a254c` | `d6c50d5d2e9e8dde080e7c77879cfd9c4c2ccc7fbcad96753a090803497dee91` | 17,996 |
| Canine Abdomen Master Prompt V1.3 | superseded | 17,913 | `142d8e53…2e654e93` (unchanged) | `4a0ee63a…6fdd9549` | 17,776 |

| Check | Result |
|---|---|
| Week 7 suite | **504 run: 499 passed, 5 skipped** (opt-in local artifact tests), 0 failures, 0 errors |
| Prompt, provider, batch, CLI, isolation and evaluation modules | 193 run, all passed |
| `test_week05_parity` | 16 run, all passed |
| Week 5 suite | 338 run: 329 passed, 9 skipped, 0 failures, 0 errors |
| flake8 `src/week_07`, `git diff --check` | clean |

New tests:
- **Exact diff:** V1.4 equals V1.3 with only item 3 and the header label replaced.
- **Item 3:** the ambiguous clause is absent, and the new item 3 wording is present.
- **Carried over:** the V1.3 policy statements and all other sections are unchanged.
- **Superseded:** V1.3 is in the superseded set and still verifies.
- **Execution path:** `canine_abdomen` loads V1.4 and records V1.4 with its digests in the run manifest.

Live OpenAI runs were not executed.


## Week 8 — verification record (2026-11-28)

| Check | Result | Notes |
|---|---|---|
| Week 7 suite (`src/week_07/tests`, scratch export of HEAD, Linux, Python 3.13) | 504 run, OK, 6 skipped | Dependencies installed from `requirements.txt` in a scratch virtual environment |
| Week 5 suite (`src/week_05/tests`, full export) | 338 run, OK, 9 skipped | Artifact-dependent tests skip without the gitignored baselines |
| `analysis/week08_statistics.py` | Reproduced all 10 registered micro confusion counts; aborts on mismatch; two runs gave identical JSON (except the timestamp) | Inputs: owner-supplied bundle (not committed) |
| flake8 on `analysis/week08_statistics.py` | Clean except E501 (line length > 100) | Analysis script; not part of the application packages |

Status correction: the Feline Thorax and Canine Abdomen live OpenAI runs **were executed** on 2026-11-21 (committed manifests, `ceb3f42`) and evaluated locally. The statements above that they were "not executed" describe the state at the time.

### Week 8 v0.2 revision (2026-11-28)

| Check | Result | Notes |
|---|---|---|
| `python -m unittest analysis/test_week08_statistics.py` | 9 tests OK | Synthetic data only: metrics, F1 zero-positive cases, Wilson, PA/NA, κ, McNemar, Holm, percentile helper |
| `analysis/week08_statistics.py` rerun | Registered counts reproduced. All previously reported sections identical to the prior output; only new fields added | Inputs: owner-supplied bundle (not committed) |
| Independent PA/NA check | The 2×2 tables recomputed from the reference workbooks by separate code match the script for CT, FT and CA | — |
| Manuscript v0.2 tables vs JSON | Table 3 and Table 4b: 0 mismatches | Automated comparison |
| flake8 on `analysis/` | Clean except E501 | — |

The Week 5 and Week 7 suites were not rerun, because no application code changed.

### Week 8 v0.3 manuscript (2026-11-28)

| Check | Result |
|---|---|
| `python -m unittest analysis/test_week08_statistics.py` | 9 tests OK |
| Manuscript v0.3 Tables 3, 4, 5, 7 and 8 vs `07_statistical_results.json` (automated) | 0 numerical mismatches (one minus-sign typography difference in the checker only) |
| Ten confusion matrices | Unchanged (Table 3 matches the registered counts) |
| Supplementary Table S1 | Generated directly from the JSON |

No Python code changed. Week 5/7 suites not rerun.

### Week 8 v0.4 manuscript review (2026-11-28)

| Check | Result |
|---|---|
| `python -m unittest analysis/test_week08_statistics.py` | 9 tests OK |
| Manuscript v0.4 Tables 3, 4, 5, 7 and 8, the rescoring values and the Supplementary S1 counts vs `07_statistical_results.json` | 0 mismatches |
| v0.1–v0.3 drafts | Unchanged (git diff empty) |

## Final verification record (2026-11-29)

**Environment:** Linux cloud container, Python 3.13.18. The packages in `requirements.txt` were installed for this run (numpy 2.5.3 was already present). All runs were offline, with no API key and no model request.

### Manuscript and statistics (from the v1.0 finalisation and the final pre-submission audit)

| Check | Result |
|---|---|
| `analysis/week08_statistics.py` rerun on the confidential bundle (held outside the repository) | Built-in count validation passed. The JSON output is identical to the committed `07_statistical_results.json` apart from the generation timestamp. |
| Manuscript tables and Supplementary Table S1 vs `07_statistical_results.json` | 150 automated checks, 0 mismatches |
| Independent recomputation of all derived metrics from the confusion counts | 136 checks, 0 failures |
| Anonymised manuscript | The build-time identifier check passes (`paper/tools/build_blinded.py`) |

Details: `paper/FINALISATION_REPORT.md` and `paper/FINAL_PRESUBMISSION_AUDIT.md`.

### Automated test suites (documentation review, 2026-11-29)

| Command | Result |
|---|---|
| `python -m unittest analysis/test_week08_statistics.py` | 9 run, OK |
| `PYTHONPATH=src python -m unittest discover -s src/week_07/tests -t src` | 504 run: 499 passed, 5 skipped (opt-in local-artifact tests), 0 failures, 0 errors |
| `PYTHONPATH=src python -m unittest discover -s src/week_05/tests -t src` | 338 run: 326 passed, 9 skipped (baseline data absent), **3 errors** |
| `python src/week_04/test_response_validator.py` | **Fails** (`FileNotFoundError`) |
| `python src/week_04/test_batch_processor.py`; `unittest discover -s src/week_04/matrix_1 -p "test_*.py"`; the optional JSON-config tests | Pass |
| `python -m flake8 --max-line-length=100 src/week_05 src/week_07` | 1 finding: E501 at `src/week_05/tests/test_reference_loader.py:39` |

**Cause of the errors.** The 3 Week 5 errors (`test_response_validator`: `test_week4_fixture_is_valid`, `test_real_week4_single_case_raw_response_is_valid`, `test_curated_cases`) and the Week 4 validator failure all read fixture files that the 2026-11-29 confidentiality cleanup removed:
- `src/week_04/case1_raw_response.json`
- `outputs/week_04/matrix_1/single_case_test.json`

The E501 line was introduced by the same cleanup commit (`cd48d4b`). The code under test is unchanged. These are open maintenance items, not research-result changes.
