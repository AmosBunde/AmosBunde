# 05 Design brief

Three surfaces: the header image, the command bar, and the README page body. The idea is one shell session read from top to bottom: the header is the session being typed, the bar is its menu, and each section below is the output of a command that the reader runs by opening it.

This document was amended for issue #15 on 2026-12-23. Surface 1 was redrawn (compact window, typed commands), Surface 2 is new, and Surface 3 was the "README body" of #13 with its sections now collapsed. The palette is unchanged.

All measurements for images are in view-box units. The header is shown at 400 px on a desktop column, so one unit is one pixel there; on a phone one unit is about 0.8 px.

## Surface 1: the header image

### Choice of size

A README cannot serve one image to phones and another to desktops, so one header has to work at both (PRD decision D-4). The header is drawn for the narrow case: a window 400 units wide, lines of at most 38 characters and 14-unit type. On a 360 px phone it is scaled to roughly 0.8 and its type renders at 10 to 11.5 px. On a desktop it is shown at its natural size, centred, and reads as a small terminal window above the page instead of a banner across it. The cost is that the header no longer fills the column on a desktop; the gain is that it can be read on a phone, where the 720-unit header rendered at about 7 px.

### Layout

A single window fills the view box of 400 by 536.

| Part | Geometry | Colour role |
|---|---|---|
| Window | `rect` x 0.5, y 0.5, width 399, height 535, corner radius 10, stroke width 1 | fill `window`, stroke `border` |
| Title bar | top 32 units of the window, top corners rounded to radius 10, bottom corners square (one `path`: `M0.5 32V10.5A10 10 0 0 1 10.5 0.5H389.5A10 10 0 0 1 399.5 10.5V32Z`) | fill `bar` |
| Separator | `line` from (0.5, 32) to (399.5, 32), stroke width 1 | stroke `border` |
| Window dots | three `circle`, radius 5, centres (18, 16), (34, 16), (50, 16) | fill `muted` |
| Dot motif | square of about 56 units centred at (350, 64); see `03-trd.md`, "Dot motif" | `dot` and `patch` |
| Cursor | `rect` x 32.8, y 499, width 8, height 16 | fill `text` |
| Typing carets | 37 `rect`, each 8 by 16, on the typing grid; see `03-trd.md`, "The schedule" | fill `text` |

Text lines. `x` is the start of the line unless stated. All type is size 14. The line step is 21; a gap of 9 more separates the blocks.

| # | Content | x | y (baseline) | Notes |
|---|---|---|---|---|
| 1 | `amos@nairobi: ~` | 200 | 21 | `text-anchor="middle"`, inside the title bar |
| 2 | `$ whoami` | 16 | 56 | typed |
| 3 | `Amos Bunde` | 16 | 77 | weight 700 |
| 4 | `role` / `Head of Data and AI, Inkomoko` | 16 / 91.6 | 107 | key column, value column |
| 5 | `location` / `Nairobi, Kenya` | 16 / 91.6 | 128 | |
| 6 | `focus` / `evaluation and measurement, with` | 16 / 91.6 | 149 | |
| 7 | `plans written before experiments` | 91.6 | 170 | continues line 6 |
| 8 | `links` / `iam-amos.io` | 16 / 91.6 | 191 | |
| 9 | `linkedin.com/in/amos-bunde` | 91.6 | 212 | |
| 10 | `orcid.org/0009-0003-3419-5715` | 91.6 | 233 | |
| 11 | `$ cat mission.txt` | 16 | 263 | typed |
| 12 | `How wrong is a test set that sits next` | 16 | 284 | |
| 13 | `to its training data?` | 16 | 305 | |
| 14 | `Place every test item at its distance` | 16 | 326 | |
| 15 | `from the training data, then draw the` | 16 | 347 | |
| 16 | `curve.` | 16 | 368 | |
| 17 | `$ ls ./studies/` | 16 | 398 | typed |
| 18 | `crop-maps/` / `novel-view-3d/` | 16 / 184 | 419 | two columns |
| 19 | `reward-gaming/` / `eval-monitor/` | 16 / 184 | 440 | |
| 20 | `runtime-simulator/` / `regenerated-benchmark/` | 16 / 184 | 461 | |
| 21 | `honest-abstention/` | 16 | 482 | |
| 22 | `$` | 16 | 512 | the cursor follows it |

In lines 2, 11, 17 and 22 the dollar sign is its own `<tspan>`. In lines 2, 11 and 17 each character of the command is its own `<tspan>` on the typing grid (`03-trd.md`, "The typing grid"). The value column at 91.6 and the second studies column at 184 are grid columns 9 and 20.

The motif sits to the right of lines 2 and 3, which end before x 103. It ends at about y 92, and the tops of the letters of line 4 are at about y 96, so line 4 passes under it without touching.

### Line budget

The fonts in the stack have a character advance between 0.55 and 0.62 of the font size. At 14 units the widest case is 8.68 units per character. Text may not pass x 384.

| Line kind | Starts at | Longest allowed | Longest used | Right edge at worst case |
|---|---|---|---|---|
| Full-width line | 16 | 42 characters | 38 (line 12) | 346 |
| Value in the key and value block | 91.6 | 33 characters | 32 (lines 6 and 7) | 369 |
| Key | 16 | 8 characters | 8 (`location`) | 85, before the value column at 91.6 |
| First studies column | 16 | 19 characters | 18 (`runtime-simulator/`) | 172, before the second column at 184 |
| Second studies column | 184 | 23 characters | 22 (`regenerated-benchmark/`) | 375 |
| Window title, centred on 200 | n/a | 30 characters | 15 | spans 135 to 265, clear of the window dots |

Typed characters are placed one by one on the 8.4-unit grid, so a command has the same width in every face. In a face with a narrower advance the letters of a command sit slightly apart, by under one unit.

### Palette

Nine roles per theme. These are the only colours any image may contain (AC-15, AC-24). Contrast is the WCAG ratio, computed for this brief.

Dark (`assets/header-dark.svg`, `assets/cmd-*-dark.svg`):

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

Light (`assets/header-light.svg`, `assets/cmd-*-light.svg`):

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

The `dot` and `patch` values are those of the first banners, so the motif keeps its look. The window colours sit one step away from GitHub's page background in each theme, and the border makes the window edge visible on either.

### Colour by line

| Element | Role |
|---|---|
| Line 1, window title | `muted` |
| The `$` in lines 2, 11, 17, 22 | `prompt` |
| The typed command after `$` | `text` |
| Line 3, the name | `text`, weight 700 |
| Keys in lines 4, 5, 6, 8 | `key` |
| Values in lines 4 to 10 | `text` |
| Lines 12 to 16, the mission | `text` |
| Directory names in lines 18 to 21 | `key` |
| Typing carets and the cursor | `text` |

Colour never carries meaning on its own: keys are also set apart by their column, directory names by their trailing slash, and the prompt by the dollar sign.

### Type

`ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace`. No web font. Size 14 throughout. No italics, no underline, no letter-spacing.

### Motion

The header plays one session and stops. The full schedule is in `03-trd.md`, "The schedule"; this section says what it should feel like.

- **A person typing.** Characters arrive one at a time at a steady 70 ms, with a slightly longer beat after a space, as when a hand moves to the next word. A solid block caret, the height of a line, stands where the next character will go and moves as each one lands.
- **Enter, then output.** After the last character the caret rests for a quarter of a second, then the output appears all at once, as a terminal prints it. The output is not typed and does not fade slowly.
- **A pause before the next command.** The next prompt appears with the output, its caret waits 0.4 seconds, and typing starts again.
- **The end.** After the third output the last prompt appears with the cursor. The cursor goes off once, comes back, and stays. Total time 4.92 seconds.
- **Nothing else moves.** The window, its title bar and the motif do not slide, scale or pulse. The motif appears with the first output and is then still.

### States

| State | What is shown |
|---|---|
| 0 to 0.4 s | Window, title, first prompt, caret after the prompt. |
| 0.4 to 4.32 s | Three rounds of: command typed behind the caret, then its output and the next prompt. |
| 4.32 to 4.92 s | Everything visible. The cursor after the last prompt goes off once and returns. |
| At rest, after 4.92 s | All 22 lines, the motif and a steady cursor. No typing caret. This is also the state when styles or animation are not applied. |
| Reduced motion | The at-rest state from the first frame. |
| Dark theme | `header-dark.svg`. |
| Light theme, or no support for the media query | `header-light.svg`. |
| Narrow column | The image scaled to the column width, same aspect ratio. |
| Image not loaded | The alt text of the PRD's Appendix B. |

There is no hover, focus or pressed state: the header is not interactive and is not wrapped in a link of ours.

## Surface 2: the command bar

Four buttons on one centred row directly under the header: `[ studies ]` `[ writing ]` `[ contact ]` `[ cv ]`.

### One button

| Part | Geometry | Colour role |
|---|---|---|
| Chip | `rect` x 0.5, y 0.5, width 107, height 31, corner radius 6, stroke width 1, in a view box of 108 by 32 | fill `window`, stroke `border` |
| Label | one `text`, size 14, `text-anchor="middle"` at x 54, baseline y 21 | brackets `muted`, word `key` |

- The label is an opening bracket, a space, the word in lower case, a space and a closing bracket. The word is in the `key` colour, which is the blue of the header's keys and directory names and reads as something that can be followed. The brackets are quieter, in `muted`.
- All four buttons are the same size, so the row reads as one control and wraps into an even grid. `[ cv ]` is centred in its chip with more room at the sides.
- The chip uses the window colour and border of the header, so the bar looks like part of the terminal.
- Shown at 108 px wide, one unit to one pixel, at every screen width. Buttons are never scaled down.

### Row behaviour

| Column width | Rows |
|---|---|
| 450 px or more (desktop, tablet) | one row of four |
| about 335 to 450 px (larger phones) | three, then one |
| under about 335 px (360 px phones) | two, then two |

The gap between buttons is the one space the browser puts between inline images. Wrapped rows are centred.

### States

| State | What is shown |
|---|---|
| Default | The button in the theme of the page. |
| Keyboard focus | GitHub's own focus ring around the linked image. |
| Hover, pressed | No change in the artwork; the pointer changes as for any link. |
| Image not loaded, or images off | The word (`studies`, `writing`, `contact`, `cv`) as a text link. |
| Reduced motion | No difference; the buttons never move. |

### Content

| Button | Leads to | Why this target |
|---|---|---|
| `[ studies ]` | the heading `$ ls ./studies` on the same page | the full table of seven studies is one click below it |
| `[ writing ]` | `https://iam-amos.io/writing/` | the list of articles on the owner's site |
| `[ contact ]` | `https://iam-amos.io/contact/` | the contact page of the owner's site |
| `[ cv ]` | `https://iam-amos.io/experience/` | the career history, with a link to the résumé file (PRD decision D-6) |

## Surface 3: the README body

### Order

| Order | Element | Level | What the reader sees on load |
|---|---|---|---|
| 1 | Header image | n/a | the typed session |
| 2 | Command bar | n/a | four buttons |
| 3 | Introduction line | paragraph | who the owner is, with Portfolio, LinkedIn and ORCID |
| 4 | `$ ls ./studies \| head -3` | 2 | three studies: linked question, then the finding |
| 5 | `$ cat held-out-distance.md` | 2 | one summary line: the first sentence of the analysis |
| 6 | `$ ls ./studies` | 2 | one summary line: "Each is small and complete: ..." |
| 7 | `$ cat predictions-i-got-wrong.md` | 3 | one summary line: "I keep these in the reports, ..." |
| 8 | `$ cat open-questions.md` | 2 | one summary line: **Open questions** |
| 9 | `$ cat technical-skills.md` | 2 | one summary line: **Technical skills** |
| 10 | `$ ls ./background` | 2 | four summary lines, as before |
| 11 | `$ cat how-i-work.md` | 2 | one summary line: **How I work** |

Elements 1 to 4 are the first screen. Before #15 the header was followed by the whole opening analysis, and the first list of studies came after a figure and five paragraphs.

### Headings

- Each heading is one code span and nothing else. GitHub shows it in monospace on a tinted chip, which reads as a typed command in both themes without any colour of our own.
- `ls` is used where the section is a set of things (studies, background blocks); `cat` where it is one text.
- `ls ./studies | head -3` says what the list under it is: the first three entries of the studies, in the order of the table (PRD decision D-9).
- Arguments are lower case with hyphens and spell out the section name, so the heading is still a plain-language label.
- Heading levels are unchanged. Predictions stays at level 3 under the studies.

### Summaries

A summary is the one line a reader sees for a closed section, and the name a screen reader gives its control.

- Where the section opened with a lead-in sentence, that sentence is the summary, in ordinary weight: it tells the reader what opening the section will give, in the owner's own words. The sentence is then not repeated inside.
- Where the section had no lead-in (open questions, technical skills, how I work), the summary is the plain name of the section in bold, in the manner of the four Background summaries.
- Exact texts are in the PRD's Appendix H. No summary is new wording.

### Content

- The first-screen list repeats the first three rows of the studies table in a form that wraps on a phone: the question as a link, then the opening of the finding. A table of three columns would scroll sideways at 360 px; a list does not.
- All other content is the README's own, word for word. The distance figure, its alt text and its `<sub>` caption are unchanged and sit inside the first section.
- The four Background `<summary>` labels keep their wording and their `<b>` markup.
- In the studies table, the fourth row's question is plain text; the other six questions remain links.

### States

| State | Behaviour |
|---|---|
| Collapsed sections | All ten closed on load. Each opens and closes on its own with pointer or keyboard through the browser's `<details>` control. |
| Section open | Its content shows under the summary, as ordinary Markdown: paragraphs, the figure, a table or a list. |
| Wide tables on a narrow screen | Scroll sideways inside their own box, as GitHub provides. |
| Links | GitHub's own link colours, focus ring and visited state. |
| A client without `<details>` support | Every section shown open, summary first. |

## Accessibility requirements

- The header alt text is the full session written as sentences (PRD Appendix B). It names each command before its output so the structure survives being read aloud.
- Each button's alt text is its word, which is also the visible label without its brackets.
- Inside each header SVG: `role="img"`, a `<title>`, and `aria-hidden="true"` on the dot motif. Inside each button SVG: `role="img"` and a `<title>` equal to the word.
- All text colours meet 4.5 to 1 against both backgrounds in both themes (tables above), in the header and on the buttons.
- Motion uses opacity only, ends within 5 seconds, never loops, never flashes more than once, and is removed under `prefers-reduced-motion: reduce`.
- No information is given by colour alone or by motion alone. Everything the typing shows is in the resting picture.
- Headings remain headings, in a sensible outline: level 2 sections with one level 3 under the studies. No heading is hidden inside a collapsed section.
- Everything interactive is a link or a `<details>` control with the platform's keyboard support. Buttons are 108 by 32 px.
- Rendered text size in the header is about 10 to 11.5 px at a 360 px viewport and 14 px on a desktop. The header is still never the only carrier of its content.

## What the design deliberately leaves out

- Typing that withholds text when animation is not applied. The resting state is the complete header, so a client that ignores the style sheet shows everything.
- A typing effect made by clipping or sliding a cover across the text. It depends on the width of the reader's font and can cut letters in half.
- A looping session or a cursor that blinks for ever: it would breach the five-second limit.
- A slower, eight-second session: it would need a pause control that an image cannot have (PRD decision D-1).
- A wide header for desktops shown above or below the compact one.
- Red, amber and green window buttons: they add three colours with no meaning.
- Badges, counters and cards from image services.
- Hover artwork for the buttons, which an image in a README cannot show.
- Any wording, artwork or layout taken from another person's page.
