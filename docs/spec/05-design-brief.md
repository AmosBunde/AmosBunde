# 05 Design brief

Two surfaces: the header image (in a dark and a light version) and the README page body. The idea is one shell session read from top to bottom: the header is the first screen of the session, and each section below it is the output of the next command.

All measurements for the image are in view-box units (720 by 528). The image is shown at 720 px on a desktop column, so one unit is one pixel there.

## Surface 1: the header image

### Layout

A single window fills the view box.

| Part | Geometry | Colour role |
|---|---|---|
| Window | `rect` x 0.5, y 0.5, width 719, height 527, corner radius 10, stroke width 1 | fill `window`, stroke `border` |
| Title bar | top 36 units of the window, top corners rounded to radius 10, bottom corners square (one `path`) | fill `bar` |
| Separator | `line` from (0.5, 36) to (719.5, 36), stroke width 1 | stroke `border` |
| Window dots | three `circle`, radius 6, centres (22, 18), (42, 18), (62, 18) | fill `muted` |
| Dot motif | 144-unit square centred at (100, 195); see `03-trd.md`, "Dot motif" | `dot` and `patch` |
| Cursor | `rect` x 44, y 486, width 10, height 18 | fill `text` |

Text lines. `x` is the start of the line unless stated. The line step is 24; a gap of 12 more separates the blocks.

| # | Content | x | y (baseline) | Size | Notes |
|---|---|---|---|---|---|
| 1 | `amos@nairobi: ~` | 360 | 23 | 14 | `text-anchor="middle"`, inside the title bar |
| 2 | `$ whoami` | 24 | 68 | 16 | |
| 3 | `Amos Bunde` | 24 | 92 | 16 | weight 700 |
| 4 | `role` / `Head of Data and AI, Inkomoko` | 200 / 304 | 128 | 16 | key column, value column |
| 5 | `location` / `Nairobi, Kenya` | 200 / 304 | 152 | 16 | |
| 6 | `focus` / `evaluation and measurement, with plans` | 200 / 304 | 176 | 16 | |
| 7 | `written before experiments` | 304 | 200 | 16 | continues line 6 |
| 8 | `links` / `iam-amos.io` | 200 / 304 | 224 | 16 | |
| 9 | `linkedin.com/in/amos-bunde` | 304 | 248 | 16 | |
| 10 | `orcid.org/0009-0003-3419-5715` | 304 | 272 | 16 | |
| 11 | `$ cat mission.txt` | 24 | 308 | 16 | |
| 12 | `How wrong is a test set that sits next to its training data?` | 24 | 332 | 16 | |
| 13 | `Place every test item at its distance from the training data,` | 24 | 356 | 16 | |
| 14 | `then draw the curve.` | 24 | 380 | 16 | |
| 15 | `$ ls ./studies/` | 24 | 416 | 16 | |
| 16 | `crop-maps/` `novel-view-3d/` `reward-gaming/` `eval-monitor/` | 24, 140, 294, 448 | 440 | 16 | four columns |
| 17 | `runtime-simulator/` `regenerated-benchmark/` `honest-abstention/` | 24, 216, 448 | 464 | 16 | three columns |
| 18 | `$` | 24 | 500 | 16 | the cursor follows it |

In lines 2, 11, 15 and 18 the dollar sign is its own `<tspan>`; the command follows after one space in the same `<text>`.

### Line budget

The fonts in the stack have a character advance between 0.55 and 0.62 of the font size. At 16 units the widest case is 9.92 units per character.

| Line kind | Starts at | Longest allowed | Longest used | Right edge at worst case |
|---|---|---|---|---|
| Full-width line | 24 | 64 characters | 61 (line 13) | 659, inside the 696 limit |
| Value in the key and value block | 304 | 38 characters | 38 (line 6) | 681, inside the 696 limit |
| Key | 200 | 9 characters | 8 (`location`) | 290, before the value column at 304 |

Column positions in lines 16 and 17 leave at least one character of space between names at the worst-case advance.

### Palette

Nine roles per theme. These are the only colours either file may contain (AC-15). Contrast is the WCAG ratio, computed for this brief.

Dark (`assets/terminal-dark.svg`):

| Role | Value | Against `window` | Against `bar` |
|---|---|---|---|
| `window` | `#161B22` | n/a | n/a |
| `bar` | `#21262D` | n/a | n/a |
| `border` | `#30363D` | decorative | decorative |
| `text` | `#E6EDF3` | 14.64 | 12.88 |
| `prompt` | `#3FB950` | 6.81 | 5.99 |
| `key` | `#79C0FF` | 8.89 | 7.82 |
| `muted` | `#9198A1` | 5.94 | 5.23 |
| `dot` | `#8FA0B8` | 6.50 | decorative |
| `patch` | `#E8825F` | 6.42 | decorative |

Light (`assets/terminal-light.svg`):

| Role | Value | Against `window` | Against `bar` |
|---|---|---|---|
| `window` | `#F6F8FA` | n/a | n/a |
| `bar` | `#EAEEF2` | n/a | n/a |
| `border` | `#D0D7DE` | decorative | decorative |
| `text` | `#1F2328` | 14.84 | 13.55 |
| `prompt` | `#116329` | 6.94 | 6.34 |
| `key` | `#0550AE` | 7.13 | 6.51 |
| `muted` | `#57606A` | 6.00 | 5.48 |
| `dot` | `#1F2E43` | 12.89 | decorative |
| `patch` | `#BA3D1A` | 5.23 | decorative |

The `dot` and `patch` values are those of the present banners, so the motif keeps its look. The window colours sit one step away from GitHub's page background in each theme, and the border makes the window edge visible on either.

### Colour by line

| Element | Role |
|---|---|
| Line 1, window title | `muted` |
| The `$` in lines 2, 11, 15, 18 | `prompt` |
| The command after `$` | `text` |
| Line 3, the name | `text`, weight 700 |
| Keys in lines 4, 5, 6, 8 | `key` |
| Values in lines 4 to 10 | `text` |
| Lines 12 to 14, the mission | `text` |
| Directory names in lines 16 and 17 | `key` |
| Cursor | `text` |

Colour never carries meaning on its own: keys are also set apart by their column, directory names by their trailing slash, and the prompt by the dollar sign.

### Type

`ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace`. No web font. Size 16, and 14 for the window title. No italics, no underline, no letter-spacing.

### States

| State | What is shown |
|---|---|
| Loading, first 2 seconds | Window frame and title at once. Blocks `r1` to `r5` fade in 0.4 s apart, each over 0.3 s. |
| 2 to 5 seconds | Everything visible. The cursor blinks three times, one second each. |
| At rest, after 5 seconds | Everything visible, cursor steady. This is also the state when styles or animation are not applied. |
| Reduced motion | The at-rest state from the first frame. |
| Dark theme | `terminal-dark.svg`. |
| Light theme, or no support for the media query | `terminal-light.svg`. |
| Narrow column | The image scaled to the column width, same aspect ratio. |
| Image not loaded | The alt text of the PRD's Appendix B. |

There is no hover, focus or pressed state: the image is not interactive and is not wrapped in a link.

## Surface 2: the README body

### Order and headings

| Order | Heading as written | Level | Section it opens |
|---|---|---|---|
| 1 | (header image) | n/a | n/a |
| 2 | `$ cat held-out-distance.md` | 2 | the opening paragraphs, the distance figure, the introduction line |
| 3 | `$ ls ./studies` | 2 | the studies lead-in and table |
| 4 | `$ cat predictions-i-got-wrong.md` | 3 | predictions I got wrong |
| 5 | `$ cat open-questions.md` | 2 | open questions |
| 6 | `$ cat technical-skills.md` | 2 | technical skills table |
| 7 | `$ ls ./background` | 2 | the four collapsible blocks |
| 8 | `$ cat how-i-work.md` | 2 | the four working rules |

Rules for headings:

- Each heading is one code span and nothing else. GitHub shows it in monospace on a tinted chip, which reads as a typed command in both themes without any colour of our own.
- `ls` is used where the section is a set of things (studies, background blocks); `cat` where it is one text.
- Arguments are lower case with hyphens and spell out the baseline section name, so the heading is still a plain-language label.
- Heading levels are those of the baseline. Predictions stays at level 3 under the studies.

### Content

All body content is the baseline's, word for word (AC-3). In particular:

- The second `<picture>`, its alt text and its `<sub>` caption are unchanged.
- The line "I am Head of Data and AI at Inkomoko in Nairobi..." with the Portfolio, LinkedIn and ORCID links stays where it is, as the real-text counterpart of the header.
- The four `<summary>` labels keep their wording and their `<b>` markup.
- In the studies table, the fourth row's question is plain text; the other six questions remain links.

### States

| State | Behaviour |
|---|---|
| Collapsible blocks | Closed by default, as in the baseline. Opened with pointer or keyboard through the browser's own `<details>` control. |
| Wide tables on a narrow screen | Scroll sideways inside their own box, as GitHub provides. |
| Links | GitHub's own link colours, focus ring and visited state. |

## Accessibility requirements

- The header alt text is the full session written as sentences (PRD Appendix B). It names each command before its output so the structure survives being read aloud.
- Inside each SVG: `role="img"`, a `<title>`, and `aria-hidden="true"` on the dot motif.
- All text colours meet 4.5 to 1 against both backgrounds in both themes (tables above).
- Motion is opacity only, ends within 5 seconds, never loops, and is removed under `prefers-reduced-motion: reduce`.
- No information is given by colour alone or by motion alone.
- Headings remain headings at their baseline levels, in a sensible outline: level 2 sections with one level 3 under the studies.
- The page has no element that needs a pointer; everything interactive is a link or a `<details>` control with the platform's keyboard support.
- Minimum rendered text size in the image is about 8 px at a 360 px column. That is below comfortable reading size, which is why the image is never the only carrier of its content.

## What the design deliberately leaves out

- A simulated typing effect that withholds text until it is "typed": it would leave an empty window wherever animation is not applied.
- A looping cursor: it would breach the five-second limit.
- Red, amber and green window buttons: they add three colours with no meaning.
- Badges, counters and cards from image services.
- Any wording, artwork or layout taken from another person's page.
