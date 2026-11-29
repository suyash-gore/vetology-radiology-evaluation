# Journal selection and submission gate

**Updated:** 29 November 2026  
**Working branch:** week-08/research-paper-development  
**Canonical manuscript:** Research_Paper_Final_Candidate_v1.0.md

## Working target

**Veterinary Radiology & Ultrasound — Original Investigation** remains the working target. The current official author instructions are available at https://onlinelibrary.wiley.com/page/journal/17408261/homepage/ForAuthors.html and the Original Investigation section at https://onlinelibrary.wiley.com/page/journal/17408261/homepage/originalinvestigations.htm.

Current author instructions state:
- Original Investigation word limit: 6,000 words.
- Unstructured abstract: no more than 250 words.
- Double-anonymized peer review: both anonymized and deanonymized editable manuscript versions required.
- Continuous line numbering throughout the main document.
- Title page: full author name, institutional affiliation where work was conducted (or accurate no-affiliation disclosure), corresponding-author address and email, 3–5 keywords not in the title or abstract, conflict statement, prior presentation/publication disclosure, reporting checklist disclosure, abbreviations if needed, and data accessibility statement.
- ORCID ID for all co-authors.
- Animal Use and Financial Disclosure form.
- Figures uploaded separately as high-resolution PNG, TIFF or EPS; supporting information as separate files.
- Acknowledged contributors must have given written permission.
- AI-generated content tools used to develop manuscript content must be described transparently in Methods or Acknowledgements; AI tools cannot be authors.
- Ethics policies expect details of relevant ethics committee approval and the journal's Animal Use form.

The abstract is unstructured. The manuscript has five revised keywords that do not repeat words in the title or abstract. The document build pipeline now adds continuous line numbering and creates an anonymized Word copy. Figure PNGs are maintained separately in paper/figures.

## Author-confirmed facts incorporated

- Independent researcher; no current institutional affiliation.
- No financial grant, stipend or research funding.
- Vetology provided a one-week Claude Code guest pass through the programme Tech Advisor for the Week 5 rebuild; subsequent Claude subscription costs were personally funded.
- No employment, consulting, financial interest or formal organisational affiliation with Vetology or BetterLogic; programme participation and guest pass are disclosed.
- ChatGPT, NotebookLM and Claude Code are transparently disclosed with their respective roles.
- Acknowledgements include Zach Tungate, Akshay Rathod and Atharva Rajadhyaksha; Dr. Parin Candy is excluded.
- Vetology permission covers research use and publication of findings, prompts, methodology and supplementary research material, subject to strict exclusion of confidential input data and report text.
- Both Canine Thorax separate-batch results and common-batch rescoring are retained and explained.
- No separate institutional ethics approval or exemption was obtained. This is stated explicitly; Vetology programme permission is not presented as ethics approval.

## Information not provided and not to be invented

The author provided corresponding-author email (suyashgore.23@gmail.com) and postal address (Lower Parel, Mumbai, Maharashtra, India, 400013); these have been added to the canonical manuscript. The author supplied ORCID https://orcid.org/0009-0003-0093-9528; it has been added to the canonical manuscript and is withheld from the blinded copy. If the portal requires a street/building-level postal address, the author must provide it.

## Confidentiality controls

The programme terms supplied by the author prohibit uploading Vetology data to GitHub, prohibit publication of data files and patient/clinic identifiers, and require confidentiality. The author clarified that the prohibition covers raw inputs, encoded inputs, manual-scoring/reference input files, all source-input formats, case-level records and report text. Only aggregate non-identifying findings, approved prompts, methodology and non-confidential supplementary material may be published.

The research branch was rewritten to remove the historical Week 4 case-level prediction JSON from the reachable history of this branch. The current branch tree has the case-level file removed and source workbook names/hashes removed from Week 7 manifests. Other repository branches and forks/caches have not been rewritten or exhaustively audited.

## Remaining submission gates

1. Confirm the GitHub Actions build succeeds and commits the current deanonymized DOCX, PDF and anonymized DOCX.
2. Visually inspect the generated PDF and DOCX, including page breaks, table layouts, figures, continuous line numbering and anonymization.
3. Re-run numerical reproduction and manuscript-to-output checks after editorial changes.
4. Add corresponding-author email, postal address and ORCID; complete the journal's Animal Use and Financial Disclosure form.
5. Obtain an editorial determination on whether this retrospective report-text-only study can be considered without separate institutional ethics approval/exemption. The journal's published ethics policy expects committee approval where such a committee exists; no approval is claimed.
6. Audit all other public branches and accessible forks for prohibited Vetology data-derived artifacts. The history rewrite applies only to the research branch.
7. Complete the Animal Use and Financial Disclosure form. Wiley directs authors to the “Resources; Instructions and Forms” link in the journal's Research Exchange submission platform; if it is not visible, request the current form from vru.office@wiley.com.
8. Add the prior-presentation disclosure: a preliminary version was presented as a static webpage during Week 5 of the Vetology Free Training Program. This has been added to the canonical manuscript.

## Final audit update (29 November 2026)

- Documents were rebuilt and visually checked.
- Anonymisation leaks were fixed: the GitHub handle, the co-reviewer names, Dr. Parin Candy and the provider name in the figures. An automated leak check was added.
- A reporting-guideline declaration was added, and the keyword "retrospective study" was replaced.
- Statistics were reproduced: 150 + 136 checks, with 0 mismatches.
- Gates 1–3 are complete locally. Gates 4–6 remain open, together with written acknowledgement permissions and the prior-presentation statement.

See `FINAL_PRESUBMISSION_AUDIT.md`.

## Status

**Research content and author declarations:** updated.  
**Submission documents:** generated build in progress; not yet visually certified.  
**Formal portal submission readiness:** not certified until the journal's ethics determination and author metadata/forms are resolved.


## Author responses (29 November 2026)

- Corresponding email and postal address received and added to manuscript.
- ORCID is not available yet; required by journal, still outstanding.
- Written permission confirmed by author for Zach Tungate, Akshay Rathod and Atharva Rajadhyaksha.
- Dr. Parin Candy is to remain named in Methods §4.4, as requested by the author.
- Author cannot find the Animal Use and Financial Disclosure form; instructions are to retrieve it from Research Exchange → Resources; Instructions and Forms, or request it from vru.office@wiley.com.
- Prior presentation disclosure added: static webpage presentation during Week 5 of Vetology Free Training Program.
- Author reports journal editor said “go ahead” after ethics situation was explained. Keep written communication or request written confirmation if verbal. This is not institutional ethics approval/exemption.


## ORCID and form update (29 November 2026)

- ORCID received: https://orcid.org/0009-0003-0093-9528. Added to the canonical title information; anonymisation tooling removes it from the blinded DOCX.
- The Animal Use and Financial Disclosure form cannot be waived on the basis of the author being unable to locate it. The live official author guidelines explicitly say authors must complete and upload the form. The form is available through “Resources; Instructions and Forms” in the submission portal. If the link is inaccessible, request the current file from vru.office@wiley.com. The author may then complete the declarations accurately for this report-text-only study; no animal approval should be invented.
