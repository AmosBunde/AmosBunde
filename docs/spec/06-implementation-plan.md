# 06 Implementation plan

Tasks run in this order. Each lists the criteria of `01-prd.md` it satisfies, the paths it touches and the commit prefix that `ci/check-paths.sh` expects. One issue, one branch, one pull request: T-1 to T-15 were issue #13 on the branch `13-terminal-profile` (pull request #14, merged); T-16 to T-31 are issue #15 on the branch `15-profile-upgrade`.

Criteria named in T-1 to T-15 are those of #13 as they stood then. Several were amended by #15; the sections for #15 below use the amended wording.

## Tasks for issue #13

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-1 | Create the baseline fixture with `git show 21d3b47a75705e93dcdf5d3831fc3184ef2b1d7e:README.md` and confirm 13,130 bytes and blob hash `19290a18817dce61a3554023a29ff0ca2a5bba6c`. | `tests/acceptance/fixtures/readme-baseline.md` | `[test]` | AC-3 | done, `[test]` commit `ebb023d` |
| T-2 | Write the README tests: header block, alt text, body equality, headings, recorded facts, link set, private repository, images, allowed HTML, old banners. Constants for Appendices B to E are copied from the PRD into the test module. | `tests/acceptance/test_readme.py` | `[test]` | AC-1, AC-2, AC-3, AC-4, AC-5, AC-6, AC-7, AC-8, AC-9, AC-10 | done, `[test]` commit `ebb023d` |
| T-3 | Write the SVG tests, parametrised over both files: well-formed and sized, nothing executable or external, the 18 lines, legible type, colour and contrast, motion, accessible name, theme parity. Palette constants are copied from the design brief. | `tests/acceptance/test_header_svg.py` | `[test]` | AC-7, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18 | done, `[test]` commit `ebb023d` |
| T-4 | Run `ci/test-acceptance.sh` and confirm the tests collect and fail only because the deliverables are absent. | none | none | precondition for AC-1 to AC-18 | done, `[test]` commit `ebb023d` |
| T-5 | Draw `assets/terminal-dark.svg` to `03-trd.md` Interface 3 and `05-design-brief.md` Surface 1: root, title, style sheet, frame, title bar, motif copied from `assets/banner-dark.svg` with the given transform, 18 text lines at the given positions, cursor, reveal groups, dark palette. | `assets/terminal-dark.svg` | `[impl]` | AC-7, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17 | done, `[impl]` commit `cc187d7` |
| T-6 | Produce `assets/terminal-light.svg` from T-5 by replacing each of the nine dark palette values with its light counterpart. Change nothing else. | `assets/terminal-light.svg` | `[impl]` | AC-7, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18 | done, `[impl]` commit `cc187d7` |
| T-7 | Replace lines 1 to 4 of `README.md` with the header block of `03-trd.md` Interface 1, using the alt text of the PRD's Appendix B. | `README.md` | `[impl]` | AC-1, AC-2, AC-8, AC-9 | done, `[impl]` commit `cc187d7` |
| T-8 | Apply edits C-1 to C-7: insert the heading above the opening paragraph and rewrite the six existing headings. | `README.md` | `[impl]` | AC-3, AC-4 | done, `[impl]` commit `cc187d7` |
| T-9 | Apply edit C-8: remove the link from the first cell of the fourth studies row and keep its text. | `README.md` | `[impl]` | AC-3, AC-6, AC-7 | done, `[impl]` commit `cc187d7` |
| T-10 | Delete `assets/banner-dark.svg` and `assets/banner-light.svg`. | `assets/` | `[impl]` | AC-10 | done, `[impl]` commit `cc187d7` |
| T-11 | Run `ci/test-acceptance.sh`, `ci/test.sh`, `ci/check-spec.sh` and `ci/check-paths.sh origin/main`; all exit 0. Confirm `git diff origin/main -- README.md` shows only the header block, seven heading lines and one table cell. | none | none | AC-1 to AC-18, AC-5 in particular | done at `cc187d7`: gates and tests exit 0 |
| T-12 | Push the branch and open its page on GitHub. Check the header in the light theme, the dark theme and a 360 px viewport; check the seven headings. Attach three screenshots to the pull request. | pull request | none | AC-19, AC-21 | done: evidence in comment 7994321556 on pull request #14 |
| T-13 | Reload the branch page with the reduced-motion setting of the operating system or the browser on (not DevTools media emulation, which does not reach an SVG shown inside `<img>`) and attach one screenshot; with it off, confirm motion has stopped at five seconds and note that in the pull request. | pull request | none | AC-20 | done: evidence in comment 7994321556 on pull request #14 |
| T-14 | If T-12 shows any line outside the window or over the motif in the browser's default monospace face, adjust positions within the limits of AC-13 to AC-15 and the line budget of the design brief, in both files alike, then repeat T-11 to T-13. | `assets/terminal-*.svg` | `[impl]` | AC-18, AC-19 | not needed: no line runs outside the window or over the motif |
| T-15 | Reconcile the specification with the delivered pull request: record the accepted `[init]` commit `5742c30` (decision of 2026-12-23), mark T-1 to T-14, clarify the AC-20 method, point to the evidence comment, state the limits of the automated tests and record the changed heading anchors. No criterion's pass condition changes. | `docs/spec/` | `[spec]` | none: documentation of AC-19 to AC-21 evidence and method | done in the commit that adds this row |

T-5 to T-10 may be one `[impl]` commit or several; T-5 and T-6 come before T-7 so that the README never points to a missing image, and T-10 comes after T-5 because the motif coordinates are read from the old banner.

## Coverage for issue #13

| Criterion | Tasks |
|---|---|
| AC-1 | T-2, T-7 |
| AC-2 | T-2, T-7 |
| AC-3 | T-1, T-2, T-8, T-9 |
| AC-4 | T-2, T-8 |
| AC-5 | T-2, T-11 |
| AC-6 | T-2, T-9 |
| AC-7 | T-2, T-3, T-5, T-6, T-9 |
| AC-8 | T-2, T-7 |
| AC-9 | T-2, T-7 |
| AC-10 | T-2, T-10 |
| AC-11 | T-3, T-5, T-6 |
| AC-12 | T-3, T-5, T-6 |
| AC-13 | T-3, T-5, T-6 |
| AC-14 | T-3, T-5, T-6 |
| AC-15 | T-3, T-5, T-6 |
| AC-16 | T-3, T-5, T-6 |
| AC-17 | T-3, T-5, T-6 |
| AC-18 | T-3, T-6, T-14 |
| AC-19 | T-12, T-14 |
| AC-20 | T-13 |
| AC-21 | T-12 |

## Done when, for issue #13

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- The Checks workflow is green on the pull request.
- The pull request carries the four screenshots and the five-second note for AC-19 to AC-21.
- The diff against `main` touches only `README.md`, `assets/`, `tests/acceptance/` and `docs/spec/`, plus `ci/` and `.github/` from the `[init]` commit `5742c30`, which the owner accepted as part of this pull request on 2026-12-23.

## Tasks for issue #15

Appended on 2026-12-23. Decisions D-1 to D-13 are in `01-prd.md`.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-16 | Amend the six specification documents for #15: criteria AC-1, AC-3, AC-4, AC-6 to AC-11 and AC-13 to AC-21 amended, AC-2, AC-5 and AC-12 unchanged, AC-22 to AC-27 added, decisions D-1 to D-13 recorded. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. List the changed sections in a comment on issue #15. | `docs/spec/` | `[spec]` | none directly: defines AC-1 to AC-27 as they now stand | done in the commit that adds this row |
| T-17 | Update the constants copied from the PRD: the 22 header lines (Appendix A), the 28 link targets (Appendix E), the four commands (Appendix F), the first-screen block (Appendix G), the eight headings and ten summaries (Appendix H), the header and button file names. Remove the baseline constants and the heading-edit table. | `tests/acceptance/_spec.py` | `[test]` | AC-4, AC-6, AC-13, AC-23, AC-25, AC-26 | open |
| T-18 | Remove the line-pin test, its helper and the fixture folder. Add the check that `tests/acceptance/fixtures/` does not exist. | `tests/acceptance/test_readme.py`, `tests/acceptance/_support.py`, `tests/acceptance/fixtures/` | `[test]` | AC-3 | open |
| T-19 | Amend the README tests: header block with the new file names and `width="400"`; eight headings, none inside `<details>`; 28 link targets; private repository across the ten SVG files; six `<picture>` elements; `code` allowed; old images absent and exactly ten files in `assets/`. | `tests/acceptance/test_readme.py` | `[test]` | AC-1, AC-2, AC-4, AC-5, AC-6, AC-7, AC-8, AC-9, AC-10 | open |
| T-20 | Add the README tests for the command bar block, the first-screen block and the collapsed sections, with helpers that return the line spans of `<details>` elements and the rows of a Markdown table. | `tests/acceptance/test_readme.py` or `tests/acceptance/test_command_bar.py`, `tests/acceptance/_support.py` | `[test]` | AC-23, AC-25, AC-26 | open |
| T-21 | Add the button-image tests, parametrised over the eight files: root, size, title, prohibitions, the one label, the one chip, colours by role, theme parity. | `tests/acceptance/test_command_bar.py` | `[test]` | AC-7, AC-24 | open |
| T-22 | Amend the header-image tests for the new files: view box 400 by 536; 22 lines; x within 16 to 384; opacity attributes only on carets; caret and cursor fill; style-sheet rules of AC-16 with the 5-second bound and `fill-opacity` allowed in `@keyframes`; 150 circles in the motif. | `tests/acceptance/test_header_svg.py` | `[test]` | AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18 | open |
| T-23 | Add the typed-command tests: `at-N` and `for-M` classes against their rules; 32 keys on the grid with rising delays; 37 carets on the grid that tile the time from 0 to the third output; three output groups and their members; the two `ps` prompts; the one cursor; the pace ranges. | `tests/acceptance/test_header_svg.py`, `tests/acceptance/_support.py` | `[test]` | AC-22 | open |
| T-24 | Run `ci/test-acceptance.sh` and confirm the tests collect, and fail only because the new images and the new README do not exist yet. | none | none | precondition for AC-1 to AC-18 and AC-22 to AC-26 | open |
| T-25 | Draw `assets/header-dark.svg` to `03-trd.md` Interface 4 and `05-design-brief.md` Surface 1: root, title, style sheet with the 38 delay rules and 5 duration rules, frame, title bar, motif copied from `assets/terminal-dark.svg` with the new transform, 22 lines at the given positions, 32 keys and 37 carets from the schedule tables, three output groups, cursor, dark palette. | `assets/header-dark.svg` | `[impl]` | AC-7, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-22 | open |
| T-26 | Produce `assets/header-light.svg` from T-25 by replacing each of the nine dark palette values with its light counterpart. Change nothing else. | `assets/header-light.svg` | `[impl]` | AC-7, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18, AC-22 | open |
| T-27 | Write the eight button images to `03-trd.md` Interface 5: the dark `studies` file as given, then the other three words, then the four light files by replacing the four colour values. | `assets/cmd-*.svg` | `[impl]` | AC-7, AC-24 | open |
| T-28 | Edit `README.md` to `03-trd.md` Interfaces 1 to 3: new header block; command bar block; introduction line moved up; heading and list of three studies; the six sections wrapped in `<details>` with the summaries of the PRD's Appendix H; the opening paragraph split; the two lead-ins moved into their summaries. Move text by cutting and pasting, and confirm with `git diff --word-diff` that no word of prose was added or removed other than the heading, the list and the three bold summaries. | `README.md` | `[impl]` | AC-1, AC-2, AC-3, AC-4, AC-5, AC-6, AC-8, AC-9, AC-23, AC-25, AC-26 | open |
| T-29 | Delete `assets/terminal-dark.svg` and `assets/terminal-light.svg`. | `assets/` | `[impl]` | AC-10 | open |
| T-30 | Run `ci/test-acceptance.sh`, `ci/test.sh`, `ci/check-spec.sh` and `ci/check-paths.sh origin/main`; all exit 0. | none | none | AC-1 to AC-18, AC-22 to AC-26 | open |
| T-31 | Push the branch and open its page on GitHub. Take the three screenshots (light desktop, dark desktop, 360 px) and measure the header width at 360 px. Watch the typing with motion on in a Chromium browser and in Firefox, and in Safari if one is at hand, and time its end; reload with the reduced-motion setting of the operating system or the browser on (not DevTools media emulation) and take one screenshot. Check the eight headings. Follow the four buttons, by pointer and by keyboard, and open and close the ten sections. Attach the evidence to the pull request. If a line overruns, the pace reads badly or a caret remains at rest, correct both header files alike within AC-11 to AC-18 and AC-22 and repeat T-30 and this task. | pull request, and `assets/header-*.svg` if a correction is needed | none, or `[impl]` for a correction | AC-19, AC-20, AC-21, AC-27 | open |

T-17 to T-23 may be one `[test]` commit or several, and T-25 to T-29 one `[impl]` commit or several. T-25 to T-27 come before T-28 so that the README never points to a missing image, and T-29 comes after T-25 and T-28 because the motif coordinates are read from the old header and the old README points to the old files.

## Coverage for issue #15

| Criterion | Tasks |
|---|---|
| AC-1 | T-19, T-28 |
| AC-2 | T-19, T-28 |
| AC-3 | T-18, T-28 |
| AC-4 | T-17, T-19, T-28 |
| AC-5 | T-19, T-28 |
| AC-6 | T-17, T-19, T-28 |
| AC-7 | T-19, T-21, T-25, T-26, T-27 |
| AC-8 | T-19, T-28 |
| AC-9 | T-19, T-28 |
| AC-10 | T-19, T-29 |
| AC-11 | T-22, T-25, T-26 |
| AC-12 | T-22, T-25, T-26 |
| AC-13 | T-17, T-22, T-25, T-26 |
| AC-14 | T-22, T-25, T-26 |
| AC-15 | T-22, T-25, T-26 |
| AC-16 | T-22, T-25, T-26 |
| AC-17 | T-22, T-25, T-26 |
| AC-18 | T-22, T-26 |
| AC-19 | T-31 |
| AC-20 | T-31 |
| AC-21 | T-31 |
| AC-22 | T-23, T-25, T-26 |
| AC-23 | T-17, T-20, T-28 |
| AC-24 | T-21, T-27 |
| AC-25 | T-17, T-20, T-28 |
| AC-26 | T-17, T-20, T-28 |
| AC-27 | T-31 |

## Done when, for issue #15

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- The Checks workflow is green on the pull request.
- The pull request carries the three screenshots with the measured header width, the reduced-motion screenshot, the timing note or recording with the list of browsers, and the note on the four buttons and ten sections, for AC-19, AC-20, AC-21 and AC-27.
- The diff against `main` touches only `README.md`, `assets/`, `tests/acceptance/` and `docs/spec/`. Nothing under `.github/` or `ci/` changes.
- The owner has seen decisions D-1 to D-13 and has either accepted them or had them changed through this specification.
