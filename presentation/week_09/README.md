# Week 9 Final Research Presentation

Seven slides for Vetology LLC and its Tech Advisors, built as a browser presentation (HTML, CSS and JavaScript). They cover the research paper *Structured Multi-Condition Classification of Veterinary Radiology Report Text with General-Purpose Large Language Models* (`paper/Research_Paper_Final_Candidate_v1.0.md`).

- **Target length:** 5 minutes. **Absolute maximum:** 6 minutes.
- **Scope:** report-text classification only. No radiographic images were analysed.

## Opening the presentation

Open `index.html` in a current browser (Chrome, Edge, Firefox or Safari), either by double-clicking it or by dragging it into the browser.

It works fully offline: there are no external fonts, libraries or network requests.

## Controls

| Key or control | Action |
|---|---|
| → / Space / PageDown, or the › button | Next slide |
| ← / PageUp, or the ‹ button | Previous slide |
| Home / End | First / last slide |
| Progress dots | Jump to a slide |
| F, or the "Full screen" button | Toggle full screen |
| N, or the "Notes" button | Toggle presenter notes (the spoken script for the current slide, with its time budget) |
| T | Start or restart the presentation timer. It also starts automatically on the first slide advance, turns amber at 5:00 and red at 6:00. |
| Esc | Close a paper-figure overlay |
| URL `#1` … `#7` | Open a specific slide |

## Folder structure

```
presentation/week_09/
├── index.html                          Presentation entry point (7 slides with presenter notes)
├── README.md                           This file
├── css/styles.css                      Styling (layout scaled from a 1600×900 stage; single column on narrow screens)
├── js/presentation.js                  Navigation, notes, timer, full screen, figure overlay, chart rendering
├── scripts/presentation_script.md      Spoken script, timings, pacing rules and prepared answers
├── documentation/evidence_map.md       Every numerical claim, its source and its verification status
└── assets/
    ├── figure_1_study_workflow.png               Unchanged copy of paper/figures/figure_1_study_workflow.png
    └── figure_3_proposed_vetology_service.png    Unchanged copy of paper/figures/figure_3_proposed_vetology_service.png
```

The two figures are byte-identical copies of the non-blinded originals; the originals in `paper/figures/` are not modified.

## Slides and timing

| # | Slide | Time |
|---|---|---:|
| 1 | Research question | 0:20 |
| 2 | Project evolution | 0:35 |
| 3 | Methodology | 0:50 |
| 4 | Results across three datasets (six confusion matrices) | 1:15 |
| 5 | Model failures | 0:50 |
| 6 | Manual coding vs Claude Code | 0:30 |
| 7 | Business relevance and next steps | 0:40 |
| | **Total** | **5:00** |

The spoken script is 614 words: about 4:06 at 150 words per minute and 4:43 at a slow 130 words per minute.

## Evidence

All figures come from the manuscript and the Week 8 evidence registers in `Vetology_Research_Knowledge_Base/04_Evidence_and_Artifacts/`. See `documentation/evidence_map.md` for each claim's source and verification status. That file also lists its limitations: the original evaluation workbooks are not in the repository.
