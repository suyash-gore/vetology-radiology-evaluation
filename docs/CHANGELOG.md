# Changelog

This file records meaningful implementation and documentation changes. Week 4 entries reflect the verified project state as of 2026-11-08; Week 5 development closeout was recorded on 2026-11-10, followed by Windows portability and live-execution updates on 2026-11-12.

## Week 2 — Scaffolding

### Added
- Command-line Excel-processing scaffold in `src/week_02/main.py`.
- Separate LangChain demonstration scripts for OpenAI, Gemini, and Hugging Face.
- Explanatory comments and docstrings across the Week 2 scripts.

### Verified
- Input workbook read successfully; 20 condition columns detected in the tested canine thorax workbook.
- Output workbook layout visually checked against the example format.
- Command-line help and optional output argument checked.
- Flake8 checks reported as passing after line-length corrections.

### Historical limitation
- The Week 2 scaffold generated the output structure; it did not calculate confusion-matrix counts. This limitation applies to that scaffold, not to the later Week 4 evaluation workflow.

## Week 3 — Prompt design and Gold Standard preparation

### Added / established
- V1.3 canine thorax master classification prompt for 20 conditions.
- Positive/Negative binary evaluation labels.
- Approved Gold Standard reference for CaseID 1–100, with 20 labels per case (2,000 labels).
- Data-handling rule: only original radiologist Findings, Conclusions, and Recommendations are sent to the LLM; CaseID is local tracking metadata.

## Week 4 — First GPT application and evaluation

### Added
- `src/week_04/week4_block1_data_loader.py` for dataset loading and validation.
- Prompt loader and V1.3 prompt integration under `src/week_04/prompts/`.
- `src/week_04/llm_client.py` for LangChain/OpenAI interaction.
- `src/week_04/single_case_test.py` for a single-case API test.
- `src/week_04/response_validator.py` and its tests for strict JSON response validation.
- `src/week_04/batch_processor.py` and `src/week_04/run_batch.py` for sequential batch execution, retries, checkpointing, restart support, and error logging.
- Matrix 2 evaluation workbook for 100 cases, 20 conditions, and 2,000 labels.
- Matrix 1 evaluation workbook and consolidated mismatch/error analysis for 100 cases and 20 conditions.
- Master adjudication register covering all 959 Matrix 1 mismatch pairs.
- Condition/family-level text-screening investigations across all 20 conditions.
- Optional JSON prompt-configuration module under `src/week_04/optional_json_config/`.

### Verified
- Block 1 data validation passed: 100 cases, 20 conditions, and 2,000 Gold Standard labels.
- Prompt integration test passed: 20 condition keys and V1.3 prompt loaded.
- Single-case OpenAI request returned a response.
- All Block 4 response-validator tests passed.
- Offline batch-processor tests passed for successful checkpointing, restart skipping, retry handling, and failure logging.
- Live batch completed with 100 successful predictions and zero final failures.
- Matrix 2 aggregate evaluation: accuracy 96.50%, sensitivity 80.38%, specificity 97.88%; TP 127, FN 31, TN 1,803, FP 39.
- Matrix 2: all 70 mismatches were reconciled to the original Block 6 mismatch source and included in its master register.
- Matrix 1: 2,000 prediction/reference pairs evaluated; TP 128, FN 921, TN 913, FP 38; accuracy 52.05%, sensitivity 12.20%, specificity 96.00%, precision 77.11%, and F1 21.07%.
- Matrix 1: all 959 mismatch pairs (921 FN and 38 FP) were included in the consolidated error-analysis workflow; text screening was completed across all 20 conditions. Veterinary adjudication remains pending.
- Optional JSON configuration: V1.3 prompt stored in `config/canine_thorax_v1_3.json`; local loader and five offline unit tests added. User ran the tests locally: 5 passed, 0 failed.

### Pending / limitations
- Veterinary adjudication of the Matrix 1 mismatch register remains pending. Text screening is not clinical adjudication; do not alter the baseline Gold Standard or original predictions without authorized approval.
- The Matrix 2 70-mismatch review also remains provisional pending authorized adjudication.
- Both evaluations are pilot comparisons and do not establish clinical readiness.
- Conditions with zero positive reference labels do not support a meaningful sensitivity estimate.

## Documentation update — 2026-11-03

- Updated README, requirements, environment example, ignore rules, decision log, testing log, weekly progress, and technical documentation to reflect Week 4.
- Git commits/tags remain deferred until project closeout.


## Week 4 optional task — JSON prompt configuration

### Added
- `src/week_04/optional_json_config/config/canine_thorax_v1_3.json` containing the existing V1.3 system prompt and configuration metadata.
- `src/week_04/optional_json_config/prompt_config_loader.py` to read and validate the JSON configuration and return the system prompt.
- `src/week_04/optional_json_config/test_prompt_config_loader.py` with offline unit tests.
- `src/week_04/optional_json_config/README.md` documenting scope and execution.

### Verified
- Five local unit tests passed: configuration load, prompt retrieval, missing file, invalid JSON, and missing required fields.
- No API calls, dataset processing, or LLM execution are part of this optional task.
- The existing Matrix 1 prompt integration and V1.3 prompt were not modified.

## Week 4 closeout — 2026-11-08

- Completed the Week 4 implementation, evaluation, quality checks, error-screening work, and optional JSON prompt-configuration task.
- Git commits and tags remain to be performed by the user after reviewing staged files and excluding confidential data.


## Week 5 — Claude Code rebuild (2026-11-10)

Independent rebuild of the Week 4 application under `src/week_05/`, developed with Claude Code on branch `week-05/claude-code-rebuild`. `src/week_04/` was not modified. At the 2026-11-10 development closeout, no live OpenAI API request had been made; separate live workflow executions were completed on 2026-11-12 and are recorded below.

### Added (by phase)
- **Phase 1 — Foundation and configuration** (`config.py`, `conditions.py`, `cli.py`): single source for the 20 condition keys and `Positive`/`Negative`; Week 4 model settings and `.env` handling; separate Matrix 1 and Matrix 2 workflow configurations with isolated outputs under `outputs/week_05/`.
- **Phase 2 — Prompt and LLM client** (`prompts/`, `llm_client.py`): byte-identical copy of Canine Thorax Master Prompt V1.3 guarded by SHA-256 checks; system and human messages reproduced byte-for-byte from Week 4, including `[Not provided]` for empty fields; payload restricted to the three original report fields.
- **Phase 3 — Dataset loading** (`dataset_loader.py`): one loader for both workflows reproducing Week 4 cleaning and validation; reference labels stored separately and read-only.
- **Phase 4 — Response validation** (`response_validator.py`): Week 4 output contract with identical error messages.
- **Phase 5 — Batch execution** (`batch_runner.py`, `jsonl_store.py`): Week 4 retry and checkpoint semantics and byte-identical JSONL records.
- **Phase 6 — Evaluation and workbooks** (`evaluation/`): shared Week 4 metric engine; separate Matrix 1 and Matrix 2 reference loaders and workbook generators; workbook comparison tool; verification against the delivered Week 4 baseline artifacts.
- CLI commands `config`, `validate-data`, `batch`, `evaluate`, `compare-references` (`python -m week_05`).
- 338 offline tests, including real-artifact tests that run only when the gitignored baseline files are present.

### Changed relative to Week 4 (all approved)
- Missing API key or invalid settings are detected before any classification instead of producing a failure record per case; a configuration error during a run stops the run.
- One OpenAI client is reused for the whole batch instead of one per case (identical request configuration).
- Crash recovery: if a JSONL file ends without a newline (interrupted write), a newline is written before appending, so the new record stays readable. Week 4 appended onto the partial line, which made that case be reclassified on every later run.
- Matrix 1 batch processes exactly 100 cases with no configurable limit; Matrix 2 keeps `--limit`.
- Evaluation skips only prediction lines that are not valid JSON (interrupted writes), listing each in the Execution Log; all other invalid content is still rejected.
- Matrix 1 workbook follows the delivered Matrix 1 baseline layout and wording; Matrix 2 workbook follows the delivered Matrix 2 baseline structure except the two approved differences below.
- Matrix 2 reference loading uses the Week 4 Matrix 2 batch-loader rules with an ambiguity guard.

### Verified
- Matrix 1 reproduced from the baseline artifacts: TP 128, FN 921, TN 913, FP 38; workbook identical to the delivered Matrix 1 workbook (input file names and generation timestamp excluded).
- Matrix 2 reproduced: TP 127, FN 31, TN 1,803, FP 39; workbook identical to the delivered Matrix 2 workbook except: (1) the Overall Summary "Balanced Accuracy" row is not produced; (2) Execution Log cell C8 states the failure-count source (input file names excluded).
- 338 tests passed with network access blocked: 0 failures, 0 skipped, 0 connection attempts; flake8 clean. Week 4 regression tests pass unchanged.

### Dependencies
- `requirements.txt` now pins every directly imported package: added `langchain-core==1.7.7` (imported by `llm_client.py`), `openai==3.49.0` and `httpx==0.28.1` (imported by the offline tests). These are the versions already installed and tested; no other version changed.

### Checkpoint commits
`d62470f` (Phases 1–3), `f670f26` (Phase 4), `dfdd3ec` (Phase 5), `ecc8153` (Phase 6 interim), `874aaea` (Phase 6 final), followed by this documentation and dependency update.

## Documentation corrections — Week 5 closeout (2026-11-10)

Corrected statements found during the Week 5 documentation audit. Historical Week 4 facts were kept; only inaccurate descriptions were fixed.
1. Matrix 1 was described in `project_documentation.md` as "original report vs second AI report… pending"; it is original Vetology scores vs LLM and was completed in Week 4.
2. Section numbering in `project_documentation.md` was inconsistent.
3. The delivered Matrix 2 workbook has five sheets (not three) and includes precision, F1 and a Balanced Accuracy row.
4. The README test command `unittest discover -s src/week_04` runs no tests; working commands are now documented.
5. The README repository layout listed a non-existent `optional_json_config/README.md` and omitted `matrix_1/` and `week_05/`.
6. The Week 4 batch was described as logging "failed attempts" separately; it writes one record per case that fails all attempts, and logs individual attempt failures to the console only.
7. Workbook naming: the delivered Matrix 1 workbook is `Evaluation_Workbook_v1.xlsx` (code default `matrix1_evaluation_workbook.xlsx`) and was produced by an evaluator variant not in the repository; no Matrix 2 evaluator source exists.
8. The Python environment now records both Week 4 (3.14.6, Windows) and Week 5 (3.13.18, Linux) versions.
9. `requirements.txt` did not declare `langchain-core`, `openai` or `httpx`, which are imported directly.


## Week 5 portability corrections — 2026-11-12

- Removed the forced LF newline override from the JSONL writer. Appends now use the platform-native text newline translation, preserving byte-level compatibility with Week 4 on the same platform (including CRLF on Windows).
- Made JSONL raw-byte expectations platform-aware while retaining checks that pre-existing file bytes are not rewritten during interrupted-write recovery.
- Closed synthetic test workbooks explicitly and added garbage collection before temporary-directory cleanup in the Week 4 parity test fixture, avoiding Windows file-handle cleanup failures without modifying Week 4.
- Corrected the evaluation package description and clarified that the 338-test development result used available baseline artifacts; nine artifact tests skip when those gitignored files are absent.
- The complete local Windows suite subsequently ran on 2026-11-12: 338 tests, 329 passed, 9 skipped, 0 failures and 0 errors. The 9 skips were real-artifact tests requiring baseline files absent from the local test location. Flake8 was not rerun locally; the earlier clean flake8 result applies to the Linux development environment.


## Week 5 local Windows verification and live execution — 2026-11-12

### Verified
- Completed the full local Windows Week 5 test suite on Windows 11 with Python 3.14.6: 338 tests run, 329 passed, 9 skipped, 0 failures and 0 errors. The 9 skipped tests require gitignored baseline artifacts that were not present in the local test location.
- Windows JSONL compatibility tests passed as part of the full suite. The JSONL writer uses platform-native newline translation, and interrupted-write recovery preserves existing file bytes.
- Matrix 1 live batch: 100 cases succeeded, 0 final failures. Evaluation counts: TP 126, FN 923, TN 916, FP 35; accuracy 52.10%, sensitivity 12.01%, specificity 96.32%, precision 78.26%, F1 20.83%.
- Matrix 2 live batch: 100 cases succeeded, 0 final failures. Evaluation counts: TP 126, FN 32, TN 1,806, FP 36; accuracy 96.60%, sensitivity 79.75%, specificity 98.05%, precision 77.78%, F1 78.75%.
- Both evaluation workbooks were generated and visually reviewed. Both `compare-references` checks passed: batch and evaluation loaders selected identical cases, order and labels for each workflow.
- Live batch commands made OpenAI API requests. Evaluation and reference-loader comparison commands did not make API requests. Reference labels were not sent to the model; input remained restricted to the three original radiologist report fields.

### Scope note
- Detailed prediction-level error analysis and veterinary adjudication were not undertaken as part of this Week 5 closeout. The Matrix 1 and Matrix 2 evaluations use different reference-label sets and should be interpreted separately.
- Flake8 was not rerun on the local Windows machine; the previously recorded clean result is from the Linux development environment.


## Week 7 — Gemini model evaluation closeout (2026-11-21)

An independent Google Gemini evaluation pipeline was built under `src/week_07/` on branch `week-07/gemini-model-evaluation`. `src/week_04/` and `src/week_05/` were not modified. Week 7 does not import `week_04` or `week_05` at runtime; only the parity tests do.

### Added
- **Independent implementation** (`src/week_07/`): configuration and workflow specs, a byte-identical V1.3 prompt and integrity-checked loader, a LangChain Gemini client, dataset loading, response validation, batch execution and JSONL checkpointing, the run manifest, output isolation, evaluation and comparison.
- **Gemini integration:** `ChatGoogleGenerativeAI` from `langchain-google-genai`, on the Google GenAI SDK (`google-genai`). Settings: model `gemini-3.8-flash`, temperature 0, 90-second timeout, `application/json` response MIME type, no response schema. The settings come from `GEMINI_MODEL`, `GEMINI_TEMPERATURE` and `GEMINI_TIMEOUT_SECONDS`. `GOOGLE_API_KEY` must be set; the SDK reads it from the environment and Week 7 never stores or prints it. `GEMINI_MAX_RETRIES` is refused.
- **Retry and error classification** (`error_policy.py`, `batch_runner.py`): one SDK transport attempt per application attempt and up to 2 application attempts per case (`batch --max-attempts`). Errors are classified by SDK exception class and HTTP status code; exception messages are never parsed:
  - fatal (HTTP 400/401/403/404 and configuration errors): not retried, the batch stops, and the case stays pending;
  - transient (HTTP 408/429/500/502/503/504 and network timeouts or network errors): bounded exponential backoff before the next attempt (base 2 s, factor 2, maximum 30 s; 2 s with the default two attempts);
  - all other errors, including validation failures: retried immediately, as in Week 5.
- **Separate Matrix 1 and Matrix 2 workflows:** each has its own input, reference labels, `outputs/week_07/matrix_1|matrix_2/` folder, run manifest, evaluation workbook and comparison folder. The isolation guard refuses writes outside `outputs/week_07/` and writes into `outputs/week_04/`, `outputs/week_05/`, `data/`, `src/`, `.git` or the other workflow's folders.
- **Prompt integrity:** Canine Thorax Master Prompt V1.3 is used byte-for-byte. It is the same prompt as Weeks 4/5, with no Gemini-specific wording. Loading fails if the file SHA-256 or the stripped-text SHA-256 changes.
- **Run manifest** (`run_manifest.json`, one per workflow): it records provenance without changing the Week 4/5 JSONL record schema. Contents: workflow, provider, model, temperature, prompt version and digests, input file name, digest and worksheet; and for each run, timestamps, status, retry policy, package versions and summary counts. A resumed run with a different identity is refused. The manifest never contains the API key, report text or reference labels.
- **Evaluation** (`python -m week_07 evaluate`): the Week 5 metric engine, reference loaders and Matrix 1/Matrix 2 workbook layouts, applied to the Gemini predictions.
- **OpenAI vs Gemini comparison** (`python -m week_07 compare`): reads the saved Week 5 OpenAI predictions and the Week 7 Gemini predictions as read-only sources (SHA-256-checked before and after) and writes a six-sheet workbook per workflow: Overall Comparison, Condition Comparison, Model Agreement, Case Disagreements, Execution Log, Metric Definitions. Error-log records are classified as superseded (a later success exists) or unresolved; any unresolved failure makes the comparison refuse.
- CLI commands `config`, `validate-data`, `batch`, `evaluate`, `compare-references`, `compare` (`python -m week_07`).
- 288 offline tests (Gemini SDK exercised through a mock transport), including opt-in local artifact tests.

### Verified
- Week 7 tests (local): 288 run; 282 passed, 6 skipped (1 Windows symlink-privilege test and 5 opt-in local artifact tests), 0 failures and 0 errors. Flake8 clean on `src/week_07`.
- Local artifact tests (opt-in): 6 run; 4 passed, 2 skipped. The real Matrix 1 error log (Week 5 OpenAI run) held 100 historical failure records, all superseded by later successful predictions, with zero unresolved. The reference loaders agreed on the real inputs. The replay reproduced the Week 5 counts for both workflows.
- Week 5 regression: 338 run; 329 passed, 9 skipped (baseline artifacts absent from the local test location), 0 failures and 0 errors.
- `python -m week_07 --help` and `config` for both workflows completed successfully.
- Live Gemini batches: 100 cases × 20 conditions (2,000 paired labels) per workflow, zero unresolved final failures.
  - Matrix 1 (original Vetology reference): TP 96, FN 953, TN 924, FP 27; accuracy 51.00%, sensitivity 9.15%, specificity 97.16%, precision 78.05%, F1 16.38%. Agreement with Week 5 OpenAI: 1,940/2,000 (97.00%), 60 disagreements.
  - Matrix 2 (Gold Standard reference): TP 102, FN 56, TN 1,822, FP 20; accuracy 96.20%, sensitivity 64.56%, specificity 98.91%, precision 83.61%, F1 72.86%. Agreement with Week 5 OpenAI: 1,944/2,000 (97.20%), 56 disagreements.
- Both six-sheet comparison workbooks were generated and inspected, and their aggregates reconciled with the CLI results.
- The two run manifests (`outputs/week_07/matrix_1/run_manifest.json`, `outputs/week_07/matrix_2/run_manifest.json`) are kept as execution-metadata artifacts. Predictions, error logs and workbooks stay local and gitignored.

### Dependencies
- Added `google-genai==2.31.0`, which `error_policy.py` and the offline tests import directly. This is the locally tested version, within the `langchain-google-genai==4.4.2` requirement (`>=2.20.0,<3`). Its `httpx>=0.28.1,<1` requirement is met by the existing `httpx==0.28.1` pin.
- `langchain-google-genai==4.4.2` is now documented as a Week 7 dependency as well as a Week 2 one. No other version changed.

### Scope note
- These are pilot results on one 100-case sample. Matrix 1 and Matrix 2 use different reference-label sets and are reported separately. Veterinary adjudication was outside the scope of this closeout.


## Week 7 extension — Feline Thorax and Canine Abdomen (2026-11-21)

Branch `week-07/feline-thorax-and-canine-abdomen`. The Week 7 engine is now application-aware. Canine Thorax (Gemini) is unchanged and is still the default. Two OpenAI applications share the engine. `src/week_04/`, `src/week_05/`, the Week 5-parity-protected Week 7 modules and the V1.3 prompt were not modified.

### Added
- **Application registry** (`applications.py`). Each application declares its condition keys (in exact order, count enforced), provider, default model, prompt, workflows, prediction-sharing mode and reference-label normalisation:
  - `canine_thorax`: Gemini, 20 conditions, V1.3. Reuses the original objects.
  - `feline_thorax`: OpenAI `gpt-4.1-mini`, 21 conditions, Feline Thorax Master Prompt V1.1.
  - `canine_abdomen`: OpenAI `gpt-4.1-mini`, 10 conditions, Canine Abdomen Master Prompt V1.2.
- **Prompt registry** (`prompts/registry.py`):
  - Each application has its own prompt identity, checked with the same rules as V1.3: file SHA-256, stripped-text SHA-256 and length.
  - Canine Thorax delegates to the original `load_system_prompt()`.
  - Feline V1.1 and Abdomen V1.2 are registered as **pending**. No approved text has been supplied yet, so no prompt file exists, and loading or building a run identity is refused.
- **Application-aware loading** (`app_dataset_loader.py`, `evaluation/app_reference_loader.py`): the Week 5 loader rules, parameterised by condition columns.
  - Feline Matrix 1 only: `Normal`→`Negative` and `Abnormal`→`Positive` for `pulmonary_nodules`, `esophagitis` and `pneumonia`, applied before strict validation and counted.
  - Matrix 2 ambiguity guardrail applied per application.
  - `check_cross_matrix`: same CaseIDs, same order and identical report payloads in both workbooks, so one prediction run serves both reference tracks. Labels are never compared or merged.
- **Strict application-aware validation** (`app_validator.py`): verbatim parsing and label stages, keys from the application, and an application-aware checkpoint reader.
- **OpenAI provider:**
  - `OpenAIModelConfig` (`OPENAI_MODEL`, `OPENAI_TEMPERATURE`, `OPENAI_TIMEOUT_SECONDS`; transport `max_retries` fixed at 0; `OPENAI_MAX_RETRIES` ignored).
  - `openai_client.OpenAIClassifier`, following the Week 5 `ChatOpenAI` pattern.
  - `openai_error_policy.classify_openai_error`, with the same fatal / transient / retryable classes as the Gemini policy.
  - `providers.py`, the provider registry.
- **Shared-prediction batch** (`batch_runner.run_application_batch`):
  - Requires an explicit `ApplicationSpec` and the `matrix1` workflow; Matrix 2 batches are refused.
  - Predicts the 100 Matrix 1 cases once, into `outputs/week_07/<application>/predictions/`.
  - Optional `matrix2_input` cross-check.
  - Prompt pinning and credential checks run before any write.
  - Same retry, checkpoint and resume semantics as Canine Thorax.
- **Run manifest** `application_run_identity`. Adds application, prediction source workflow, condition keys, human instruction, source-label normalisation and the transport retry setting to the existing identity fields. The Canine Thorax identity is byte-identical.
- **Evaluation:**
  - `evaluation/app_reconcile.py` and `evaluate.evaluate_application` / `write_application_workbook` cover both matrices. The run manifest's application, provider, condition keys, prompt and source-workbook digest are verified.
  - Matrix 2 also runs the cross-matrix check.
  - The Matrix 1 (A5) and Matrix 2 (A6) builders take an `application` argument. Condition rows, headers and counts, the prompt record and the dataset name come from it. Canine output is unchanged (parity tests).
- **CLI:**
  - `--application` on every command (default `canine_thorax`).
  - `batch --provider` and `--matrix2-input`; `evaluate --prediction-source-input`.
  - `config` shows the provider, model, prompt status and key presence. Pending prompts give exit 2.
- **Tests:** 196 new offline tests (Week 7 total 484). They cover the registry, prompts, validators, loaders and normalisation, the cross-matrix check, the OpenAI provider, batch, manifests, isolation, evaluation, workbooks and CLI backward compatibility.

### Changed
- **Isolation** (`isolation.py`):
  - Workflows are identified as `<application>/<workflow>`, and the default policy holds all six workflows plus both application roots.
  - No workflow may write into another application's tree.
  - Feline/Abdomen writes, overrides included, must stay inside their own `outputs/week_07/<application>/`.
  - Only an application's own two workflows share its `predictions/` folder.
  - Canine Thorax permissions and messages are unchanged. Writes without a workflow keep the previous rules.
- **`evaluate.check_prediction_source`:**
  - Refuses predictions anywhere inside another application's tree.
  - A new application may read predictions under `outputs/week_07/` only from its own tree.
  - A Canine evaluation refuses a run manifest that names another application.
- **`WorkflowSpec`:** gains `application` and `shared_predictions_dir`, and `comparison_dir` / `week5_output_dir` may be `None`. All defaults reproduce the original Canine Thorax specs.
- **`run_batch`:** gains optional `condition_keys` and `error_classifier` parameters. Their defaults keep the existing behaviour.

### Verified
- Week 7: 484 tests, 479 passed, 5 skipped (opt-in local artifact tests), 0 failures and 0 errors.
- Week 5: 338 tests, 329 passed, 9 skipped, 0 failures and 0 errors.
- `test_week05_parity` passes, and flake8 is clean.
- Real-data validation of the four supplied workbooks, offline, with no workbook modified:
  - each has worksheet `Sheet1`, the expected headers and exactly 100 unique integer CaseIDs (1–100);
  - the Gold Standard drafts have trailing fully blank rows, which are skipped;
  - the batch and evaluation loaders agree, so the Matrix 2 guardrail passes;
  - Feline Matrix 1 normalisation touched only the three approved columns;
  - Matrix 1 and Matrix 2 have identical cases and report text.
- An offline end-to-end run on the real workbooks produced all four evaluation workbooks in a temporary directory. It used a fake classifier and a temporary stand-in prompt; these are not model results.

### Not done (blocked)
- **Live OpenAI runs:** blocked until the approved Feline Thorax V1.1 and Canine Abdomen V1.2 prompt files and their SHA-256 digests are supplied and registered. No `OPENAI_API_KEY` was available in the development container either.
- **No Feline Thorax or Canine Abdomen model results exist yet.**
- *Later status:* the live Feline Thorax and Canine Abdomen OpenAI runs were executed locally on 2026-11-21 and evaluated against both matrices (`docs/project_documentation.md` §18.9). This entry records the state at the time it was written.

### Dependencies
- None changed. `langchain-openai==1.7.2`, `openai==3.49.0`, `langchain-core`, `httpx` and `openpyxl` were already pinned.

## Week 7 extension — approved prompts registered (2026-11-21)

- **Added:** the owner-approved `feline_thorax_master_prompt_v1_1.txt` and `canine_abdomen_master_prompt_v1_2.txt` to `src/week_07/prompts/`, byte-for-byte as supplied (contents not edited).
- **Pinned values** in `prompts/registry.py`, which ends the pending status:

| Prompt | File SHA-256 | Stripped-text SHA-256 | Text length |
|---|---|---|---:|
| Feline V1.1 | `7696598eda2faa39ef44df3e9c260ca7870d487094df40ae6e05c4b0c2665d27` | `bf9142f7b753e3bfdf67d64869332672082796859e02aaafac0c11e202eeb103` | 25,833 |
| Abdomen V1.2 | `f25b56fb0fbd2a7e697be287ef51357a8e911243523464d860eff7726a5e17aa` | `1156c72a6ceaed5f466a77e5490add36ec25214bd3ccb1b785a0bef205402305` | 17,081 |

- **Tests:** approved-prompt loading and tamper detection, output-contract key order, and the real OpenAI execution path with a fake chat model. Pending-state tests now use a synthetic pending spec. Week 7: 492 run, 487 passed, 5 skipped; Week 5: 338 run, 329 passed, 9 skipped; parity and flake8 clean.
- **Not executed:** live OpenAI runs. They are to be run locally with `OPENAI_API_KEY` in `.env`.

## Week 7 extension — corrected prompts Feline Thorax V1.2 and Canine Abdomen V1.3 (2026-11-21)

Owner-approved corrections (D-065, D-066). The supplied originals are kept byte-for-byte, still pinned, as superseded provenance (`SUPERSEDED_PROMPTS`).

- **Feline Thorax Master Prompt V1.2** (`feline_thorax_master_prompt_v1_2.txt`):
  - the 84 curly quotation marks of the JSON output example (V1.1 lines 563–573) are replaced by straight double quotes, so the example is valid JSON;
  - the header version label is V1.2;
  - no key, value, definition or instruction changed.
  - Digests: file SHA-256 `9bbd36c4a1d9ac15cb24c39b3e9d0ad5af9106a9bddb3adf3401098e1c418f25`; text SHA-256 `a7adb7078bc50df891f23110d6c4de9046db779b118e39201b4923f96f9c81c3`; 25,833 characters.
- **Canine Abdomen Master Prompt V1.3** (`canine_abdomen_master_prompt_v1_3.txt`): the inclusive uncertainty policy is applied consistently.
  - General rule 7 → new rule 2: conclusions carry weight unless negated, and qualified conclusions follow Section 4.1.
  - Rule 11 → new rule 6: the policy statement.
  - Checklist item 5 is rescoped to Section 4.1.
  - General rules renumbered 1–10; Section 6 heading corrected; header version V1.3.
  - Sections 4, 4.1 and 6 unchanged.
  - Digests: file SHA-256 `142d8e532fcd851dda98c3982e4ece1f4561c1f844c0232dc2ef1b312e654e93`; text SHA-256 `4a0ee63a855853b0b9a931618affb6e1987ee244e502244ec755cfa60fdd9549`; 17,776 characters.
- **Applications:** `feline_thorax` now uses V1.2 and `canine_abdomen` V1.3, so run manifests record these versions and digests.
- **Tests:** 501 Week 7 tests (496 passed, 5 skipped) and 338 Week 5 tests (329 passed, 9 skipped); parity and flake8 clean.
- **Not executed:** live OpenAI runs.

## Week 7 extension — Canine Abdomen Master Prompt V1.4 (2026-11-21)

- **Added** `canine_abdomen_master_prompt_v1_4.txt` (D-067), now active for `canine_abdomen`. V1.3 is kept byte-for-byte, still pinned, as superseded provenance.
- **Change:** only Section 4.1 item 3 and the header version label. The ambiguous clause "or provides sufficient supporting evidence" is replaced:
  - a differential-only mention is Negative, and supporting findings alone do not make it Positive;
  - it may be Positive only if the report independently establishes the condition (item 1 and Section 6) or explicitly elevates it in the Conclusions/Impression (item 2).
- **Digests:** file SHA-256 `9336be3fa463be14bdfd71d93e2709b4bad70c626d0533d8e4f887809b2a254c`; text SHA-256 `d6c50d5d2e9e8dde080e7c77879cfd9c4c2ccc7fbcad96753a090803497dee91`; 17,996 characters (18,133 bytes).
- **Tests:** Week 7 504 run (499 passed, 5 skipped); Week 5 338 run (329 passed, 9 skipped); parity and flake8 clean.
- **Not executed:** live OpenAI runs.


## Week 8 — Research paper development (2026-11-28)

### Added
- `Vetology_Research_Knowledge_Base/`: source extractions; consolidated knowledge base (00–11); evidence registers (00–07).
- `analysis/week08_statistics.py`: deterministic statistics over the confidential case-level files, which are supplied at run time and not committed. It computes report-level cluster-bootstrap and Wilson intervals, paired reference contrasts, reference-label κ, the CT model comparison (κ, exact McNemar with Holm), run-to-run consistency and the D-A compatibility check. Outputs are aggregate only (`04_Evidence_and_Artifacts/07_*`).
- `paper/Research_Paper_Draft_v0.1.md` and `paper/README.md`: first full manuscript draft with an evidence map.

### Verified
- All ten reference-based evaluation counts were reproduced from the prediction files and reference workbooks. They equal the evaluation workbooks.

### Corrected
- The README status for Feline Thorax and Canine Abdomen now records the completed live runs and local evaluations of 2026-11-21. Earlier entries in this file that said "Not executed" describe the state at the time they were written.

## Week 8 — Statistical settings finalized; manuscript v0.2 (2026-11-28)

### Added
- Reference-label agreement now also reports positive agreement, negative agreement, both-positive/both-negative counts and matrix prevalence, with intervals (`analysis/week08_statistics.py`; `07_*` regenerated).
- `analysis/test_week08_statistics.py`: focused unit tests on synthetic data.
- `paper/Research_Paper_Draft_v0.2.md`: revised manuscript. v0.1 is retained unchanged.

### Changed
- Finalized and owner-approved statistical settings documented (plan §13.1; D-072). Settings finalized during analysis are distinguished from pre-specified ones.
- The manuscript's interpretation of reference disagreement now uses PA, NA, the directional counts and prevalence alongside κ (D-073). It makes no claim about which reference is correct.
- The Canine Thorax common-batch rescoring is explicitly exploratory; D-A remains open.

### Verified
- All ten confusion matrices and all previously reported statistics are unchanged (JSON compared field by field).

## Week 8 — Manuscript v0.3 (2026-11-28)

### Added
- `paper/Research_Paper_Draft_v0.3.md`: complete draft with background, objectives and questions, full methods, results, discussion, limitations, implications, conclusion, references, appendices and Supplementary Table S1 (generated from the statistics JSON). v0.1 and v0.2 are unchanged.

### Changed
- Matrix 2 is now described as a three-reviewer, independently generated, majority-vote research-team reference (D-074). The deleted individual files and the resulting lack of inter-reviewer reliability are disclosed.
- The negative-label prevalence of both matrices is added to the reference-agreement table (derived from the verified counts).
- Updated `paper/README.md`, plan §13.2, `05_…` §5, gap note, inventory, `testing_log`, `weekly_progress` and `project_documentation`.

### Verified
- All ten confusion matrices are unchanged. The manuscript tables match `07_statistical_results.json`.

## Week 8 — Manuscript v0.4, supervisor-review corrections (2026-11-28)

### Added
- `paper/Research_Paper_Draft_v0.4.md`. v0.1–v0.3 are unchanged.
- A pre-submission checklist in `paper/README.md`: corrections completed, author confirmations, external requirements.

### Changed (manuscript)
- Abstract: the CT reference comparison is no longer presented as a paired effect. It is reported as the separately batched Week 5 evaluations, with the exploratory common-batch rescoring alongside.
- Paired-contrast statements are restricted to genuinely shared predictions.
- Matrix 2 terminology harmonised ("three-reviewer, independent manual, majority-vote reference set"; "Gold Standard" as project name only).
- Statistical-settings wording: plan-proposed candidates are separated from settings finalized during analysis.
- References: online-first dates added, plus a source-verification-level table. Supplementary Table S1 has an F1-definition note.

### Verified
- All manuscript tables and the rescoring values match `07_statistical_results.json` (0 mismatches). The ten confusion matrices are unchanged. No statistics changed.

## Week 8 — Manuscript final-content candidate v1.0 (2026-11-29)

### Added
- `paper/Research_Paper_Final_Candidate_v1.0.md`, the canonical source, with a generated `.docx` (editable, embedded figures, native tables, landscape wide tables, page numbers) and a review `.pdf` (26 A4 pages).
- `paper/AUTHOR_CONFIRMATIONS_REQUIRED.md` and `paper/FINALISATION_REPORT.md`.
- `paper/tools/render_figures.js` (SVG to PNG) and `paper/tools/build_docx.py` (Markdown to DOCX/PDF), plus 2× PNG renderings of Figures 1–3.

### Changed
- Manuscript changes (editorial and disclosure only):
  - removed internal notes and repository paths;
  - defined run-week labels;
  - stated the API access period, unset seed and alias/snapshot drift;
  - stated that report characteristics were not described;
  - added potential harms;
  - explained the non-consecutive evaluation IDs.
- Figures 1 and 3: layout-only fixes for text overflow and the feedback-arrow overlap.
- `paper/README.md` now points to v1.0.

### Verified
- Unit tests pass (9).
- The statistical reproduction is identical to the committed outputs except for the timestamp.
- Tables 1–8 and S1 match `07_statistical_results.json` (150 checks, 0 mismatches).
- Prompt digests, run manifests and the Crossref metadata for all 11 references are consistent.
- The DOCX tables equal the Markdown tables.
- No numbers were changed.

## Week 8 — Final pre-submission audit (2026-11-29)

### Fixed
- Anonymised manuscript leaks:
  - the author's GitHub handle, co-reviewer names and Dr. Parin Candy appeared in the text;
  - the provider name appeared in the figure images.

  `paper/tools/build_blinded.py` now withholds these, uses anonymised figure renderings (`figure_N_blinded.png`) and fails the build if any identifier remains.

### Changed
- Manuscript:
  - removed the internal status line;
  - replaced the keyword "retrospective study", which repeats a title word, with "artificial intelligence";
  - added a reporting-guideline declaration (FLAIR consulted only; no compliance claimed).
- Rebuilt the DOCX, the PDF (27 pages) and the anonymised DOCX.

### Verified
- Tests pass (9).
- Statistics reproduce identically.
- 150 manuscript-vs-JSON checks and 136 independent recomputations found 0 mismatches.
- The confidentiality scan of the tracked tree and the path history found no confidential material.
- Details: `paper/FINAL_PRESUBMISSION_AUDIT.md`.

## Documentation — final review and revision (2026-11-29)

### Changed
- **`README.md`:** rewritten as the project entry point. It now covers:
  - research overview, methodology summary and key findings, taken from the canonical manuscript;
  - limitations and publication status;
  - a verified repository structure and setup and reproduction instructions;
  - current test status and a documentation index.

  The stale content it replaces:
  - the manuscript was listed as "v0.2";
  - the tree listed files that no longer exist (`case1_raw_response.json`, `outputs/week_04/...`);
  - it omitted `analysis/`, `paper/`, the knowledge base and the workflow.
- **`docs/project_documentation.md`:**
  - added a reading guide and Matrix 1 / Matrix 2 terminology;
  - corrected §18.9: the Feline Thorax and Canine Abdomen live runs were executed on 2026-11-21, and the results are now included;
  - replaced §19 (previously "current v0.3") with the final study summary;
  - noted the redacted committed run manifests and the 2026-11-29 confidentiality cleanup.
- **`docs/DECISION_LOG.md`:**
  - added a Week 8 heading;
  - added D-079 (both Canine Thorax views reported; no primary batch) and D-080 (owner clarification on the Canine Abdomen keyword analysis);
  - marked D-070 superseded.
- **`docs/weekly_progress.md`, `docs/testing_log.md` and this changelog:** dated status notes and a final verification record.

### Not changed
- The manuscript, scientific results, datasets, analytical outputs, code and generated documents.
