# Claude review notes — manuscript v0.7

**Source:** `Research_Paper_Draft_v0.6.md` (unchanged)
**Output:** `Research_Paper_Draft_v0.7.md`
**Brief:** `CLAUDE_TASK_v0.6.md`
**Date:** 2026-11-29
**Status:** for supervisor review; **not journal-submission-ready**.

## 1. Changes made

**Header**
- Corrected the stale "Manuscript draft v0.5" label (it appeared in the v0.6 header).
- Added a revision note.

**Introduction**
- Condensed from four paragraphs to two.
- Kept the Research/Engineering/Product framing and the pointer to Figure 2.

**Background**
- Merged §2.1–2.5 into one section with bold run-in headings, and shortened it by about 35%.
- Kept:
  - the targeted, non-systematic review statement;
  - the caveat that the 23 veterinary studies in Chang and Chu were not screened;
  - the verification levels (4 full text, 5 abstract, 2 metadata);
  - the metadata-only caveat for Reichenpfader and Khosravi;
  - FLAIR Appendix S1 not retrieved, with no compliance claimed;
  - the provisional-gap / no-novelty statement.
- Removed secondary detail, such as the Fins and VetLLM point estimates and some study sizes. No source or verification level was upgraded.

**Methods (§4.1–4.7, previously §4.1–4.9)**
- Consolidated, while keeping all of the following:
  - first-100 convenience sampling and its rationale;
  - the three report fields and `[Not provided]`;
  - the inputs excluded by code;
  - strict JSON validation with no repair;
  - Matrix 1 provenance, including the legacy "GS" heading and the Feline Thorax Normal/Abnormal mapping;
  - the Matrix 2 procedure: three reviewers, independent, written guidance, blinded to model outputs, **could see Matrix 1 labels**, anchoring risk, deleted files, no inter-reviewer reliability, qualifications not available, "draft" files confirmed as final, the 21-difference record undocumented, and not adjudication, consensus or ground truth;
  - the PA/NA/κ definitions;
  - prompt versions, the advisor clarifications, the `Fe_Alveolar` caveat and the NotebookLM/ChatGPT/textbook provenance with its gaps;
  - the three uncertainty policies;
  - the overlap cases (3, 4, 5, 7, 8; 13–17);
  - the Canine Abdomen keyword analysis using CaseID plus the three report fields only;
  - not held out;
  - model settings, no snapshot identifiers, failed attempts;
  - batch design;
  - the exploratory rescoring and D-A open;
  - metric and undefined-value rules;
  - the workbook F1 convention;
  - the statistical-settings chronology (pre-specified / candidate / finalized and owner-approved).
- Moved the declarations (data availability, ethics, funding, COI, AI use) into a back-matter **Declarations** section after the Conclusion. §4.7 now points to it.

**Results**
- Merged §5.1 and §5.2, and §5.5 and §5.6.
- Section numbering is now §5.1–5.5.
- All tables were carried over **verbatim**: Tables 1, 2, 3a–3c, 4, 5, 6, 7 and 8.

**Discussion and Limitations**
- Removed repetition. Every limitation is retained: sample, text only, both reference caveats, independence/overlap, confounding, models/snapshots/repeatability, sparse conditions and statistics, D-A, no clinical validation.

**Implications**
- §8.1 Research, §8.2 Engineering and §8.3 Product/Business remain distinct subsections.
- Each separates *demonstrated* or *implemented* work from *recommended* or *proposed* work.
- §8.3 keeps:
  - the product hypothesis and its clinic uses;
  - the explicit list of unmeasured outcomes;
  - the human-in-the-loop concept;
  - the four-stage pathway.

**Conclusion**
- Condensed to one paragraph.

**Figures**
- Figures 1–3 are now embedded (`![…](figures/…svg)`) immediately before their captions; v0.6 had captions only.
- The SVGs were not modified.

**AI-use statement**
- v0.6 wording retained.
- Added an author-confirmation marker on whether Claude Code should also be disclosed, because it assisted with analysis code and editing. This is not asserted as final wording.

**Acknowledgements**
- Added a confirmation marker for contributor consent. This item was already open in the README.

**Supplementary Table S1**
- The cross-reference "Section 4.7" was corrected to "Section 4.6", following the methods renumbering.
- The table body is verbatim.

**Unchanged**
- References, the source-verification table, Appendices A–C and Supplementary Table S1 are verbatim apart from that cross-reference.

## 2. Word counts and counting method

The counting script splits on whitespace after removing Markdown `#`, `*` and `` ` `` characters.

**Main narrative**
- Spans from `## 1. Introduction` up to the first `## Declarations` / `## Acknowledgements` / `## References` heading.
- Excludes:
  - every Markdown table row (lines starting with `|`);
  - image-embed lines;
  - table and figure caption lines (lines starting with `**Table n` or `**Figure n`);
  - Declarations, Acknowledgements, References, the verification table, appendices and S1.

| Item | v0.6 (same method) | v0.7 |
|---|---:|---:|
| Main narrative, including section headings | 5,932 | **4,025** |
| Main narrative, excluding section headings (123 words) | — | **3,902** |
| Abstract, including the five bold sub-labels | 189 | **189** (184 without labels) |
| Whole file (`wc -w`) | 12,157 | ~10,400 |

- The README's v0.6 figure of 6,316 came from a different, earlier first-pass method. The v0.6 figure here (5,932) uses the v0.7 method so the two drafts can be compared.
- Excluding headings, the main narrative is within the 3,500–4,000 target. Including headings, it is 25 words over.

## 3. Page count

A Word export was attempted with pandoc + LibreOffice. It went to the scratchpad only and was **not committed**.
- The title page through the Acknowledgements produced **19 PDF pages** with default pandoc styles: portrait, 12-pt, full-width tables.
- That export **is not representative**:
  - Wide tables wrap one word per line. Table 5 has 12 columns, and Tables 3a–3c have 11.
  - The SVG figures were not embedded, because `rsvg-convert` is not installed.
- **Estimate for a formatted single-column layout:**
  - prose of about 3,900 words at about 450 words per page is about 8.5–9 pages;
  - Tables 1–8 at 9-pt, with Table 5 landscape or split, are about 3–4 pages;
  - three figures are about 1.5–2 pages.
- **Total: about 13–15 pages**, excluding references, appendices and S1.
- **This exceeds the 6–10-page target in the README.** See Discrepancy D1.

## 4. Table, figure and reference checks

- **Table numbering** is sequential: 1, 2, 3a, 3b, 3c, 4, 5, 6, 7, 8 and S1. Each table is cited in the text before or at its position.
- **Figures** 1–3 are each cited and embedded once, in order:
  - Figure 1 at the end of the Methods;
  - Figures 2 and 3 in §8.
- **Captions match the SVG text**:
  - Fig. 1: report text only; IDs/labels/AI fields excluded; Matrix 1 radiologist-created; Matrix 2 three-reviewer majority vote; shared vs separate batches, with rescoring exploratory.
  - Fig. 2: "No demand, ROI or readiness measured".
  - Fig. 3: "Proposed concept only — not implemented, clinically validated or commercially assessed" and "no image analysis or diagnosis".
- **No SVG error** was found, so the figures were not recreated.
- **References:** 11 author–year entries, unchanged. Each is cited in the text.
  - Verification levels are unchanged.
  - No DOI metadata was added.
- **Stale-text scan:**
  - no "blinded to Matrix 1" claim;
  - "Gold Standard" appears only as the historical project name;
  - no claim of Springer Nature compliance;
  - no claim of submission readiness;
  - no confirmation checklist left in the manuscript.

## 5. Statistical evidence checks

- **Tables:** every Markdown table row in v0.6 appears verbatim in v0.7 (automated set comparison: 0 missing). That is 203 rows in v0.7, including the main tables (69 rows), the appendices and S1.
- **Table 3a–3c:** all 10 rows were checked against `07_statistical_results.json` → `evaluations`. That covers the TP/FN/FP/TN counts plus accuracy, sensitivity, specificity, precision and F1, each with a 95% bootstrap interval. **0 mismatches.**
- **Table 4:** all 15 paired contrasts (3 prediction sets × 5 metrics, each point and interval) were checked against `paired_reference_contrasts`. **0 mismatches.**
- **Table 5:** both-Positive and both-Negative counts, PA with its interval, and κ were checked against `reference_label_agreement`. **0 mismatches.**
- **Prose numbers:** an automated scan found no number in v0.7 prose that is absent from v0.6. The only hit was the token "07," from "RUN-07,".
- **Statistics were not regenerated.** The brief allows this only with the confidential bundle and validation. Tables 6–8 are verbatim from v0.6, whose values were re-verified against the registered outputs in the v0.5 review.

## 6. Tests

`python -m unittest analysis/test_week08_statistics.py` → **Ran 9 tests … OK.**

## 7. Unresolved issues

**Author declarations still open** (marked `[AUTHOR CONFIRMATION REQUIRED]` in the manuscript):
- affiliation and ORCID;
- ethics committee or institution, approval ID and date;
- funding;
- conflicts of interest;
- final AI-use wording, including whether to disclose Claude Code;
- contributors' consent to be acknowledged.

**Evidence and venue gaps:**
- D-A is open.
- Model snapshot identifiers were never recorded.
- Literature: 5 sources are verified at abstract level and 2 at metadata level only.
- FLAIR Appendix S1 has not been retrieved, because pubs.rsna.org serves a challenge page that was not bypassed.
- No target journal has been chosen.
- Permission to publish the full prompts is unconfirmed.
- A formatted Word manuscript has not yet been produced.

## 8. Discrepancies requiring Suyash's decision

- **D1 — length targets conflict.** The brief's 3,500–4,000-word main narrative, together with all of Tables 1–8 and three figures, gives about 13–15 formatted pages, not 6–10. Options:
  - (a) accept about 13–15 pages;
  - (b) move Tables 1, 2, 6, 7 and/or 8 to the supplement, saving about 2–3 pages;
  - (c) cut the prose further to about 3,000 words;
  - (d) use a denser journal template.
- **D2 — word-count method.** The README's earlier v0.6 count (6,316) differs from this method's result (5,932). Decide whether section headings count toward the limit. v0.7 is 3,902 without them and 4,025 with them.
- **D3 — AI-use disclosure.** Decide whether Claude Code should be named alongside ChatGPT and NotebookLM.
- **No numerical discrepancy was found.** No count, metric, interval, model identifier, prompt version, date or sample size was changed.
