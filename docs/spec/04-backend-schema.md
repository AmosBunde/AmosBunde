# 04 Data and file schema

This change has no backend: no database, no service, no API and no stored user data. The "schema" is the set of files in the repository and the fixed structure each must have. This document records that structure in the same terms a data schema would use, so the tests and the implementation share one definition.

## Entities

| Entity | Path | Kind | Owner of truth |
|---|---|---|---|
| Profile README | `README.md` | Markdown, UTF-8, LF | this repository |
| Header image, dark | `assets/terminal-dark.svg` | SVG 1.1, UTF-8 | this repository |
| Header image, light | `assets/terminal-light.svg` | SVG 1.1, UTF-8 | this repository |
| Baseline fixture | `tests/acceptance/fixtures/readme-baseline.md` | byte copy of the baseline README | commit `21d3b47a75705e93dcdf5d3831fc3184ef2b1d7e` |
| Distance figure, dark and light | `analysis/held-out-distance/docs/img/distance-dark.svg`, `distance-light.svg` | SVG | unchanged by this work |

Removed entities: `assets/banner-dark.svg`, `assets/banner-light.svg`.

## Profile README: fields

The file is a sequence of blocks in a fixed order.

| # | Block | Type | Source | Rule |
|---|---|---|---|---|
| 1 | Header | HTML `<p align="center">` holding `<picture>` | new | `03-trd.md`, Interface 1 |
| 2 | Heading `$ cat held-out-distance.md` | level 2 | new (C-1) | exact text |
| 3 | Opening paragraph | paragraph | baseline line 6 | unchanged |
| 4 | Distance figure and caption | `<picture>`, `<sub>` | baseline lines 8 to 13 | unchanged |
| 5 | Three paragraphs: finding, the test, what it means | paragraphs | baseline lines 15 to 19 | unchanged |
| 6 | Introduction with Portfolio, LinkedIn, ORCID | paragraph | baseline line 21 | unchanged |
| 7 | Heading `$ ls ./studies` | level 2 | baseline line 23 (C-2) | exact text |
| 8 | Studies lead-in and table of seven rows | paragraph, table | baseline lines 25 to 35 | unchanged except row 4, first cell (C-8) |
| 9 | Heading `$ cat predictions-i-got-wrong.md` | level 3 | baseline line 37 (C-3) | exact text |
| 10 | Lead-in and four predictions | paragraph, list | baseline lines 39 to 44 | unchanged |
| 11 | Heading `$ cat open-questions.md` | level 2 | baseline line 46 (C-4) | exact text |
| 12 | Five open questions | list | baseline lines 48 to 52 | unchanged |
| 13 | Heading `$ cat technical-skills.md` | level 2 | baseline line 54 (C-5) | exact text |
| 14 | Skills table of eight rows | table | baseline lines 56 to 65 | unchanged |
| 15 | Heading `$ ls ./background` | level 2 | baseline line 67 (C-6) | exact text |
| 16 | Four `<details>` blocks: production systems, open source, writing, learning log | HTML and Markdown | baseline lines 69 to 117 | unchanged |
| 17 | Heading `$ cat how-i-work.md` | level 2 | baseline line 119 (C-7) | exact text |
| 18 | Four working rules | list | baseline lines 121 to 124 | unchanged |

Constraints on the whole file:

| Constraint | Value | Criterion |
|---|---|---|
| Heading lines | exactly 7, in the order above | AC-4 |
| `<picture>` elements | exactly 2 | AC-8 |
| Link targets | exactly the 25 of the PRD's Appendix E | AC-6 |
| Allowed HTML tags | `p`, `picture`, `source`, `img`, `sub`, `a`, `details`, `summary`, `b` | AC-9 |
| Final byte | one LF | AC-3 |

## Header image: fields

One record per file. `theme` is `dark` or `light`.

| Field | Type | Value or rule | Criterion |
|---|---|---|---|
| `viewBox` | string | `0 0 720 528` | AC-11 |
| `role` | string | `img` | AC-17 |
| `title` | text | `Terminal session: Amos Bunde` | AC-17 |
| `style` | CSS text | motion only, as in `03-trd.md` | AC-16 |
| `frame` | `rect`, one `path` or `rect` for the bar, one `line`, three `circle` | window, title bar, separator, three window dots | AC-15 |
| `motif` | `g[aria-hidden=true]` with 150 `circle` | coordinates from the baseline banner | AC-17 |
| `lines` | 18 `text` | PRD Appendix A, in order | AC-13 |
| `cursor` | `rect.cursor` | 10 by 18 units after the last prompt | AC-16 |
| `size` | integer, bytes | at most 40,000 | AC-11 |

### Text line record

| Field | Type | Rule |
|---|---|---|
| `index` | integer 1 to 18 | document order |
| `content` | string | PRD Appendix A |
| `x`, `y` | number | `05-design-brief.md`, "Layout"; within 24 to 696 and 0 to 528 |
| `font-size` | number | 14 for line 1, 16 otherwise |
| `role colour` | enum `text`, `prompt`, `key`, `muted` | `05-design-brief.md`, "Colour by line" |
| `reveal group` | enum `none`, `r1` to `r5` | `03-trd.md`, "Reveal groups" |

### Palette record

One per theme, nine colours, each a six-digit hexadecimal value. Values are in `05-design-brief.md`, "Palette".

| Field | Used for |
|---|---|
| `window` | window background |
| `bar` | title bar background |
| `border` | window outline and separator |
| `text` | commands, values, name, mission, cursor |
| `prompt` | the `$` sign |
| `key` | keys of the key and value block, directory names |
| `muted` | window title, window dots |
| `dot` | 129 small circles of the motif |
| `patch` | 21 larger circles of the motif |

## Baseline fixture: fields

| Field | Value |
|---|---|
| Source | `git show 21d3b47a75705e93dcdf5d3831fc3184ef2b1d7e:README.md` |
| Size | 13,130 bytes |
| Lines | 124, final newline present |
| Git blob hash | `19290a18817dce61a3554023a29ff0ca2a5bba6c` |
| Mutability | read-only; replaced only by a specification change (PRD assumption A-10) |

## Relations

```text
README.md  --header <img src>-->      assets/terminal-light.svg
README.md  --header <source srcset>-> assets/terminal-dark.svg
README.md  --figure <img>, <source>-> analysis/held-out-distance/docs/img/distance-{light,dark}.svg
README.md  --link-->                  analysis/held-out-distance/
README.md  ==body equals==            readme-baseline.md lines 5-124 + edits C-1..C-8
terminal-dark.svg  ==same tree, same text, other colours==  terminal-light.svg
terminal-*.svg  --motif coordinates from-->  banner-dark.svg at the baseline commit (then deleted)
```

Cardinality: one README, two header images, one fixture. Each header image is referenced exactly once, from the header block.

## Indexes

None. There is nothing to query. The lookups the tests perform are linear scans of files under 40 KB.

## Migrations

| Step | Change | Reversible by |
|---|---|---|
| M-1 | Add `tests/acceptance/fixtures/readme-baseline.md` and the tests | deleting the folder |
| M-2 | Add `assets/terminal-dark.svg` and `assets/terminal-light.svg` | deleting the two files |
| M-3 | Edit `README.md`: header block, edits C-1 to C-8 | `git revert` of the commit |
| M-4 | Delete `assets/banner-dark.svg` and `assets/banner-light.svg` | `git revert` of the commit; the files remain in history at the baseline commit |

M-2 comes before M-3 so that the README never points to a missing image on the branch. M-4 comes after M-2 because the motif coordinates are read from the old banner. No data is converted and no visitor-side state exists, so there is no rollout or backfill step: the change takes effect when the pull request is merged to `main`.
