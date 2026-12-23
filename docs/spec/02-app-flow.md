# 02 Flows

The product is one rendered page, the profile README, and ten image files. There is no server of ours, no form and no stored state. The flows below cover what a visitor sees, what GitHub's renderer does with the files, and how a change reaches `main`. Criteria are those of `01-prd.md`. This document was amended for issue #15 on 2026-12-23: F-1 to F-9 were updated and F-10 to F-12 are new.

## F-1. Visitor opens the profile, desktop, light theme

1. The visitor opens `github.com/AmosBunde`.
2. GitHub renders `README.md` from `main` into the profile page.
3. The browser evaluates the first `<picture>`. The `<source>` media query `(prefers-color-scheme: dark)` does not match, so it requests `assets/header-light.svg`.
4. The image is shown 400 px wide, centred in the column, 536 px high (AC-1, AC-11).
5. The session plays once (AC-16, AC-22, AC-20). Times are from the moment the image appears:
   1. At 0 seconds the window, its title and the first prompt are visible, with a caret after the prompt.
   2. From 0.40 to 0.75 seconds `whoami` is typed, one character every 70 ms, the caret moving ahead of the text.
   3. At 1.00 second the output appears: the name, the dot motif and the role, location, focus and links lines. The second prompt appears with it, with the caret.
   4. From 1.40 to 2.48 seconds `cat mission.txt` is typed, with a longer step after the space.
   5. At 2.73 seconds the five mission lines appear, and the third prompt with the caret.
   6. From 3.13 to 4.07 seconds `ls ./studies/` is typed.
   7. At 4.32 seconds the four lines of directory names appear, then the last prompt with the cursor. The cursor goes off once for 0.3 seconds and is back on at 4.92 seconds. Nothing moves after that.
6. Under the header the visitor sees the command bar: `[ studies ]`, `[ writing ]`, `[ contact ]`, `[ cv ]` on one row (AC-23).
7. Under the bar the visitor reads the introduction line with the Portfolio, LinkedIn and ORCID links, then the heading `$ ls ./studies | head -3` and three studies, each a linked question and its finding (AC-25).
8. Below that the visitor sees the seven section headings. Under each is a closed block showing one summary line, or four under `$ ls ./background` (AC-26). Nothing else is on the page until a block is opened (F-11).

Failure path: the visitor arrives through an outside link that ends in an anchor of a first-baseline heading (`#the-studies`, `#predictions-i-got-wrong`, `#open-questions`, `#technical-skills`, `#background` or `#how-i-work`). Those anchors have not existed since #13, so the page opens at the top. The anchors created by #13 (for example `#-ls-studies`) are unchanged by #15 and still work (assumption A-11 of the PRD).

## F-2. Visitor opens the profile, dark theme

1. Steps 1 and 2 of F-1.
2. The media query matches, so the browser requests `assets/header-dark.svg`, and the dark version of each button.
3. The rest is as F-1 from step 4. The two header images have the same layout, text and timing (AC-18), and each pair of button images the same layout and text (AC-24), so only colour differs.

Failure path: the visitor switches theme while the page is open. The browser re-evaluates each `<picture>` and swaps the images; the session plays once more for the newly loaded header. Nothing else changes.

## F-3. Visitor on a narrow screen (about 360 px)

1. GitHub renders the README in a column between about 290 and 330 px wide (assumption A-16).
2. GitHub's image rule `max-width: 100%` shrinks the header from 400 px to the column width. With no `height` attribute the height shrinks in proportion (AC-1).
3. Type in the image is 14 units high in a 400-unit view box, so on a 328 px column it renders at about 11.5 px and on a 290 px column at about 10 px. Every line can be read without zooming (AC-19). The session plays as in F-1.
4. The buttons keep their 108 px width. Two or three fit on the first row and the rest wrap to a second row, centred (decision D-8, AC-19). Each is 32 px high, which meets the 24 px minimum target size.
5. The introduction line and the three studies are ordinary text and wrap to the column.
6. A table inside an opened section that is wider than the column scrolls sideways inside its own box. The page itself does not scroll sideways (AC-19).

Failure path: the column is narrower than 286 px (a very small phone, or a client with wide margins). The header still fits and is complete, with type below 10 px. Nothing in the image is needed to use the page: the introduction line states the same identity in real text, the buttons and links are real links, and the studies listed in the image are rows of the studies table.

## F-4. Visitor with reduced motion

1. The visitor's system reports `prefers-reduced-motion: reduce`.
2. The media query inside the header SVG matches and sets `animation: none` on every element.
3. Every typed character and every output line has no hiding rule of its own, so all 22 lines show at once. Every typing caret carries `opacity="0"` as an attribute, so none shows. The cursor after the last prompt shows and is steady (AC-14, AC-16, AC-20, AC-22).
4. The buttons have no motion in any setting (AC-24).

## F-5. Visitor with a screen reader, or with images off

1. The reader reaches the header image and announces its alt text: the whole terminal session as sentences (AC-2, Appendix B of the PRD). The typing is not announced, because the image is one `<img>`.
2. It reaches the command bar and announces four links by their words: "studies", "writing", "contact", "cv" (AC-23, decision D-7).
3. It reads the introduction line and its three links, then the heading and the list of three studies.
4. It reads each later heading as a heading at its level. A heading is one code span, so the reader speaks, for example, "dollar l s dot slash studies" or "l s studies" depending on its punctuation setting; the words that name the section are kept in every heading.
5. Under each heading it finds a disclosure control whose name is the summary: a sentence of the README or the plain name of the section (Appendix H of the PRD). The control reports that it is collapsed. Activating it exposes the content.
6. With images off, the browser shows the alt text in place of the header, and the four words in place of the buttons, still as links. The distance figure shows its own alt text when its section is opened.

## F-6. GitHub's renderer handles the files

1. Markdown: GitHub sanitises the README HTML. Tags outside its allow list, `style` attributes and event attributes would be removed without notice. The README uses only the ten tags of AC-9, all of which GitHub keeps (assumption A-14), so nothing is removed.
2. Headings: a heading whose text is a code span renders as a heading with monospace text. The dollar sign and the vertical bar are inside the code span, so GitHub's mathematics syntax and its table syntax do not apply (AC-21).
3. Images: GitHub serves the ten SVG files from the repository and the browser loads each through `<img>`. In that mode the browser runs no script, follows no link and fetches no outside resource. The files contain none of those things in any case (AC-12, AC-24).
4. Styles in the header SVG: the `<style>` element applies, including `@keyframes` and the reduced-motion media query.
5. Linked images: an `<img>` that is inside an `<a>` keeps that link, so each button leads to its target (assumption A-14).
6. Collapsed sections: content after an empty line inside `<details>` is rendered as Markdown, so the tables, lists, bold text and links inside behave as they did outside.

Failure paths:

- The renderer or a client drops the `<style>` element or ignores animation (some mobile clients rasterise SVG). The resting state of every line is fully visible, the typing carets are hidden by an attribute and no rule outside `@keyframes` hides anything, so the complete header is shown, static (AC-14, AC-16, AC-22).
- A browser does not animate `fill-opacity` on `<tspan>`. The characters of each command are then visible from the start while the caret still crosses them, and the outputs still appear in turn. The header is complete at the end. This would fail AC-20 for that browser and is recorded there.
- The client does not support `<picture>` media queries. It falls back to each `<img>`, the light image. The light header and the light buttons have their own background and border, so they are legible on a dark page.
- An image fails to load. Its alt text is shown; for a button the alt text is still a link (F-5 step 6).
- A monospace font named in the stack is missing. The next family in the stack is used, ending at the generic `monospace`. Line lengths are capped (see `05-design-brief.md`, "Line budget") so that the widest common monospace face still fits inside the window. Typed characters and carets sit on a fixed grid, so they stay aligned with each other in any face.

## F-7. Visitor follows a link in the text

1. The visitor selects any link in the README text.
2. Every target is one of the 28 in Appendix E of the PRD (AC-6): the owner's site, LinkedIn, ORCID, public GitHub repositories and issue pages, the `analysis/held-out-distance/` folder in this repository, and the anchor `#-ls-studies`.
3. The row "Real regression, or a broken measurement?" has no link, so the visitor cannot reach the private repository's 404 page from the README (AC-7).

Failure path: a public target is later made private or removed by its owner. That is outside this change; the link set is pinned by AC-6 so any later edit is deliberate.

## F-8. Owner edits the README later

1. The owner edits `README.md` as Markdown on a branch.
2. `ci/test-acceptance.sh` runs in the Checks workflow.
3. If the edit rewords prose without touching a recorded fact, a link, a heading, a summary or the first-screen block, every test passes. This is the purpose of replacing the line pin (AC-3).
4. If the edit removes or alters a recorded fact, AC-5 fails and names the string. The owner either restores it or changes Appendix D through a specification change in the same pull request.
5. If the edit adds, removes or changes a link target, AC-6 fails and names the target.
6. If the edit changes a row among the first three of the studies table without changing the first-screen list to match, or the reverse, AC-25 fails (F-12).
7. If the edit adds an outside image, a disallowed tag, a heading, or content outside the `<details>` elements, AC-8, AC-9, AC-4 or AC-26 fails and names the offending value.

## F-9. Delivery of a change

For #13 this flow ran on the branch `13-terminal-profile` and ended with pull request #14; its record is in `06-implementation-plan.md`, T-1 to T-15. For #15 it runs on the branch `15-profile-upgrade`:

1. Specification: the six documents in `docs/spec/` are amended and committed with the prefix `[spec]`. `ci/check-spec.sh` and `ci/check-paths.sh origin/main` pass. The changed sections are listed in a comment on issue #15.
2. Tests: the acceptance tests are updated to the amended criteria and committed under `tests/acceptance/` with the prefix `[test]`. The baseline fixture and the line-pin test are removed. At this point the tests fail, because the new images and the new README do not exist yet.
3. Implementation: the ten SVG files, the README and the removal of the two old header images are committed with the prefix `[impl]`. `ci/test-acceptance.sh` passes.
4. The Checks workflow runs path rules, the specification gate, unit tests and acceptance tests on the branch. No workflow file is added or changed.
5. The owner views the branch page on GitHub, records the evidence for AC-19, AC-20, AC-21 and AC-27 in the pull request, and merges.

Failure paths:

- A commit touches a path its prefix does not allow. `ci/check-paths.sh` reports the commit and the path, and the commit is redone with the right prefix or split.
- An automated criterion fails after implementation. The implementation is corrected; the tests and the specification are not edited to fit it.
- A manual criterion fails on the branch page: a line overruns the window in the reader's default monospace face, the typing reads too fast or too slow, or a browser shows a caret at rest. The SVG is corrected within the limits of AC-11 to AC-18 and AC-22, in both themes alike, and the evidence is retaken. If the pace cannot be made to read well inside the ranges of AC-22 and the 5 seconds of AC-16, that is a question for the owner (decision D-1), raised on the issue.
- A button target does not load when checked for AC-27. The site is corrected, or the target is changed through a specification change to Appendix E and Appendix F of the PRD. The README is not merged with a dead button.

## F-10. Visitor uses the command bar

1. The visitor selects `[ studies ]`. The browser moves the page to the heading `$ ls ./studies` in the same README. Under it the visitor sees the summary of the studies section and opens it to see the table of seven (F-11).
2. The visitor selects `[ writing ]`. The browser opens `https://iam-amos.io/writing/`.
3. The visitor selects `[ contact ]`. The browser opens `https://iam-amos.io/contact/`.
4. The visitor selects `[ cv ]`. The browser opens `https://iam-amos.io/experience/`, which carries the career history and a link to the résumé file.
5. With a keyboard, the four buttons are reached with the Tab key in the same order, each shows GitHub's focus ring, and Enter follows the link (AC-27).

Failure paths:

- The anchor does not match because GitHub changes how it builds anchors. The page stays at the top. This is caught by the manual check of AC-27 on the branch page and would be corrected through Appendix E and Appendix F of the PRD.
- The README is read somewhere that does not build heading anchors (a plain Markdown viewer). `[ studies ]` does nothing there; the other three buttons work, and the studies are a short scroll below.
- A site page is moved or removed later. The button leads to the site's 404 page. The targets are pinned by AC-6 and AC-23, so the correction is a deliberate specification change.

## F-11. Visitor opens a collapsed section

1. The visitor selects a summary line, with the pointer or with Enter or Space when it has focus.
2. The browser's own `<details>` control opens the block and shows its content: for `$ cat held-out-distance.md`, the rest of the opening paragraph, the distance figure in the theme of the page, its caption and the three paragraphs; for `$ ls ./studies`, the table of seven; and so on as listed in Appendix H of the PRD.
3. Selecting the summary again closes the block. Each block opens and closes on its own; the four Background blocks behave as before.

Failure paths:

- A client does not support `<details>`. It shows every block open, with the summary as a first line. All content is visible and in order.
- The visitor uses the browser's find-in-page for a word inside a closed block. Some browsers open the block to show the match and some do not. No content is lost either way; the word is found once the block is open.
- The distance figure fails to load inside its block. Its alt text, which states every number in the figure, is shown.

## F-12. The first-screen list and the table drift apart

1. A later edit changes the wording or the link of one of the first three rows of the studies table.
2. `ci/test-acceptance.sh` fails on AC-25, because the list item is no longer the row's question followed by a prefix of its finding.
3. The owner updates the list item to match the row and updates Appendix G of the PRD in the same pull request. The same applies if the rows are reordered, since the list is defined as the first three rows in table order (decision D-9).
