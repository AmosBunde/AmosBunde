# 04 Data and file schema

This product has no backend: no database, no service, no API and no stored user data. The "schema" is the set of files in the repository and the fixed structure each must have. This document records that structure in the same terms a data schema would use, so the tests and the implementation share one definition. It was amended for issue #15 on 2026-12-23; sections that #15 changed say so.

## Entities

Amended by #15.

| Entity | Path | Kind | Owner of truth |
|---|---|---|---|
| Profile README | `README.md` | Markdown, UTF-8, LF | this repository |
| Header image, dark | `assets/header-dark.svg` | SVG 1.1, UTF-8 | this repository |
| Header image, light | `assets/header-light.svg` | SVG 1.1, UTF-8 | this repository |
| Button image, four names in two themes | `assets/cmd-NAME-dark.svg`, `assets/cmd-NAME-light.svg` for NAME in `studies`, `writing`, `contact`, `cv` | SVG 1.1, UTF-8 | this repository |
| Distance figure, dark and light | `analysis/held-out-distance/docs/img/distance-dark.svg`, `distance-light.svg` | SVG | unchanged by this work |
| Site pages | `https://iam-amos.io/writing/`, `/contact/`, `/experience/` | HTML pages | the site's own repository; referenced, never copied |

Removed entities: `assets/banner-dark.svg` and `assets/banner-light.svg` (by #13); `assets/terminal-dark.svg`, `assets/terminal-light.svg` and the baseline fixture `tests/acceptance/fixtures/readme-baseline.md` (by #15).

## Profile README: fields

Amended by #15. The file is a sequence of blocks in a fixed order. "Kept" means the text is that of `README.md` at commit `29e5843`.

| # | Block | Type | Source | Rule |
|---|---|---|---|---|
| 1 | Header | HTML `<p align="center">` holding `<picture>` | amended | `03-trd.md`, Interface 1 |
| 2 | Command bar | HTML `<p align="center">` holding four `<a>`, each with a `<picture>` | new | `03-trd.md`, Interface 2 |
| 3 | Introduction with Portfolio, LinkedIn, ORCID | paragraph | kept, moved up | PRD Appendix G |
| 4 | Heading `$ ls ./studies \| head -3` | level 2 | new | exact text |
| 5 | Three studies | list of three items | repeated from the first three table rows | PRD Appendix G |
| 6 | Heading `$ cat held-out-distance.md` | level 2 | kept | exact text |
| 7 | Section 1: rest of the opening paragraph, distance figure, caption, three paragraphs | `<details>` | kept; first sentence is the summary | PRD Appendix H |
| 8 | Heading `$ ls ./studies` | level 2 | kept | exact text; target of `[ studies ]` |
| 9 | Section 2: studies table of seven rows | `<details>` | kept; lead-in is the summary | PRD Appendix H |
| 10 | Heading `$ cat predictions-i-got-wrong.md` | level 3 | kept | exact text |
| 11 | Section 3: four predictions | `<details>` | kept; lead-in is the summary | PRD Appendix H |
| 12 | Heading `$ cat open-questions.md` | level 2 | kept | exact text |
| 13 | Section 4: five open questions | `<details>` | kept; summary `Open questions` | PRD Appendix H |
| 14 | Heading `$ cat technical-skills.md` | level 2 | kept | exact text |
| 15 | Section 5: skills table of eight rows | `<details>` | kept; summary `Technical skills` | PRD Appendix H |
| 16 | Heading `$ ls ./background` | level 2 | kept | exact text |
| 17 | Sections 6 to 9: production systems, open source, writing, learning log | four `<details>` | kept in every byte | PRD Appendix H |
| 18 | Heading `$ cat how-i-work.md` | level 2 | kept | exact text |
| 19 | Section 10: four working rules | `<details>` | kept; summary `How I work` | PRD Appendix H |

Constraints on the whole file:

| Constraint | Value | Criterion |
|---|---|---|
| Heading lines | exactly 8, in the order above, none inside `<details>` | AC-4 |
| `<picture>` elements | exactly 6 | AC-8 |
| `<details>` elements | exactly 10, not nested, none open | AC-26 |
| Link targets | exactly the 28 of the PRD's Appendix E | AC-6 |
| Recorded facts | all 101 of the PRD's Appendix D | AC-5 |
| Allowed HTML tags | `p`, `picture`, `source`, `img`, `sub`, `a`, `details`, `summary`, `b`, `code` | AC-9 |
| First-screen block (blocks 3 to 5) | at most 1,300 characters | AC-25 |
| Final byte | one LF | `03-trd.md`, Interface 3 |

### Section record

One per `<details>` element.

| Field | Type | Rule |
|---|---|---|
| `index` | integer 1 to 10 | document order |
| `heading` | one of the seven section headings | PRD Appendix H |
| `summary` | HTML string | PRD Appendix H, exact |
| `open` | absent | closed on load |
| `content` | Markdown | starts after one empty line; ends before one empty line and `</details>` |

### Command record

One per button, four in all.

| Field | Type | Rule |
|---|---|---|
| `order` | integer 1 to 4 | PRD Appendix F |
| `name` | enum `studies`, `writing`, `contact`, `cv` | alt text and SVG `<title>` |
| `label` | string | `[ ` + name + ` ]`, drawn in the image |
| `href` | string | PRD Appendix F; a member of Appendix E |
| `dark`, `light` | path | `assets/cmd-NAME-dark.svg`, `assets/cmd-NAME-light.svg` |
| `width` | integer | 108 |

## Header image: fields

Amended by #15. One record per file. `theme` is `dark` or `light`.

| Field | Type | Value or rule | Criterion |
|---|---|---|---|
| `viewBox` | string | `0 0 400 536` | AC-11 |
| `role` | string | `img` | AC-17 |
| `title` | text | `Terminal session: Amos Bunde` | AC-17 |
| `style` | CSS text | motion only, as in `03-trd.md`, "Style sheet" | AC-16 |
| `frame` | `rect`, one `path` for the bar, one `line`, three `circle` | window, title bar, separator, three window dots | AC-15 |
| `motif` | `g[aria-hidden=true]` with 150 `circle` | coordinates from the header of #13 | AC-17 |
| `lines` | 22 `text` | PRD Appendix A, in order | AC-13 |
| `keys` | 32 `tspan.key` | one per typed character | AC-22 |
| `carets` | 37 `rect.caret` | one per caret position, `opacity="0"` | AC-22 |
| `outputs` | 3 `g.out` | the output of each command | AC-22 |
| `cursor` | 1 `rect.cursor` | 8 by 16 units after the last prompt | AC-22 |
| `size` | integer, bytes | at most 40,000 | AC-11 |

### Text line record

| Field | Type | Rule |
|---|---|---|
| `index` | integer 1 to 22 | document order |
| `content` | string | PRD Appendix A |
| `x`, `y` | number | `05-design-brief.md`, "Layout"; within 16 to 384 and 0 to 536 |
| `font-size` | number | 14, inherited from the font group |
| `role colour` | enum `text`, `prompt`, `key`, `muted` | `05-design-brief.md`, "Colour by line" |
| `output group` | enum `none`, 1, 2, 3 | `03-trd.md`, "Groups" |

### Key record

| Field | Type | Rule |
|---|---|---|
| `command` | integer 1 to 3 | `whoami`, `cat mission.txt`, `ls ./studies/` |
| `position` | integer from 0 | index in the command text, spaces counted |
| `character` | one character, not a space | the command text at that position |
| `x` | number | 16 + 8.4 × (2 + position) |
| `delay` | integer, milliseconds | class `at-N`; `03-trd.md`, "The schedule" |

### Caret record

| Field | Type | Rule |
|---|---|---|
| `command` | integer 1 to 3 | as above |
| `position` | integer 0 to the command's length | where the next character will appear |
| `x`, `y` | number | 16 + 8.4 × (2 + position); the line's `y` minus 13 |
| `width`, `height` | number | 8, 16 |
| `delay` | integer, milliseconds | class `at-N` |
| `duration` | integer, milliseconds | class `for-M`; delay plus duration is the next caret's delay |
| `opacity` | attribute | `0` |

### Palette record

One per theme, nine colours, each a six-digit hexadecimal value. Values are in `05-design-brief.md`, "Palette". Unchanged by #15, except that the buttons now use four of the roles.

| Field | Used for |
|---|---|
| `window` | window background; button background |
| `bar` | title bar background |
| `border` | window outline and separator; button outline |
| `text` | commands, values, name, mission, carets, cursor |
| `prompt` | the `$` sign |
| `key` | keys of the key and value block, directory names; the word on a button |
| `muted` | window title, window dots; the brackets on a button |
| `dot` | 129 small circles of the motif |
| `patch` | 21 larger circles of the motif |

## Button image: fields

New in #15. One record per file, eight in all.

| Field | Type | Value or rule | Criterion |
|---|---|---|---|
| `viewBox` | string | `0 0 108 32` | AC-24 |
| `role` | string | `img` | AC-24 |
| `title` | text | the name | AC-24 |
| `chip` | one `rect` | x 0.5, y 0.5, width 107, height 31, corner radius 6; fill `window`, stroke `border` | AC-24 |
| `label` | one `text` with three `tspan` | `[`, the name, `]`; size 14; centred at x 54, baseline y 21 | AC-24 |
| `style`, `class`, animation | none | not present | AC-24 |
| `size` | integer, bytes | at most 2,000 | AC-24 |

## Relations

Amended by #15.

```text
README.md  --header <img src>-->        assets/header-light.svg
README.md  --header <source srcset>-->  assets/header-dark.svg
README.md  --button <img>, <source>-->  assets/cmd-{studies,writing,contact,cv}-{light,dark}.svg
README.md  --button <a href>-->         #-ls-studies (heading "$ ls ./studies" in README.md)
README.md  --button <a href>-->         https://iam-amos.io/writing/ , /contact/ , /experience/
README.md  --figure <img>, <source>-->  analysis/held-out-distance/docs/img/distance-{light,dark}.svg
README.md  --link-->                    analysis/held-out-distance/
README.md  first-screen item n  ==question and prefix of finding==  studies table row n (n = 1..3)
header-dark.svg  ==same tree, same text, same timing, other colours==  header-light.svg
cmd-NAME-dark.svg  ==same tree, same text, other colours==  cmd-NAME-light.svg
header-*.svg  --motif coordinates from-->  terminal-dark.svg at commit 29e5843 (then deleted)
header-*.svg key (command, position j)  ==same delay==  caret (command, position j + 1)
```

Cardinality: one README, two header images, eight button images. Each image is referenced exactly once. Each of the four `href` values of the command bar is a member of the link set; `https://iam-amos.io/writing/` is also the target of a text link in the Writing block.

## Indexes

None. There is nothing to query. The lookups the tests perform are linear scans of files under 40 KB.

## Migrations

M-1 to M-4 were carried out by #13. M-5 to M-9 are those of #15.

| Step | Change | Reversible by |
|---|---|---|
| M-1 | Add `tests/acceptance/fixtures/readme-baseline.md` and the tests | done in `ebb023d`; undone in part by M-5 |
| M-2 | Add `assets/terminal-dark.svg` and `assets/terminal-light.svg` | done in `cc187d7`; undone by M-9 |
| M-3 | Edit `README.md`: header block, edits C-1 to C-8 | done in `cc187d7` |
| M-4 | Delete `assets/banner-dark.svg` and `assets/banner-light.svg` | done in `cc187d7`; the files remain in history |
| M-5 | Amend the acceptance tests to the criteria of #15; delete the fixture and its folder | `git revert` of the commit |
| M-6 | Add `assets/header-dark.svg` and `assets/header-light.svg` | deleting the two files |
| M-7 | Add the eight `assets/cmd-*.svg` files | deleting the eight files |
| M-8 | Edit `README.md`: header block, command bar, first-screen block, six sections wrapped in `<details>` | `git revert` of the commit |
| M-9 | Delete `assets/terminal-dark.svg` and `assets/terminal-light.svg` | `git revert` of the commit; the files remain in history at commit `29e5843` |

M-6 and M-7 come before M-8 so that the README never points to a missing image on the branch. M-9 comes after M-6 because the motif coordinates are read from the old header, and after M-8 because the old README points to the old files. No data is converted and no visitor-side state exists, so there is no rollout or backfill step: the change takes effect when the pull request is merged to `main`. A browser or proxy that has cached an old image cannot show it in a new slot, because every new image has a new file name (assumption A-8).
