# 04 Data and file schema

This product has no backend: no database, no service, no API and no stored user data. The "schema" is the set of files in the repository and the fixed structure each must have. This document records that structure in the terms a data schema would use, so the tests and the implementation share one definition. It was rewritten on 2026-12-23 for issue #15 as redirected by the owner (PRD decision D-20). Issue #19 (2026-12-26) adds the infrastructure block and its record, renumbers the blocks after it and adds M-12 to M-14. Issue #21 (2026-12-26) changes the note on the resume entity, whose path stays, the columns of the text line record and the last paragraph of "Migrations", and adds the header rows constraint and M-15 to M-17.

## Entities

| Entity | Path | Kind | Owner of truth |
|---|---|---|---|
| Profile README | `README.md` | Markdown, UTF-8, LF | this repository; its facts come from the resume file it was built from (PRD A-20), for the infrastructure section from the pages of PRD A-35, and for the changes of issue #21 from the sources of PRD D-45 to D-47 |
| Header image, dark | `assets/header-dark.svg` | SVG 1.1, UTF-8 | this repository |
| Header image, light | `assets/header-light.svg` | SVG 1.1, UTF-8 | this repository |
| Button image, four names in two themes | `assets/btn-NAME-dark.svg`, `assets/btn-NAME-light.svg` for NAME in `resume`, `site`, `linkedin`, `orcid` | SVG 1.1, UTF-8 | this repository |
| Resume | `Amos_Bunde_Resume_ReciprocalResearch_ResearchScientist.pdf` in `AmosBunde/resume` | PDF | that repository; referenced, never copied. The path is unchanged and the file name is historical: from pull request #4 of that repository the content is the owner's general resume (PRD D-44, A-38). The page was built from the earlier content of the same file (PRD A-20) |
| Study repositories | six public repositories under `github.com/AmosBunde` | repositories | referenced |
| Infrastructure pages | two public repositories under `github.com/AmosBunde` and pull request #3954 of `apache/iceberg-rust` | repositories, pull request | referenced; the source of the figures of the infrastructure section (PRD A-35) |
| Site, LinkedIn profile, ORCID record | the addresses of PRD Appendix F | web pages | referenced |

Removed entities: `assets/terminal-dark.svg`, `assets/terminal-light.svg` and the fixture `tests/acceptance/fixtures/readme-baseline.md`. No longer referenced by the README, and left in place: `analysis/held-out-distance/` with its two figures.

## Profile README: fields

The file is a sequence of blocks in a fixed order. Its full text is PRD Appendix G.

| # | Block | Type | Rule |
|---|---|---|---|
| 1 | Header | HTML `<p align="center">` holding one `<picture>` | `03-trd.md`, Interface 1; AC-30, AC-31 |
| 2 | Link bar | HTML `<p align="center">` holding four `<a>`, each with one `<picture>` | `03-trd.md`, Interface 2; AC-32 |
| 3 | Heading `$ cat summary.txt` | level 2 | exact text; AC-33 |
| 4 | Summary | one paragraph | AC-34, AC-59 |
| 5 | Heading `$ ls ./research` | level 2 | exact text |
| 6 | Studies | list of seven study records | AC-34 |
| 7 | Heading `$ ls ./infrastructure` | level 2 | exact text |
| 8 | Infrastructure | list of three infrastructure records | AC-34, AC-58 |
| 9 | Heading `$ cat experience.log` | level 2 | exact text |
| 10 | Roles | seven role records | AC-34 |
| 11 | Heading `$ cat stack.txt` | level 2 | exact text |
| 12 | Skills | table of four skill records | AC-34 |
| 13 | Heading `$ ls ./writing` | level 2 | exact text |
| 14 | Writing | list of three items | AC-34 |
| 15 | Heading `$ cat education.txt` | level 2 | exact text |
| 16 | Degrees | list of two items | AC-34 |
| 17 | Languages | one line | exact text; AC-34 |
| 18 | Executive and professional education | `<details>` with a list of six items | AC-34 |
| 19 | Courses and certifications | `<details>` with a list of seven items | AC-34 |

Constraints on the whole file:

| Constraint | Value | Criterion |
|---|---|---|
| Heading lines | exactly 7, all level 2, none inside `<details>` | AC-33 |
| `<picture>` elements | exactly 5 | AC-41 |
| `<details>` elements | exactly 2, not nested, none open, both in the education section | AC-34 |
| Link targets | exactly the 14 of PRD Appendix F | AC-36 |
| Recorded facts | all 121 of PRD Appendix E; no number outside them | AC-35 |
| Allowed HTML tags | `p`, `picture`, `source`, `img`, `a`, `details`, `summary`, `b` | AC-42 |
| Excluded | private repository names, email addresses, telephone numbers, the strings of AC-40 | AC-37, AC-38, AC-40 |
| Clinical safety item | the fifth list item after the second role line; exactly the text given in AC-57; the only item that contains `judge-free release gate` | AC-57 |
| Infrastructure limits | each of the three items of block 8 contains the two strings that AC-58 gives for it | AC-58 |
| Summary | the paragraph of block 4 begins with `AI systems engineer with a statistics background` and contains the three strings of AC-59, which are those of the owner's paragraph of 2026-12-26, and neither sentence of the mission | AC-59 |
| Final byte | one LF | `03-trd.md`, Interface 3 |

### Study record

One list item of block 6.

| Field | Type | Rule |
|---|---|---|
| Title | text in bold, ending with its own full stop or question mark | a string of PRD Appendix E |
| Repository | URL, optional | present for studies 1, 2, 3, 4, 6 and 7 (targets 5 to 10 of Appendix F); absent for study 5 |
| Findings | one to three sentences | words of the resume; every number is in Appendix E |

### Infrastructure record

One list item of block 8.

| Field | Type | Rule |
|---|---|---|
| Title | text in bold, ending with its own full stop | a string of PRD Appendix E |
| Page | URL, required | targets 12 to 14 of PRD Appendix F, in order: two public repositories of the owner, then pull request #3954 of `apache/iceberg-rust` |
| Findings | two to four sentences | every number is in Appendix E and on the item's own page (PRD A-35) |
| Limit | the last sentence of the item | states what the item does not cover. For the first two items it holds both strings that AC-58 gives; for the third it holds `It covers the order of those two lists only`, and the other string, `merged as pull request #3954`, is in the findings |

### Role record

One entry of block 10.

| Field | Type | Rule |
|---|---|---|
| Opening | bold "Title, Organisation." then the dates and a full stop | one of the seven strings of PRD Appendix D, in order; the first carries the title `Head of Data and Applied AI` (PRD decision D-47), the second `Manager, Data Infrastructure, AIOps and Cloud Engineering` (PRD decision D-39) and the sixth `Data Analytics and Support Engineer` (PRD decision D-46) |
| Place | text ending with a full stop | on the same line; absent for "Earlier" |
| Note | sentence | only for the second role: the promotions and the reporting line |
| Group labels | italic line | only for the second role: two labels |
| Bullets | list items | 2, 7 (5 and 2 under the two labels), 1, 1, 1, 1, 0 |

### Skill record

One data row of block 12.

| Field | Type | Rule |
|---|---|---|
| Area | bold text | `Experiments on AI systems`, `Statistics and design`, `Neuroscience and modelling`, `Computing`, in this order |
| Skills | text | the resume's row, whole |

## Header image: fields

Both files; values in view-box units.

| Field | Value | Criterion |
|---|---|---|
| Root | `svg`, SVG namespace, `viewBox="0 0 400 486"`, `role="img"`, no `width`, no `height` | AC-45, AC-51 |
| Size | at most 20,000 bytes | AC-45 |
| `<title>` | first child; `Terminal session: Amos Bunde` | AC-51 |
| `<style>` | exactly one; motion only | AC-50 |
| Text lines | 20 text line records | AC-47 |
| Key and value block | lines 6 to 13 at y 149 to 296 in steps of 21; a key and a value on lines 6, 8, 9, 11 and 13; a continued value on lines 7, 10 and 12 | AC-60 |
| Keys | 20 key records | AC-53 |
| Carets | 23 caret records | AC-53 |
| Output groups | 2: `out at-1000` (lines 3 to 13), `out at-2660` (lines 15 to 20 and the cursor) | AC-53 |
| Cursor | 1 `<rect class="cursor at-2660 for-600">` | AC-53 |
| Colours | the 7 palette records of the theme | AC-49 |

### Text line record

| Field | Type | Rule |
|---|---|---|
| Number | 1 to 20 | document order |
| Content | string of at most 41 characters | PRD Appendix A; line 4 has 19 characters and line 5 has 40; the value of line 6 has 27 and line 7 has 8 |
| `x`, `y` | numbers | `05-design-brief.md`, "Layout"; 16 ≤ x ≤ 384, 0 ≤ y ≤ 486 |
| Columns | zero or two `<tspan>` with their own `x` | lines 6, 8, 9, 11 and 13: key at 16 in the `key` colour, value at 116.8. Lines 7, 10 and 12 continue the value above them: no `<tspan>`, `x` 116.8 on the `<text>` (AC-60) |
| Fill | one of `text`, `prompt`, `key`, `muted` | `05-design-brief.md`, "Colour by line" |

### Key record

| Field | Type | Rule |
|---|---|---|
| Command | 1 or 2 | `whoami`, `cat mission.txt` |
| Position | integer from 0 | index into the command, spaces counted |
| Character | one character, not a space | sole content of a `<tspan class="key at-N">` |
| `x` | number | 16 + 8.4 × (2 + position) |
| Delay | N, milliseconds | `03-trd.md`, "The schedule" |

### Caret record

| Field | Type | Rule |
|---|---|---|
| Command, position | as above, position 0 to the command's length | one caret per position |
| `x`, `y` | numbers | grid `x`; `y` is the line's `y` minus 13 (43 or 313) |
| Size | 8 by 16 | fixed |
| Delay, duration | N and M, milliseconds | `at-N`, `for-M`; the 23 carets tile 0 to 2660 |
| Resting state | `opacity="0"` | hidden when no animation applies |

### Palette record

| Field | Type | Rule |
|---|---|---|
| Role | `window`, `bar`, `border`, `text`, `prompt`, `key`, `muted` | seven per theme |
| Value | `#RRGGBB`, upper case | `05-design-brief.md`, "Palette" |
| Contrast | ratio against `window` and `bar` | at least 4.5 for the four text roles |

## Button image: fields

Eight files.

| Field | Value | Criterion |
|---|---|---|
| Root | `svg`, SVG namespace, `viewBox="0 0 W 32"`, `role="img"`, no `width`, no `height` | AC-44 |
| Size | at most 2,000 bytes | AC-44 |
| `<title>` | first child; LABEL | AC-44 |
| Chip | one `<rect>`: x 0.5, y 0.5, width W − 1, height 31, `rx` 6; fill `window`, stroke `border` | AC-44 |
| Label | one `<text>` at x W ÷ 2, y 21, `text-anchor="middle"`, size 14: `[`, LABEL, `]` in three `<tspan>` | AC-44 |
| W by NAME | `resume` 134, `site` 142, `linkedin` 116, `orcid` 90 | PRD Appendix C |

## Relations

- The README references each of the ten images exactly once: the header pair in block 1, the four button pairs in block 2.
- Each button's `href` is a member of the link set. No link target occurs twice in the README except that `https://iam-amos.io` and `https://iam-amos.io/writing/` are distinct targets on the same site.
- Each dark image has exactly one light counterpart with the same structure (AC-52, AC-44).
- Every fact string of PRD Appendix E belongs to the README; the header images repeat a subset of them as drawn text (PRD Appendix A), and the alt text repeats that subset in the README.
- Each of the three infrastructure records has exactly one link target, and no target of the research section is repeated in it.
- Nothing in the repository refers to the two private repositories.

## Indexes

None. There is nothing to query. The lookups the tests perform are linear scans of files under 20 KB.

## Migrations

M-1 to M-4 were carried out by issue #13 in pull request #14 and are on `main`. M-5 to M-9 are those of issue #15, M-10 and M-11 those of issue #17 (pull request #18, merged into `main` on 2026-12-26), M-12 to M-14 those of issue #19 (pull request #20, merged into `main` on 2026-12-26), and M-15 to M-17 those of issue #21, with M-18 and M-19 for its amendment of 2026-12-26.

| Step | Change | Reversible by |
|---|---|---|
| M-1 | Add `tests/acceptance/fixtures/readme-baseline.md` and the tests of AC-1 to AC-18 | done in `ebb023d`; undone by M-5 |
| M-2 | Add `assets/terminal-dark.svg` and `assets/terminal-light.svg` | done in `cc187d7`; undone by M-9 |
| M-3 | Edit `README.md`: terminal header and command headings | done in `cc187d7`; replaced by M-8 |
| M-4 | Delete `assets/banner-dark.svg` and `assets/banner-light.svg` | done in `cc187d7` |
| M-5 | Replace the acceptance tests with tests for AC-30 to AC-53; delete the fixture and its folder | `git revert` of the commit |
| M-6 | Add `assets/header-dark.svg` and `assets/header-light.svg` | deleting the two files |
| M-7 | Add the eight `assets/btn-*.svg` files | deleting the eight files |
| M-8 | Replace `README.md` with the text of PRD Appendix G | `git revert` of the commit |
| M-9 | Delete `assets/terminal-dark.svg` and `assets/terminal-light.svg` | `git revert` of the commit |
| M-10 | Issue #17: add the tests of AC-57 | `git revert` of the commit |
| M-11 | Issue #17: replace the one list item of `README.md` named in AC-57 with its text in PRD Appendix G | `git revert` of the commit; the earlier wording of that item is not reproduced here |
| M-12 | Issue #19: amend the constants of AC-31 and AC-47, amend the constants and the tests of AC-33 to AC-36 and add the tests of AC-58 and AC-59 | `git revert` of the commit |
| M-13 | Issue #19: in `README.md`, replace the title and the mission in the header's alt text and the summary paragraph, insert the infrastructure section and change the title in the second role line, to the text of PRD Appendix G | `git revert` of the commit |
| M-14 | Issue #19: in `assets/header-dark.svg` and `assets/header-light.svg`, replace the text of lines 4, 5 and 15 to 19 with the lines of PRD Appendix A; the file names stay, since the slot and the structure are the same | `git revert` of the commit |
| M-15 | Issue #21: amend the constants of AC-31, AC-34, AC-35 and AC-47 and add the tests of AC-60; the constants of AC-32 and AC-36 are as on `main` | `git revert` of the commit |
| M-16 | Issue #21: in `README.md`, replace the role and the location in the header's alt text, the title in the first role line, the title in the sixth role line and two titles in the "Earlier" line, to the text of PRD Appendix G; the link bar block is not touched | `git revert` of the commit |
| M-17 | Issue #21: in `assets/header-dark.svg` and `assets/header-light.svg`, change the three `<text>` elements of lines 6, 7 and 8 as `03-trd.md`, Interface 4, gives them; the file names stay, since the slot, the view box and the structure are the same | `git revert` of the commit |
| M-18 | Amendment to issue #21: amend the fifth role opening and three fact strings among the constants of AC-34 and AC-35, and add the tests of AC-61 and AC-62 | `git revert` of the commit |
| M-19 | Amendment to issue #21: in `README.md`, change the fifth role line, the "Earlier" line and the first item of the education section to the text of PRD Appendix G; no image is touched | `git revert` of the commit |

M-12 comes before M-13 and M-14, which belong together so that the alt text and the images never differ in their title or their mission. Lines 4 and 5 change in the same step as lines 15 to 19: the new line 5 has 40 characters and needs no change to any other field of the image (PRD A-36, D-43). M-10 comes before M-11, and neither touches an image. M-6 and M-7 come before M-8, and M-9 after it, so that the README never points to a missing image on the branch. No data is converted and no visitor-side state exists, so there is no rollout or backfill step: the change to the README takes effect when the pull request is merged to `main`.

M-15 comes before M-16 and M-17, which belong together so that the alt text and the images never differ in the role or the location. M-18 comes before M-19; M-19 changes text of the README only, so no cached image is involved. No migration of this repository touches the resume or the link to it. The general resume replaces the content of the linked file through pull request #4 of `AmosBunde/resume`; the file name and the address stay, so the first button works before and after that merge and the two merges can come in either order (PRD D-44).

The ten images of issue #15 were added under new file names, so a cached copy of an older image could not be shown in their slots (assumption A-29). That does not hold for M-14 and M-17: the two header images keep their file names, `assets/header-dark.svg` and `assets/header-light.svg`, and are changed in place. GitHub serves README images through its image cache, so after such a merge a visitor may be shown the earlier picture for a while, beside the new alt text and the new body of the README. No step of this repository clears that cache; the picture follows when the cached copy expires. Because the view box and the `width` attribute are the same before and after, the earlier picture fills the same space while it is shown.
