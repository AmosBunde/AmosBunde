# 03 Technical requirements

Amended for issue #15 on 2026-12-23. Interface numbers changed: the command bar is new as Interface 2, and the header image and the button image are Interfaces 4 and 5. Decisions D-1 to D-13 are in `01-prd.md`.

## Platform constraints

| # | Constraint | Consequence |
|---|---|---|
| P-1 | GitHub renders README Markdown with its own style sheet. Author CSS and JavaScript are not available, and `style` attributes are stripped. | All styling of the page body is done with Markdown structure: headings, code spans, tables, lists, `<details>`. |
| P-2 | GitHub sanitises README HTML against an allow list. | The README uses only `p`, `picture`, `source`, `img`, `sub`, `a`, `details`, `summary`, `b`, `code` (AC-9). The one layout attribute used is `align="center"` on `<p>`. |
| P-3 | An SVG shown through `<img>` runs no script, follows no link and loads no outside resource, including fonts. | The images are self-contained: system font stack only, no `href`, no `url()` to outside, no `<image>` (AC-12, AC-24). A button is made clickable by an `<a>` in the README around its `<picture>`, never by anything inside the SVG. |
| P-4 | A `<style>` element inside such an SVG does apply, with `@keyframes` and media queries. | Motion is CSS only and is switched off under `prefers-reduced-motion: reduce` (AC-16). |
| P-5 | GitHub treats text between dollar signs as mathematics in ordinary Markdown text. | Every command heading is a code span, where that syntax does not apply (AC-21). |
| P-6 | README images get `max-width: 100%`. | Every image has a `width` attribute and no `height`, so it scales down on narrow screens (AC-1, AC-23). |
| P-7 | The repository is public and the README is shown on the owner's profile page. | Nothing in the files may point to a private repository (AC-7). |
| P-8 | A README cannot select an image by screen width; only `prefers-color-scheme` is relied on in `<source media>` (assumption A-15). | One header serves every width. It is drawn for a phone and shown at its natural size on a desktop (decision D-4). |
| P-9 | A link to an anchor inside a closed `<details>` does not open it in every browser (assumption A-13). | Headings stay outside `<details>`; the button `[ studies ]` targets a heading. |
| P-10 | Markdown is not processed inside the line of an HTML tag such as `<summary>`. | A summary is written in HTML: `<b>` for a bold label, `<code>` for `REPORT.md`. Markdown resumes after the empty line that follows `</summary>`. |
| P-11 | An image cannot contain a control, so motion that runs by itself cannot be paused by the reader. | All motion ends within 5 seconds (decision D-1, AC-16). |

## Deliverables

Delivered by #13 (pull request #14): the first header images, the command headings, the removal of one link and of the two banners, the acceptance tests, and the `[init]` commit `5742c30` that the owner accepted as part of that pull request on 2026-12-23. The record is in `06-implementation-plan.md`.

For #15, on the branch `15-profile-upgrade`:

| Path | Action | Commit prefix |
|---|---|---|
| `docs/spec/*.md` | amend | `[spec]` |
| `tests/acceptance/test_readme.py`, `test_header_svg.py`, `_spec.py`, `_support.py` | amend to the criteria of `01-prd.md`; the line-pin test and its constants are removed | `[test]` |
| `tests/acceptance/test_command_bar.py` | create, or hold the same tests in an existing module | `[test]` |
| `tests/acceptance/fixtures/readme-baseline.md` and the folder `fixtures/` | delete | `[test]` |
| `assets/header-dark.svg`, `assets/header-light.svg` | create | `[impl]` |
| `assets/cmd-studies-dark.svg`, `assets/cmd-studies-light.svg`, `assets/cmd-writing-dark.svg`, `assets/cmd-writing-light.svg`, `assets/cmd-contact-dark.svg`, `assets/cmd-contact-light.svg`, `assets/cmd-cv-dark.svg`, `assets/cmd-cv-light.svg` | create | `[impl]` |
| `assets/terminal-dark.svg`, `assets/terminal-light.svg` | delete | `[impl]` |
| `README.md` | edit: header block, command bar, first-screen block, `<details>` around six sections | `[impl]` |

No other path changes. Nothing is added or changed under `.github/` or `ci/`. No workflow is scheduled. No `pyproject.toml` is added at the repository root: `ci/test-acceptance.sh` then runs `uv run --with pytest pytest -q tests/acceptance`, and `ci/test.sh` reports that there is nothing to test.

## Interface 1: the README header block

The file begins with this block, followed by one empty line. The `alt` value is Appendix B of the PRD, written here as `ALT`.

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img src="assets/header-light.svg" alt="ALT" width="400">
  </picture>
</p>
```

Requirements:

- The alt text contains no double quotation mark, `<`, `>` or `&`, so it needs no escaping.
- The header `<picture>` is not wrapped in `<a>`.

## Interface 2: the command bar block

Directly after Interface 1 and its empty line comes this block, followed by one empty line. Each `<a>` is on one line.

```html
<p align="center">
  <a href="#-ls-studies"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cmd-studies-dark.svg"><img src="assets/cmd-studies-light.svg" alt="studies" width="108"></picture></a>
  <a href="https://iam-amos.io/writing/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cmd-writing-dark.svg"><img src="assets/cmd-writing-light.svg" alt="writing" width="108"></picture></a>
  <a href="https://iam-amos.io/contact/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cmd-contact-dark.svg"><img src="assets/cmd-contact-light.svg" alt="contact" width="108"></picture></a>
  <a href="https://iam-amos.io/experience/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cmd-cv-dark.svg"><img src="assets/cmd-cv-light.svg" alt="cv" width="108"></picture></a>
</p>
```

Requirements:

- The line break and indentation between two `<a>` elements render as one space, which is the gap between buttons. No other separator is written.
- No `target`, `rel`, `title` or other attribute on `<a>`; GitHub adds its own `rel`.
- The targets were checked on 2026-12-23 (assumptions A-12 and A-18 of the PRD). A target is changed only through Appendix E and Appendix F of the PRD.

## Interface 3: README body

The body follows Interface 2. Encoding is UTF-8, line endings are LF, the file ends with exactly one newline, and the U+2212 minus signs of the text are kept. "Unchanged" below means the lines as they are in `README.md` at commit `29e5843`, byte for byte.

Order of the body:

1. The introduction line (PRD Appendix G), unchanged, then one empty line.
2. The heading `` ## `$ ls ./studies | head -3` ``, one empty line, the three list items of PRD Appendix G on three consecutive lines, one empty line.
3. Seven sections. Each is its heading line, one empty line, then one or more `<details>` elements each followed by one empty line. The file ends after the last `</details>` and its newline.

Each `<details>` element added by #15 has this shape, where SUMMARY is the inner HTML given in PRD Appendix H:

```html
<details>
<summary>SUMMARY</summary>

(content as Markdown, starting and ending with a non-empty line)

</details>
```

Content of each section:

| Heading | `<details>` content, in order |
|---|---|
| `` ## `$ cat held-out-distance.md` `` | The paragraph "Deployment asks for something further away. I went back to the per-item results of three of my studies, placed every test item at its actual distance from the training data, and drew the curve."; the distance-figure `<picture>` of four lines, unchanged; its `<sub>` caption line, unchanged; the three paragraphs that begin `**Every predictor fitted directly`, `**The test.**` and `**What it means, and does not.**`, unchanged. One empty line between each of these. |
| `` ## `$ ls ./studies` `` | The studies table, unchanged: header line, separator line and seven rows. |
| `` ### `$ cat predictions-i-got-wrong.md` `` | The four list items, unchanged. |
| `` ## `$ cat open-questions.md` `` | The five list items, unchanged. |
| `` ## `$ cat technical-skills.md` `` | The skills table, unchanged: header line, separator line and eight rows. |
| `` ## `$ ls ./background` `` | The four existing `<details>` elements, unchanged in every byte, each followed by one empty line. They are not wrapped in another `<details>`. |
| `` ## `$ cat how-i-work.md` `` | The four list items, unchanged. |

What moves and what is split, relative to commit `29e5843`:

- The opening paragraph is split after its first sentence. The first sentence becomes the summary of section 1; the rest opens the content. The single space between the two sentences is dropped.
- The studies lead-in and the predictions lead-in each become the summary of their section and no longer stand as paragraphs. In the studies summary the Markdown code span `` `REPORT.md` `` is written `<code>REPORT.md</code>`.
- The introduction line moves from the end of the first section to the top of the body.
- The first three table rows are repeated, in part, as the list of step 2. The table keeps all seven rows.
- No other line of text changes.

## Interface 4: the header SVG files

Both files follow the same structure; only colour values differ (AC-18). Units are those of the view box.

Document:

- Root: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 536" role="img">`. No `width` or `height` on the root, no `xmlns:xlink`, no XML processing instruction other than an optional XML declaration, no doctype, no comments that mention tooling.
- Children of the root, in this order: `<title>`, `<style>`, then the drawing.
- `<title>` text: `Terminal session: Amos Bunde`.

Drawing elements allowed: `g`, `rect`, `circle`, `line`, `text`, `tspan`, and at most one `path` (the title bar with rounded top corners). Not allowed: everything listed in AC-12, and `filter`, `mask`, `clipPath`, `pattern`, `linearGradient`, `radialGradient`, `symbol`, `defs`.

Text:

- Exactly 22 `<text>` elements, one per rendered line, in the order of the PRD's Appendix A.
- `font-family` is set once, on a `<g>` that encloses all text: `ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace`.
- `font-size="14"` on that group and nowhere else. `font-weight="700"` on line 3 only.
- Where a line has columns (lines 4, 5, 6, 8 and 18 to 20), each column is a `<tspan>` with its own `x`, with one space between the two `<tspan>` elements in the source.
- Colour and font are presentation attributes on elements (`fill`, `stroke`, `font-family`, `font-size`, `font-weight`, `text-anchor`). The style sheet holds motion only (AC-14, AC-16).
- Positions and colours are in `05-design-brief.md`, "Layout" and "Colour by line".

Dot motif:

- One `<g aria-hidden="true">` holding the 150 circles of `assets/terminal-dark.svg` at commit `29e5843`: the same `cx`, `cy` and `r` values.
- The group carries `transform="translate(350 64) scale(0.26) translate(-1020.25 -129.45)"`, which places the cluster in a square of about 56 units centred at (350, 64), in the top right corner of the window body.
- The 129 circles with `r="3.2"` take the palette colour `dot`; the 21 circles with `r="4.2"` take `patch`.

### The typing grid

Typed characters and carets sit on a grid whose pitch is 8.4 units, which is 0.6 of the font size. Column c of the grid starts at x = 16 + 8.4 × c. The prompt `$` is in column 0, column 1 is the space after it, and position j of a command is in column 2 + j.

A command line is written like this (line 11, shortened here to its first five positions; colours are those of the dark theme):

```xml
<text x="16" y="263"><tspan class="ps at-1000" fill="#3FB950">$</tspan> <tspan class="key at-1400" x="32.8">c</tspan><tspan class="key at-1470" x="41.2">a</tspan><tspan class="key at-1540" x="49.6">t</tspan> <tspan class="key at-1780" x="66.4">m</tspan></text>
<rect class="caret at-1000 for-400" x="32.8" y="250" width="8" height="16" fill="#E6EDF3" opacity="0"/>
<rect class="caret at-1400 for-70" x="41.2" y="250" width="8" height="16" fill="#E6EDF3" opacity="0"/>
```

Rules:

- Every character of a command other than a space is alone in a `<tspan class="key at-N">` with its own `x`. A space in the command is one literal space character between two `<tspan>` elements; it has no element of its own.
- The `$` of line 2 is `<tspan fill="...">$</tspan>` with no class. The `$` of lines 11 and 17 has `class="ps at-N"` with the delay of the output group before it.
- The carets of a command follow its `<text>` in the document, in position order.
- Each caret is `<rect class="caret at-N for-M">` with `width="8"`, `height="16"`, `y` equal to the line's `y` minus 13, the `text` colour as `fill`, and `opacity="0"`.

### The schedule

All times are in milliseconds from the start of the animation. The typing step is 70. The first character after a space comes 100 later than the step alone would give. The output of a command appears 250 after its last character. The first command starts at 400, and each later command starts 400 after the output before it.

| Event | Time |
|---|---|
| Window, title, first prompt, first caret | 0 |
| `whoami` typed | 400 to 750 |
| Output group 1: lines 3 to 10 and the motif; prompt of line 11 | 1000 |
| `cat mission.txt` typed | 1400 to 2480 |
| Output group 2: lines 12 to 16; prompt of line 17 | 2730 |
| `ls ./studies/` typed | 3130 to 4070 |
| Output group 3: lines 18 to 22 and the cursor | 4320 |
| Cursor off | 4620 |
| Cursor on again; end of all motion | 4920 |

Keys. "Delay" is N in the element's `at-N` class.

| Command | Position | Character | x | Delay |
|---|---|---|---|---|
| 1 | 0 | `w` | 32.8 | 400 |
| 1 | 1 | `h` | 41.2 | 470 |
| 1 | 2 | `o` | 49.6 | 540 |
| 1 | 3 | `a` | 58.0 | 610 |
| 1 | 4 | `m` | 66.4 | 680 |
| 1 | 5 | `i` | 74.8 | 750 |
| 2 | 0 | `c` | 32.8 | 1400 |
| 2 | 1 | `a` | 41.2 | 1470 |
| 2 | 2 | `t` | 49.6 | 1540 |
| 2 | 3 | (space) | 58.0 | no element |
| 2 | 4 | `m` | 66.4 | 1780 |
| 2 | 5 | `i` | 74.8 | 1850 |
| 2 | 6 | `s` | 83.2 | 1920 |
| 2 | 7 | `s` | 91.6 | 1990 |
| 2 | 8 | `i` | 100.0 | 2060 |
| 2 | 9 | `o` | 108.4 | 2130 |
| 2 | 10 | `n` | 116.8 | 2200 |
| 2 | 11 | `.` | 125.2 | 2270 |
| 2 | 12 | `t` | 133.6 | 2340 |
| 2 | 13 | `x` | 142.0 | 2410 |
| 2 | 14 | `t` | 150.4 | 2480 |
| 3 | 0 | `l` | 32.8 | 3130 |
| 3 | 1 | `s` | 41.2 | 3200 |
| 3 | 2 | (space) | 49.6 | no element |
| 3 | 3 | `.` | 58.0 | 3440 |
| 3 | 4 | `/` | 66.4 | 3510 |
| 3 | 5 | `s` | 74.8 | 3580 |
| 3 | 6 | `t` | 83.2 | 3650 |
| 3 | 7 | `u` | 91.6 | 3720 |
| 3 | 8 | `d` | 100.0 | 3790 |
| 3 | 9 | `i` | 108.4 | 3860 |
| 3 | 10 | `e` | 116.8 | 3930 |
| 3 | 11 | `s` | 125.2 | 4000 |
| 3 | 12 | `/` | 133.6 | 4070 |

Carets. A caret is visible from its delay for its duration. "Duration" is M in the element's `for-M` class.

| Command | Position | x | y | Delay | Duration |
|---|---|---|---|---|---|
| 1 | 0 | 32.8 | 43 | 0 | 400 |
| 1 | 1 | 41.2 | 43 | 400 | 70 |
| 1 | 2 | 49.6 | 43 | 470 | 70 |
| 1 | 3 | 58.0 | 43 | 540 | 70 |
| 1 | 4 | 66.4 | 43 | 610 | 70 |
| 1 | 5 | 74.8 | 43 | 680 | 70 |
| 1 | 6 | 83.2 | 43 | 750 | 250 |
| 2 | 0 | 32.8 | 250 | 1000 | 400 |
| 2 | 1 | 41.2 | 250 | 1400 | 70 |
| 2 | 2 | 49.6 | 250 | 1470 | 70 |
| 2 | 3 | 58.0 | 250 | 1540 | 70 |
| 2 | 4 | 66.4 | 250 | 1610 | 170 |
| 2 | 5 | 74.8 | 250 | 1780 | 70 |
| 2 | 6 | 83.2 | 250 | 1850 | 70 |
| 2 | 7 | 91.6 | 250 | 1920 | 70 |
| 2 | 8 | 100.0 | 250 | 1990 | 70 |
| 2 | 9 | 108.4 | 250 | 2060 | 70 |
| 2 | 10 | 116.8 | 250 | 2130 | 70 |
| 2 | 11 | 125.2 | 250 | 2200 | 70 |
| 2 | 12 | 133.6 | 250 | 2270 | 70 |
| 2 | 13 | 142.0 | 250 | 2340 | 70 |
| 2 | 14 | 150.4 | 250 | 2410 | 70 |
| 2 | 15 | 158.8 | 250 | 2480 | 250 |
| 3 | 0 | 32.8 | 385 | 2730 | 400 |
| 3 | 1 | 41.2 | 385 | 3130 | 70 |
| 3 | 2 | 49.6 | 385 | 3200 | 70 |
| 3 | 3 | 58.0 | 385 | 3270 | 170 |
| 3 | 4 | 66.4 | 385 | 3440 | 70 |
| 3 | 5 | 74.8 | 385 | 3510 | 70 |
| 3 | 6 | 83.2 | 385 | 3580 | 70 |
| 3 | 7 | 91.6 | 385 | 3650 | 70 |
| 3 | 8 | 100.0 | 385 | 3720 | 70 |
| 3 | 9 | 108.4 | 385 | 3790 | 70 |
| 3 | 10 | 116.8 | 385 | 3860 | 70 |
| 3 | 11 | 125.2 | 385 | 3930 | 70 |
| 3 | 12 | 133.6 | 385 | 4000 | 70 |
| 3 | 13 | 142.0 | 385 | 4070 | 250 |

The carets tile the time from 0 to 4320 with no gap and no overlap, so exactly one caret is visible at any moment before the last output, and none after it.

### Groups

| Element | Class | Content |
|---|---|---|
| `<g>` | `out at-1000` | line 3, the motif group, lines 4 to 10 |
| `<g>` | `out at-2730` | lines 12 to 16 |
| `<g>` | `out at-4320` | lines 18 to 22 and the cursor |
| `<rect>` | `cursor at-4320 for-600` | the cursor after the last prompt: `x="32.8"`, `y="499"`, `width="8"`, `height="16"`, `fill` in the `text` colour, no `opacity` attribute |

Lines 1, 2, 11 and 17, the window frame, the title bar and the carets are outside the three groups. Document order of the drawing: frame, bar, separator, window dots, then inside the font group: line 1; line 2 and its 7 carets; group 1; line 11 and its 16 carets; group 2; line 17 and its 14 carets; group 3.

### Style sheet

This is the only CSS in the file. The 38 `.at-N` rules and the 5 `.for-M` rules are one line each, in ascending order.

```css
.key, .ps {
  animation-name: ink;
  animation-duration: 0.05s;
  animation-timing-function: linear;
  animation-fill-mode: backwards;
  animation-iteration-count: 1;
}
.out {
  animation-name: appear;
  animation-duration: 0.05s;
  animation-timing-function: linear;
  animation-fill-mode: backwards;
  animation-iteration-count: 1;
}
.caret {
  animation-name: hold;
  animation-timing-function: linear;
  animation-fill-mode: none;
  animation-iteration-count: 1;
}
.cursor {
  animation-name: blink;
  animation-timing-function: steps(1, end);
  animation-fill-mode: none;
  animation-iteration-count: 1;
}
.at-0 { animation-delay: 0s; }
.at-400 { animation-delay: 0.4s; }
.at-470 { animation-delay: 0.47s; }
.at-540 { animation-delay: 0.54s; }
.at-610 { animation-delay: 0.61s; }
.at-680 { animation-delay: 0.68s; }
.at-750 { animation-delay: 0.75s; }
.at-1000 { animation-delay: 1s; }
.at-1400 { animation-delay: 1.4s; }
.at-1470 { animation-delay: 1.47s; }
.at-1540 { animation-delay: 1.54s; }
.at-1610 { animation-delay: 1.61s; }
.at-1780 { animation-delay: 1.78s; }
.at-1850 { animation-delay: 1.85s; }
.at-1920 { animation-delay: 1.92s; }
.at-1990 { animation-delay: 1.99s; }
.at-2060 { animation-delay: 2.06s; }
.at-2130 { animation-delay: 2.13s; }
.at-2200 { animation-delay: 2.2s; }
.at-2270 { animation-delay: 2.27s; }
.at-2340 { animation-delay: 2.34s; }
.at-2410 { animation-delay: 2.41s; }
.at-2480 { animation-delay: 2.48s; }
.at-2730 { animation-delay: 2.73s; }
.at-3130 { animation-delay: 3.13s; }
.at-3200 { animation-delay: 3.2s; }
.at-3270 { animation-delay: 3.27s; }
.at-3440 { animation-delay: 3.44s; }
.at-3510 { animation-delay: 3.51s; }
.at-3580 { animation-delay: 3.58s; }
.at-3650 { animation-delay: 3.65s; }
.at-3720 { animation-delay: 3.72s; }
.at-3790 { animation-delay: 3.79s; }
.at-3860 { animation-delay: 3.86s; }
.at-3930 { animation-delay: 3.93s; }
.at-4000 { animation-delay: 4s; }
.at-4070 { animation-delay: 4.07s; }
.at-4320 { animation-delay: 4.32s; }
.for-70 { animation-duration: 0.07s; }
.for-170 { animation-duration: 0.17s; }
.for-250 { animation-duration: 0.25s; }
.for-400 { animation-duration: 0.4s; }
.for-600 { animation-duration: 0.6s; }
@keyframes ink { from { fill-opacity: 0; } to { fill-opacity: 1; } }
@keyframes appear { from { opacity: 0; } to { opacity: 1; } }
@keyframes hold { from { opacity: 1; } to { opacity: 1; } }
@keyframes blink { 0% { opacity: 1; } 50% { opacity: 0; } 100% { opacity: 1; } }
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; }
}
```

How it works:

- A key or a prompt is filled as normal at rest. The `backwards` fill mode holds it at `fill-opacity: 0` until its delay, then `ink` shows it within 50 ms.
- An output group is at full opacity at rest and is held at `opacity: 0` until its delay in the same way.
- A caret is hidden at rest by its `opacity="0"` attribute. `hold` overrides that with `opacity: 1` from its delay for its duration, and with fill mode `none` it is hidden again afterwards.
- The cursor is inside output group 3, so it is hidden with the group until 4320. `blink` then turns it off for the second half of 600 ms.
- With the style sheet absent, or under reduced motion, every element is in its resting state: all text visible, all carets hidden, the cursor visible.

Timing bound checked by AC-16: the largest delay is 4.32 s and the largest duration is 0.6 s, which together make 4.92 s.

## Interface 5: the button SVG files

Eight files, `assets/cmd-NAME-dark.svg` and `assets/cmd-NAME-light.svg` for NAME in `studies`, `writing`, `contact`, `cv`. All eight have the same structure. The dark `studies` button in full:

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 32" role="img">
  <title>studies</title>
  <rect x="0.5" y="0.5" width="107" height="31" rx="6" fill="#161B22" stroke="#30363D" stroke-width="1"/>
  <text x="54" y="21" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace" font-size="14"><tspan fill="#9198A1">[</tspan> <tspan fill="#79C0FF">studies</tspan> <tspan fill="#9198A1">]</tspan></text>
</svg>
```

Requirements:

- The other files differ only in the `<title>` text, the word in the middle `<tspan>` and, for the light theme, the four colour values: `window`, `border`, `muted` and `key` of the light palette.
- No `<style>`, no `class`, no animation, no `path`. Every prohibition of AC-12 applies.
- At most 2,000 bytes each. The file above is 488 bytes.
- The widest label, `[ studies ]`, is 11 characters, at most 95.5 units at the widest character advance (assumption A-17), which leaves 6 units on each side inside the 108-unit button.

## Dependencies

| Dependency | Use | Version |
|---|---|---|
| Python | acceptance tests | 3.12, as set in `.github/workflows/checks.yml` |
| pytest | test runner | supplied by `uv run --with pytest`; no pin, no lock file |
| Python standard library | `xml.etree.ElementTree`, `html.parser`, `re`, `pathlib` | n/a |
| uv | runs the tests | provided by the workflow step `astral-sh/setup-uv@v6` |
| `iam-amos.io` | target of three buttons and of links the README already had | the pages of assumption A-18; not fetched by any test |

No runtime dependency exists: the delivered product is eleven static files. The tests use no network and no third-party parser.

## Test requirements

- Tests live in `tests/acceptance/` and are named `test_*.py`. Each test function names the criterion it covers in its name or docstring, for example `test_ac25_first_screen_block`.
- Tests read files relative to the repository root, found from the test file's own path, so they pass from any working directory.
- Tests do not call `git`, do not read `origin/main` and do not use the network. From #15 they read no fixture.
- AC-1, AC-2, AC-4 to AC-18 and AC-22 to AC-26 each have at least one automated test. AC-3 is covered by the tests of AC-5 and AC-6 and by a check that `tests/acceptance/fixtures/` does not exist. AC-11 to AC-17 and AC-22 are parametrised over both header files, and AC-24 over the eight button files.
- Constants are copied from the PRD's appendices and from the palette of the design brief into the test modules. The schedule tables of this document are a reference for the implementation; the tests check the rules of AC-22, not the individual times.
- Before implementation the amended tests fail for the right reason (missing files, old header block, content outside `<details>`), not on import or collection.
- AC-19, AC-20, AC-21 and AC-27 are manual and are recorded in the pull request for #15. The evidence for #13 is in comment 7994321556 on pull request #14.
- Limits of the automated tests. They do not check where each output line sits inside the bounds of 16 to 384 horizontally and 0 to 536 vertically, or whether any text overlaps the dot motif. They do not check which colour role a given output line has, only that every text fill is one of the four text roles. They do not check that a browser plays the animation as scheduled, that a target page loads, or that an anchor resolves. Those are covered by AC-19, AC-20 and AC-27.

## Performance requirements

- Each header SVG is at most 40,000 bytes (AC-11). The header of #13 is 12,823 bytes; the new one adds 32 key elements, 37 carets and about 60 style rules to the same 150 circles, for about 20,000 bytes.
- Each button SVG is at most 2,000 bytes (AC-24). A page view loads one header, four buttons and, once its section is opened or as the browser chooses, one distance figure.
- The page makes no request to any host other than GitHub's own for the README and its images (AC-8).
- Motion uses `opacity` and `fill-opacity` only, with no layout work, and ends within 5 seconds.
- The first-screen block is at most 1,300 characters of Markdown (AC-25); as specified it is 1,037.
- The acceptance suite completes in under 10 seconds on the workflow runner, excluding the time uv takes to fetch pytest.

## Security and privacy requirements

- No script, event handler, embedded document or outside reference in any SVG (AC-12, AC-24).
- No tracking pixel, counter, badge service, analytics or third-party image service in the README (AC-8, AC-9).
- No link or text that identifies the private repository (AC-7).
- No secret, token or personal datum beyond what the README already publishes. The buttons add three link targets, all on the owner's own site or inside this README (AC-6).
- No workflow is added, scheduled or given new permissions.
- The files contain no mention of how they were produced: no generator comment, editor metadata or tool signature in the SVG source.

## Accessibility requirements

Target: WCAG 2.2 level AA for the parts the owner controls.

| Success criterion | How it is met |
|---|---|
| 1.1.1 Non-text content | Alt text carries the whole header (AC-2). Each button's alt text is its word (AC-23). The dot motif is decorative and hidden from assistive technology (AC-17). |
| 1.3.1 Info and relationships | Sections remain real Markdown headings (AC-4). Collapsed content uses the native `<details>` control (AC-26). |
| 1.4.3 Contrast (minimum) | Every text colour is at least 4.5 to 1 against the window and bar colours (AC-15). Button text uses the `key` and `muted` colours on `window` (AC-24). |
| 1.4.5 Images of text | The header and the buttons are images of text by design. The header's content is in its alt text and its facts are repeated as real text directly below it; each button's word is its alt text. |
| 1.4.10 Reflow | The header scales to the column and the buttons wrap; no sideways scroll at 360 px (AC-19). |
| 2.1.1 Keyboard | Buttons are links and sections are `<details>` controls; both work from the keyboard (AC-27). |
| 2.2.2 Pause, stop, hide | All motion ends within 5 seconds (AC-16, decision D-1). |
| 2.3.1 Three flashes | No element flashes more than once: each caret is shown once, and the cursor goes off once for 0.3 seconds. Each covers 8 by 16 units. |
| 2.3.3 Animation from interactions (AAA, adopted) | Motion is removed under `prefers-reduced-motion: reduce` (AC-16, AC-20). |
| 2.4.4 Link purpose | Each button's accessible name is the word that names its target. |
| 2.4.6 Headings and labels | Each heading keeps the words that name its section (AC-4); each summary is a sentence or a plain section name (AC-26). |
| 2.5.3 Label in name | The accessible name of each button is the word drawn on it; the brackets are punctuation. |
| 2.5.8 Target size (minimum) | Each button is 108 by 32 px, above the 24 px minimum. |

## Content and style rules

- British spelling in any new wording, matching the README.
- No hype and no new claim. Issue #15 adds no sentence to the README. Its only new strings are the heading `$ ls ./studies | head -3`, the four button words, and the two summaries `Technical skills` and `How I work`, which with `Open questions` are section names from the first baseline.
- Commit subjects are imperative sentences with the node prefix. No trailer and no footer on commits or on the pull request.
