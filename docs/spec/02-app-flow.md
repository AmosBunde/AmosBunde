# 02 Flows

The product is one rendered page, the profile README, and two image files. There is no server of ours, no form and no stored state. The flows below cover what a visitor sees, what GitHub's renderer does with the files, and how a change reaches `main`. Criteria are those of `01-prd.md`.

## F-1. Visitor opens the profile, desktop, light theme

1. The visitor opens `github.com/AmosBunde`.
2. GitHub renders `README.md` from `main` into the profile page.
3. The browser evaluates the first `<picture>`. The `<source>` media query `(prefers-color-scheme: dark)` does not match, so it requests `assets/terminal-light.svg`.
4. The image is shown 720 px wide, centred in the column, with its height following from the 720 by 528 view box.
5. Over about two seconds the five blocks of the terminal appear in order: `$ whoami` and the name; the key and value block with the dot motif; `$ cat mission.txt` and its three lines; `$ ls ./studies/` and its two lines; the last prompt. The cursor then blinks three times and stays on. All motion has ended five seconds after load (AC-16, AC-20).
6. Below the header the visitor reads the heading `$ cat held-out-distance.md`, the opening paragraph, the distance figure and the paragraphs after it, the one-line introduction with the Portfolio, LinkedIn and ORCID links, and then the sections under their command headings in the baseline order (AC-3, AC-4).

Failure path: the visitor arrives through an outside link that ends in an anchor of a baseline heading (`#the-studies`, `#predictions-i-got-wrong`, `#open-questions`, `#technical-skills`, `#background` or `#how-i-work`). The rewritten headings have different generated anchors, so the old anchor matches nothing and the page opens at the top, on the header. The visitor reaches the section by scrolling; the section words are kept in every heading so it can be recognised (assumption A-11 of the PRD).

## F-2. Visitor opens the profile, dark theme

1. Steps 1 and 2 of F-1.
2. The media query matches, so the browser requests `assets/terminal-dark.svg`.
3. The rest is as F-1 from step 4. The two images have the same layout and text (AC-18), so only colour differs.

Failure path: the visitor switches theme while the page is open. The browser re-evaluates `<picture>` and swaps the image; the reveal plays once more for the newly loaded file. Nothing else changes.

## F-3. Visitor on a narrow screen (about 360 px)

1. GitHub renders the README in a column narrower than 720 px.
2. GitHub's image rule `max-width: 100%` shrinks the header to the column width. With no `height` attribute the height shrinks in proportion (AC-1).
3. Body text in the image is 16 units high in a 720-unit view box, so on a 360 px column it renders at about 8 px. It is small but complete, and nothing in the image is needed to use the page, because step 4 follows.
4. Directly below the header the README states the same identity in real text ("I am Head of Data and AI at Inkomoko in Nairobi...") with live links. The studies listed in the image are the rows of the studies table.
5. Tables wider than the column scroll sideways inside their own box, as they do in the baseline. The page itself does not scroll sideways (AC-19).

## F-4. Visitor with reduced motion

1. The visitor's system reports `prefers-reduced-motion: reduce`.
2. The media query inside the SVG matches and sets `animation: none` on every element.
3. The header appears complete at once, with the cursor shown and steady (AC-16, AC-20).

## F-5. Visitor with a screen reader, or with images off

1. The reader reaches the header image and announces its alt text: the whole terminal session as sentences (AC-2, Appendix B of the PRD).
2. It then reads each heading as a heading at its level. A heading is one code span, so the reader speaks, for example, "dollar l s dot slash studies" or "l s studies" depending on its punctuation setting; the words that name the section (`studies`, `predictions-i-got-wrong`, `open-questions`, `technical-skills`, `background`, `how-i-work`) are kept in every heading so that the section can be recognised either way.
3. With images off, the browser shows the alt text in place of the header. The distance figure shows its own alt text, which is unchanged.

## F-6. GitHub's renderer handles the files

1. Markdown: GitHub sanitises the README HTML. Tags outside its allow list, `style` attributes and event attributes would be removed without notice. The README uses only tags the baseline already uses, plus `<p align="center">` (AC-9), so nothing is removed.
2. Headings: a heading whose text is a code span renders as a heading with monospace text. The dollar sign is inside the code span, so GitHub's mathematics syntax, which is triggered by dollar signs in ordinary text, does not apply (AC-21).
3. Images: GitHub serves `assets/terminal-*.svg` from the repository and the browser loads each through `<img>`. In that mode the browser runs no script, follows no link and fetches no outside resource. The files contain none of those things in any case (AC-12).
4. Styles in the SVG: the `<style>` element applies, including `@keyframes` and both media queries.

Failure paths:

- The renderer or a client drops the `<style>` element or ignores animation (some mobile clients rasterise SVG). The resting state of every element is fully visible and no rule outside `@keyframes` hides anything, so the complete header is shown, static (AC-14, AC-16).
- The client does not support `<picture>` media queries. It falls back to the `<img>`, the light image. The light image has its own window background and border, so it is legible on a dark page.
- The image fails to load. The alt text is shown (F-5 step 3).
- A monospace font named in the stack is missing. The next family in the stack is used, ending at the generic `monospace`. Line lengths are capped (see `05-design-brief.md`, "Line budget") so that the widest common monospace face still fits inside the window.

## F-7. Visitor follows a link

1. The visitor selects any link in the README.
2. Every target is one of the 25 in Appendix E of the PRD (AC-6): the owner's site, LinkedIn, ORCID, public GitHub repositories and issue pages, and the `analysis/held-out-distance/` folder in this repository.
3. The row "Real regression, or a broken measurement?" has no link, so the visitor cannot reach the private repository's 404 page from the README (AC-7).

Failure path: a public target is later made private or removed by its owner. That is outside this change; the link set is pinned by AC-6 so any later edit is deliberate.

## F-8. Owner edits the README later

1. The owner edits `README.md` as Markdown on a branch.
2. `ci/test-acceptance.sh` runs in the Checks workflow.
3. If the edit changes body content, AC-3 fails by design. The owner updates the baseline fixture and the recorded facts through a specification change in the same pull request (assumption A-10), and the tests pass again.
4. If the edit adds an outside image, a disallowed tag or a new link target, AC-8, AC-9 or AC-6 fails and names the offending value.

## F-9. Delivery of this change

0. Repository rules: the pull request opens with the `[init]` commit `5742c30`, which tightens `ci/check-paths.sh`, updates `ci/check-quick.sh`, renames the workflow file to `.github/workflows/checks.yml` (Checks) and runs it on every branch, and adds `.github` to `.github/CODEOWNERS`. Decision, 2026-12-23: the owner accepted this commit as part of this pull request (see `03-trd.md`, "Deliverables").
1. Specification: the six documents in `docs/spec/` are committed with the prefix `[spec]`. `ci/check-spec.sh` and `ci/check-paths.sh origin/main` pass.
2. Tests: the acceptance tests and the baseline fixture are committed under `tests/acceptance/` with the prefix `[test]`. At this point they fail, because the images and the new README do not exist yet.
3. Implementation: the two SVG files, the README edits and the removal of the old banners are committed with the prefix `[impl]`. `ci/test-acceptance.sh` passes.
4. The Checks workflow runs path rules, the specification gate, unit tests and acceptance tests on the branch.
5. The owner views the branch page on GitHub, records the screenshots for AC-19 to AC-21 in the pull request, and merges.

Failure paths:

- A commit touches a path its prefix does not allow. `ci/check-paths.sh` reports the commit and the path, and the commit is redone with the right prefix or split.
- The fixture hash does not match A-1. The fixture was copied from the wrong commit; it is recreated with `git show 21d3b47a75705e93dcdf5d3831fc3184ef2b1d7e:README.md`.
- An automated criterion fails after implementation. The implementation is corrected; the tests and the specification are not edited to fit it.
- A manual criterion fails on the branch page (for example a line overruns the window in the reader's default monospace face). The SVG is corrected within the limits of AC-11 to AC-18 and the screenshots are retaken.
