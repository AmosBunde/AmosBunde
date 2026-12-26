# 03 Technical requirements

Rewritten on 2026-12-23 for issue #15 as redirected by the owner (PRD decision D-20). It replaces the technical requirements of commit `d79fac6`. The typing mechanism, the safe-SVG rules and the palette are carried over; the content, the files, the link bar and the tests are new.

## Platform constraints

| # | Constraint | Consequence |
|---|---|---|
| P-1 | GitHub renders README Markdown with its own style sheet. Author CSS and JavaScript are not available, and `style` attributes are stripped. | All styling of the page body is Markdown structure: headings, code spans, a table, lists, `<details>`. |
| P-2 | GitHub sanitises README HTML against an allow list. | The README uses only `p`, `picture`, `source`, `img`, `a`, `details`, `summary` and `b` (AC-42). The one layout attribute is `align="center"` on `<p>`. |
| P-3 | An SVG shown through `<img>` runs no script, follows no link and loads no outside resource, including fonts. | The images are self-contained: system font stack only, no `href`, no outside `url()`, no `<image>` (AC-46, AC-44). A button is made clickable by an `<a>` in the README around its `<picture>`. |
| P-4 | A `<style>` element inside such an SVG does apply, with `@keyframes` and media queries. | Motion is CSS only and is switched off under `prefers-reduced-motion: reduce` (AC-50). |
| P-5 | GitHub treats text between dollar signs as mathematics in ordinary Markdown text. | Every command heading is a code span, where that syntax does not apply (AC-33, AC-54). |
| P-6 | README images get `max-width: 100%`. | Every image has a `width` attribute and no `height`, so it scales down on a narrow screen (AC-30, AC-32). |
| P-7 | The repository is public and its README is the owner's profile page. | Nothing in the files names a private repository (AC-37), a telephone number or an email address (AC-38). |
| P-8 | A README cannot select an image by screen width. | One header serves every width. It is drawn for a phone and shown at its natural size on a desktop (decision D-29). |
| P-9 | An image cannot contain a control, so motion that runs by itself cannot be paused by the reader. | All motion ends within 5 seconds (decision D-28, AC-50). |
| P-10 | Markdown is not processed on the line of an HTML tag such as `<summary>`. | A summary label is written with `<b>`. Markdown resumes after the empty line that follows `</summary>`. |

## Deliverables

On the branch `15-profile-upgrade`:

| Path | Action | Commit prefix |
|---|---|---|
| `docs/spec/*.md` | rewrite | `[spec]` |
| `tests/acceptance/test_readme.py`, `tests/acceptance/test_header_svg.py`, `tests/acceptance/_spec.py`, `tests/acceptance/_support.py` | rewrite to AC-30 to AC-53 (AC-39 is withdrawn and has no test); every test and constant of AC-1 to AC-18 is removed | `[test]` |
| `tests/acceptance/test_buttons_svg.py` | create (delivered under this name in `7de2ac4`) | `[test]` |
| `tests/acceptance/fixtures/readme-baseline.md` and the folder `fixtures/` | delete | `[test]` |
| `assets/header-dark.svg`, `assets/header-light.svg` | create | `[impl]` |
| `assets/btn-resume-dark.svg`, `assets/btn-resume-light.svg`, `assets/btn-site-dark.svg`, `assets/btn-site-light.svg`, `assets/btn-linkedin-dark.svg`, `assets/btn-linkedin-light.svg`, `assets/btn-orcid-dark.svg`, `assets/btn-orcid-light.svg` | create | `[impl]` |
| `assets/terminal-dark.svg`, `assets/terminal-light.svg` | delete | `[impl]` |
| `README.md` | replace with the text of PRD Appendix G | `[impl]` |

No other path changes. Nothing is added or changed under `.github/` or `ci/`. No workflow is scheduled. No `pyproject.toml` is added at the repository root: `ci/test-acceptance.sh` then runs `uv run --with pytest pytest -q tests/acceptance`, and `ci/test.sh` reports that there is nothing to test. The folder `analysis/held-out-distance/` is not touched.

On the branch `outcome-safety-fix`, for issue #17 (added on 2026-12-24):

| Path | Action | Commit prefix |
|---|---|---|
| `docs/spec/*.md` | edit: PRD scope item 8, A-33, A-34, D-37, D-38, AC-57 and Appendix G; the matching notes in the other five documents | `[spec]` |
| `tests/acceptance/test_readme.py`, `tests/acceptance/_spec.py` | add the tests and the constants of AC-57 (the item text only); no existing test or constant changes | `[test]` |
| `README.md` | replace the one list item named in AC-57 with its text in PRD Appendix G; no other byte changes | `[impl]` |

No other path changes. The ten images are not edited.

On the branch `19-ai-systems-heading`, for issue #19 (added on 2026-12-26):

| Path | Action | Commit prefix |
|---|---|---|
| `docs/spec/*.md` | edit: PRD scope items 4 and 9, A-35 to A-37, D-39 to D-43, AC-33 to AC-36, AC-54, AC-56, AC-58, AC-59 and Appendices A, B and D to G; the matching parts of the other five documents | `[spec]` |
| `tests/acceptance/_spec.py`, `tests/acceptance/test_readme.py` | amend the constants (lines 4, 5 and 15 to 19 of the header, the alt text, seven headings, the second role opening, 121 fact strings, fourteen link targets) and the tests of AC-33 to AC-36; add the tests of AC-58 and AC-59. The tests of AC-31 and AC-47 need no change other than their constants | `[test]` |
| `README.md` | replace the title and the mission in the alt text of the header, replace the summary paragraph, insert the section `$ ls ./infrastructure` after the research section and change the title in the second role line, all to the text of PRD Appendix G; no other byte changes | `[impl]` |
| `assets/header-dark.svg`, `assets/header-light.svg` | replace the text content of the seven `<text>` elements of lines 4, 5 and 15 to 19 with the lines of PRD Appendix A; every attribute, position, class and colour, and every other element, stays as it is | `[impl]` |

No other path changes. The tests come first, then the two images and the README in one `[impl]` step (PRD decision D-43). The eight button images do not change at all.

On the branch `21-resume-and-titles`, for issue #21 (added on 2026-12-26):

| Path | Action | Commit prefix |
|---|---|---|
| `docs/spec/*.md` | edit: PRD scope item 10, A-38 to A-40, D-44 to D-48, AC-60 and Appendices A, B, D, E and G, with dated notes on the earlier assumptions and decisions they touch; the matching parts of the other five documents | `[spec]` |
| `tests/acceptance/_spec.py`, `tests/acceptance/test_header_svg.py` | amend the constants (lines 6, 7 and 8 of the header, the alt text, the first and the sixth role opening, five fact strings); add the tests of AC-60. The tests of AC-31, AC-34, AC-35 and AC-47 need no change other than their constants, and the constants of the link bar and of the link targets are as on `main` | `[test]` |
| `README.md` | replace the role and the location in the alt text of the header, the title in the first role line, the title in the sixth role line and two titles in the "Earlier" line, all to the text of PRD Appendix G; no other byte changes | `[impl]` |
| `assets/header-dark.svg`, `assets/header-light.svg` | change the three `<text>` elements of lines 6, 7 and 8 as "Interface 4" gives them; every other element, attribute, class and colour, and the whole style sheet, stays as it is | `[impl]` |

For the amendment of 2026-12-26 to issue #21 (PRD decision D-49), on the same branch:

| Path | Action | Commit prefix |
|---|---|---|
| `docs/spec/*.md` | edit: PRD scope item 10 (e), D-49, AC-61, AC-62 and Appendices D, E and G, with dated notes on A-39, D-46 and D-48; the matching parts of the other five documents | `[spec]` |
| `tests/acceptance/_spec.py`, `tests/acceptance/test_readme.py` | amend the fifth entry of `ROLE_OPENINGS` and three entries of `FACTS` (the Zealtech title, the Examinations Council entry and the dissertation string) to PRD Appendices D and E; add constants for the three lines of AC-61 and AC-62 and the tests of those two criteria. `FACTS` keeps 121 entries, and no other constant or test changes | `[test]` |
| `README.md` | change the fifth role line, the "Earlier" line and the first item of the education section to the text of PRD Appendix G; no other byte changes | `[impl]` |

No other path changes. The link bar block of the README and the eight button images do not change, and for the amendment neither header image changes. The general resume replaces the content of the linked file in `AmosBunde/resume` through that repository's pull request #4; the file name and the address stay (PRD D-44, A-38).

## Interface 1: the README header block

The file begins with this block, followed by one empty line. `ALT` stands for the text of PRD Appendix B.

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <img src="assets/header-light.svg" alt="ALT" width="400">
  </picture>
</p>
```

The alt text contains no double quotation mark, `<`, `>` or `&`, so it needs no escaping. The header `<picture>` is not wrapped in `<a>`.

## Interface 2: the link bar block

Directly after Interface 1 and its empty line comes this block, followed by one empty line. Each `<a>` is on one line.

```html
<p align="center">
  <a href="https://github.com/AmosBunde/resume/blob/main/Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-resume-dark.svg"><img src="assets/btn-resume-light.svg" alt="resume.pdf" width="134"></picture></a>
  <a href="https://iam-amos.io"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-site-dark.svg"><img src="assets/btn-site-light.svg" alt="iam-amos.io" width="142"></picture></a>
  <a href="https://www.linkedin.com/in/amos-bunde"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><img src="assets/btn-linkedin-light.svg" alt="linkedin" width="116"></picture></a>
  <a href="https://orcid.org/0009-0003-3419-5715"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-orcid-dark.svg"><img src="assets/btn-orcid-light.svg" alt="orcid" width="90"></picture></a>
</p>
```

Requirements:

- The line break and indentation between two `<a>` elements render as one space, which is the gap between buttons. No other separator is written.
- No `target`, `rel`, `title` or other attribute on `<a>`; GitHub adds its own `rel`.
- A target is changed only through PRD Appendices C and F.

## Interface 3: the README body

The body follows Interface 2 and is the text of PRD Appendix G from its first heading to the end. Encoding is UTF-8, line endings are LF, and the file ends with exactly one newline after the last `</details>`.

Structure:

| Heading | Content, in order |
|---|---|
| `` ## `$ cat summary.txt` `` | One paragraph of five sentences: the summary of PRD Appendix G, the owner's text for issue #19 (PRD decisions D-42 and D-43). It begins with `AI systems engineer with a statistics background` (AC-59). |
| `` ## `$ ls ./research` `` | A list of seven items. Each is the study title in bold, ending with the title's own full stop or question mark inside the bold, then its findings. In six items the title is a link to the study's repository, written `**[Title.](URL)**`. The fifth item has no link. |
| `` ## `$ ls ./infrastructure` `` | A list of three items, in the form of the research items: the title in bold, ending with its own full stop inside the bold, written `**[Title.](URL)**`, then the findings and the item's limit (AC-58). All three titles are links. |
| `` ## `$ cat experience.log` `` | Seven roles. Each is one line that begins with the role opening of PRD Appendix D, followed, for the first six, by the place. After the line of a role comes an empty line and its list of bullets. The second role has two italic labels, each on its own line, each followed by its own list. The seventh role, "Earlier", is one line with no list. |
| `` ## `$ cat stack.txt` `` | One table of two columns, `Area` and `Skills`, with four rows. The first cell of each row is bold. |
| `` ## `$ ls ./writing` `` | A list of three items. The second holds the link to `https://iam-amos.io/writing/` on the words `iam-amos.io`. |
| `` ## `$ cat education.txt` `` | A list of two degrees; the line `Languages: English (fluent), Swahili (native).`; two `<details>` elements. |

Each `<details>` element has this shape:

```html
<details>
<summary><b>LABEL</b></summary>

- first item
- last item

</details>
```

Characters to keep exactly: the en dash with a space on each side in month ranges (`Aug 2026 – Present`) and in the two degree ranges (`2024 – 2026`, `2010 – 2014`); the en dash without spaces in `2026–2029`, `2014–2017` and `2024–2025`; the middle dot in the place of the first three roles; the diaeresis in `Saïd`; straight apostrophes. No em dash occurs in the file.

## Interface 4: the header SVG files

Both files have the same structure; only colour values differ (AC-52). Units are those of the view box.

Document:

- Root: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 486" role="img">`. No `width` or `height` on the root, no `xmlns:xlink`, no doctype, no comment that mentions tooling, no metadata element.
- Children of the root, in this order: `<title>`, `<style>`, then the drawing.
- `<title>` text: `Terminal session: Amos Bunde`.

Drawing elements allowed: `g`, `rect`, `circle`, `line`, `text`, `tspan`, and at most one `path` (the title bar with rounded top corners). Not allowed: everything listed in AC-46, and `filter`, `mask`, `clipPath`, `pattern`, `linearGradient`, `radialGradient`, `symbol`, `defs`.

Text:

- Exactly 20 `<text>` elements, one per rendered line, in the order of PRD Appendix A.
- `font-family` is set once, on a `<g>` that encloses all text: `ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace`.
- `font-size="14"` on that group and nowhere else. `font-weight="700"` on line 3 only.
- Where a line has a key and a value (lines 6, 8, 9, 11 and 13), each is a `<tspan>` with its own `x`, with one space between the two `<tspan>` elements in the source. A value that continues on a second row (lines 7, 10 and 12) is a plain `<text>` at x 116.8.
- Colour and font are presentation attributes on elements (`fill`, `stroke`, `font-family`, `font-size`, `font-weight`, `text-anchor`). The style sheet holds motion only (AC-48, AC-50).
- Positions and colours are in `05-design-brief.md`, "Layout" and "Colour by line".
- Lines 4 and 5, the title, are plain `<text>` elements with no `<tspan>`, no class and no attribute other than those shown. In the dark theme they are `<text x="16" y="98">AI Systems Engineer</text>` and `<text x="16" y="119" fill="#9198A1">Evals, ML Infrastructure and Reliability</text>`; in the light theme the `fill` of line 5 is `#57606A`. Line 4 takes the `text` colour from the group that encloses it. Neither has a `textLength` or a `letter-spacing`, and both are inside output group 1, so they appear with the rest of the first output at 1000 and are not typed (PRD A-36).
- Lines 6, 7 and 8, the role and the location, are these three elements in this order, directly after line 5 and directly before line 9 inside output group 1 (PRD A-40, AC-60). In the dark theme:

  ```xml
  <text y="149"><tspan x="16" fill="#79C0FF">role</tspan> <tspan x="116.8">Head of Data and Applied AI</tspan></text>
  <text x="116.8" y="170">Inkomoko</text>
  <text y="191"><tspan x="16" fill="#79C0FF">location</tspan> <tspan x="116.8">Nairobi, Kenya</tspan></text>
  ```

  In the light theme the two `fill` values are `#0550AE`. The values and line 7 take the `text` colour from the group that encloses them. None of the three has a class, a `textLength` or a `letter-spacing`. Against the image of issue #19 the change is: the value of the role row is new; the location row moves from y 170 to y 191 and now comes third; and the plain row at x 116.8 moves from y 191 to y 170, comes second and holds `Inkomoko`. No other element of the file is added, removed, moved or edited.

### The typing grid

Typed characters and carets sit on a grid whose pitch is 8.4 units, which is 0.6 of the font size. Column c of the grid starts at x = 16 + 8.4 × c. The prompt `$` is in column 0, column 1 is the space after it, and position j of a command is in column 2 + j.

A command line is written like this (line 14, shortened to its first five positions, with its first two carets; colours are those of the dark theme):

```xml
<text x="16" y="326"><tspan class="ps at-1000" fill="#3FB950">$</tspan> <tspan class="key at-1400" x="32.8">c</tspan><tspan class="key at-1470" x="41.2">a</tspan><tspan class="key at-1540" x="49.6">t</tspan> <tspan class="key at-1710" x="66.4">m</tspan></text>
<rect class="caret at-1000 for-400" x="32.8" y="313" width="8" height="16" fill="#E6EDF3" opacity="0"/>
<rect class="caret at-1400 for-70" x="41.2" y="313" width="8" height="16" fill="#E6EDF3" opacity="0"/>
```

Rules:

- Every character of a command other than a space is alone in a `<tspan class="key at-N">` with its own `x`. A space in the command is one literal space character between two `<tspan>` elements; it has no element of its own.
- The `$` of line 2 is `<tspan fill="...">$</tspan>` with no class. The `$` of line 14 has `class="ps at-1000"`, the delay of the first output group. The `$` of line 20 has no class and is inside the second output group.
- The carets of a command follow its `<text>` in the document, in position order.
- Each caret is `<rect class="caret at-N for-M">` with `width="8"`, `height="16"`, `y` equal to the line's `y` minus 13, the `text` colour as `fill`, and `opacity="0"`.

### The schedule

All times are in milliseconds from the start of the animation. The typing step is 70. The first character after a space comes 170 after the character before the space. The output of a command appears 250 after its last character. The first command starts at 400, and the second starts 400 after the first output.

| Event | Time |
|---|---|
| Window, title, first prompt, first caret | 0 |
| `whoami` typed | 400 to 750 |
| Output group 1: lines 3 to 13; prompt of line 14 | 1000 |
| `cat mission.txt` typed | 1400 to 2410 |
| Output group 2: lines 15 to 20 and the cursor | 2660 |
| Cursor off | 2960 |
| Cursor on again; end of all motion | 3260 |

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
| 2 | 4 | `m` | 66.4 | 1710 |
| 2 | 5 | `i` | 74.8 | 1780 |
| 2 | 6 | `s` | 83.2 | 1850 |
| 2 | 7 | `s` | 91.6 | 1920 |
| 2 | 8 | `i` | 100.0 | 1990 |
| 2 | 9 | `o` | 108.4 | 2060 |
| 2 | 10 | `n` | 116.8 | 2130 |
| 2 | 11 | `.` | 125.2 | 2200 |
| 2 | 12 | `t` | 133.6 | 2270 |
| 2 | 13 | `x` | 142.0 | 2340 |
| 2 | 14 | `t` | 150.4 | 2410 |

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
| 2 | 0 | 32.8 | 313 | 1000 | 400 |
| 2 | 1 | 41.2 | 313 | 1400 | 70 |
| 2 | 2 | 49.6 | 313 | 1470 | 70 |
| 2 | 3 | 58.0 | 313 | 1540 | 70 |
| 2 | 4 | 66.4 | 313 | 1610 | 100 |
| 2 | 5 | 74.8 | 313 | 1710 | 70 |
| 2 | 6 | 83.2 | 313 | 1780 | 70 |
| 2 | 7 | 91.6 | 313 | 1850 | 70 |
| 2 | 8 | 100.0 | 313 | 1920 | 70 |
| 2 | 9 | 108.4 | 313 | 1990 | 70 |
| 2 | 10 | 116.8 | 313 | 2060 | 70 |
| 2 | 11 | 125.2 | 313 | 2130 | 70 |
| 2 | 12 | 133.6 | 313 | 2200 | 70 |
| 2 | 13 | 142.0 | 313 | 2270 | 70 |
| 2 | 14 | 150.4 | 313 | 2340 | 70 |
| 2 | 15 | 158.8 | 313 | 2410 | 250 |

The carets tile the time from 0 to 2660 with no gap and no overlap, so exactly one caret is visible at any moment before the last output, and none after it.

### Groups

| Element | Class | Content |
|---|---|---|
| `<g>` | `out at-1000` | lines 3 to 13 |
| `<g>` | `out at-2660` | lines 15 to 20 and the cursor |
| `<rect>` | `cursor at-2660 for-600` | the cursor after the last prompt: `x="32.8"`, `y="448"`, `width="8"`, `height="16"`, `fill` in the `text` colour, no `opacity` attribute |

Lines 1, 2 and 14, the window frame, the title bar and the carets are outside the two groups. Document order of the drawing: frame, bar, separator, window dots, then inside the font group: line 1; line 2 and its 7 carets; group 1; line 14 and its 16 carets; group 2.

### Style sheet

This is the only CSS in the file. The 24 `.at-N` rules and the 5 `.for-M` rules are one line each, in ascending order.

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
.at-1710 { animation-delay: 1.71s; }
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
.at-2660 { animation-delay: 2.66s; }
.for-70 { animation-duration: 0.07s; }
.for-100 { animation-duration: 0.1s; }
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
- The cursor is inside output group 2, so it is hidden with the group until 2660. `blink` then turns it off for the second half of 600 ms.
- With the style sheet absent, or under reduced motion, every element is in its resting state: all text visible, all carets hidden, the cursor visible.

Timing bound checked by AC-50: the largest delay is 2.66 s and the largest duration is 0.6 s, which together make 3.26 s.

## Interface 5: the button SVG files

Eight files, `assets/btn-NAME-dark.svg` and `assets/btn-NAME-light.svg`, with NAME, LABEL and W from PRD Appendix C. All eight have the same structure. The dark `resume` button in full (W = 134):

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 134 32" role="img">
  <title>resume.pdf</title>
  <rect x="0.5" y="0.5" width="133" height="31" rx="6" fill="#161B22" stroke="#30363D" stroke-width="1"/>
  <text x="67" y="21" text-anchor="middle" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace" font-size="14"><tspan fill="#9198A1">[</tspan> <tspan fill="#79C0FF">resume.pdf</tspan> <tspan fill="#9198A1">]</tspan></text>
</svg>
```

Requirements:

- For each file: the view box is `0 0 W 32`, the `<rect>` width is W − 1, the `<text>` `x` is W ÷ 2, the `<title>` and the middle `<tspan>` hold LABEL. For the light theme the four colour values are `window`, `border`, `muted` and `key` of the light palette.
- No `<style>`, no `class`, no animation, no `path`. Every prohibition of AC-46 applies.
- At most 2,000 bytes each.
- Width budget, at the widest character advance of assumption A-27 (8.68 units):

| NAME | Text drawn | Characters | Text width at most | W | Clear space each side at least |
|---|---|---|---|---|---|
| `resume` | `[ resume.pdf ]` | 14 | 121.5 | 134 | 6.2 |
| `site` | `[ iam-amos.io ]` | 15 | 130.2 | 142 | 5.9 |
| `linkedin` | `[ linkedin ]` | 12 | 104.2 | 116 | 5.9 |
| `orcid` | `[ orcid ]` | 9 | 78.1 | 90 | 5.9 |

## Dependencies

| Dependency | Use | Version |
|---|---|---|
| Python | acceptance tests | 3.12, as set in `.github/workflows/checks.yml` |
| pytest | test runner | supplied by `uv run --with pytest`; no pin, no lock file |
| Python standard library | `xml.etree.ElementTree`, `html.parser`, `re`, `pathlib` | n/a |
| uv | runs the tests | provided by the workflow step `astral-sh/setup-uv@v6` |
| `AmosBunde/resume` | target of the first button | the file `Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf`, at the address it has had since issue #15. The name is historical: from pull request #4 of that repository the content is the owner's general resume (PRD D-44, A-38). The facts of the page were read from the earlier content of the same file (PRD A-20). Not fetched by any test |
| Six public study repositories, `iam-amos.io`, LinkedIn, ORCID | link targets | not fetched by any test |
| Two public infrastructure repositories of the owner and pull request #3954 of `apache/iceberg-rust` | link targets; sources of the figures of the infrastructure section | as read on 2026-12-26 (PRD A-35); not fetched by any test |

No runtime dependency exists: the delivered product is eleven static files. The tests use no network and no third-party parser.

## Test requirements

- Tests live in `tests/acceptance/` and are named `test_*.py`. Each test function names the criterion it covers in its name or docstring, for example `test_ac35_resume_fact_inventory`.
- Tests read files relative to the repository root, found from the test file's own path, so they pass from any working directory.
- Tests do not call `git`, do not use the network, do not read the resume and read no fixture.
- AC-30 to AC-53, other than the withdrawn AC-39, each have at least one automated test. AC-45 to AC-51 and AC-53 are parametrised over both header files, and AC-44 over the eight button files. AC-37 is parametrised over the README and the ten images.
- Constants are copied from the PRD's appendices and from the palette of the design brief into the test modules: the 20 header lines, the alt text, the link bar table, the seven headings, the seven role openings, the 121 fact strings and the fourteen link targets. The tests hold no telephone number and no email address: AC-38 is tested with its two patterns only.
- AC-57 has automated tests named `test_ac57_...`: one that exactly one list item of the experience section contains `judge-free release gate`, and one that the fifth item after the second role line equals the item text of AC-57. The only constant is that item text. The tests hold no part of the earlier wording of that item and no list of words taken from it.
- AC-58 has an automated test named `test_ac58_...`, parametrised over the three items of the infrastructure section: each item contains its two strings. AC-59 has automated tests named `test_ac59_...`: the one paragraph of the summary section starts with its opening string, contains its three strings and contains neither sentence of the mission. The constants are those strings, copied from AC-58 and AC-59. AC-60 has automated tests named `test_ac60_...`, parametrised over both header files: the `y` of lines 6 to 13, the absence of `y` and `dy` on every `<tspan>` of those lines, the two columns and the key colour of lines 6, 8, 9, 11 and 13, the plain form of lines 7, 10 and 12, and the exact text of line 7 and of the values of lines 6 and 8. The amended tests of AC-34 count three items in the infrastructure section, each starting with `- **[` and holding one link, with targets 12 to 14 of PRD Appendix F in order.
- AC-61 has automated tests named `test_ac61_...`: the fifth and the seventh role line of the experience section each equal their line of AC-61. AC-62 has automated tests named `test_ac62_...`: the first list item of the education section equals its line, and `Dissertation` occurs once in `README.md`. The constants are the three lines, copied from AC-61 and AC-62, which are also lines of PRD Appendix G. The tests of AC-34 and AC-35 need no change other than the constants they read.
- The schedule tables of this document are a reference for the implementation; the tests check the rules of AC-53, not the individual times.
- Before implementation the new tests fail for the right reason (missing files, old header block, old headings), not on import or collection.
- AC-54, AC-55 and AC-56 are manual and are recorded in pull request #16. For issue #19, AC-54 and AC-56 are checked again for the parts that issue changes and recorded in its pull request, and so they are for issue #21. The target of the first button is the one on `main`, so its check does not depend on any merge in `AmosBunde/resume` (PRD D-44).
- Limits of the automated tests. They do not compare the page with the resume or with the source pages of the infrastructure items: the inventory of PRD Appendix E stands in for them, and was checked against the resume text when this specification was written and against the source pages on 2026-12-26 (PRD A-35). They do not check where each line sits inside the window, other than the rows and columns of lines 6 to 13 (AC-60) and the carets of the two commands (AC-53), that a browser plays the animation as scheduled, or that a link target loads. Those are covered by AC-54, AC-55 and AC-56. In the header files they also do not constrain the geometry of the `line` element (the separator under the title bar), the `letter-spacing` of any text, or the extent of the title-bar `path`: a file could pass every test with the separator misplaced, the letters spread or squeezed, or the bar drawn outside the window. Those three are covered by AC-54, which is checked by eye on the rendered page in both themes and at 360 px.
- Open finding on a link target, of 2026-12-23. No test fetches a link target, so none reports that the LinkedIn address shows "Profile Not Found" to a signed-out visitor (PRD A-32). The address in Interface 2 is not changed; the finding is pending the owner's confirmation (plan task T-51).

## Performance requirements

- Each header SVG is at most 20,000 bytes (AC-45). As specified it holds 20 text lines, 20 keys, 23 carets and about 45 style rules; as delivered for issue #19 it is 7,650 bytes, and with issue #21 it is 7,638.
- Each button SVG is at most 2,000 bytes (AC-44). A page view loads one header and four buttons.
- The page makes no request to any host other than GitHub's own for the README and its images (AC-41).
- Motion uses `opacity` and `fill-opacity` only, with no layout work, and ends within 5 seconds.
- `README.md` is about 14,300 bytes with the text of issue #19 (PRD Appendix G is 14,340 bytes). Each header SVG goes from 7,653 to 7,650 bytes with that issue: the new mission is seven characters shorter than the old and the new title four characters longer.
- With issue #21 `README.md` goes from 14,340 to 14,345 bytes and each header SVG from 7,650 to 7,638: the value of line 6 is two characters shorter and line 7 is ten characters shorter than the row it replaces (PRD A-40).
- With the amendment to issue #21 `README.md` goes from 14,345 to 14,314 bytes: the dissertation title is 31 characters shorter, and the eleven characters of ` (Contract)` leave one line and join another (PRD D-49). No image changes size.
- The acceptance suite completes in under 10 seconds on the workflow runner, excluding the time uv takes to fetch pytest.

## Security and privacy requirements

- No script, event handler, embedded document or outside reference in any SVG (AC-46, AC-44).
- No tracking pixel, counter, badge service, analytics or third-party image service in the README (AC-41, AC-42).
- No link or text that identifies either private repository (AC-37).
- No telephone number and no email address in the README, in any alt text or in any image (AC-38). The specification and the tests do not write those values either; they use patterns.
- The page states the outcome of the clinical safety fix only (PRD decision D-37). The README item is held word for word by AC-57, the header alt text by AC-31, the header lines by AC-47 and the button labels by AC-44. The earlier wording of that item is not quoted in the specification, in the tests or in any commit message or pull request text.
- The infrastructure items claim no more than their source pages give, and each states its limit in its own text (AC-58, PRD decision D-40). The page makes no claim about scale and none about real GPU hardware.
- No workflow is added, scheduled or given new permissions.
- The files contain no mention of how they were produced: no generator comment, editor metadata or tool signature in the SVG source, and none in commit messages or in the pull request.

## Accessibility requirements

Target: WCAG 2.2 level AA for the parts the owner controls.

| Success criterion | How it is met |
|---|---|
| 1.1.1 Non-text content | The alt text carries the whole header (AC-31). Each button's alt text is its label (AC-32). |
| 1.3.1 Info and relationships | Sections are real Markdown headings (AC-33); lists are lists; the skills are a table with a header row; folded content uses the native `<details>` control (AC-34). |
| 1.4.3 Contrast (minimum) | Every text colour is at least 4.5 to 1 against the window and bar colours (AC-49). Button text uses the `key` and `muted` colours on `window` (AC-44). |
| 1.4.5 Images of text | The header and the buttons are images of text by design. The header's content is in its alt text and is given again as real text in the summary, experience and education sections; each button's label is its alt text. |
| 1.4.10 Reflow | The header scales to the column and the buttons wrap; the page does not scroll sideways at 360 px (AC-54). |
| 2.1.1 Keyboard | Buttons are links and the folded blocks are `<details>` controls; both work from the keyboard (AC-56). |
| 2.2.2 Pause, stop, hide | All motion ends within 5 seconds (AC-50, decision D-28). |
| 2.3.1 Three flashes | No element flashes more than once: each caret is shown once, and the cursor goes off once for 0.3 seconds. Each covers 8 by 16 units. |
| 2.3.3 Animation from interactions (AAA, adopted) | Motion is removed under `prefers-reduced-motion: reduce` (AC-50, AC-55). |
| 2.4.4 Link purpose | Each button's accessible name is the label that names its target; each study link and each infrastructure link is the title of its item. |
| 2.4.6 Headings and labels | Each heading's argument names its section (AC-33); each summary is the plain name of its block (AC-34). |
| 2.5.3 Label in name | The accessible name of each button is the text drawn on it; the brackets are punctuation. |
| 2.5.8 Target size (minimum) | Each button is 32 px high and at least 90 px wide, above the 24 px minimum. |

## Content and style rules

- The wording is the resume's. Where the page shortens it, it removes words and adds none (decisions D-27, D-32). The exceptions are the first half of the list item on the clinical safety fix, which is the owner's wording from issue #17 (decision D-37), and the departures of issue #19 (decision D-39): the summary, the title of the Aga Khan University role, the infrastructure section, and the title and the mission of the header. "The resume" in these rules is the file the page was built from (PRD A-20). Issue #21 adds the title of the present role, which is the owner's own (decision D-47), the location, which is the general resume's (decision D-45), and three earlier job titles, which follow the owner's site and the general resume (decision D-46). Its amendment adds the dissertation title, the Zealtech title without `(Contract)` and the Examinations Council entry with it, which are the owner's own (decision D-49).
- Spellings are as in the resume, including American spellings inside titles.
- No hype and no claim beyond the resume and, for the infrastructure section, the pages of PRD A-35. The summary is the owner's text, in the first person, and uses only facts that are elsewhere on the page (decisions D-42 and D-43).
- Commit subjects are imperative sentences with the node prefix. No trailer and no footer on commits or on the pull request.
