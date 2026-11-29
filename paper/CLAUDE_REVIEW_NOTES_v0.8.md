# Manuscript revision notes — v0.8

**Source:** `Research_Paper_Draft_v0.7.md` (retained unchanged)  
**Output:** `Research_Paper_Draft_v0.8.md`  
**Date:** 2026-11-29  
**Branch:** `week-08/research-paper-development`  
**Status:** academic supervisor review; not journal-submission-ready.

## Changes made

1. **Versioning:** created v0.8 as a new manuscript file. v0.7 and earlier drafts were not overwritten.
2. **Figure 1:** redrawn with a separate text-only scope note. The reference matrices now visibly feed into offline scoring, rather than appearing as outputs of the scoring stage. The CT separate-batch and FT/CA shared-batch distinction remains in the footer.
3. **Figure 2:** unchanged.
4. **Figure 3:** extended the proposed service architecture to include:
   - primary report-classification model;
   - separate AI-assisted verification model checking source support, omissions and contradictions;
   - triage of agreement versus disagreement/uncertainty;
   - qualified human confirmation, editing or rejection;
   - approved structured output and a governed feedback repository.
   The diagram states that future updates require controlled evaluation and that no automatic live retraining is proposed.
5. **Section 4.5:** clarified that offline evaluation/scoring is deterministic for fixed prediction/reference inputs, while model inference itself was not perfectly reproducible, as documented in Table 8.
6. **Section 8.3:** added an explicitly proposed independent verification layer and a governed feedback/improvement direction. Reviewer-approved corrections may inform controlled prompt revisions or future model updates, but do not automatically alter a live model. The text states that incremental value, error independence, reliability and review workload require prospective evaluation.
7. **Figure 3 caption:** updated to reflect the expanded concept and to retain the caveat that it is not implemented, clinically validated or commercially assessed.

## Scope and evidence safeguards

- No study data, predictions, counts, metrics, intervals, tables or statistical results were changed.
- The second model and feedback cycle are product/future-work proposals only; they were not evaluated in the current study.
- Agreement between two models is explicitly not treated as proof of correctness.
- Human review remains in the proposed workflow.
- No Turing Test claim or terminology was added; the proposed mechanism is more accurately described as independent AI-assisted verification and governed feedback-driven improvement.

## Remaining decisions and work

- **D-A:** Canine Thorax primary-batch decision remains open.
- **D1:** Resolve 6–10-page target versus estimated 13–15 pages; decide whether to move selected tables to supplementary material.
- **D2:** Confirm word-count convention for headings.
- **D3:** Confirm whether Claude Code should be named in the AI-use declaration.
- Author declarations remain open: affiliation/ORCID, ethics committee details if required, funding, conflicts of interest and acknowledgements consent.
- Confirm permission to publish or redistribute prompts and source-derived material.
- Verify remaining literature sources and model snapshot identifiers if recoverable.
- Generate and inspect the formatted Word manuscript; then prepare the short presentation.

## Verification note

The manuscript and SVG files were updated directly on the requested branch. The source manuscript v0.7 and Figure 2 were left unchanged. This was a focused editorial/diagram revision, not a re-run of statistical analysis or independent reproduction of the underlying results.
