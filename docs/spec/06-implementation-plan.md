# 06 Implementation plan

Tasks run in this order. Each lists the criteria of `01-prd.md` it satisfies, the paths it touches and the commit prefix that `ci/check-paths.sh` expects. One issue, one branch, one pull request: T-1 to T-15 were issue #13 on the branch `13-terminal-profile` (pull request #14, merged). T-16 to T-31 were the first direction of issue #15 on the branch `15-profile-upgrade`, which the owner withdrew on 2026-12-23; only T-16 was carried out. T-32 to T-46 are issue #15 as redirected: the README rebuilt from the resume. T-52 to T-57 are issue #17 on the branch `outcome-safety-fix` (pull request #18, merged on 2026-12-26). T-58 to T-66 are issue #19 on the branch `19-ai-systems-heading` (pull request #20, merged on 2026-12-26). T-67 to T-74 are issue #21 on the branch `21-resume-and-titles`.

Criteria named in T-1 to T-31 are AC-1 to AC-27 as they stood when those tasks were written. All of them are withdrawn (`01-prd.md`, "Withdrawn criteria"); the tasks are kept as a record. The sections for T-32 onward use AC-30 to AC-56; AC-39 was withdrawn on 2026-12-23 (PRD decision D-35).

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

## Tasks for issue #15, first direction (withdrawn)

Appended on 2026-12-23 and withdrawn the same day by the owner (decision D-20 of `01-prd.md`). Decisions D-1 to D-13 named below were those of commit `d79fac6` and no longer apply.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-16 | Amend the six specification documents for #15: criteria AC-1, AC-3, AC-4, AC-6 to AC-11 and AC-13 to AC-21 amended, AC-2, AC-5 and AC-12 unchanged, AC-22 to AC-27 added, decisions D-1 to D-13 recorded. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. List the changed sections in a comment on issue #15. | `docs/spec/` | `[spec]` | none directly: defines AC-1 to AC-27 as they now stand | done in `d79fac6`; superseded by T-32 |
| T-17 | Update the constants copied from the PRD: the 22 header lines (Appendix A), the 28 link targets (Appendix E), the four commands (Appendix F), the first-screen block (Appendix G), the eight headings and ten summaries (the last appendix of the PRD as it stood at commit `d79fac6`), the header and button file names. Remove the baseline constants and the heading-edit table. | `tests/acceptance/_spec.py` | `[test]` | AC-4, AC-6, AC-13, AC-23, AC-25, AC-26 | withdrawn on 2026-12-23, not started |
| T-18 | Remove the line-pin test, its helper and the fixture folder. Add the check that `tests/acceptance/fixtures/` does not exist. | `tests/acceptance/test_readme.py`, `tests/acceptance/_support.py`, `tests/acceptance/fixtures/` | `[test]` | AC-3 | withdrawn on 2026-12-23, not started |
| T-19 | Amend the README tests: header block with the new file names and `width="400"`; eight headings, none inside `<details>`; 28 link targets; private repository across the ten SVG files; six `<picture>` elements; `code` allowed; old images absent and exactly ten files in `assets/`. | `tests/acceptance/test_readme.py` | `[test]` | AC-1, AC-2, AC-4, AC-5, AC-6, AC-7, AC-8, AC-9, AC-10 | withdrawn on 2026-12-23, not started |
| T-20 | Add the README tests for the command bar block, the first-screen block and the collapsed sections, with helpers that return the line spans of `<details>` elements and the rows of a Markdown table. | `tests/acceptance/test_readme.py` or `tests/acceptance/test_command_bar.py`, `tests/acceptance/_support.py` | `[test]` | AC-23, AC-25, AC-26 | withdrawn on 2026-12-23, not started |
| T-21 | Add the button-image tests, parametrised over the eight files: root, size, title, prohibitions, the one label, the one chip, colours by role, theme parity. | `tests/acceptance/test_command_bar.py` | `[test]` | AC-7, AC-24 | withdrawn on 2026-12-23, not started |
| T-22 | Amend the header-image tests for the new files: view box 400 by 536; 22 lines; x within 16 to 384; opacity attributes only on carets; caret and cursor fill; style-sheet rules of AC-16 with the 5-second bound and `fill-opacity` allowed in `@keyframes`; 150 circles in the motif. | `tests/acceptance/test_header_svg.py` | `[test]` | AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18 | withdrawn on 2026-12-23, not started |
| T-23 | Add the typed-command tests: `at-N` and `for-M` classes against their rules; 32 keys on the grid with rising delays; 37 carets on the grid that tile the time from 0 to the third output; three output groups and their members; the two `ps` prompts; the one cursor; the pace ranges. | `tests/acceptance/test_header_svg.py`, `tests/acceptance/_support.py` | `[test]` | AC-22 | withdrawn on 2026-12-23, not started |
| T-24 | Run `ci/test-acceptance.sh` and confirm the tests collect, and fail only because the new images and the new README do not exist yet. | none | none | precondition for AC-1 to AC-18 and AC-22 to AC-26 | withdrawn on 2026-12-23, not started |
| T-25 | Draw `assets/header-dark.svg` to `03-trd.md` Interface 4 and `05-design-brief.md` Surface 1: root, title, style sheet with the 38 delay rules and 5 duration rules, frame, title bar, motif copied from `assets/terminal-dark.svg` with the new transform, 22 lines at the given positions, 32 keys and 37 carets from the schedule tables, three output groups, cursor, dark palette. | `assets/header-dark.svg` | `[impl]` | AC-7, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-22 | withdrawn on 2026-12-23, not started |
| T-26 | Produce `assets/header-light.svg` from T-25 by replacing each of the nine dark palette values with its light counterpart. Change nothing else. | `assets/header-light.svg` | `[impl]` | AC-7, AC-11, AC-12, AC-13, AC-14, AC-15, AC-16, AC-17, AC-18, AC-22 | withdrawn on 2026-12-23, not started |
| T-27 | Write the eight button images to `03-trd.md` Interface 5: the dark `studies` file as given, then the other three words, then the four light files by replacing the four colour values. | `assets/cmd-*.svg` | `[impl]` | AC-7, AC-24 | withdrawn on 2026-12-23, not started |
| T-28 | Edit `README.md` to `03-trd.md` Interfaces 1 to 3: new header block; command bar block; introduction line moved up; heading and list of three studies; the six sections wrapped in `<details>` with the summaries of the last appendix of the PRD as it stood at commit `d79fac6`; the opening paragraph split; the two lead-ins moved into their summaries. Move text by cutting and pasting, and confirm with `git diff --word-diff` that no word of prose was added or removed other than the heading, the list and the three bold summaries. | `README.md` | `[impl]` | AC-1, AC-2, AC-3, AC-4, AC-5, AC-6, AC-8, AC-9, AC-23, AC-25, AC-26 | withdrawn on 2026-12-23, not started |
| T-29 | Delete `assets/terminal-dark.svg` and `assets/terminal-light.svg`. | `assets/` | `[impl]` | AC-10 | withdrawn on 2026-12-23, not started |
| T-30 | Run `ci/test-acceptance.sh`, `ci/test.sh`, `ci/check-spec.sh` and `ci/check-paths.sh origin/main`; all exit 0. | none | none | AC-1 to AC-18, AC-22 to AC-26 | withdrawn on 2026-12-23, not started |
| T-31 | Push the branch and open its page on GitHub. Take the three screenshots (light desktop, dark desktop, 360 px) and measure the header width at 360 px. Watch the typing with motion on in a Chromium browser and in Firefox, and in Safari if one is at hand, and time its end; reload with the reduced-motion setting of the operating system or the browser on (not DevTools media emulation) and take one screenshot. Check the eight headings. Follow the four buttons, by pointer and by keyboard, and open and close the ten sections. Attach the evidence to the pull request. If a line overruns, the pace reads badly or a caret remains at rest, correct both header files alike within AC-11 to AC-18 and AC-22 and repeat T-30 and this task. | pull request, and `assets/header-*.svg` if a correction is needed | none, or `[impl]` for a correction | AC-19, AC-20, AC-21, AC-27 | withdrawn on 2026-12-23, not started |

T-17 to T-23 may be one `[test]` commit or several, and T-25 to T-29 one `[impl]` commit or several. T-25 to T-27 come before T-28 so that the README never points to a missing image, and T-29 comes after T-25 and T-28 because the motif coordinates are read from the old header and the old README points to the old files.

## Coverage for issue #15, first direction (withdrawn)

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

## Done when, for issue #15, first direction (withdrawn)

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- The Checks workflow is green on the pull request.
- The pull request carries the three screenshots with the measured header width, the reduced-motion screenshot, the timing note or recording with the list of browsers, and the note on the four buttons and ten sections, for AC-19, AC-20, AC-21 and AC-27.
- The diff against `main` touches only `README.md`, `assets/`, `tests/acceptance/` and `docs/spec/`. Nothing under `.github/` or `ci/` changes.
- The owner has seen decisions D-1 to D-13 and has either accepted them or had them changed through this specification.

## Tasks for issue #15: the README rebuilt from the resume

Appended on 2026-12-23. Decisions D-20 to D-34 are in `01-prd.md`.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-32 | Rewrite the specification for the owner's direction of 2026-12-23: the README rebuilt from the resume. Withdraw AC-1 to AC-27, define AC-30 to AC-56, record decisions D-20 to D-34 and the fact inventory. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. List the changed sections in a comment on issue #15. | `docs/spec/` | `[spec]` | none directly: defines AC-30 to AC-56 | done in the commit that adds this row |
| T-33 | Obtain the owner's answer on the decisions marked "to confirm": D-23 (the two resume passages left out), D-24 (removed content and the analysis folder) and D-31 (sections and order). If an answer changes the text of the page, amend PRD Appendices E to G first. | issue #15 | none | precondition for AC-34, AC-35, AC-40 | done on 2026-12-23: the owner approved the specification with one change (D-35), made in T-47 |
| T-34 | Replace the constants module: the 20 header lines (Appendix A), the alt text (B), the link bar table (C), the six headings and seven role openings (D), the 101 fact strings (E), the eleven link targets (F), the strings of AC-40, the two private repository names, the two palettes and the ten image paths. Remove every constant of AC-1 to AC-18. | `tests/acceptance/_spec.py` | `[test]` | AC-31 to AC-37, AC-40, AC-44, AC-47, AC-49 | done in `7de2ac4` |
| T-35 | Delete the fixture folder and the helpers that read it. Add helpers that split the README at heading lines, list its link targets, tokenise its HTML tags, strip tags and link targets, and read the text nodes of an SVG. | `tests/acceptance/fixtures/`, `tests/acceptance/_support.py` | `[test]` | AC-34, AC-35, AC-36, AC-38, AC-42, AC-43 | done in `7de2ac4` |
| T-36 | Write the README structure tests: header block, alt text, link bar block, six headings, and the counts per section. | `tests/acceptance/test_readme.py` | `[test]` | AC-30, AC-31, AC-32, AC-33, AC-34 | done in `7de2ac4` |
| T-37 | Write the README content tests: fact inventory with the number check, exact link set, private repository names, the email and telephone patterns, the removed strings, images, allowed HTML, and the contents of `assets/`. Those that also cover images are parametrised over the ten image files. | `tests/acceptance/test_readme.py` | `[test]` | AC-35, AC-36, AC-37, AC-38, AC-40, AC-41, AC-42, AC-43 | done in `7de2ac4` |
| T-38 | Write the button-image tests, parametrised over the eight files: root and view box by name, size, title, prohibitions, the one label, the one chip, colours by role, theme parity. | `tests/acceptance/test_buttons_svg.py` | `[test]` | AC-44 | done in `7de2ac4` |
| T-39 | Write the header-image tests, parametrised over both files: view box 400 by 486 and size; prohibitions; the 20 lines and their length; type and positions; colours and contrast; the style-sheet rules with the 5-second bound; title; theme parity. | `tests/acceptance/test_header_svg.py` | `[test]` | AC-45, AC-46, AC-47, AC-48, AC-49, AC-50, AC-51, AC-52 | done in `7de2ac4` |
| T-40 | Write the typed-command tests: `at-N` and `for-M` classes against their rules; 20 keys on the grid with rising delays; 23 carets on the grid that tile the time from 0 to the second output; two output groups and their members; the one `ps` prompt; the one cursor; the pace ranges. | `tests/acceptance/test_header_svg.py`, `tests/acceptance/_support.py` | `[test]` | AC-53 | done in `7de2ac4` |
| T-41 | Run `ci/test-acceptance.sh` and confirm the tests collect, and fail only because the new images and the new README do not exist yet. | none | none | precondition for AC-30 to AC-53 other than AC-39 | done on 2026-12-23 at `7de2ac4`: 130 tests failed and 4 passed, the 4 being guards the earlier page already met; recorded in a comment on issue #15 |
| T-42 | Draw `assets/header-dark.svg` to `03-trd.md` Interface 4 and `05-design-brief.md` Surface 1: root, title, style sheet with the 24 delay rules and 5 duration rules, frame, title bar, window dots, 20 lines at the given positions, 20 keys and 23 carets from the schedule tables, two output groups, cursor, dark palette. Produce `assets/header-light.svg` from it by replacing each of the seven dark palette values with its light counterpart and changing nothing else. | `assets/header-dark.svg`, `assets/header-light.svg` | `[impl]` | AC-37, AC-38, AC-45, AC-46, AC-47, AC-48, AC-49, AC-50, AC-51, AC-52, AC-53 | done in `edf8d93` |
| T-43 | Write the eight button images to `03-trd.md` Interface 5: the dark `resume` file as given, then the other three names with their widths, then the four light files by replacing the four colour values. | `assets/btn-*.svg` | `[impl]` | AC-37, AC-38, AC-44 | done in `edf8d93` |
| T-44 | Replace `README.md` with the text of PRD Appendix G, byte for byte, and delete `assets/terminal-dark.svg` and `assets/terminal-light.svg`. Confirm with a comparison against the appendix that no character differs, the en dashes, middle dots and the diaeresis included. | `README.md`, `assets/` | `[impl]` | AC-30, AC-31, AC-32, AC-33, AC-34, AC-35, AC-36, AC-37, AC-38, AC-40, AC-41, AC-42, AC-43 | done in `edf8d93` |
| T-45 | Run `ci/test-acceptance.sh`, `ci/test.sh`, `ci/check-spec.sh` and `ci/check-paths.sh origin/main`; all exit 0. | none | none | AC-30 to AC-53 other than AC-39 | done on 2026-12-23 at `edf8d93`: 134 acceptance tests passed and the other three scripts exit 0; recorded in the description of pull request #16 |
| T-46 | Push the branch and open its page on GitHub. Take the three screenshots (light desktop, dark desktop, 360 px) and measure the header width at 360 px. Watch the typing with motion on in a Chromium browser and in Firefox, and in Safari if one is at hand, and time its end; reload with the reduced-motion setting of the browser or the operating system on (not DevTools media emulation) and take one screenshot. Signed out, follow the four buttons, the six study links and the writing link, tab through the buttons, and open and close the two folded blocks. Record all of it in pull request #16. If a line overruns the window or the pace reads badly, correct both header files alike within AC-45 to AC-53 and repeat T-45 and this task. | pull request #16; `assets/header-*.svg` if a correction is needed | none, or `[impl]` | AC-54, AC-55, AC-56 | done on 2026-12-23, except Firefox and Safari, which were not available (T-50). Evidence: the comment of 2026-12-23 on pull request #16 (https://github.com/AmosBunde/AmosBunde/pull/16#issuecomment-8002105934), from a headless Chromium browser, signed out. AC-54: the dark and the light header each served in its theme at 1280 px and shown 400 px wide; at 360 px the header is 294 px wide (type about 10.3 px), the page is 360 px wide with no sideways scroll, and the buttons wrap two and two; the six headings render as headings in monospace and none as mathematics. AC-55: the typing plays in order and the picture is still from about 3.35 s; with the browser's reduced-motion setting the complete header shows from the first frame. AC-56: the six study repositories, the resume file, `iam-amos.io` and its writing page answer with status 200; the ORCID record loads in a browser; the four buttons are reached with Tab in order; both folded blocks open and close. The LinkedIn target shows "Profile Not Found" to a signed-out visitor: an open finding (PRD A-32, T-51). No correction to the header files was needed. |

T-34 to T-40 may be one `[test]` commit or several, and T-42 to T-44 one `[impl]` commit or several. T-42 and T-43 come before T-44 so that the README never points to a missing image. T-33 comes before T-34 so that the tests are written against text the owner has accepted.

## Coverage for issue #15: the README rebuilt from the resume

| Criterion | Tasks |
|---|---|
| AC-30 | T-36, T-44 |
| AC-31 | T-34, T-36, T-44 |
| AC-32 | T-34, T-36, T-44 |
| AC-33 | T-34, T-36, T-44 |
| AC-34 | T-33, T-35, T-36, T-44 |
| AC-35 | T-33, T-34, T-37, T-44 |
| AC-36 | T-34, T-37, T-44 |
| AC-37 | T-37, T-42, T-43, T-44 |
| AC-38 | T-37, T-42, T-43, T-44 |
| AC-39 | none: withdrawn on 2026-12-23 (PRD decision D-35) |
| AC-40 | T-33, T-37, T-44 |
| AC-41 | T-37, T-44 |
| AC-42 | T-37, T-44 |
| AC-43 | T-35, T-37, T-44 |
| AC-44 | T-38, T-43 |
| AC-45 | T-39, T-42 |
| AC-46 | T-39, T-42 |
| AC-47 | T-34, T-39, T-42 |
| AC-48 | T-39, T-42 |
| AC-49 | T-39, T-42 |
| AC-50 | T-39, T-42 |
| AC-51 | T-39, T-42 |
| AC-52 | T-39, T-42 |
| AC-53 | T-40, T-42 |
| AC-54 | T-46 |
| AC-55 | T-46, T-50 |
| AC-56 | T-46, T-51 |

## Done when, for issue #15: the README rebuilt from the resume

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- The Checks workflow is green on pull request #16.
- The pull request carries the three screenshots with the measured header width, the reduced-motion screenshot, the timing note or recording with the list of browsers, and the note on the eleven link targets and the two folded blocks, for AC-54, AC-55 and AC-56.
- The diff against `main` touches only `README.md`, `assets/`, `tests/acceptance/` and `docs/spec/`. Nothing under `.github/` or `ci/` changes.
- The owner has approved the specification (PRD decision D-35, given on 2026-12-23) and the change he asked for is in the specification (T-47).

## Tasks for issue #15: the owner's approval of 2026-12-23

Appended on 2026-12-23. Decisions D-35 and D-36 are in `01-prd.md`. No task above changes its number.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-47 | Record the owner's approval and make the one change it carries: withdraw AC-39, delete PRD Appendix H, and remove every reference to either from the six documents (PRD scope, decisions and successor note; app flow F-8 and F-9; TRD test and security requirements; schema table of excluded values; design brief content notes; plan rows T-33, T-34, T-37, T-42, T-43, T-44 and the coverage table). Reword D-23 so that it names the two passages by where they are in the resume. Record D-35 (approval) and D-36 (squash merge). Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. List the changed sections in a comment on issue #15. | `docs/spec/` | `[spec]` | none directly: withdraws AC-39 | done in the commit that adds this row |
| T-48 | Squash-merge pull request #16 once T-45 and T-46 are done and the Checks workflow is green. The owner does this, or asks for it; no one else merges. | pull request #16 | none | none: delivery (D-36) | open |

## Tasks for issue #15: reconciliation with the delivered pull request

Appended on 2026-12-23. No task above changes its number and no criterion changes its pass condition. Finding A-32 is in `01-prd.md`.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-49 | Reconcile the specification with what was delivered: mark T-34 to T-45 done and T-46 done except Firefox and Safari; give the delivered name of the button test file, `tests/acceptance/test_buttons_svg.py`, in `03-trd.md` and in T-38; record in the test requirements of `03-trd.md` what the automated tests do not constrain; record the open finding on the LinkedIn target (PRD A-32, app flow F-6, design brief Surface 2). Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. List the changed sections in a comment on issue #15. | `docs/spec/` | `[spec]` | none directly: a record of delivery | done in the commit that adds this row |
| T-50 | Finish the part of T-46 that is open: on the GitHub page, watch the typing with motion on in Firefox, and in Safari if one is at hand, time its end, and add the browsers and the result to pull request #16. If the pace reads badly or a line overruns the window, correct both header files alike within AC-45 to AC-53 and repeat T-45. | pull request #16; `assets/header-*.svg` if a correction is needed | none, or `[impl]` | AC-55 | open |
| T-51 | Obtain the owner's confirmation on the LinkedIn target (PRD A-32): either the profile's public visibility is off, or the address has changed. If he turns public visibility on, check again signed out and record the result in pull request #16. If the address has changed, amend PRD Appendices C, F and G and the places that repeat the address through a specification change first, then the tests' constants and `README.md`. Until he answers, the link stays as specified. | pull request #16; `docs/spec/` if the address changes | none, or `[spec]` | AC-56 | open |

The evidence for AC-56 is complete for ten of the eleven targets. Whether T-48 waits for T-50 and T-51 is the owner's decision, since he alone merges (D-36).

## Tasks for issue #17: the clinical safety fix described by its outcome

Appended on 2026-12-24. Decisions D-37 and D-38, assumptions A-33 and A-34 and criterion AC-57 are in `01-prd.md`. No task above changes its number and no earlier criterion changes its pass condition.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-52 | Specify the change: replace the list item in PRD Appendix G, add scope item 8, A-33, A-34, D-37, D-38 and AC-57, and carry the change into the app flow (F-8, F-10), the TRD (deliverables, test, security and content rules), the schema (constraints, M-10, M-11) and the design brief (Content). Read the header images, the button images and the alt texts against the earlier wording of that item and record the result (A-33). Run `ci/check-spec.sh`. List the changed sections in a comment on issue #17. | `docs/spec/` | `[spec]` | none directly: defines AC-57 | done in the commit that adds this row |
| T-56 | Narrow AC-57 to the exact item: remove its second part and every list of words from the earlier wording of that item in the six documents (PRD A-33, D-37, D-38 and AC-57; app flow F-8 and F-10; TRD deliverables, test and security requirements; schema constraints; plan rows T-52 and T-53 and the last "done when" line). Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. Carried out before T-53, so no test was written to the removed part. | `docs/spec/` | `[spec]` | none directly: narrows AC-57 | done in the commit that adds this row |
| T-53 | Add the tests of AC-57 to `tests/acceptance/test_readme.py`, with the item text as the one new constant in `tests/acceptance/_spec.py`: exactly one item of the experience section contains `judge-free release gate`; the fifth item after the second role line equals the item text. The tests and constants hold no part of the earlier wording of that item. Confirm that the equality test fails on the present README for the right reason and that every earlier test still passes. | `tests/acceptance/` | `[test]` | AC-57 | done in `a4035c8` |
| T-54 | Replace the one list item in `README.md` with its text in PRD Appendix G. Change no other byte and no image. Run `ci/test-acceptance.sh`; AC-30 to AC-53 and AC-57 pass. Run `ci/check-paths.sh origin/main`. | `README.md` | `[impl]` | AC-57; keeps AC-34, AC-35, AC-36 | done in `f6a47f8` |
| T-57 | Reconcile the specification with what was delivered: mark T-53 and T-54 done; remove the commit addresses at which an earlier README can be read from PRD A-33 and schema M-8 and M-11. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. List the changed sections in a comment on pull request #18. | `docs/spec/` | `[spec]` | none directly: a record of delivery | done in the commit that adds this row |
| T-55 | Open the pull request for issue #17 once the owner asks for it, with the Checks workflow green. The owner reads the item on the branch page and merges; no one else merges. | the pull request | none | none: delivery | done: pull request #18 was merged into `main` on 2026-12-26 |

## Coverage for issue #17

| Criterion | Tasks |
|---|---|
| AC-57 | T-52, T-56, T-53, T-54 |

## Done when, for issue #17

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- The diff against `main` touches only `README.md`, `tests/acceptance/` and `docs/spec/`. Nothing under `assets/`, `.github/` or `ci/` changes.
- In `README.md` the diff is the one list item, which now equals the text of AC-57.

## Tasks for issue #19: lead with AI systems engineering and add the infrastructure work

Appended on 2026-12-26. Decisions D-39 to D-43, assumptions A-35 to A-37 and criteria AC-58 and AC-59 are in `01-prd.md`. T-66 was appended on 2026-12-26 with the owner's approval; it rewrites T-59 to T-65, which had not been started. No task above changes its number. AC-33, AC-34, AC-35, AC-36, AC-54 and AC-56 change their pass conditions as that document records, and AC-31 and AC-47 hold new text through Appendices B and A; no other criterion changes.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-58 | Specify the change: read the three source pages and record their figures (A-35); write the summary, the three infrastructure items and the new job title into PRD Appendix G; write the owner's mission into Appendices A, B and G and into the layout table of the design brief; amend Appendices D, E and F, AC-33 to AC-36, AC-54 and AC-56; define AC-58 and AC-59; record D-39 to D-42 and A-37; check the new header line against the line budget and record the result (A-36). Carry the change into the app flow (F-1, F-5, F-6, F-8, F-11), the TRD (deliverables, Interface 3, dependencies, test, performance, security and content rules), the schema (entities, blocks, constraints, infrastructure record, M-12, M-13) and the design brief (Surface 3). Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. List the changed sections in a comment on issue #19. | `docs/spec/` | `[spec]` | none directly: defines AC-58 and AC-59 and amends AC-33 to AC-36, AC-54, AC-56 | done in the commit that adds this row |
| T-59 | Obtain the owner's choice on how the second title line of the header is set (PRD A-36). | issue #19 | none | precondition for the header part of issue #19 | done on 2026-12-26: the owner chose shorter words, `Evals, ML Infrastructure and Reliability`, at the positions of the present lines 4 and 5 (PRD decision D-43); specified in T-66 |
| T-60 | Amend the constants in `tests/acceptance/_spec.py`: lines 4, 5 and 15 to 19 of the header and the alt text (which the existing tests of AC-31 and AC-47 read), the seven headings, the second role opening, the 121 fact strings, the fourteen link targets, and the strings of AC-58 and AC-59. Amend the tests of AC-33, AC-34, AC-35 and AC-36 in `tests/acceptance/test_readme.py` to them, with the infrastructure section counted as three items that start with `- **[` and hold one link each. Add `test_ac58_...`, parametrised over the three items, and `test_ac59_...`, which also confirms that neither mission sentence is in the summary. The tests of AC-45, AC-48, AC-50, AC-52, AC-53 and AC-57 are not edited. Confirm that the amended and new tests fail on the present files for the right reason (six headings, eleven targets, the earlier summary, the earlier title and the earlier mission in the alt text and in both images) and that the tests of every unchanged criterion still pass. | `tests/acceptance/` | `[test]` | AC-31, AC-33, AC-34, AC-35, AC-36, AC-47, AC-58, AC-59 | done in `ea799e3`; 13 of the 142 tests failed before T-61, all on the new text |
| T-61 | In `assets/header-dark.svg` and `assets/header-light.svg` replace the text of the seven `<text>` elements of lines 4, 5 and 15 to 19 with the lines of PRD Appendix A and change nothing else in either file: no attribute, position, class, colour, style rule, caret or key, so that the two still differ only in colour (`03-trd.md`, Interface 4). Then change `README.md` to the text of PRD Appendix G: replace the title and the mission in the header's alt text, replace the summary paragraph, insert the heading `$ ls ./infrastructure` and its three items after the research section, and change the title in the second role line. Change no other byte: the rest of the header block, the link bar and the clinical safety item stay as they are. Confirm with a comparison against the appendix that no character differs. | `README.md`, `assets/header-dark.svg`, `assets/header-light.svg` | `[impl]` | AC-31, AC-33, AC-34, AC-35, AC-36, AC-47, AC-58, AC-59; keeps AC-30, AC-32, AC-37 to AC-46, AC-48 to AC-53 and AC-57 | done in `b91f2a4` |
| T-62 | Run `ci/test-acceptance.sh`, `ci/test.sh`, `ci/check-spec.sh` and `ci/check-paths.sh origin/main`; all exit 0. | none | none | AC-30 to AC-53 other than AC-39, AC-57, AC-58, AC-59 | done on 2026-12-26: 142 acceptance tests pass and all four scripts exit 0 |
| T-63 | On the GitHub page of the branch, signed out: check that the seven headings show as headings in monospace and none as mathematics; follow the three infrastructure links and confirm that the first two open public repositories and the third opens the merged pull request #3954 of `apache/iceberg-rust`; read the summary and the three items against PRD Appendix G; in the light and in the dark theme, and at a viewport 360 px wide, read the two title lines and the five mission lines against PRD Appendix A and confirm that none runs outside the window. Record the result, with the fourteen targets, in the pull request. | the pull request | none | AC-54, AC-56 | recorded in the pull request: the check of 2026-12-26 is in the description of pull request #20 |
| T-64 | Confirm the title of the header as delivered by T-60 and T-61, in the same pass: in both images lines 4 and 5 read as PRD Appendix A gives them and stand at x 16, y 98 and y 119; the diff of each image against the branch of issue #17 is the text of seven `<text>` elements and nothing else; the view box is still 400 by 486, and the file still holds 20 keys, 23 carets and one cursor; the alt text in `README.md` equals PRD Appendix B. No separate test or image step remains for the title. | none | none | AC-31, AC-45, AC-47, AC-48, AC-52, AC-53 | done on 2026-12-26: confirmed in both images and in the alt text |
| T-65 | Open the pull request for issue #19 when the owner asks for it, with the Checks workflow green. The title, the mission and the summary are delivered together by T-61, so `main` never shows the earlier title above the new summary. The owner merges; no one else does. | the pull request | none | none: delivery | done: pull request #20 was merged into `main` on 2026-12-26 |
| T-66 | Record the owner's approval of 2026-12-26 and his two decisions (PRD D-43). Specify the title of the header: PRD scope item 9 (d), A-36 (closed), A-37, D-39, D-41, Appendices A, B, E and G; the app flow (F-5, F-11); the TRD (deliverables, Interface 3, Interface 4, performance, content rules); the schema (constraints, text line record, M-13, M-14); the design brief (Surface 1 layout, line budget and colour tables). Replace the summary paragraph of Appendix G with the owner's text and amend D-42, AC-59, the three summary strings of Appendix E and the design brief's note on the summary. Confirm that AC-45, AC-48, AC-50, AC-52, AC-53 and AC-57 keep their pass conditions. Rewrite T-59 to T-65. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. | `docs/spec/` | `[spec]` | none directly: amends AC-59 and the text held by AC-31, AC-35 and AC-47 | done in the commit that adds this row |

T-66 comes first. T-60 to T-64 then run in one pass and in this order: the tests (T-60), which are seen to fail; the two images and the README (T-61); the four scripts (T-62); the confirmation of the title (T-64); and the check on the branch page (T-63). Nothing in them waits on a further decision.

## Coverage for issue #19

| Criterion | Tasks |
|---|---|
| AC-31 | T-58, T-66, T-60, T-61, T-64 |
| AC-33 | T-58, T-60, T-61 |
| AC-34 | T-58, T-60, T-61 |
| AC-35 | T-58, T-66, T-60, T-61 |
| AC-36 | T-58, T-60, T-61 |
| AC-45, AC-48, AC-52, AC-53 (pass conditions unchanged; confirmed for the new title) | T-62, T-64 |
| AC-47 | T-58, T-66, T-60, T-61, T-64 |
| AC-54 | T-63 |
| AC-56 | T-63 |
| AC-58 | T-58, T-60, T-61 |
| AC-59 | T-58, T-66, T-60, T-61 |

## Done when, for issue #19

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- `README.md` equals the text of PRD Appendix G, and its diff against `main`, which holds issue #17, is the title and the mission in the header's alt text, the summary paragraph, the new section and the one job title.
- The two header images differ from those of issue #17 in the text of lines 4, 5 and 15 to 19 only.
- The clinical safety item still equals the text of AC-57.
- The header shows the title the owner decided (D-39, D-43): `AI Systems Engineer` on line 4 and `Evals, ML Infrastructure and Reliability` on line 5.
- The pull request carries the note for AC-54 and AC-56 on the parts this issue changes.
- Nothing under `.github/` or `ci/` changes, and no button image changes.

## Tasks for issue #21: the general resume, the location and four job titles

Appended on 2026-12-26. Decisions D-44 to D-48, assumptions A-38 to A-40 and criterion AC-60 are in `01-prd.md`. T-74 was appended on the same day with the owner's decision that the resume file keeps its name; it rewrites T-68, T-69, T-72 and T-73. No task above changes its number. AC-31, AC-34, AC-35 and AC-47 hold new text through Appendices A, B, D and E; AC-32, AC-36 and AC-56 are as on `main`; no other criterion changes.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-67 | Specify the change: read the general resume and the owner's site and record what they give (A-38, A-39); write a new target for the first button into PRD Appendices C, F and G (withdrawn by T-74); write the role on two rows and the location on one into Appendices A, B and G, and the title of the present role, the location and the three earlier titles into Appendices D, E and G; work out the three changed rows of the header and record them (A-40); define AC-60; record D-44 to D-48 and the dated notes on A-20, A-29, A-34, A-37, D-22, D-23, D-27 and D-30. Carry the change into the app flow (F-1, F-6, F-8, F-10, F-12), the TRD (deliverables, Interfaces 2 and 4, dependencies, test, performance and content rules), the schema (entities, role record, header fields, text line record, M-15 to M-17, the last paragraphs of "Migrations") and the design brief (Surface 1 layout, line budget and colour tables; Surface 2 content; Surface 3 content). Correct the account of cached images in the schema. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. | `docs/spec/` | `[spec]` | none directly: defines AC-60 | done in `1dcb259` |
| T-68 | Amend the constants in `tests/acceptance/_spec.py`: lines 6, 7 and 8 of the header and the alt text (which the existing tests of AC-31 and AC-47 read), the first and the sixth role opening, and five fact strings (the present title, the location and the three earlier titles). The `href` of the first row of the link bar table and the first link target are as on `main`. Add the tests `test_ac60_...` to `tests/acceptance/test_header_svg.py`, parametrised over both header files; they also hold that no `<tspan>` of lines 6 to 13 has `y` or `dy`. No other test is edited: the view box, the count of 20 lines, the keys, the carets and the output groups are as they were. Confirm that the tests of AC-31, AC-34, AC-35, AC-47 and AC-60 fail on the present files for the right reason (the earlier role, location and titles) and that the tests of every unchanged criterion still pass. The tests fetch no link target. | `tests/acceptance/` | `[test]` | AC-31, AC-34, AC-35, AC-47, AC-60 | done in `5db1346` and `d6dfd4b`, the second of which restores the resume target of `main`; before T-69, 11 of the 148 tests failed, all on the new text, and 137 passed |
| T-69 | In `assets/header-dark.svg` and `assets/header-light.svg` change the three `<text>` elements of lines 6, 7 and 8 to those of `03-trd.md`, Interface 4: the role row with its new value at y 149, then `Inkomoko` at x 116.8, y 170, then the location row at y 191. Change nothing else in either file, so that the two still differ only in colour and each is 7,638 bytes. Then change `README.md` to the text of PRD Appendix G: the role and the location in the header's alt text, the title in the first role line, the title in the sixth role line and the two titles in the "Earlier" line. Change no other byte: the link bar block stays as it is, and the file is 14,345 bytes. Confirm with a comparison against the appendix that no character differs. | `README.md`, `assets/header-dark.svg`, `assets/header-light.svg` | `[impl]` | AC-31, AC-34, AC-35, AC-47, AC-60; keeps AC-30, AC-32, AC-33, AC-36 to AC-46, AC-48 to AC-53 and AC-57 to AC-59 | done in `827dc71` |
| T-70 | Run `ci/test-acceptance.sh`, `ci/test.sh`, `ci/check-spec.sh` and `ci/check-paths.sh origin/main`; all exit 0. | none | none | AC-30 to AC-53 other than AC-39, AC-57 to AC-60 | done on `827dc71`: all four exit 0, and the 148 acceptance tests pass |
| T-71 | On the GitHub page of the branch, signed out, in the light and in the dark theme and at a viewport 360 px wide: read lines 6, 7 and 8 of the header against PRD Appendix A and confirm that the organisation stands under the title in the value column, that the location follows on the next row, that no row is empty and that no line runs outside the window; read the first role line, the sixth role line and the "Earlier" line against PRD Appendix G; follow the first button and confirm that its target loads. Record the result in the pull request. If the earlier picture is shown from GitHub's image cache, open the image file of the branch itself. | the pull request | none | AC-54, AC-56 | done on 2026-12-26; the result is recorded in the description of pull request #22 |
| T-72 | Once pull request #4 of `AmosBunde/resume` is merged, follow the first button again, signed out, and confirm that the unchanged address now shows the general resume. Note the result in the pull request of this issue, or on the issue if the pull request is already merged. This is a record of what the button opens; it changes no file here and nothing waits on it. | the pull request or issue #21 | none | none: a record for D-44 | done on 2026-12-26: pull requests #4 and #6 of `AmosBunde/resume` are merged, the unchanged address answers 200 signed out and its file is the general resume; the description of pull request #22 names both |
| T-73 | Open the pull request for issue #21 when the owner asks for it, with the Checks workflow green. It does not wait on `AmosBunde/resume`: the target of the first button is the one already on `main` and is never broken (D-44). The owner merges; no one else does. | the pull request | none | none: delivery | pull request #22 is open; the merge is the owner's |
| T-74 | Record the owner's decision of 2026-12-26 that the resume keeps its file name and that its content is the general resume (PRD D-44): restore the target of `main` in PRD Appendices C, F and G and in `03-trd.md`, Interface 2; restore AC-56; rewrite scope item 10 (a), A-38, D-44 and D-48 and the notes on A-20, A-37, D-22, D-23 and D-30; note in AC-60 that no `<tspan>` carries `y` or `dy`; correct the size of `README.md` to 14,345 bytes; carry the decision into the app flow (F-6, F-8, F-12), the TRD (deliverables, dependencies, test and performance requirements), the schema (resume entity, M-15, M-16, "Migrations") and the design brief (Surface 2 content); rewrite T-68, T-69, T-72 and T-73, the coverage table and the "done when" list. Confirm in a copy outside the repository that the text of PRD Appendix G as `README.md`, with the three header rows of `03-trd.md`, passes all 148 acceptance tests. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. | `docs/spec/` | `[spec]` | none directly: keeps AC-32, AC-36 and AC-56 as on `main` | done in the commit that adds this row |

T-67 and T-74 come first. T-68 to T-71 then run in this order: the tests, which are seen to fail; the two images and the README; the four scripts; the check on the branch page. T-72 follows the merge in the other repository, whenever that is, and T-73 does not wait on it.

## Coverage for issue #21

| Criterion | Tasks |
|---|---|
| AC-31 | T-67, T-68, T-69 |
| AC-34 | T-67, T-68, T-69 |
| AC-35 | T-67, T-68, T-69 |
| AC-47 | T-67, T-68, T-69 |
| AC-32, AC-36 (as on `main`; the resume target is unchanged) | T-74, T-70 |
| AC-45, AC-48 to AC-53 (pass conditions unchanged; confirmed for the changed rows) | T-70 |
| AC-54 | T-71 |
| AC-56 (as on `main`) | T-74, T-71 |
| AC-60 | T-67, T-74, T-68, T-69 |

## Done when, for issue #21

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- `README.md` equals the text of PRD Appendix G, and its diff against `main` is the role and the location in the header's alt text and four job titles. The link bar block is the same as on `main`.
- The two header images differ from those on `main` in the three `<text>` elements of lines 6, 7 and 8 only; each still has 20 lines and the view box 400 by 486.
- The first button opens the address it has on `main`, and that address loads. That it shows the general resume once pull request #4 of `AmosBunde/resume` is merged is noted afterwards (T-72) and does not hold up this change.
- The clinical safety item still equals the text of AC-57.
- The pull request carries the note for AC-54 and AC-56 on the parts this issue changes.
- Nothing under `.github/` or `ci/` changes, and no button image changes.

## Tasks for the amendment to issue #21: the dissertation title and two contract marks

Appended on 2026-12-26. Decision D-49 and criteria AC-61 and AC-62 are in `01-prd.md`. No task above changes its number or its status. AC-34 and AC-35 hold new text through Appendices D and E; no other criterion changes. T-73 stands: the pull request is open, and these tasks are done on its branch before the owner merges.

| # | Task | Paths | Prefix | Satisfies | Status |
|---|---|---|---|---|---|
| T-75 | Specify the amendment: record D-49 and the dated notes on A-39, D-46 and D-48; add scope item 10 (e); define AC-61 and AC-62; write the three lines into PRD Appendices D, E and G; carry the change into the app flow (F-12), the TRD (deliverables, test, performance and content rules), the schema (M-18, M-19) and the design brief (Surface 3 content). Search `README.md`, `assets/` and `docs/` for any other statement of the three facts. Run `ci/check-spec.sh` and `ci/check-paths.sh origin/main`. | `docs/spec/` | `[spec]` | none directly: defines AC-61 and AC-62 | done in the commit that adds this row; the search found the three facts in the three lines only |
| T-76 | In `tests/acceptance/_spec.py` amend the fifth entry of `ROLE_OPENINGS` and the three entries of `FACTS` that carry the Zealtech title, the Examinations Council entry and the dissertation string, to PRD Appendices D and E; `FACTS` keeps 121 entries. Add constants for the two lines of AC-61 and the line of AC-62, and add the tests `test_ac61_...` and `test_ac62_...` to `tests/acceptance/test_readme.py`. No other constant or test is edited. Confirm that the tests of AC-34, AC-35, AC-61 and AC-62 fail on the present `README.md` for the right reason (the earlier wording of the three lines) and that every other test passes. | `tests/acceptance/` | `[test]` | AC-34, AC-35, AC-61, AC-62 | done in `9f900d4`: on the earlier `README.md` five tests fail, those of AC-34 and AC-35, two of AC-61 and one of AC-62, and the other 146 pass |
| T-77 | Change three lines of `README.md` to the text of PRD Appendix G: the fifth role line loses ` (Contract)`; the second entry of the "Earlier" line gains it; the dissertation title is replaced, with `Dissertation (77%): ` and the full stop kept. Change no other byte: the file is 14,314 bytes. Confirm with a comparison against the appendix that no character differs. No image changes. | `README.md` | `[impl]` | AC-34, AC-35, AC-61, AC-62; keeps every other automated criterion | done in `3f29ecb`: three lines change and the file is 14,314 bytes |
| T-78 | Run `ci/test-acceptance.sh`, `ci/test.sh`, `ci/check-spec.sh` and `ci/check-paths.sh origin/main`; all exit 0. | none | none | AC-30 to AC-53 other than AC-39, AC-57 to AC-62 | done on `3f29ecb`: all four exit 0, and the 151 acceptance tests pass |
| T-79 | On the GitHub page of the branch, signed out, read the fifth role line, the "Earlier" line and the first item of the education section against PRD Appendix G, and note the result in pull request #22. | the pull request | none | AC-54 | done on 2026-12-26; the note is in the description of pull request #22 |

T-75 comes first. T-76 to T-79 then run in this order: the tests, which are seen to fail; the README; the four scripts; the reading on the branch page.

## Coverage for the amendment to issue #21

| Criterion | Tasks |
|---|---|
| AC-34 | T-75, T-76, T-77 |
| AC-35 | T-75, T-76, T-77 |
| AC-61 | T-75, T-76, T-77 |
| AC-62 | T-75, T-76, T-77 |
| AC-30 to AC-33, AC-36 to AC-53 other than AC-39, AC-57 to AC-60 (pass conditions unchanged) | T-78 |
| AC-54 | T-79 |

## Done when, for the amendment to issue #21

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- `README.md` equals the text of PRD Appendix G, and its diff against the commit `827dc71` is the three lines of D-49 and nothing else.
- No file under `assets/` differs from the commit `827dc71`.
- The clinical safety item still equals the text of AC-57.
- The pull request carries the note of T-79.
- Nothing under `.github/` or `ci/` changes.
