# Week 9 Final Presentation: Spoken Script

**Title:** Can an LLM turn radiology report text into reliable condition labels?
**Presenter:** Suyash Gore
**Audience:** Vetology LLC, Tech Advisors and the Vetology director
**Target:** 5:00 · **Absolute maximum:** 6:00

The same text is in the presenter notes: press **N** during the presentation. The notes panel includes a timer. It starts on the first slide advance, and **T** restarts it. The timer turns amber at 5:00 and red at 6:00.

## Timing plan

| Slide | Subject | Allotted | Words | Time at 130 wpm (slow) | Time at 150 wpm (typical) |
|---|---|---:|---:|---:|---:|
| 1 | Research question | 0:20 | 42 | 0:19 | 0:17 |
| 2 | Project evolution | 0:35 | 76 | 0:35 | 0:30 |
| 3 | Methodology | 0:50 | 106 | 0:49 | 0:42 |
| 4 | Results across three datasets | 1:15 | 137 | 1:03 | 0:55 |
| 5 | Model failures | 0:50 | 102 | 0:47 | 0:41 |
| 6 | Manual coding vs Claude Code | 0:30 | 66 | 0:30 | 0:26 |
| 7 | Business relevance and next steps | 1:00 | 144 | 1:06 | 0:58 |
| **Total** | | **5:20** | **673** | **5:11** | **4:29** |

The word counts and times are computed from the text below; see the QA section of the final report. Even at a slow 130 words per minute, the script finishes in about 5:11. Adding about 1 second per slide transition gives roughly 5:18, still inside the 6:00 maximum.

**Pacing rules**
- Do not read the slide text aloud. The script is written to complement it.
- If you are behind at the end of Slide 4 (notes timer past **3:00**), shorten Slide 5 to the first two paragraphs.
- If you are behind at Slide 6, say only its first two sentences.
- Do not open the paper-figure overlays during the timed talk. They are for questions afterwards.

---

## Slide 1: Research question (0:20)

> Vetology's reports hold rich clinical information, but it is locked in free text. My question: can a general-purpose LLM turn report text — not images — into reliable condition labels? And how much does the answer depend on whose labels we score it against?

*On screen: the question, plus 3 datasets · 300 reports · 5,100 report–condition pairs per reference · 10 evaluations.*

## Slide 2: Project evolution (0:35)

> The project evolved in five stages across three datasets. In Week 4 I built the Canine Thorax application by hand, using GPT-4.1 mini and Master Prompt V1.3. In Week 5, Claude Code rebuilt it: same data, model and prompt, better engineering. In Week 7 I ran three applications: Gemini on Canine Thorax with the same prompt, then Feline Thorax and Canine Abdomen with GPT and their own prompts. In total: eight prediction batches and ten evaluations.

*On screen: a five-card timeline, dataset brackets, and the counts 3 / 5 / 8 / 10.*

## Slide 3: Methodology (0:50)

> Each dataset is the first 100 reports. The model saw only the Findings, Conclusions and Recommendations: no case IDs, labels or images. It returned strict JSON: every condition Positive or Negative.
>
> We evaluated the predictions against two references. For Feline Thorax and Canine Abdomen, the same prediction batch was scored against both. Canine Thorax used separate prediction batches in its primary evaluations, with an additional exploratory cross-scoring exercise.
>
> Matrix 1 is Vetology's original radiologist-derived labels. Matrix 2 is our Gold Standard: three reviewers labelled independently; a two-of-three majority decided. Caveats: reviewers saw the Matrix 1 labels, individual files were deleted, and this was not radiologist adjudication.

*On screen: heading "Predictions evaluated against two reference workflows.", a four-step pipeline, the conditions per dataset (20 / 21 / 10), the batch-design note, the Matrix 1 and Matrix 2 cards with caveats, and the metric formulas.*

## Slide 4: Results across three datasets (1:15)

> Here are all six confusion matrices: three datasets, two references. Two patterns stand out.
>
> First, specificity is high everywhere, at least 96 percent. The model rarely calls a condition Positive when the reference says Negative.
>
> Second, sensitivity swings with the reference. Against Matrix 1 it is 5 to 12 percent; against Matrix 2, about 50 to 80 percent. For Feline Thorax and Canine Abdomen, these are the same predictions scored twice, and sensitivity rose 44 and 53 points just by changing the reference. An exploratory cross-scoring of Canine Thorax showed 67 points.
>
> Why? The two references disagree. Matrix 1 labels three-and-a-half to six-and-a-half times as many pairs Positive, and Cohen's kappa between them is only 0.03 to 0.13. So this does not prove that Matrix 2 is more correct. It proves that the reference defines the score.

*On screen: six matrices (TP / FN / FP / TN) with sensitivity and specificity, plus the insight panel.*

## Slide 5: Model failures (0:50)

> Where did the model fail? Mostly by missing things. Against Matrix 1, false negatives far outnumber false positives: 923 versus 35 in Canine Thorax, 505 versus 37 in Feline Thorax, 246 versus 23 in Canine Abdomen.
>
> Some conditions were almost never flagged: Feline esophagitis, zero of 59; Feline pneumonia, zero of 51; Canine Abdomen pancreatitis, two of 75.
>
> Those are observations. The explanations are still hypotheses. The original labels may draw on information not in the text, such as the images. The references may use different thresholds. And the Feline prompt's conservative uncertainty rule may contribute, but that's confounded with the dataset.

*On screen: FN vs FP bars, three failure examples, and the possible explanations (labelled "not established").*

## Slide 6: Manual coding vs Claude Code (0:30)

> Manual coding versus Claude Code. My Week 4 application had 12 source modules and 21 test functions. The Claude Code rebuild has 20 modules and 338 test functions, with a shared loader, prompt hash checks and fail-fast configuration. Its exact replay of Week 4 results is documented. It wasn't autonomous: I made eight corrections to its plan. And it did not make the model more accurate.

*On screen: Week 4 vs Week 5 metrics, the human-role panel, and the caveat banner (current test log: 326 passed / 9 skipped / 3 errors).*

## Slide 7: Business relevance and next steps (0:40)

> Why this matters for Vetology. The opportunity is not simply to generate another AI report. It is to turn unstructured radiology findings into structured, searchable information that could support day-to-day operations. For example, consistent condition tags with supporting text could make it easier to retrieve similar cases, analyse caseload patterns, identify trends, and build audit dashboards.
>
> The proposed workflow keeps a qualified human in control: the AI suggests tags, a second check flags uncertainty, and a reviewer can accept, edit or reject them. This is a proposed direction, not a validated product. But reliable report structuring could become a foundation for useful operational tools and better use of radiology data.
>
> Next steps: an independent, documented reference process; larger held-out datasets; retained reviewer annotations; controlled prompt and repeat-run experiments; and operational validation. The core lesson: define the reference before you trust the score. Thank you.

*On screen: the proposed three-stage concept (adapted from paper Figure 3, labelled "Proposed concept — not implemented, clinically validated or commercially assessed"), the four applications, and the five priorities.*

---

## Prepared answers for questions (not part of the timed talk)

- **"Is Matrix 2 the ground truth?"** No. It is a three-reviewer research reference. Reviewers could see the Matrix 1 labels, the individual files were deleted, and it was not radiologist adjudication. The paper does not establish either reference as clinical truth.
- **"Why is Canine Thorax different?"** Its primary evaluations used a separate prediction batch for each reference. The +67.1-point figure comes from an exploratory rescoring of one Week 5 batch against both references.
- **"How did Gemini compare?"** Canine Thorax only, one run per model. Agreement with GPT-4.1 mini was 97.0% (Matrix 1) and 97.2% (Matrix 2); agreement is not accuracy. Gemini was more conservative: sensitivity was 15.2 points lower against Matrix 2. No per-condition difference was significant after Holm adjustment.
- **"Is temperature 0 deterministic?"** Not fully. Separate runs on identical text differed on 8–13 of 2,000 pairs.
- **"Does this analyse images?"** No. Report text only.
