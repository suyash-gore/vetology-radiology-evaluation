# Final pre-submission audit — Research_Paper_Final_Candidate_v1.0

**Date:** 29 November 2026
**Branch:** `week-08/research-paper-development` (audited from `aaf1f5c`; the author's rewritten history was adopted as the base)
**Verdict:** **MANUSCRIPT PACKAGE READY; ONE JOURNAL FORM ITEM PENDING.** The current identified and blinded submission documents have been regenerated and committed. The only currently identified outstanding administrative item is the Animal Use and Financial Disclosure Form (or Wiley confirmation that it is not applicable/need not be uploaded).

## 1. Statistical and scientific consistency

| Check | Method | Result |
|---|---|---|
| Unit tests | `python -m unittest analysis/test_week08_statistics.py` | 9/9 OK |
| Statistical reproduction | `analysis/week08_statistics.py` re-run on the confidential bundle (held outside the repository) | Passed the script's built-in validation of every confusion count against the evaluation workbooks. JSON identical to the committed `07_statistical_results.json` apart from the timestamp. |
| Manuscript vs JSON | Automated comparison | 150 checks, 0 mismatches. Covers:<br>• Tables 1, 3a–3c, 4, 5, 7 and 8<br>• the §5.5 rescoring values<br>• all 102 rows of Supplementary Table S1 |
| Independent recomputation from counts | Recomputed from TP/FN/FP/TN, without the script's metric values | 136 checks, 0 failures. Covers:<br>• accuracy, sensitivity, specificity, precision and F1 for all ten evaluations<br>• N = 2,000 / 2,100 / 1,000 pairs; 20 / 21 / 10 conditions; 100 reports per condition<br>• per-condition sums equal the micro counts<br>• Table 4 point differences, including the Canine Thorax RUN-03 common batch (EVAL-05 counts versus rescored counts)<br>• Table 5 prevalences, raw agreement, PA, NA and κ from the 2×2 counts<br>• Table 7 agreement<br>• abstract and Results text values |
| Class orientation | Positive = condition present. Sensitivity = TP/(TP+FN) against reference positives; specificity = TN/(TN+FP). | Consistent in the code, JSON and manuscript |
| Canine Thorax design | Manual review | Both are retained and kept distinct: the separate-batch EVAL-05/06 (12.01% vs 79.75%) and the common-batch rescoring (12.01% vs 79.11%, labelled complementary/exploratory). |
| Interpretation | Manual review of the abstract, §4.3, §6.1, §7 and §8.3 | All required caveats are present:<br>• Matrix 2 is not ground truth or adjudication;<br>• reviewers were blinded to model outputs but could see Matrix 1, with an anchoring risk;<br>• individual reviewer files were deleted, so no inter-reviewer reliability is claimed;<br>• report text only, no images;<br>• first 100 records, non-random;<br>• prompt-development overlap;<br>• unknown reviewer qualifications;<br>• no model snapshot IDs;<br>• the product architecture is hypothetical. |

**Not verifiable from the aggregate outputs.** These are drawn from documentary records, not statistics, and are reported as such:
- run dates and the aborted/failed-attempt details (Table 2, §4.5), from the run register and manifests;
- the description of EVAL-03/04 as replays;
- the prompt-development case numbers and keyword-analysis inputs (owner-confirmed);
- the literature values (Wulcan et al. and others), at the verification levels stated in the paper.

## 2. Corrections made

| File | Correction | Evidence |
|---|---|---|
| `paper/tools/build_blinded.py` | **Fixed anonymisation leaks.** The anonymised DOCX exposed:<br>• the author's GitHub handle (`github.com/suyash-gore/…`);<br>• the co-reviewers' names (§4.3);<br>• Dr. Parin Candy (§4.4);<br>• the data-provider name inside all three figure images.<br><br>Now:<br>• names are replaced by roles;<br>• the repository link is withheld;<br>• the provider name is replaced with grammatical phrasing;<br>• anonymised figure renderings are used;<br>• the intermediate Markdown is removed;<br>• the **build fails if any identifier remains** in any XML part of the DOCX. | Scan of `word/document.xml` in the previously committed anonymised DOCX |
| `paper/tools/render_figures.js` | Also renders `figure_N_blinded.png`, with the provider name removed and neutral file names. The SVG originals are unchanged. | — |
| `paper/Research_Paper_Final_Candidate_v1.0.md` | Removed the internal "Status" line from the title block (status is tracked in the README). | Journal title-page requirements |
| same | Keyword "retrospective study" replaced with "artificial intelligence": "Retrospective" appears in the title and abstract. | Journal keyword rule |
| same | Added a **Reporting guideline** declaration: FLAIR was consulted as voluntary guidance only, and no checklist compliance is claimed. | Already stated in §2; the gate requires a reporting-checklist disclosure |
| DOCX, PDF and anonymised DOCX | Rebuilt with the repository scripts | §3 |

No statistic, count, interval or conclusion was changed.

## 3. Build and validation

- `node paper/tools/render_figures.js`
- `python paper/tools/build_docx.py paper/Research_Paper_Final_Candidate_v1.0.md --pdf`
- `python paper/tools/build_blinded.py`

**Results:**
- All builds succeeded, and the anonymisation check passed.
- The CI validations from `.github/workflows/build-manuscript.yml` were run locally and passed:
  - Markdown: no "[Author to confirm"; no false ethics claim; the no-images statement is present.
  - PDF: the ethics, AI-use and S1 strings are present.
- All three files reopen:
  - **Main DOCX:** 19 native tables, 3 figures, continuous line numbering in every section, and the author name and all declarations present.
  - **Anonymised DOCX:** the same structure, with the author, affiliation, acknowledgements, named individuals and provider name absent.
  - **PDF:** 27 A4 pages.
- **Visual check performed:**
  - the title pages of both versions;
  - all three anonymised figures;
  - line numbering continuing across pages.

## 4. Journal checks (Veterinary Radiology & Ultrasound, Original Investigation)

The official author instructions were reviewed separately during journal selection; the requirements are recorded in `paper/JOURNAL_SELECTION_AND_SUBMISSION_GATE.md`.

| Requirement | Status |
|---|---|
| ≤ 6,000 words | About 4,700 words, Introduction to Conclusion, excluding tables and figures |
| Unstructured abstract ≤ 250 words | Unstructured, 189 words |
| 3–5 keywords not already in the title or abstract | 5 keywords, none repeating a title or abstract phrase. Two share single words ("workflow"; "model", "evaluation"). The author may prefer alternatives. |
| Continuous line numbering | Present in both DOCX files |
| Anonymised and identified versions | Both generated; the anonymised version passed the automated leak check |
| Title page: corresponding-author postal address, email; ORCID | Supplied and incorporated; ORCID is removed from the blinded copy. |
| Data-accessibility statement; conflicts; AI disclosure; reporting checklist | Present |
| Prior presentation or publication disclosure | Added: preliminary static webpage presentation during Week 5 of the Vetology Free Training Program. |
| Animal Use and Financial Disclosure form | **Pending**; this is the sole currently identified journal-form item. |
| Ethics | States accurately that no institutional approval or exemption was obtained. **An editorial determination by the journal is required.** No acceptance is claimed. |
| Figures as separate high-resolution files | PNGs are in `paper/figures/`: 2× renderings, 3200–3600 px wide |

## 5. Confidentiality audit

**What was inspected:**
1. All 237 files tracked on the current branch tree. Text was extracted from DOCX, PDF and ZIP members (excluding `.pyc`) and compared against the confidential bundle's report text (2,884 sentence fragments of 60 characters from the Findings, Conclusions and Recommendations fields, original and AI-generated) and against the original-radiologist field.
2. File paths across the full history of this branch (19 commits) and of `main`, `week-05/claude-code-rebuild`, `week-07/feline-thorax-and-canine-abdomen` and `week-07/gemini-model-evaluation`, looking for workbook, CSV, JSONL, prediction, raw-response and reference-file names.

**Result:**
- No report text, radiologist identifiers, input workbooks or prediction-level files were found.
- The one match is a generic 9-word clinical phrase in the Canine Abdomen prompts (V1.2–V1.4), used in a condition rule. It also occurs in report text, but it is not a case excerpt, and the author states that publishing the prompts is permitted.
- The tracked CSV is a file inventory. The Week 7 manifests contain settings and digests only.

**Limits of the audit:**
- CaseIDs are 1–3-digit row numbers and could not be meaningfully searched.
- The history checks were path-based only; blob contents were not scanned.
- Forks, clones, GitHub caches and CI artefacts could not be audited.
- Pre-rewrite objects that still exist in other clones are outside this audit.

## 6. Historical audit items and current status

The original blockers above have since been addressed as follows: corresponding-author email, supplied postal address and ORCID added; written acknowledgement permissions confirmed for Zach Tungate, Akshay Rathod and Atharva Rajadhyaksha; Dr. Parin Candy retained in Methods §4.4 at the author's request; prior presentation disclosed; and the author reports that the journal editor advised proceeding after being informed of the ethics circumstances. The manuscript does not claim institutional ethics approval or exemption. The Animal Use and Financial Disclosure Form remains outstanding and is tracked as the sole currently identified submission-administration item.


## Author responses and updated submission gate (29 November 2026)

The author has now supplied the following information after this audit:

- Corresponding email: **suyashgore.23@gmail.com**.
- Postal address: **Lower Parel, Mumbai, Maharashtra, India, 400013**.
- ORCID: **not available**. The journal instructions require an ORCID for every author; this remains an author action.
- Written permission to be named in Acknowledgements: author confirms **yes** for Zach Tungate, Akshay Rathod and Atharva Rajadhyaksha.
- Dr. Parin Candy: author explicitly requests that her attribution remain in Methods §4.4. She is not added to Acknowledgements.
- Prior presentation: author reports that a preliminary version was presented as a static webpage during Week 5 of the Vetology Free Training Program. This disclosure has been added to the manuscript title information.
- Ethics/editor: author reports that the journal editor was consulted about the absence of separate institutional ethics approval/exemption and said “go ahead”. The manuscript now records this as the author's report; it does not claim institutional approval or exemption. Retain the written communication, or request written confirmation if the response was verbal.
- Animal Use and Financial Disclosure form: author cannot find it. Wiley's author instructions state it is available through “Resources; Instructions and Forms” in the journal's Research Exchange submission platform. If it is not visible, contact vru.office@wiley.com to request the current form.

**Current status:** ORCID, email, supplied postal address, acknowledgement permissions and prior-presentation disclosure are incorporated. The generated identified DOCX, PDF and blinded DOCX have been regenerated and committed by successful GitHub Actions run `46237469270`; the blinded-document leak check passed. The author reports the editor advised proceeding; retain the communication if available. The Animal Use and Financial Disclosure Form is the sole currently identified outstanding submission-administration item.


## ORCID update (29 November 2026)

The author supplied ORCID **https://orcid.org/0009-0003-0093-9528**. It has been added to the canonical manuscript title information. The blinded-document builder now removes the ORCID line.

The Animal Use and Financial Disclosure form remains outstanding by author choice for later follow-up. The author does not currently have time to contact Wiley. Do not block further manuscript preparation on this item. When the author returns, ask Wiley whether the form should be completed as not applicable for this report-text-only study or may be omitted. Until clarified, do not claim that the journal has waived it. The manuscript itself is otherwise prepared.
