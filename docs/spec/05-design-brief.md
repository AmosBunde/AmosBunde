# 05 Design brief

Three surfaces: the header image, the link bar, and the README page body. The idea is one shell session read from top to bottom: the header is the session being typed, the bar holds the ways out of the page, and each section below is the output of a command named in its heading.

Rewritten on 2026-12-23 for issue #15 as redirected by the owner (PRD decision D-20). The palette, the type and the typing motion are carried over from the earlier specification; the content of every surface is new and comes from the resume. Issue #19 (2026-12-26) adds the infrastructure section to Surface 3 and gives it a new summary (PRD decisions D-39 to D-42). On Surface 1 the title, lines 4 and 5, and the mission, lines 15 to 19, are new with issue #19 (PRD A-36, D-43). Issue #21 (2026-12-26) changes lines 6, 7 and 8 of Surface 1, the role on two rows and the location on one (PRD A-40, D-45, D-47), what the first button of Surface 2 opens, at its unchanged address (PRD D-44), and four job titles of Surface 3 (PRD D-46, D-47).

All measurements for images are in view-box units. The header is shown at 400 px on a desktop column, so one unit is one pixel there; on a phone one unit is about 0.75 to 0.8 px.

## Surface 1: the header image

### Choice of size

A README cannot serve one image to phones and another to desktops, so one header has to work at both (PRD decision D-29). The header is drawn for the narrow case: a window 400 units wide, lines of at most 41 characters and 14-unit type. On a 360 px phone it is scaled to roughly 0.75 and its type renders at 10 px or a little more. On a desktop it is shown at its natural size, centred, and reads as a small terminal window above the page.

### Layout

A single window fills the view box of 400 by 486.

| Part | Geometry | Colour role |
|---|---|---|
| Window | `rect` x 0.5, y 0.5, width 399, height 485, corner radius 10, stroke width 1 | fill `window`, stroke `border` |
| Title bar | top 32 units of the window, top corners rounded to radius 10, bottom corners square (one `path`: `M0.5 32V10.5A10 10 0 0 1 10.5 0.5H389.5A10 10 0 0 1 399.5 10.5V32Z`) | fill `bar` |
| Separator | `line` from (0.5, 32) to (399.5, 32), stroke width 1 | stroke `border` |
| Window dots | three `circle`, radius 5, centres (18, 16), (34, 16), (50, 16) | fill `muted` |
| Cursor | `rect` x 32.8, y 448, width 8, height 16 | fill `text` |
| Typing carets | 23 `rect`, each 8 by 16, on the typing grid; see `03-trd.md`, "The schedule" | fill `text` |

Text lines. `x` is the start of the line unless stated. All type is size 14. The line step is 21; a gap of 9 more separates the blocks.

| # | Content | x | y (baseline) | Notes |
|---|---|---|---|---|
| 1 | `amos@nairobi: ~` | 200 | 21 | `text-anchor="middle"`, inside the title bar |
| 2 | `$ whoami` | 16 | 56 | typed |
| 3 | `Amos Bunde` | 16 | 77 | weight 700 |
| 4 | `AI Systems Engineer` | 16 | 98 | 19 characters |
| 5 | `Evals, ML Infrastructure and Reliability` | 16 | 119 | 40 characters |
| 6 | `role` / `Head of Data and Applied AI` | 16 / 116.8 | 149 | key column, value column; the value has 27 characters |
| 7 | `Inkomoko` | 116.8 | 170 | continues line 6 |
| 8 | `location` / `Nairobi, Kenya` | 16 / 116.8 | 191 | one row |
| 9 | `experience` / `12 years building production` | 16 / 116.8 | 212 | |
| 10 | `data and AI systems` | 116.8 | 233 | continues line 9 |
| 11 | `education` / `MSc Distinction, Liverpool` | 16 / 116.8 | 254 | |
| 12 | `John Moores University` | 116.8 | 275 | continues line 11 |
| 13 | `languages` / `English, Swahili` | 16 / 116.8 | 296 | |
| 14 | `$ cat mission.txt` | 16 | 326 | typed |
| 15 | `I build AI systems and measure how they` | 16 | 347 | |
| 16 | `fail. Predictions are written down before` | 16 | 368 | |
| 17 | `any result, and the ones that failed are` | 16 | 389 | |
| 18 | `reported as plainly as the ones that` | 16 | 410 | |
| 19 | `held.` | 16 | 431 | |
| 20 | `$` | 16 | 461 | the cursor follows it |

In lines 2, 14 and 20 the dollar sign is its own `<tspan>`. In lines 2 and 14 each character of the command is its own `<tspan>` on the typing grid (`03-trd.md`, "The typing grid"). The value column at 116.8 is grid column 12.

The title, "AI Systems Engineer · Evals, ML Infrastructure and Reliability", is the owner's and not the resume's (PRD decisions D-39 and D-43). It is set on two rows (lines 4 and 5) without its middle dot, at the positions and in the colours of the title it replaces; the alt text has it whole. Line 5 says "Evals" so that the row fits the window: with "Evaluation" it would have 45 characters, three over the budget below. The role value, "Head of Data and Applied AI, Inkomoko", has 37 characters, seven over the budget of a value, so it is set on lines 6 and 7 and broken after its comma, which is not drawn; the alt text has it whole (PRD decision D-47). The location is the city and country only and takes one row, line 8 (PRD decision D-45). Lines 6 to 13 follow one another at the line step of 21, with no row left empty. The mission of lines 15 to 19 is the owner's own two sentences, given in issue #19 (PRD decision D-39), broken at word spaces so that no line passes 41 characters; its positions, size and colour are those of the mission it replaces.

### Line budget

The fonts in the stack have a character advance between 0.55 and 0.62 of the font size. At 14 units the widest case is 8.68 units per character. Text may not pass x 384.

| Line kind | Starts at | Longest allowed | Longest used | Right edge at worst case |
|---|---|---|---|---|
| Full-width line | 16 | 42 characters | 41 (line 16) | 372 |
| of which line 5, the second title row | 16 | 42 characters | 40 | 363.2 |
| Value in the key and value block | 116.8 | 30 characters | 28 (line 9) | 360 |
| of which the value of line 6, the title of the present role | 116.8 | 30 characters | 27 | 351.2 |
| Key | 16 | 11 characters | 10 (`experience`) | 103, before the value column at 116.8 |
| Window title, centred on 200 | n/a | 30 characters | 15 | spans 135 to 265, clear of the window dots |

Typed characters are placed one by one on the 8.4-unit grid, so a command has the same width in every face. In a face with a narrower advance the letters of a command sit slightly apart, by under one unit.

### Palette

Seven roles per theme. These are the only colours any image may contain (AC-49, AC-44). Contrast is the WCAG ratio, computed for this brief.

Dark (`assets/header-dark.svg`, `assets/btn-*-dark.svg`):

| Role | Value | Against `window` | Against `bar` |
|---|---|---|---|
| `window` | `#161B22` | n/a | n/a |
| `bar` | `#21262D` | n/a | n/a |
| `border` | `#30363D` | decorative | decorative |
| `text` | `#E6EDF3` | 14.64 | 12.88 |
| `prompt` | `#3FB950` | 6.81 | 5.99 |
| `key` | `#79C0FF` | 8.89 | 7.82 |
| `muted` | `#9198A1` | 5.94 | 5.23 |

Light (`assets/header-light.svg`, `assets/btn-*-light.svg`):

| Role | Value | Against `window` | Against `bar` |
|---|---|---|---|
| `window` | `#F6F8FA` | n/a | n/a |
| `bar` | `#EAEEF2` | n/a | n/a |
| `border` | `#D0D7DE` | decorative | decorative |
| `text` | `#1F2328` | 14.84 | 13.55 |
| `prompt` | `#116329` | 6.94 | 6.34 |
| `key` | `#0550AE` | 7.13 | 6.51 |
| `muted` | `#57606A` | 6.00 | 5.48 |

The window colours sit one step away from GitHub's page background in each theme, and the border makes the window edge visible on either. The two colours of the dot motif that the #13 header carried are gone with the motif (PRD decision D-26).

### Colour by line

| Element | Role |
|---|---|
| Line 1, window title | `muted` |
| The `$` in lines 2, 14 and 20 | `prompt` |
| The typed command after `$` | `text` |
| Line 3, the name | `text`, weight 700 |
| Line 4, `AI Systems Engineer` | `text` |
| Line 5, the field | `muted` |
| Keys in lines 6, 8, 9, 11 and 13 | `key` |
| Values in lines 6 to 13, the continued values of lines 7, 10 and 12 among them | `text` |
| Lines 15 to 19, the mission | `text` |
| Window dots | `muted` |
| Typing carets and the cursor | `text` |

Colour never carries meaning on its own: keys are also set apart by their column, and the prompt by the dollar sign.

### Type

`ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace`. No web font. Size 14 throughout. No italics, no underline, no letter-spacing.

### Motion

The header plays one session and stops. The full schedule is in `03-trd.md`, "The schedule"; this section says what it should feel like.

- **A person typing.** Characters arrive one at a time at a steady 70 ms, with a slightly longer beat after a space. A solid block caret, the height of a line, stands where the next character will go and moves as each one lands.
- **Enter, then output.** After the last character the caret rests for a quarter of a second, then the output appears all at once, as a terminal prints it. The output is not typed and does not fade slowly.
- **A pause before the next command.** The second prompt appears with the first output, its caret waits 0.4 seconds, and typing starts again.
- **The end.** After the second output the last prompt appears with the cursor. The cursor goes off once, comes back, and stays. Total time 3.26 seconds.
- **Nothing else moves.** The window and its title bar do not slide, scale or pulse.

### States

| State | What is shown |
|---|---|
| 0 to 0.4 s | Window, title, first prompt, caret after the prompt. |
| 0.4 to 2.66 s | Two rounds of: command typed behind the caret, then its output. |
| 2.66 to 3.26 s | Everything visible. The cursor after the last prompt goes off once and returns. |
| At rest, after 3.26 s | All 20 lines and a steady cursor. No typing caret. This is also the state when styles or animation are not applied. |
| Reduced motion | The at-rest state from the first frame. |
| Dark theme | `header-dark.svg`. |
| Light theme, or no support for the media query | `header-light.svg`. |
| Narrow column | The image scaled to the column width, same aspect ratio. |
| Image not loaded | The alt text of PRD Appendix B. |

There is no hover, focus or pressed state: the header is not interactive and is not wrapped in a link.

## Surface 2: the link bar

Four buttons on one centred row directly under the header: `[ resume.pdf ]` `[ iam-amos.io ]` `[ linkedin ]` `[ orcid ]`.

### One button

| Part | Geometry | Colour role |
|---|---|---|
| Chip | `rect` x 0.5, y 0.5, width W − 1, height 31, corner radius 6, stroke width 1, in a view box of W by 32 | fill `window`, stroke `border` |
| Label | one `text`, size 14, `text-anchor="middle"` at x W ÷ 2, baseline y 21 | brackets `muted`, label `key` |

- The label is an opening bracket, a space, the words in lower case, a space and a closing bracket. The words are in the `key` colour, the blue of the header's keys, which reads as something that can be followed. The brackets are quieter, in `muted`.
- Each button is as wide as its label needs: W is 134, 142, 116 and 90 (PRD Appendix C). All four are 32 high, so the row reads as one control.
- The chip uses the window colour and border of the header, so the bar looks like part of the terminal.
- Shown at W px wide, one unit to one pixel, at every screen width. Buttons are never scaled down.

### Row behaviour

| Column width | Rows |
|---|---|
| 500 px or more (desktop, tablet) | one row of four (482 px of buttons and three spaces) |
| about 285 to 500 px (phones) | `[ resume.pdf ]` `[ iam-amos.io ]`, then `[ linkedin ]` `[ orcid ]`; on the wider phones the third button may join the first row |
| under about 285 px | the first two buttons on separate rows |

The gap between buttons is the one space the browser puts between inline images. Wrapped rows are centred.

### States

| State | What is shown |
|---|---|
| Default | The button in the theme of the page. |
| Keyboard focus | GitHub's own focus ring around the linked image. |
| Hover, pressed | No change in the artwork; the pointer changes as for any link. |
| Image not loaded, or images off | The label (`resume.pdf`, `iam-amos.io`, `linkedin`, `orcid`) as a text link. |
| Reduced motion | No difference; the buttons never move. |

### Content

| Button | Leads to | Why this target |
|---|---|---|
| `[ resume.pdf ]` | GitHub's page for the resume file in `AmosBunde/resume`, at the address the button has always had | the owner's current general resume; GitHub shows the PDF and offers the download. The file name is historical and is kept because existing links use it; the content is the general resume (PRD decision D-44). The page was built from the earlier content of that file (PRD A-20, A-39) |
| `[ iam-amos.io ]` | `https://iam-amos.io` | the owner's site, as printed in the resume |
| `[ linkedin ]` | `https://www.linkedin.com/in/amos-bunde` | as printed in the resume; on 2026-12-23 it showed "Profile Not Found" to a signed-out visitor, an open finding pending the owner's confirmation (PRD A-32), and the target is unchanged |
| `[ orcid ]` | `https://orcid.org/0009-0003-3419-5715` | as printed in the resume |

## Surface 3: the README body

### Order

| Order | Element | What the reader sees |
|---|---|---|
| 1 | Header image | the typed session |
| 2 | Link bar | four buttons |
| 3 | `$ cat summary.txt` | one paragraph: field, the three areas of work, one fact for each, method |
| 4 | `$ ls ./research` | seven studies, one list item each |
| 5 | `$ ls ./infrastructure` | three pieces of infrastructure work, one list item each, each ending with its limit |
| 6 | `$ cat experience.log` | seven roles, newest first, with their bullets |
| 7 | `$ cat stack.txt` | a table of four skill areas |
| 8 | `$ ls ./writing` | three lines on reports, articles and a paper |
| 9 | `$ cat education.txt` | two degrees, languages, and two closed blocks |

Research comes first, as in the resume. The infrastructure work follows it directly, so that the two lists of work are read together and in the same form before the career history (PRD decision D-40).

### Headings

- Each heading is one code span and nothing else. GitHub shows it in monospace on a tinted chip, which reads as a typed command in both themes without any colour of our own.
- `ls` is used where the section is a set of things (studies, pieces of infrastructure work, pieces of writing); `cat` where it is one text.
- The argument names the section in a plain word, so the heading still works as a label when read aloud.
- All seven are level 2. There is no level 1 heading, because GitHub shows the repository name above the README.

### Content

- **Summary.** One paragraph of five sentences, the owner's text of 2026-12-26 and no longer the resume's (PRD decisions D-42 and D-43). The first sentence names the field, AI systems engineering, the statistics background and the 12 years. The second names the three areas of the header's title line in full words: evaluation, ML infrastructure and reliability. The third gives one fact for each, which the reader finds again lower on the page: the evaluation harness and release gate of the clinical system, the platform behind about 250,000 transactions a day, and the timing of deploys, failures and recovery. The fourth names what he studies, and the last is the working method: each study begins with numbered predictions, and its report gives the failed ones the same space as the supported ones. It says this in words of its own and does not repeat the header's mission word for word (AC-59), so a reader who has just read the header is not given the same sentence twice. It is plain, claims nothing the page does not show, and in particular does not claim work on GPU clusters. The tooling sentence of the resume stays out (PRD decision D-23).
- **Research.** One list item per study, in the resume's order: the title in bold, linked to the repository where it is public, then the sentences that carry the headline numbers. Three passages of the resume are left out to keep each item short, and nothing is added:
  1. from the persuasion study, the clause on comparing scores across studies and on small language models used as judges;
  2. from the calcium imaging study, the opening words on building both pipelines and a simulator;
  3. from the reward-gaming study, the first sentence, which describes the environments.

  The other four studies are given whole. The fifth has no link (PRD decision D-25). The repository addresses that the resume prints after each study are not printed; they are the link targets.
- **Infrastructure.** Three list items in the form of the research items: the title in bold and linked, then what was built and what was measured, then the limit. In order: the Cold-Restore benchmark, the GPU fabric congestion simulator, and the fix to Apache Iceberg Rust. The first two titles are the titles of their own pages; the third says what the fix does. Every item ends with a sentence that says how far the result goes: one laptop with small services and nothing about scale; a simulated fabric with no real hardware measured; the order of two lists only. The limit is part of the item, not a footnote, and is not set in italics or in smaller type. The figures are those of the item's own page (PRD A-35) and no figure is rounded up.
- **Experience.** Every role, date, place and bullet of the resume the page was built from, whole. The title of the Aga Khan University role is the one the owner gave in issue #19, `Manager, Data Infrastructure, AIOps and Cloud Engineering` (PRD decision D-39). Four titles are those of issue #21: the present role is `Head of Data and Applied AI` (PRD decision D-47), the Cropnuts role is `Data Analytics and Support Engineer`, and in the "Earlier" line the Redbric Consultancy entry is `Assistant Research Officer` and the Ahero entry `Health Information Systems Assistant` (PRD decision D-46). Two more are those of its amendment (PRD decision D-49): the Zealtech Data Solutions role is `Business Intelligence and Analytics Consultant`, with no `(Contract)` after it, and in the "Earlier" line the Kenya National Examinations Council entry is `Data Systems Analyst (Contract)`, with the word in round brackets after the title and before the comma, as in the Zubale role line. They are set exactly as the titles they replace, with no mark that they changed. A role is one bold line; its bullets follow as a list. The Aga Khan University entry keeps the resume's two groups, "Model evaluation and investigation" and "Leadership and platform", as italic labels. One item is not in the resume's words: the fifth under "Model evaluation and investigation" opens with the owner's outcome-level sentence on the clinical safety fix and then keeps the resume's clause on the judge-free release gate (PRD decision D-37, AC-57). It reads as one sentence with a semicolon, like the item it replaces, and is no longer than it.
- **Stack.** The resume's skills table, less the rows "Writing" (moved to its own section) and the row about research automation (PRD decision D-23).
- **Writing.** The three parts of the resume's "Writing" row as three list items. The words `iam-amos.io` link to the site's writing page.
- **Education.** The two degrees with the dissertation title and mark, then the languages line. The dissertation title is `AI-Driven Workload and Energy Optimization for Exascale Scientific Computing` (PRD decision D-49, AC-62); it follows `Dissertation (77%): ` in plain type, with no quotation marks and no italics, and ends the item with a full stop. "Executive and professional education" (six entries) and "Courses and certifications" (seven entries) are each inside a closed `<details>` block, because together they are longer than everything else in the section and matter to fewer readers.

### States

| State | Behaviour |
|---|---|
| Folded blocks | Both closed on load. Each opens and closes on its own with pointer or keyboard through the browser's `<details>` control. |
| Wide table on a narrow screen | Scrolls sideways inside its own box, as GitHub provides. |
| Links | GitHub's own link colours, focus ring and visited state. The third infrastructure link leaves the owner's account for a pull request in `apache/iceberg-rust`; it is a plain link like the others. |
| A client without `<details>` support | Both blocks shown open, summary first. |

## Accessibility requirements

- The header alt text is the full session written as sentences (PRD Appendix B). It names each command before its output so the structure survives being read aloud.
- Each button's alt text is its label, which is also the visible text without its brackets.
- Inside each header SVG: `role="img"` and a `<title>`. Inside each button SVG: `role="img"` and a `<title>` equal to the label.
- All text colours meet 4.5 to 1 against both backgrounds in both themes (tables above), in the header and on the buttons.
- Motion uses opacity only, ends within 5 seconds, never loops, never flashes more than once, and is removed under `prefers-reduced-motion: reduce`.
- No information is given by colour alone or by motion alone. Everything the typing shows is in the resting picture.
- Headings are real headings at one level, in reading order. No heading is hidden inside a folded block.
- Everything interactive is a link or a `<details>` control with the platform's keyboard support. Buttons are 32 px high and at least 90 px wide.
- Rendered text size in the header is 10 px or more at a 360 px viewport and 14 px on a desktop. The header is never the only carrier of its content.

## What the design deliberately leaves out

- A telephone number, an email address and a contact button (PRD decision D-22).
- Typing that withholds text when animation is not applied. The resting state is the complete header.
- A typing effect made by clipping or sliding a cover across the text. It depends on the width of the reader's font and can cut letters in half.
- A looping session or a cursor that blinks for ever: it would breach the five-second limit.
- A third command listing the studies inside the image. The studies are real text directly below, where their titles can be links.
- A wide header for desktops shown above or below the compact one.
- Red, amber and green window buttons: they add three colours with no meaning.
- Badges, counters, contribution graphs and cards from image services.
- Hover artwork for the buttons, which an image in a README cannot show.
- Any wording, artwork, layout detail or branding taken from another person's page.
