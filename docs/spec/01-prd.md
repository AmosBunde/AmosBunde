# 01 Product requirements: the profile README as a terminal session

Issue: #13, "Redesign the profile README as a terminal session".

## Problem

The profile README of `AmosBunde/AmosBunde` opens with a serif banner that carries a name and one question. It says nothing about role, location or focus until the fifth paragraph, and its section headings look like those of any other README. The page also links one study to a private repository, so a visitor who follows that link gets a 404.

The owner wants the page to read as a shell session: a terminal-window header that answers "who is this" at a glance, and section headings written as commands. Everything the page already says must stay as it is.

## Users

| User | What they need from the page |
|---|---|
| Visitor on github.com (desktop, light or dark theme) | To learn in a few seconds who the owner is and what he works on, then to read the studies. |
| Visitor on a phone (GitHub mobile web or app, about 360 px wide) | The same, with no sideways scrolling and no content that exists only in a picture. |
| Visitor using a screen reader, or with images turned off | The full content of the header as text, and headings that make sense when read aloud. |
| Visitor who has asked the system for reduced motion | A static page. |
| The owner | A README he can still edit as plain Markdown, with no build step and no outside service. |

## Scope

1. Two new header images, `assets/terminal-dark.svg` and `assets/terminal-light.svg`, each drawn as a shell window. They show, in this order: `$ whoami` and its answer; a key and value block (role, location, focus, links) beside the dot motif from the present banner; `$ cat mission.txt` and its text; `$ ls ./studies/` and seven directory names; a final prompt with a cursor.
2. The README serves those images through `<picture>` with `prefers-color-scheme`, with alt text that carries all of the header's content.
3. The six section headings of the README become command-style headings, and one command-style heading is added above the opening paragraphs.
4. The hyperlink to `github.com/AmosBunde/Eval-Fleet_training-run-monitor` is removed. The text of that table row stays.
5. `assets/banner-dark.svg` and `assets/banner-light.svg` are deleted, because nothing uses them afterwards.
6. Acceptance tests in Python under `tests/acceptance/`, run by `ci/test-acceptance.sh`.

## Non-goals

- No change to any fact, number, sentence, table row, list item or link in the README body, other than the one link removal in Scope 4 and the heading text in Scope 3.
- No new claims, badges, counters, statistics cards or activity widgets.
- No image, font, script or style sheet loaded from outside this repository.
- No change to `analysis/held-out-distance/` or to its two figures.
- No change to the other files in the repository root (`netlify.toml`, `theme.toml`, `go.mod`, `preview.png`, the notebooks, `academic.Rproj`, `LICENSE.md`).
- No change to the `<summary>` labels inside the Background section.
- No build step, generator script or package manifest at the repository root.
- No text, name, layout or artwork taken from any other person's site.

## Assumptions

- A-1. The baseline is `README.md` at commit `21d3b47a75705e93dcdf5d3831fc3184ef2b1d7e` on `main`: 124 lines, 13,130 bytes, git blob `19290a18817dce61a3554023a29ff0ca2a5bba6c`. "Existing content" always means that file.
- A-2. The words in the header that are not in the baseline README come from the issue brief and are approved by it: "Head of Data and AI, Inkomoko", "Nairobi, Kenya", and "evaluation and measurement, with plans written before experiments". The three link lines are the baseline's Portfolio, LinkedIn and ORCID addresses without the scheme.
- A-3. The mission text restates the baseline: its first line is the question in the present banner's alt text, and its second sentence restates "placed every test item at its actual distance from the training data, and drew the curve" from the first paragraph.
- A-4. The seven names under `$ ls ./studies/` are short labels for the seven rows of the studies table, in table order. They are not repository names, so the header does not print the name of the private repository.
- A-5. The window title `amos@nairobi: ~` and the file names used in headings (`mission.txt`, `held-out-distance.md`, `open-questions.md` and so on) are presentation. They are not claims and no such files need to exist. `held-out-distance` is the name of the analysis folder the opening paragraphs describe.
- A-6. GitHub renders README Markdown with no author CSS and no JavaScript. It serves an SVG from the repository inside `<img>`, where scripts, links and outside resources do not load, and where a `<style>` element with CSS animation and media queries does apply. The same is assumed for `prefers-color-scheme` on `<source>` inside `<picture>`, which the baseline already uses.
- A-7. GitHub applies `max-width: 100%` to README images, so an image with `width="720"` and no `height` shrinks in proportion on a narrow screen.
- A-8. The new images get new file names instead of reusing the banner names, so that a cached copy of an old banner can never be shown under the new alt text.
- A-9. The header is animated (a short reveal and a cursor that blinks three times). The complete text is the resting state, so a renderer that ignores the animation shows everything.
- A-10. The acceptance tests pin the README body to the baseline. A later content edit to the README is a specification change: it updates the baseline fixture and Appendix D in the same pull request.
- A-11. Known consequence of Scope 3: GitHub generates each heading's anchor from its text, so the six rewritten headings (C-2 to C-7) get new anchors and the old ones no longer exist: `#the-studies`, `#predictions-i-got-wrong`, `#open-questions`, `#technical-skills`, `#background` and `#how-i-work`. A link from outside the README to one of them now opens the profile at the top of the page instead of at the section. The README itself links to none of them (Appendix E), no redirect is possible in a README, and none is provided.

## Acceptance criteria

Each criterion names how it is tested. "Automated" means a Python test under `tests/acceptance/` run by `ci/test-acceptance.sh`. Appendices A to D below are part of the criteria.

### README

- **AC-1. Header block.** The first element of `README.md` is a `<picture>`, either at the top level or as the only child of `<p align="center">`. It contains exactly one `<source>` with `media="(prefers-color-scheme: dark)"` and `srcset="assets/terminal-dark.svg"`, followed by exactly one `<img>` with `src="assets/terminal-light.svg"` and `width="720"` and no `height` attribute. *Test: automated; parse the HTML at the top of the file.*
- **AC-2. Header alt text.** The `alt` attribute of that `<img>` equals the text in Appendix B, character for character. *Test: automated; string equality.*
- **AC-3. Body kept line for line.** Take the baseline file (A-1), drop its lines 1 to 4, and apply the eight edits in Appendix C. The result equals, line for line and in order, the part of the new `README.md` that follows the header block, including the single newline at the end of the file. The test fixture `tests/acceptance/fixtures/readme-baseline.md` is a byte-for-byte copy of the baseline and its git blob hash equals the value in A-1. *Test: automated; hash the fixture, build the expected body, compare lists of lines.*
- **AC-4. Headings.** The Markdown heading lines of `README.md`, in order, are exactly the seven lines in Appendix C, table "Headings". There is no other heading line. *Test: automated; collect lines that start with `#` outside code fences.*
- **AC-5. Recorded facts.** Each of the 101 strings in Appendix D occurs in `README.md`. *Test: automated; substring search per string.*
- **AC-6. Links.** The set of link targets in `README.md` (Markdown links and `href` attributes) equals the 25 targets in Appendix E, no more and no fewer. *Test: automated; extract and compare sets.*
- **AC-7. Private repository.** The string `Eval-Fleet_training-run-monitor` occurs nowhere in `README.md`, `assets/terminal-dark.svg` or `assets/terminal-light.svg`. The table row that begins `| Real regression, or a broken measurement? |` is present and its first cell contains no link. *Test: automated.*
- **AC-8. Images.** `README.md` contains exactly two `<picture>` elements and no Markdown image syntax. Every `src` and `srcset` value is a relative path, contains no `:` and no leading `/`, and names a file that exists in the repository. Every `<img>` has a non-empty `alt`. *Test: automated.*
- **AC-9. HTML allowed in the README.** The only HTML tags in `README.md` are `p`, `picture`, `source`, `img`, `sub`, `a`, `details`, `summary` and `b`. No tag has a `style` attribute or an attribute whose name begins with `on`. *Test: automated; tokenise tags outside code spans.*
- **AC-10. Old banners removed.** `assets/banner-dark.svg` and `assets/banner-light.svg` do not exist, and `README.md` does not contain the string `banner-`. *Test: automated.*

### Header images

AC-11 to AC-17 apply to both `assets/terminal-dark.svg` and `assets/terminal-light.svg`.

- **AC-11. Well-formed and sized.** The file exists, parses as XML, has a root element `svg` in the namespace `http://www.w3.org/2000/svg` with `viewBox="0 0 720 528"`, and is at most 40,000 bytes. *Test: automated; `xml.etree.ElementTree` and file size.*
- **AC-12. Nothing executable or external.** The file contains no `script`, `foreignObject`, `image`, `iframe`, `a`, `use`, `animate`, `animateTransform`, `animateMotion` or `set` element; no attribute whose name begins with `on`; no `href` attribute in any namespace; no `url(` other than `url(#`; no `@import` and no `@font-face`; and no occurrence of `http` other than the one SVG namespace declaration. *Test: automated; walk the element tree and search the source text.*
- **AC-13. Text content.** The file contains exactly 18 `<text>` elements. Taking each in document order, joining its text and that of its `<tspan>` children, collapsing runs of white space and trimming, gives exactly the 18 lines of Appendix A. No glyph is drawn as a `path`: the file contains no `path` element other than at most one that draws the title bar. *Test: automated.*
- **AC-14. Legible type.** Font and colour are set with presentation attributes, not in the style sheet. Every `font-size` value in the file is a plain number of at least 14. Every `font-family` value ends with the generic family `monospace`. Every `x` on a `<text>` or `<tspan>` is between 24 and 696, and every `y` between 0 and 528. No `<text>` element and none of its ancestors has an `opacity`, `visibility` or `display` attribute. *Test: automated.*
- **AC-15. Colour.** Every `fill` and `stroke` value in the file is `none` or one of the nine colours of that theme's palette in `05-design-brief.md`, section "Palette". The effective fill of every `<text>` and `<tspan>` (its own `fill`, or the nearest ancestor's) is one of the four text roles: `text`, `prompt`, `key`, `muted`. Each of those four colours has a WCAG contrast ratio of at least 4.5 to 1 against both the `window` and the `bar` colour of the same theme. *Test: automated; resolve fills by walking ancestors and compute contrast from the palette constants.*
- **AC-16. Motion.** The file has one `<style>` element. It contains `@media (prefers-reduced-motion: reduce)` enclosing a rule for `*` that declares `animation: none !important`. Outside that block the `animation` shorthand is not used; only the longhand properties are. The word `infinite` does not occur. The largest `animation-delay`, plus the largest `animation-duration` multiplied by the largest `animation-iteration-count`, is at most 5 seconds. `@keyframes` blocks change `opacity` only. Outside `@keyframes`, no rule declares `opacity`, `visibility`, `display`, `fill`, `stroke`, `font-size` or `font-family`. *Test: automated; a small parser for the style sheet text.*
- **AC-17. Accessible name inside the image.** The root has `role="img"`. Its first child is `<title>` with the text `Terminal session: Amos Bunde`. The group that holds the dot motif has `aria-hidden="true"`. *Test: automated.*
- **AC-18. Theme parity.** The two files have the same sequence of element names and the same text content. They differ only in colour values. *Test: automated; compare the two trees with `fill` and `stroke` values masked.*

### Rendering on GitHub

- **AC-19. Light, dark and narrow.** On the GitHub page for the branch, the header shows the light image in the light theme and the dark image in the dark theme; in each, all 18 lines of Appendix A are visible, no line runs outside the window and no text overlaps the dot motif. At a viewport 360 px wide the header fits the column with no sideways scroll, and every table in the README scrolls inside its own box as before. *Test: manual; three screenshots (light desktop, dark desktop, 360 px) attached to the pull request.*
- **AC-20. Reduced motion and no motion.** With the operating system or the browser set to prefer reduced motion (`prefers-reduced-motion: reduce`), a fresh load of the branch page shows the complete header at once with a steady cursor. Without that setting, all motion has stopped five seconds after load and the picture is then identical to the reduced-motion one. *Test: manual; one screenshot with the setting on, and a note in the pull request confirming the five-second check. Method: use the reduced-motion setting of the operating system or of the browser itself, not DevTools media emulation, which does not reach an SVG shown inside `<img>`.*
- **AC-21. Headings render as headings.** On the same page each of the seven headings shows as a heading with the command in monospace, the dollar sign is visible, and no heading is rendered as mathematics. *Test: manual; visible in the screenshots for AC-19.*

## Appendix A: the 18 text lines of the header

In document order. A double space in the source may separate columns; after collapsing white space each line reads as below.

| # | Line |
|---|---|
| 1 | `amos@nairobi: ~` |
| 2 | `$ whoami` |
| 3 | `Amos Bunde` |
| 4 | `role Head of Data and AI, Inkomoko` |
| 5 | `location Nairobi, Kenya` |
| 6 | `focus evaluation and measurement, with plans` |
| 7 | `written before experiments` |
| 8 | `links iam-amos.io` |
| 9 | `linkedin.com/in/amos-bunde` |
| 10 | `orcid.org/0009-0003-3419-5715` |
| 11 | `$ cat mission.txt` |
| 12 | `How wrong is a test set that sits next to its training data?` |
| 13 | `Place every test item at its distance from the training data,` |
| 14 | `then draw the curve.` |
| 15 | `$ ls ./studies/` |
| 16 | `crop-maps/ novel-view-3d/ reward-gaming/ eval-monitor/` |
| 17 | `runtime-simulator/ regenerated-benchmark/ honest-abstention/` |
| 18 | `$` |

## Appendix B: alt text of the header image

One line, no line breaks, no double quotation marks:

```text
Terminal window. $ whoami: Amos Bunde. role: Head of Data and AI, Inkomoko. location: Nairobi, Kenya. focus: evaluation and measurement, with plans written before experiments. links: iam-amos.io, linkedin.com/in/amos-bunde, orcid.org/0009-0003-3419-5715. $ cat mission.txt: How wrong is a test set that sits next to its training data? Place every test item at its distance from the training data, then draw the curve. $ ls ./studies/: crop-maps, novel-view-3d, reward-gaming, eval-monitor, runtime-simulator, regenerated-benchmark, honest-abstention.
```

## Appendix C: the eight edits to the baseline body

Line numbers are those of the baseline file (A-1). Lines 1 to 4, the old banner `<picture>`, are replaced by the header block of AC-1. Every other line is unchanged.

Headings (seven lines in the new file, in this order):

| Edit | Baseline line | Baseline text | New text |
|---|---|---|---|
| C-1 | inserted before line 6 | (none) | ``## `$ cat held-out-distance.md` `` followed by one empty line |
| C-2 | 23 | `## The studies` | ``## `$ ls ./studies` `` |
| C-3 | 37 | `### Predictions I got wrong` | ``### `$ cat predictions-i-got-wrong.md` `` |
| C-4 | 46 | `## Open questions` | ``## `$ cat open-questions.md` `` |
| C-5 | 54 | `## Technical skills` | ``## `$ cat technical-skills.md` `` |
| C-6 | 67 | `## Background` | ``## `$ ls ./background` `` |
| C-7 | 119 | `## How I work` | ``## `$ cat how-i-work.md` `` |

Each new heading line is the hash marks, one space, and one code span; for example the line for C-2 is exactly ``## `$ ls ./studies` `` with nothing after the closing backtick.

Link removal:

| Edit | Baseline line | Change |
|---|---|---|
| C-8 | 32 | The first cell `[Real regression, or a broken measurement?](https://github.com/AmosBunde/Eval-Fleet_training-run-monitor)` becomes `Real regression, or a broken measurement?`. The rest of the line is unchanged. |

## Appendix D: recorded facts

Each line below is one string that must occur in `README.md` exactly as written (AC-5). The minus signs are U+2212, as in the baseline.

Numbers and measurements:

```text
0.29 to 0.21
3,286 fields
Busia County, Kenya
1.9 dB of PSNR
depth error rose only 3%
20% of episodes
all 11 regressions of 5 points or more
3 of 18 clean runs
17 of 18
about 20% error
gradient boosting rose to 50%
30% repeat error
Nine open image-text and audio-text models
72 items per task
two of six image tasks
4.5-point regression
8.5-point gain
GC-Accuracy
1.02 against 1.08
difference −0.059
95% interval −0.101 to −0.018
18 parameters of a fitted growth curve
Beyond 400 m
twelve years
3% against 56%
88% of episodes
only 20% of the time
only a tenth of the loss
615 health care workers
About 250,000 transactions a day
99.95% uptime
cut referral payouts by 60%
35 AfriXNLI task configurations
18 African languages
200 documents produced 1 distinct prompt
Issue #3930
proposed patch #3932
closed without merge
87% fewer parameters
33 ms to 0.5 ms
sensitivity held at 98.2%
Nov 2026
0.32 to 0.24
0.22 to 0.16
near 0.16
2.15 times
1.1 times
3.45 times
2.25 times
0.93 times
95% intervals from a cluster bootstrap
0009-0003-3419-5715
```

Named people, places, organisations, projects and courses:

```text
Head of Data and AI at Inkomoko in Nairobi
Afya Gemma
Aga Khan University Hospital
Kenyan Ministry of Health guidelines
Google GenAI Accelerator Award
Research and clinical data platform, Aga Khan University
Kenya and Pakistan
NIH-funded consortium
Commercial data platform, Copia Global
EleutherAI/lm-evaluation-harness
Agent-Arena
corpus-gate
anomaly-desk
grounding-conditional-eval
UdaciMed
MSc in Computing and Information Systems, Liverpool John Moores University
AI-Driven Workload and Energy Optimization for Exascale Scientific Computing
Udacity Nanodegree, Machine Learning Model Optimization
Udacity Nanodegree, Responsible AI
Stanford University, Agentic AI; BlueDot Impact, Technical AI Safety
HLRS Stuttgart: MPI, OpenMP and CUDA
non-separable-uq
ubuntu-rl
Your Eval Harness Is Optimizing a Number That Hides the Thing You Care About
Our Clinical RAG Evaluation Was Rewarding the Wrong Behaviour
Static vs Dynamic Quantization: What Actually Breaks, and When
```

Skills table, section labels and working rules:

```text
Evaluation engineering
Statistics for evals
Models, RL and agents
Retrieval
Performance
Data platforms
Infrastructure
Languages
Inspect AI, lm-evaluation-harness, Langfuse
PyTorch, Hugging Face Transformers, PPO, CLIP, SigLIP and CLAP
pgvector, Qdrant, FAISS, LanceDB, Elasticsearch
MPI, OpenMP, CUDA
Databricks, Delta Lake, Iceberg, PostgreSQL and PostGIS, ClickHouse, BigQuery, Redshift
Terraform, Kubernetes, k3s, Helm, Docker, GitHub Actions; AWS, Azure, Google Cloud; Prometheus, Grafana, OpenTelemetry
Python, SQL, Bash, C++, TypeScript
Production systems I have led
Open source
Writing
Learning log: what I studied and what I made with it
The plan, the splits and the metrics are written down before the full run.
Every number in a README comes from a committed result file.
Failed predictions and noisy measurements go in the report, with the reason if I know it.
One issue, one branch, one pull request.
```

## Appendix E: the 25 link targets

These are the baseline's 26 link targets less the private repository (AC-6).

```text
https://github.com/AmosBunde/crop-map-spatial-validation/blob/main/FOLLOW_UP_PLAN.md
https://iam-amos.io
https://www.linkedin.com/in/amos-bunde
https://orcid.org/0009-0003-3419-5715
https://github.com/AmosBunde/crop-map-spatial-validation
https://iam-amos.io/work/crop-map-spatial-validation/
https://github.com/AmosBunde/Novel-View_3D-reconstruction-evaluation
https://github.com/AmosBunde/Reward-Gaming_RL-safety-environments
https://github.com/AmosBunde/Tensor-Workload_runtime-simulator
https://github.com/AmosBunde/Procedural-Multimodal_benchmark-reliability-suite
https://github.com/AmosBunde/grounding-conditional-eval
https://iam-amos.io/projects/
https://github.com/EleutherAI/lm-evaluation-harness/issues/3930
https://github.com/EleutherAI/lm-evaluation-harness/pull/3932
https://github.com/AmosBunde/Agent-Arena
https://github.com/AmosBunde/corpus-gate
https://github.com/AmosBunde/anomaly-desk
https://www.linkedin.com/pulse/your-eval-harness-optimizing-number-hides-thing-you-care-amos-b--3ourf/
https://www.linkedin.com/pulse/our-clinical-rag-evaluation-rewarding-wrong-behaviour-amos-b--kkv7f/
https://www.linkedin.com/pulse/static-dynamic-quantization-what-actually-breaks-when-amos-b--w6qsf/
https://iam-amos.io/writing/
https://github.com/AmosBunde/UdaciMed
https://github.com/AmosBunde/non-separable-uq
https://github.com/AmosBunde/ubuntu-rl
analysis/held-out-distance/
```
