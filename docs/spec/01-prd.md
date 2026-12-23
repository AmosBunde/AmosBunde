# 01 Product requirements: the profile README as a terminal session

Issues: #13, "Redesign the profile README as a terminal session" (delivered in pull request #14), and #15, "Upgrade the profile: typed terminal, command bar, shorter first screen, phone header". This document describes the product after #15. Where #15 changed something that #13 specified, the text says so.

## Problem

The profile README of `AmosBunde/AmosBunde` opened with a serif banner that carried a name and one question. It said nothing about role, location or focus until the fifth paragraph, and its section headings looked like those of any other README. The page also linked one study to a private repository, so a visitor who followed that link got a 404.

Issue #13 turned the page into a shell session: a terminal-window header that answers "who is this" at a glance, and section headings written as commands.

Issue #15 addresses four things that remained after #13:

1. The header appears in five fades. It does not read as someone typing at a terminal.
2. Nothing near the top of the page can be clicked. The addresses shown in the header are part of a picture.
3. The first thing under the header is a long analysis. A visitor has to scroll through a figure and four paragraphs before reaching a list of studies or a way to make contact.
4. The header is 720 units wide. On a phone it is scaled to less than half size and its type renders at about 7 px.

## Users

| User | What they need from the page |
|---|---|
| Visitor on github.com (desktop, light or dark theme) | To learn in a few seconds who the owner is and what he works on, to reach the studies, the writing, the contact page and the career history in one click, then to read further if they wish. |
| Visitor on a phone (GitHub mobile web or app, about 360 px wide) | The same, with a header they can read without zooming, no sideways scrolling and no content that exists only in a picture. |
| Visitor using a screen reader, or with images turned off | The full content of the header as text, command buttons with plain names, and headings that make sense when read aloud. |
| Visitor who has asked the system for reduced motion | A static page. |
| The owner | A README he can still edit as plain Markdown, with no build step and no outside service. |

## Scope

Delivered by #13 and still in force unless amended below:

1. Two header images drawn as a shell window. They show, in this order: `$ whoami` and its answer; a key and value block (role, location, focus, links) with the dot motif from the first banner; `$ cat mission.txt` and its text; `$ ls ./studies/` and seven directory names; a final prompt with a cursor.
2. The README serves those images through `<picture>` with `prefers-color-scheme`, with alt text that carries all of the header's content.
3. Section headings of the README are command-style headings.
4. The hyperlink to `github.com/AmosBunde/Eval-Fleet_training-run-monitor` is removed. The text of that table row stays.
5. `assets/banner-dark.svg` and `assets/banner-light.svg` are deleted.
6. Acceptance tests in Python under `tests/acceptance/`, run by `ci/test-acceptance.sh`.

Added or changed by #15:

7. **Typed header.** New header images `assets/header-dark.svg` and `assets/header-light.svg` replace `assets/terminal-dark.svg` and `assets/terminal-light.svg`, which are deleted. Each of the three commands is typed character by character behind a moving caret, and its output appears after it. Motion is CSS only, runs once, ends within 5 seconds and is removed under `prefers-reduced-motion: reduce`. The text stays real `<text>`.
8. **Compact header.** The new header is 400 units wide and 536 high with 14-unit type, shown 400 px wide at most. It is the only header and is used at every screen width.
9. **Command bar.** Directly under the header, four buttons drawn as `[ studies ]`, `[ writing ]`, `[ contact ]` and `[ cv ]`. Each is a small image in this repository, in a dark and a light version, wrapped in a link.
10. **First screen.** After the command bar: the one-line introduction with the Portfolio, LinkedIn and ORCID links, then a list of three studies taken from the studies table.
11. **Collapsed sections.** The analysis with the distance figure, the full studies table, the failed predictions, the open questions, the technical skills table and the working rules each sit inside a closed `<details>` element under their command heading. The four Background blocks stay as they are.
12. **Inventory check.** The acceptance test that pinned the README body line for line to a baseline copy is withdrawn. In its place the tests check that every recorded fact and every recorded link target is present and that no other link target has appeared.

## Non-goals

- No change to any fact, number, sentence, table row, list item or link target in the README. Issue #15 moves text and repeats three table rows in the first-screen list; it rewrites nothing.
- No new claims, badges, counters, statistics cards or activity widgets.
- No image, font, script or style sheet loaded from outside this repository. No third-party image service.
- No scheduled workflow and no new file under `.github/`.
- No change to `analysis/held-out-distance/` or to its two figures.
- No change to the other files in the repository root (`netlify.toml`, `theme.toml`, `go.mod`, `preview.png`, the notebooks, `academic.Rproj`, `LICENSE.md`).
- No change to the `<summary>` labels inside the Background section.
- No build step, generator script or package manifest at the repository root.
- No text, name, layout or artwork taken from any other person's site.
- No second header for wide screens, and no two headers shown one above the other.
- No hover, focus or pressed artwork for the buttons. An image in a README cannot respond to the pointer; GitHub's own link focus ring applies.
- No change to the pages of `iam-amos.io`. The command bar links to pages that already exist there.

## Assumptions

- A-1. The first baseline was `README.md` at commit `21d3b47a75705e93dcdf5d3831fc3184ef2b1d7e` on `main`: 124 lines, 13,130 bytes, git blob `19290a18817dce61a3554023a29ff0ca2a5bba6c`. Issue #13 was specified against that file. For #15, "existing content" means `README.md` at commit `29e5843` on `main`, the merge of pull request #14.
- A-2. The words in the header that are not in the first baseline come from the brief of issue #13 and are approved by it: "Head of Data and AI, Inkomoko", "Nairobi, Kenya", and "evaluation and measurement, with plans written before experiments". The three link lines are the Portfolio, LinkedIn and ORCID addresses without the scheme.
- A-3. The mission text restates the README: its first sentence is the question in the first banner's alt text, and its second sentence restates "placed every test item at its actual distance from the training data, and drew the curve".
- A-4. The seven names under `$ ls ./studies/` are short labels for the seven rows of the studies table, in table order. They are not repository names, so the header does not print the name of the private repository.
- A-5. The window title `amos@nairobi: ~`, the file names used in headings (`mission.txt`, `held-out-distance.md`, `open-questions.md` and so on) and the pipeline `ls ./studies | head -3` are presentation. They are not claims and no such files need to exist.
- A-6. GitHub renders README Markdown with no author CSS and no JavaScript. It serves an SVG from the repository inside `<img>`, where scripts, links and outside resources do not load, and where a `<style>` element with CSS animation and media queries does apply. GitHub chooses between `<source>` and `<img>` inside `<picture>` by `prefers-color-scheme`.
- A-7. GitHub applies `max-width: 100%` to README images, so an image with a `width` attribute and no `height` shrinks in proportion on a narrow screen.
- A-8. New images get new file names instead of reusing old ones, so that a cached copy of an old image can never be shown in a new slot. This is why the header files are renamed in #15.
- A-9. The complete header is the resting state of the image. A renderer that ignores the style sheet or the animation shows everything, with no caret left behind.
- A-10. Withdrawn by #15. It said that the acceptance tests pin the README body to the baseline. From #15 the tests hold an inventory instead (AC-3). A later edit that removes a recorded fact or changes the set of link targets is a specification change; an edit that rewords other prose is not.
- A-11. Issue #13 changed the anchors of six headings (`#the-studies`, `#predictions-i-got-wrong`, `#open-questions`, `#technical-skills`, `#background` and `#how-i-work` no longer exist). Issue #15 changes no existing heading, so the seven anchors that exist after #13 stay as they are. It adds one heading and therefore one anchor.
- A-12. GitHub builds a heading's anchor by lower-casing the text, dropping punctuation other than hyphens, and turning each space into a hyphen. The heading `$ ls ./studies` has the anchor `#-ls-studies`. This was read from GitHub's rendering of the README on `main` on 2026-12-23.
- A-13. A link to an anchor inside a closed `<details>` element does not open it in every browser. Headings therefore stay outside the `<details>` elements, so that the `[ studies ]` button always lands on a visible heading.
- A-14. GitHub keeps `<a>` around `<picture>`, keeps `<code>` inside `<summary>`, and renders a Markdown table placed after a blank line inside `<details>`. This was checked against GitHub's Markdown rendering on 2026-12-23.
- A-15. A README cannot choose an image by screen width. Only `prefers-color-scheme` is relied on in `<source media>`. One header therefore has to serve every width (decision D-4).
- A-16. At a viewport 360 px wide, GitHub's README column is between about 290 and 330 px wide, depending on the page (profile or repository) and the client.
- A-17. The monospace faces in the font stack have a character advance between 0.55 and 0.62 of the font size.
- A-18. The pages `https://iam-amos.io/writing/`, `https://iam-amos.io/contact/` and `https://iam-amos.io/experience/` exist: each has an `index.html` on `main` of the site's repository, each is listed in the site's `sitemap.xml`, and each answered with status 200 on 2026-12-23. The experience page carries the career history and a link to the résumé file.
- A-19. `fill-opacity` can be animated with CSS on a `<tspan>`, and `opacity` on a `<rect>` or `<g>`. The specification does not rely on `opacity` applied to a `<tspan>`. A trial of this mechanism in Chrome on 2026-12-23 showed the partly typed state with its caret and, with reduced motion, the complete line with no caret. Firefox and Safari are covered by the manual check in AC-20.

## Decisions for issue #15

All dated 2026-12-23. The owner approved the direction of #15 in conversation on that date; the points below are the choices made inside that direction and are open to his correction.

- D-1. **Motion ends within 5 seconds.** The brief allows up to 8 seconds. WCAG 2.2.2 (level A) requires a way to pause any motion that starts by itself and lasts longer than 5 seconds, and an image in a README cannot offer one. The schedule in `03-trd.md` types all three commands at 70 ms a character and ends at 4.92 seconds. Raising the limit to 8 seconds would give a slower pace at the cost of that conformance.
- D-2. **How typing is done.** Each typed character is its own `<tspan>` at a fixed position on an 8.4-unit grid and is revealed by a `fill-opacity` step. The caret is a row of `<rect>` elements, one per position, each shown for its own time slot. Nothing is clipped, moved or masked, so the result does not depend on which monospace face the reader has.
- D-3. **Commands.** The three commands of #13 are kept (`whoami`, `cat mission.txt`, `ls ./studies/`) and none is added.
- D-4. **One compact header for every width.** Trade-off: a header that a phone can read needs lines of about 40 characters, which gives a narrow, tall window. On a desktop it is shown at its natural size, 400 px wide with 14 px type, centred, instead of filling the column as the 720-unit header did. It was preferred to a wide header because the wide one renders at about 7 px on a phone, and to a larger display width (for example 480 px) because that would add about 110 px of height above the first-screen text on a desktop. The display width is one attribute (AC-1) and can be raised later without redrawing.
- D-5. **Header words unchanged.** The header carries the same words as in #13, wrapped to 22 lines instead of 18. Its alt text is unchanged. The dot motif is kept at a smaller size in the top right corner of the window.
- D-6. **Command bar.** Four buttons: `[ studies ]` to the anchor `#-ls-studies`; `[ writing ]` to `https://iam-amos.io/writing/`; `[ contact ]` to `https://iam-amos.io/contact/`; `[ cv ]` to `https://iam-amos.io/experience/`. The experience page was chosen for `[ cv ]` over the résumé file `https://iam-amos.io/assets/docs/Bunde_Resume.pdf` because a page address is stable while a file name changes with each new résumé, and because the page links to the file.
- D-7. **Button alt text.** The alt text is the word on the button without the brackets (`studies`, `writing`, `contact`, `cv`), so that a screen reader says the word and not "left bracket".
- D-8. **Button size and wrapping.** All eight button images are 108 by 32 units and are shown 108 px wide. Four fit on one row from a column width of about 450 px. On a narrower column the row wraps to two rows; the buttons are not shrunk.
- D-9. **The three studies on the first screen** are the first three rows of the studies table, in table order, under the heading `$ ls ./studies | head -3`. Taking the first three makes the heading true and makes no judgement about which studies matter most. Each item is the row's question with its link, followed by the opening sentences of the row's finding, word for word. The full table of seven stays below.
- D-10. **Introduction line kept whole.** The sentence "I am Head of Data and AI at Inkomoko in Nairobi..." and its Portfolio, LinkedIn and ORCID links stay one line, placed directly under the command bar. Who the owner is and how to reach him are then both visible before the studies.
- D-11. **Headings outside, content inside.** Each command heading stays a real heading above its `<details>` element (A-13). The `<summary>` of a section is wording the README already had: the section's own lead-in sentence where it has one, and otherwise the section's plain name from the first baseline in bold. All sections are closed when the page loads.
- D-12. **Inventory in place of the line pin.** AC-3 is replaced as the brief asks. The baseline fixture is withdrawn.
- D-13. **One more HTML tag.** `<code>` is allowed in the README, for `REPORT.md` inside a `<summary>`, where Markdown backticks are not processed.

## Acceptance criteria

Each criterion names how it is tested. "Automated" means a Python test under `tests/acceptance/` that uses only the standard library and pytest and is run by `ci/test-acceptance.sh`. Appendices A to H below are part of the criteria. A criterion marked "amended by #15" replaces the wording it had for #13, and the existing test for it is updated to the wording here.

### README

- **AC-1. Header block (amended by #15).** The first element of `README.md` is `<p align="center">` whose only child is one `<picture>`. The `<picture>` contains exactly one `<source>` with `media="(prefers-color-scheme: dark)"` and `srcset="assets/header-dark.svg"`, followed by exactly one `<img>` with `src="assets/header-light.svg"` and `width="400"` and no `height` attribute. The header `<picture>` is not inside an `<a>`. *Test: automated; parse the HTML at the top of the file.*
- **AC-2. Header alt text.** The `alt` attribute of that `<img>` equals the text in Appendix B, character for character. *Test: automated; string equality.*
- **AC-3. Inventory (replaced by #15).** The README is no longer compared with a baseline copy. Instead: every fact string of Appendix D occurs in `README.md`; every link target of Appendix E occurs in `README.md`; and `README.md` has no link target outside Appendix E. The first part is AC-5 and the other two are AC-6, so AC-3 is met exactly when AC-5 and AC-6 pass and has no test of its own. The test `test_ac3_body_follows_baseline_line_for_line`, its helper and the fixture `tests/acceptance/fixtures/readme-baseline.md` are removed. *Test: automated, through AC-5 and AC-6; and no file exists under `tests/acceptance/fixtures/`.*
- **AC-4. Headings (amended by #15).** The Markdown heading lines of `README.md`, in order, are exactly the eight lines in Appendix H, "Headings". There is no other heading line, and no heading line is inside a `<details>` element. *Test: automated; collect lines that start with `#` outside code fences and compare; check each against the spans of the `<details>` elements.*
- **AC-5. Recorded facts.** Each of the 101 strings in Appendix D occurs in `README.md`. *Test: automated; substring search per string.*
- **AC-6. Links (amended by #15).** The set of link targets in `README.md` (Markdown links and `href` attributes) equals the 28 targets in Appendix E, no more and no fewer. *Test: automated; extract and compare sets.*
- **AC-7. Private repository (amended by #15).** The string `Eval-Fleet_training-run-monitor` occurs nowhere in `README.md` or in any of the ten files `assets/header-*.svg` and `assets/cmd-*.svg`. The table row that begins `| Real regression, or a broken measurement? |` is present and its first cell contains no link. *Test: automated.*
- **AC-8. Images (amended by #15).** `README.md` contains exactly six `<picture>` elements (the header, the four buttons and the distance figure) and no Markdown image syntax. Every `src` and `srcset` value is a relative path, contains no `:` and no leading `/`, and names a file that exists in the repository. Every `<img>` has a non-empty `alt`. *Test: automated.*
- **AC-9. HTML allowed in the README (amended by #15).** The only HTML tags in `README.md` are `p`, `picture`, `source`, `img`, `sub`, `a`, `details`, `summary`, `b` and `code`. No tag has a `style` attribute or an attribute whose name begins with `on`. *Test: automated; tokenise tags outside code spans.*
- **AC-10. Old images removed (amended by #15).** None of `assets/banner-dark.svg`, `assets/banner-light.svg`, `assets/terminal-dark.svg` and `assets/terminal-light.svg` exists, and `README.md` contains neither the string `banner-` nor the string `terminal-`. The folder `assets/` holds exactly ten files: the two header images and the eight button images. *Test: automated.*

### Command bar

- **AC-23. Command bar block (new in #15).** The second element of `README.md`, separated from the header block by one empty line, is `<p align="center">` whose children are exactly four `<a>` elements and nothing else. Taken in order, the four have the `href` values and names of Appendix F. Each `<a>` has no attribute other than `href` and holds exactly one `<picture>`, which contains exactly one `<source>` with `media="(prefers-color-scheme: dark)"` and `srcset="assets/cmd-NAME-dark.svg"`, followed by exactly one `<img>` with `src="assets/cmd-NAME-light.svg"`, `alt="NAME"`, `width="108"` and no `height`, where NAME is the name in Appendix F. *Test: automated; parse the block.*
- **AC-24. Button images (new in #15).** Each of the eight files `assets/cmd-NAME-dark.svg` and `assets/cmd-NAME-light.svg`, for the four names of Appendix F:
  - parses as XML with root `svg` in the SVG namespace, `viewBox="0 0 108 32"`, `role="img"`, no `width` or `height` on the root, and is at most 2,000 bytes;
  - has `<title>` as its first child, with the text NAME;
  - meets every prohibition of AC-12, and in addition has no `style` element, no `class` attribute and no `path` element;
  - has exactly one `<text>`, whose text joined with that of its `<tspan>` children, with white space collapsed, is `[ NAME ]`; its `font-size` is 14, its `font-family` ends with `monospace`, its `text-anchor` is `middle` and its `x` is 54;
  - has exactly one `<rect>`, filled with the `window` colour of its theme and stroked with the `border` colour; the two brackets are filled with `muted` and the word with `key`; no other `fill` or `stroke` value occurs;
  - has the same element sequence and text as the file of the other theme for the same name, differing only in colour values.

  *Test: automated; parametrised over the eight files.*

### First screen and sections

- **AC-25. First-screen block (new in #15).** Between the command bar block and the heading `` ## `$ cat held-out-distance.md` `` the README holds, in this order and with nothing else but empty lines: the introduction line of Appendix G; the heading `` ## `$ ls ./studies | head -3` ``; and a list of exactly three items equal to the three lines of Appendix G. For item n (1 to 3), the linked question equals the first cell of the nth data row of the studies table, link target included, and the text after it is a prefix of that row's second cell that ends with a full stop. This part of the file contains no `<picture>`, no table, no `<details>` and at most 1,300 characters. *Test: automated; compare with Appendix G, then compare each item with the table row read from the same file.*
- **AC-26. Collapsed sections (new in #15).** After the heading `` ## `$ cat held-out-distance.md` ``, every non-empty line of `README.md` is either one of the seven remaining heading lines or lies inside a `<details>` element. There are exactly ten `<details>` elements, none nested in another and none with an `open` attribute, distributed under the headings as in Appendix H, "Sections". Each begins with one `<summary>` whose inner HTML equals the entry in Appendix H. Inside them, counted per section: the distance figure `<picture>` and its `<sub>` caption are in the first; the studies table has seven data rows; the predictions list has four items; the open-questions list has five items; the skills table has eight data rows; the working-rules list has four items. *Test: automated; compute the line spans of `<details>` elements, then count rows and items per span.*

### Header images

AC-11 to AC-18 and AC-22 apply to both `assets/header-dark.svg` and `assets/header-light.svg`.

- **AC-11. Well-formed and sized (amended by #15).** The file exists, parses as XML, has a root element `svg` in the namespace `http://www.w3.org/2000/svg` with `viewBox="0 0 400 536"`, no `width` or `height` on the root, and is at most 40,000 bytes. *Test: automated; `xml.etree.ElementTree` and file size.*
- **AC-12. Nothing executable or external.** The file contains no `script`, `foreignObject`, `image`, `iframe`, `a`, `use`, `animate`, `animateTransform`, `animateMotion` or `set` element; no attribute whose name begins with `on`; no `href` attribute in any namespace; no `url(` other than `url(#`; no `@import` and no `@font-face`; and no occurrence of `http` other than the one SVG namespace declaration. *Test: automated; walk the element tree and search the source text.*
- **AC-13. Text content (amended by #15).** The file contains exactly 22 `<text>` elements. Taking each in document order, joining its text and that of its `<tspan>` children, collapsing runs of white space and trimming, gives exactly the 22 lines of Appendix A. No glyph is drawn as a `path`: the file contains no `path` element other than at most one that draws the title bar. The file contains no `clipPath`, `mask`, `filter`, `pattern`, `defs`, `symbol`, `linearGradient` or `radialGradient` element. *Test: automated.*
- **AC-14. Legible type (amended by #15).** Font and colour are set with presentation attributes, not in the style sheet. Every `font-size` value in the file is a plain number of at least 14. Every `font-family` value ends with the generic family `monospace`. Every `x` on a `<text>` or `<tspan>` is between 16 and 384, and every `y` between 0 and 536. No `<text>` or `<tspan>` and none of their ancestors has an `opacity`, `fill-opacity`, `visibility` or `display` attribute. The only elements in the file with an `opacity` attribute are the `<rect>` elements of class `caret` (AC-22), and no element has a `fill-opacity`, `visibility`, `display` or `style` attribute. *Test: automated.*
- **AC-15. Colour (amended by #15).** Every `fill` and `stroke` value in the file is `none` or one of the nine colours of that theme's palette in `05-design-brief.md`, section "Palette". The effective fill of every `<text>` and `<tspan>` (its own `fill`, or the nearest ancestor's) is one of the four text roles: `text`, `prompt`, `key`, `muted`. The fill of every `<rect>` of class `caret` or `cursor` is the `text` colour. Each of the four text colours has a WCAG contrast ratio of at least 4.5 to 1 against both the `window` and the `bar` colour of the same theme. *Test: automated; resolve fills by walking ancestors and compute contrast from the palette constants.*
- **AC-16. Motion (amended by #15).** The file has one `<style>` element. It contains `@media (prefers-reduced-motion: reduce)` enclosing a rule for `*` that declares `animation: none !important`. Outside that block and outside `@keyframes`, every declaration is one of the longhand properties `animation-name`, `animation-duration`, `animation-delay`, `animation-timing-function`, `animation-fill-mode` and `animation-iteration-count`; the `animation` shorthand is not used. The word `infinite` does not occur and every `animation-iteration-count` is `1`. The largest `animation-delay` plus the largest `animation-duration` is at most 5 seconds. `@keyframes` blocks change `opacity` and `fill-opacity` only. *Test: automated; a small parser for the style sheet text.*
- **AC-17. Accessible name inside the image (amended by #15).** The root has `role="img"`. Its first child is `<title>` with the text `Terminal session: Amos Bunde`. The group that holds the dot motif has `aria-hidden="true"` and holds 150 `<circle>` elements. *Test: automated.*
- **AC-18. Theme parity (amended by #15).** The two files have the same sequence of element names, the same attributes other than colour, and the same text content. They differ only in colour values. *Test: automated; compare the two trees with `fill` and `stroke` values masked.*
- **AC-22. Typed commands (new in #15).** In this criterion a command is the text after `$ ` in lines 2, 11 and 17 of Appendix A (`whoami`, `cat mission.txt`, `ls ./studies/`), a position is a zero-based index into that text with spaces counted, and a delay is the number in an element's `at-N` class, in milliseconds.
  - *Classes.* Every `at-N` class used in the file has a style rule `.at-N` whose only declaration sets `animation-delay` to N milliseconds, and every `for-N` class a rule `.for-N` whose only declaration sets `animation-duration` to N milliseconds. No element has more than one `at-` class or more than one `for-` class.
  - *Keys.* Every character of a command other than a space is the only content of its own `<tspan>` of class `key`. The file has exactly 32 such elements (6, 14 and 12) and no other element of class `key`. Each has one `at-` class and no `for-` class, and an `x` equal to 16 + 8.4 × (2 + position), within 0.05. In document order the 32 delays increase strictly.
  - *Carets.* The file has exactly 37 `<rect>` elements of class `caret`: for each command of length n, one for each position 0 to n, with `x` equal to 16 + 8.4 × (2 + position) within 0.05, `width="8"`, `height="16"`, `y` equal to the `y` of the command's `<text>` minus 13, and `opacity="0"`. Each has one `at-` class and one `for-` class. In document order the carets tile the time from 0 to the delay of the third output group: the first has delay 0, and each caret's delay plus its duration equals the delay of the next caret, or for the last caret the delay of the third output group. For every key at position j, the caret at position j + 1 of the same command has the same delay.
  - *Outputs.* The file has exactly three `<g>` elements of class `out`, each with one `at-` class and no `for-` class. Every `<text>` other than lines 1, 2, 11 and 17, and the dot motif, has exactly one of them as an ancestor: lines 3 to 10 and the motif in the first, lines 12 to 16 in the second, lines 18 to 22 in the third. The `$` of lines 11 and 17 is a `<tspan>` of class `ps` with the same delay as the first and the second output group. The `$` of line 2 has no class. The delay of output group n is greater than the delay of the last key of command n, and for n below 3 it is less than the delay of the first key of command n + 1.
  - *Cursor.* The file has exactly one `<rect>` of class `cursor`. It is inside the third output group, has no `opacity` attribute, has the same delay as that group and one `for-` class.
  - *Pace.* The first key has a delay of at least 200. Within a command, the delays of successive keys differ by 40 to 250. From the last key of a command to its output group is 150 to 600. From an output group to the first key of the next command is 200 to 800.

  *Test: automated; read classes from the element tree and times from the parsed style sheet.*

### Rendering on GitHub

AC-19 to AC-21 and AC-27 are checked by eye on the GitHub page of the branch and recorded in the pull request.

- **AC-19. Light, dark and narrow (amended by #15).** The header shows the light image in the light theme and the dark image in the dark theme; in each, after the motion has ended, all 22 lines of Appendix A are visible, no line runs outside the window and no text overlaps the dot motif. The four buttons show in the matching theme, in the order of Appendix F, on one row on a desktop. At a viewport 360 px wide: the page does not scroll sideways; the header image is at least 286 px wide, so that its 14-unit type renders at 10 px or more, and every line can be read without zooming; the buttons are each fully visible at 108 px wide on at most two rows; and every table, once its section is opened, scrolls inside its own box. *Test: manual; three screenshots (light desktop, dark desktop, 360 px) attached to the pull request, with the measured width of the header image at 360 px.*
- **AC-20. Typing, reduced motion and no motion (amended by #15).** Without a reduced-motion setting, a fresh load of the branch page shows each command typed one character at a time behind a caret, with its output appearing after it, in the order `whoami`, `cat mission.txt`, `ls ./studies/`; all motion has stopped 5 seconds after the image appears; nothing repeats; and no caret remains other than the cursor after the last prompt. With the operating system or the browser set to prefer reduced motion (`prefers-reduced-motion: reduce`), a fresh load shows the complete header at once with a steady cursor, and that picture is identical to the resting picture without the setting. This is checked in a Chromium browser and in Firefox, and in Safari if one is at hand. *Test: manual; one screenshot with the setting on, one screen recording or timed note with it off, and the list of browsers used. Method: use the reduced-motion setting of the operating system or of the browser itself, not DevTools media emulation, which does not reach an SVG shown inside `<img>`.*
- **AC-21. Headings render as headings (amended by #15).** On the same page each of the eight headings shows as a heading with the command in monospace, the dollar sign is visible, the vertical bar in the first heading is visible, and no heading is rendered as mathematics or as a table. *Test: manual; visible in the screenshots for AC-19.*
- **AC-27. Buttons and sections work (new in #15).** On the branch page: `[ studies ]` moves the page to the heading `$ ls ./studies`; `[ writing ]`, `[ contact ]` and `[ cv ]` open the writing, contact and experience pages of `iam-amos.io`, and each loads; each button can be reached with the Tab key, shows a focus ring and is announced by its word. Each of the ten sections is closed on load, opens and closes with a click and with the keyboard, and shows its full content when open; the distance figure appears in the theme of the page when its section is opened. *Test: manual; a note in the pull request listing the four targets reached and the ten sections opened.*

## Appendix A: the 22 text lines of the header

Amended by #15: the words are those of #13, wrapped for a window 400 units wide. In document order. A double space in the source may separate columns; after collapsing white space each line reads as below.

| # | Line |
|---|---|
| 1 | `amos@nairobi: ~` |
| 2 | `$ whoami` |
| 3 | `Amos Bunde` |
| 4 | `role Head of Data and AI, Inkomoko` |
| 5 | `location Nairobi, Kenya` |
| 6 | `focus evaluation and measurement, with` |
| 7 | `plans written before experiments` |
| 8 | `links iam-amos.io` |
| 9 | `linkedin.com/in/amos-bunde` |
| 10 | `orcid.org/0009-0003-3419-5715` |
| 11 | `$ cat mission.txt` |
| 12 | `How wrong is a test set that sits next` |
| 13 | `to its training data?` |
| 14 | `Place every test item at its distance` |
| 15 | `from the training data, then draw the` |
| 16 | `curve.` |
| 17 | `$ ls ./studies/` |
| 18 | `crop-maps/ novel-view-3d/` |
| 19 | `reward-gaming/ eval-monitor/` |
| 20 | `runtime-simulator/ regenerated-benchmark/` |
| 21 | `honest-abstention/` |
| 22 | `$` |

## Appendix B: alt text of the header image

Unchanged by #15. One line, no line breaks, no double quotation marks:

```text
Terminal window. $ whoami: Amos Bunde. role: Head of Data and AI, Inkomoko. location: Nairobi, Kenya. focus: evaluation and measurement, with plans written before experiments. links: iam-amos.io, linkedin.com/in/amos-bunde, orcid.org/0009-0003-3419-5715. $ cat mission.txt: How wrong is a test set that sits next to its training data? Place every test item at its distance from the training data, then draw the curve. $ ls ./studies/: crop-maps, novel-view-3d, reward-gaming, eval-monitor, runtime-simulator, regenerated-benchmark, honest-abstention.
```

## Appendix C: the eight edits of issue #13 (record only)

This appendix records what #13 changed in the first baseline (A-1). From #15 no criterion refers to it: the headings are fixed by Appendix H and the content by Appendices D and E.

| Edit | Baseline line | Baseline text | Text after #13 |
|---|---|---|---|
| C-1 | inserted before line 6 | (none) | ``## `$ cat held-out-distance.md` `` |
| C-2 | 23 | `## The studies` | ``## `$ ls ./studies` `` |
| C-3 | 37 | `### Predictions I got wrong` | ``### `$ cat predictions-i-got-wrong.md` `` |
| C-4 | 46 | `## Open questions` | ``## `$ cat open-questions.md` `` |
| C-5 | 54 | `## Technical skills` | ``## `$ cat technical-skills.md` `` |
| C-6 | 67 | `## Background` | ``## `$ ls ./background` `` |
| C-7 | 119 | `## How I work` | ``## `$ cat how-i-work.md` `` |
| C-8 | 32 | first cell linked to the private repository | `Real regression, or a broken measurement?` as plain text |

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

## Appendix E: the 28 link targets

Amended by #15. The first 25 are the targets the README had after #13. The last three are added by the command bar (Appendix F); its fourth target, `https://iam-amos.io/writing/`, was already in the list.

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
#-ls-studies
https://iam-amos.io/contact/
https://iam-amos.io/experience/
```

## Appendix F: the command bar

New in #15. In this order (AC-23, AC-24).

| # | Name (alt text, `<title>`) | Text drawn on the button | `href` | Image files |
|---|---|---|---|---|
| 1 | `studies` | `[ studies ]` | `#-ls-studies` | `assets/cmd-studies-dark.svg`, `assets/cmd-studies-light.svg` |
| 2 | `writing` | `[ writing ]` | `https://iam-amos.io/writing/` | `assets/cmd-writing-dark.svg`, `assets/cmd-writing-light.svg` |
| 3 | `contact` | `[ contact ]` | `https://iam-amos.io/contact/` | `assets/cmd-contact-dark.svg`, `assets/cmd-contact-light.svg` |
| 4 | `cv` | `[ cv ]` | `https://iam-amos.io/experience/` | `assets/cmd-cv-dark.svg`, `assets/cmd-cv-light.svg` |

## Appendix G: the first-screen block

New in #15 (AC-25). Every word is in the README after #13: the introduction line is unchanged, and each list item is the first cell of a studies-table row followed by the opening of its second cell.

The introduction line:

```text
I am Head of Data and AI at Inkomoko in Nairobi, with twelve years in data, machine learning and platform engineering. [Portfolio](https://iam-amos.io) | [LinkedIn](https://www.linkedin.com/in/amos-bunde) | [ORCID](https://orcid.org/0009-0003-3419-5715)
```

The three list items:

```text
- [How much does a random split overstate crop-map accuracy?](https://github.com/AmosBunde/crop-map-spatial-validation) Macro-F1 fell from 0.29 to 0.21 when a whole image tile was held out instead of random fields (3,286 fields, Busia County, Kenya).
- [Does the usual held-out-view test flatter a 3D reconstruction?](https://github.com/AmosBunde/Novel-View_3D-reconstruction-evaluation) Holding out a whole patch of viewing directions cost 1.9 dB of PSNR, while depth error rose only 3%.
- [If an agent learns to game one grader, does it game another?](https://github.com/AmosBunde/Reward-Gaming_RL-safety-environments) Agents trained to game three exploit types gamed an unseen fourth in 20% of episodes. Agents trained without exploits never did.
```

## Appendix H: headings, sections and summaries

Amended by #15 (AC-4, AC-26).

Headings: the eight heading lines of the README, in order. Each is the hash marks, one space and one code span, with nothing after the closing backtick. The first is new in #15; the other seven are unchanged.

```text
## `$ ls ./studies | head -3`
## `$ cat held-out-distance.md`
## `$ ls ./studies`
### `$ cat predictions-i-got-wrong.md`
## `$ cat open-questions.md`
## `$ cat technical-skills.md`
## `$ ls ./background`
## `$ cat how-i-work.md`
```

Sections: the `<details>` elements under each heading, in order, with the inner HTML of each `<summary>` and what the element holds. "Lead-in" means the sentence that opened the section after #13; it moves into the summary and is not repeated inside.

| # | Under the heading | Inner HTML of `<summary>` | Holds |
|---|---|---|---|
| 1 | `$ cat held-out-distance.md` | `A model is usually scored on test data that sits next to its training data: neighbouring fields, neighbouring camera positions, workloads of the same size.` | The rest of the opening paragraph, beginning "Deployment asks for something further away."; the distance figure; its caption; the three paragraphs that begin "**Every predictor fitted directly**", "**The test.**" and "**What it means, and does not.**" |
| 2 | `$ ls ./studies` | `Each is small and complete: a plan written before the experiments ran, tests, committed result files, and a <code>REPORT.md</code> that says which predictions failed.` | The studies table: header, separator and seven rows |
| 3 | `$ cat predictions-i-got-wrong.md` | `I keep these in the reports, because a write-up with no failed predictions usually means the predictions were written afterwards.` | The four predictions |
| 4 | `$ cat open-questions.md` | `<b>Open questions</b>` | The five open questions |
| 5 | `$ cat technical-skills.md` | `<b>Technical skills</b>` | The skills table: header, separator and eight rows |
| 6 | `$ ls ./background` | `<b>Production systems I have led</b>` | Unchanged |
| 7 | `$ ls ./background` | `<b>Open source</b>` | Unchanged |
| 8 | `$ ls ./background` | `<b>Writing</b>` | Unchanged |
| 9 | `$ ls ./background` | `<b>Learning log: what I studied and what I made with it</b>` | Unchanged |
| 10 | `$ cat how-i-work.md` | `<b>How I work</b>` | The four working rules |
