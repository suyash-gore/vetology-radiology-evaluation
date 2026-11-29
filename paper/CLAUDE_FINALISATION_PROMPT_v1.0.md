# Claude Code Task Prompt — Vetology Research Paper Finalisation (v0.9 baseline)

## Mission
Take the existing research paper from a formatted pre-submission baseline to the strongest defensible, genuinely submission-ready manuscript possible. Work on the research paper ONLY. Do not create, edit, export, or spend time on any presentation, slide deck, website, or Gamma artifact.

Repository: `suyash-gore/vetology-radiology-evaluation`
Branch: `week-08/research-paper-development`
Canonical baseline: `paper/Research_Paper_Draft_v0.9.md`
Previous baseline: `paper/Research_Paper_Draft_v0.8.md`
Working Word pre-submission file supplied by the author separately: `Vetology_Research_Paper_PreSubmission_v0.9.docx` (if available in the local workspace). The Markdown source is canonical; do not treat a DOCX export as the sole source.

## Operating constraints
1. Conserve Claude usage: perform one consolidated audit and implementation pass. Avoid repeated broad rereads, speculative edits and unnecessary back-and-forth.
2. Do not fabricate facts, approvals, credentials, author details, results, citations, data permissions, or journal requirements.
3. Preserve all reported counts, confusion matrices, metrics, confidence intervals, p-values, run identifiers, prompt hashes and statistical conclusions unless an underlying source artifact proves an error. Never silently “correct” a number.
4. Do not choose the unresolved Canine Thorax primary batch on the author's behalf. Keep common-batch rescoring exploratory unless the owner decision is explicitly documented in the repository.
5. Keep the scope strictly report-text classification. The models received written report text only; no radiographic images were supplied or analysed. Do not imply image interpretation, diagnosis, clinical validity, clinical readiness or autonomous use.
6. Matrix 2 is a three-reviewer majority-vote research-team reference, not clinical ground truth, radiologist adjudication or formal expert consensus. Reviewers could see Matrix 1; incorporation/anchoring risk must remain explicit. The individual reviewer files were deleted, so retrospective inter-reviewer reliability cannot be calculated.
7. Keep Positive/Negative terminology. Do not revert to Abnormal/Normal except when describing the original source encoding.
8. Treat all source data, report text, predictions, workbooks and prompts as confidential. Do not publish or add confidential data to Git.
9. No target journal has been selected. Use a neutral, generic single-column scholarly manuscript format and identify journal-specific requirements as pending; do not claim compliance with Springer Nature or any particular journal.
10. Distinguish implemented project outputs from proposed future product capabilities.

## Required source-first audit
Before editing, inspect the current branch and these sources as relevant:
- `paper/Research_Paper_Draft_v0.9.md`
- `paper/README.md`
- `paper/CLAUDE_REVIEW_NOTES_v0.8.md`
- `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/05_Decisions_Limitations_and_Open_Questions.md`
- `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/09_Literature_Evidence_Matrix.md`
- `Vetology_Research_Knowledge_Base/03_Consolidated_Knowledge_Base/11_FLAIR_Checklist_Crosswalk.md`
- `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_Statistical_Analysis_Results.md`
- `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/07_statistical_results.json`
- `analysis/week08_statistics.py` and its tests
- figure source files under `paper/figures/`
- prompt files and run manifests cited in the paper.

Use existing repository artifacts as the primary evidence. Only do additional web/bibliographic research where needed to resolve a specific citation or methodological issue. Keep a concise source-verification log and cite authoritative publisher/DOI/PubMed/ACL sources. Do not describe a source as full-text reviewed if only its abstract or metadata was checked. The FLAIR Appendix S1 was not retrieved in the prior review; do not claim checklist compliance or exact checklist crosswalk verification beyond what the repository evidence supports.

## Scientific checks
A. Reconcile the manuscript's narrative, tables, figures, appendices and Supplementary Table S1 against the retained statistical JSON and case-level evaluation artifacts. Confirm all confusion counts and derived metrics. Run the existing tests and reproducibility script. If a mismatch appears, stop and document it with exact file/field/value evidence; do not patch numbers without tracing the source.
B. Check all ten evaluations, three datasets (100 reports each), condition counts (CT 20, FT 21, CA 10), total pair counts, label prevalences, reference agreement, paired contrasts, model agreement and run-to-run variation.
C. Preserve design distinctions: FT/CA share prediction batches across matrices; CT originally uses separate batches; CT common-batch rescoring is exploratory and D-A remains open.
D. Check statistical language: report-level clustered bootstrap, Wilson intervals, paired comparisons only on shared predictions, exploratory per-condition McNemar/Holm tests, analysis settings finalised during analysis, and inference uncertainty. Avoid treating pooled report-condition pairs as independent.
E. Check that the convenience sample (first 100 populated records), evaluation-case overlap during prompt development, non-independent references, unknown reviewer qualifications, missing reviewer-level files, missing provider snapshot IDs, and non-random case limitations are explicit.
F. Do not claim causal prompt effects: uncertainty rules are confounded with dataset, condition set and prevalence.
G. Verify the product proposal is clearly hypothetical and untested, including second-model verification and governed feedback. No automatic live retraining is proposed.

## Author confirmations — do not invent
Create a short, clearly actionable `paper/AUTHOR_CONFIRMATIONS_REQUIRED.md` listing only unresolved author decisions and why each is needed. At minimum inspect and retain these:
- Institutional affiliation and ORCID (if any).
- Ethics approving committee/institution, approval reference and date, if required by institution/venue; ethics approval and Vetology data-use permission are stated as obtained, but particulars are absent.
- Funding statement (including explicit no-funding confirmation if accurate).
- Conflict-of-interest declaration.
- Whether Claude Code should be disclosed in the AI-tools statement, and a truthful description of its actual assistance.
- Consent of named contributors to be acknowledged.
- Whether Vetology permission covers publication/release of prompts and any supplemental material; confidential source data, report text, predictions and workbooks must remain private unless explicitly authorised.
- Canine Thorax D-A primary-batch decision (do not decide this yourself).
- Target journal and its author instructions.
Do not block safe editorial improvements while waiting for these answers. If unresolved items prevent a submission-ready declaration, label the deliverable “final-content candidate / author approval required,” not submission-ready.

## Manuscript and document deliverables
1. Produce a clean revised Markdown manuscript named `paper/Research_Paper_Final_Candidate_v1.0.md` (or a clearly versioned successor). Preserve the prior v0.8 and v0.9 files unchanged.
2. Create a professionally formatted, editable Word manuscript `paper/Research_Paper_Final_Candidate_v1.0.docx` using the existing project toolchain if present. Single-column layout, readable academic typography, consistent heading hierarchy, page numbers, native editable tables, embedded figures, captions, references and complete supplementary table. Avoid tiny table text; use landscape pages or split wide tables only when necessary and preserve every value.
3. If a PDF export is supported by the existing toolchain, create a matching review PDF. Verify the DOCX/PDF by reopening or rendering it: check page count, clipped/wrapped tables, figure visibility, headings stranded at page bottoms, blank pages, footers and references. Do not claim a visual check unless actually performed.
4. Keep the manuscript text and the Word document in sync. No placeholder figure boxes if the actual figure source files are available. Convert SVGs to high-resolution PNG or EMF for Word embedding while preserving the originals.
5. Update `paper/README.md`, `CHANGELOG.md`, `DECISION_LOG.md`, and relevant weekly progress/project documentation only where the repository's existing conventions require it. Avoid unrelated documentation churn.

## Editorial and reference review
- Improve clarity, concision, grammar, consistency, terminology, and section transitions without changing meaning.
- Ensure abstract claims exactly match results tables.
- Check all in-text citations against references and all references against authoritative metadata; correct metadata only with evidence.
- Distinguish source verification level in a compact, transparent manner if retained.
- Check reporting against the repository's FLAIR crosswalk, but do not claim formal FLAIR compliance.
- Do not inflate novelty. The gap remains provisional because the literature review is targeted and non-systematic.
- Make the manuscript generic and journal-neutral until a journal is selected.
- Remove internal-only comments and revision notes from the clean candidate, but preserve the author-confirmation checklist separately.
- Keep all necessary methodological caveats and limitations.

## Final validation and reporting
Run tests, statistical reproduction, document generation and document integrity checks. Record exact commands, results, tool versions and any failures in `paper/FINALISATION_REPORT.md`. Update the changelog and decision log with concise, factual entries.

At completion, report:
- Exact branch and commit SHA.
- Files created/changed.
- Test and statistical reproduction status.
- Manuscript and DOCX page count.
- Whether figures and all tables are embedded and visually checked.
- Any unresolved author confirmations or permissions.
- Any issue preventing a genuine journal submission.
- Explicitly state that no presentation work was done.

Do not mark the manuscript submission-ready while any required factual declaration, author approval, data/publication permission, D-A decision or target-journal-specific requirement remains unresolved. Do not merge into main or publish confidential materials.