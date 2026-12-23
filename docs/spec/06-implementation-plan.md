# 06 Implementation plan

Tasks run in this order. Each lists the criteria of `01-prd.md` it satisfies, the paths it touches and the commit prefix that `ci/check-paths.sh` expects. One issue (#13), one branch (`13-terminal-profile`), one pull request.

## Tasks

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

## Coverage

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

## Done when

- `ci/check-spec.sh`, `ci/check-paths.sh origin/main`, `ci/test.sh` and `ci/test-acceptance.sh` all exit 0 on the branch.
- The Checks workflow is green on the pull request.
- The pull request carries the four screenshots and the five-second note for AC-19 to AC-21.
- The diff against `main` touches only `README.md`, `assets/`, `tests/acceptance/` and `docs/spec/`, plus `ci/` and `.github/` from the `[init]` commit `5742c30`, which the owner accepted as part of this pull request on 2026-12-23.
