# 03 Technical requirements

## Platform constraints

| # | Constraint | Consequence |
|---|---|---|
| P-1 | GitHub renders README Markdown with its own style sheet. Author CSS and JavaScript are not available, and `style` attributes are stripped. | All styling of the page body is done with Markdown structure: headings, code spans, tables, `<details>`. |
| P-2 | GitHub sanitises README HTML against an allow list. | The README uses only `p`, `picture`, `source`, `img`, `sub`, `a`, `details`, `summary`, `b` (AC-9). The one layout attribute used is `align="center"` on `<p>`. |
| P-3 | An SVG shown through `<img>` runs no script, follows no link and loads no outside resource, including fonts. | The images are self-contained: system font stack only, no `href`, no `url()` to outside, no `<image>` (AC-12). |
| P-4 | A `<style>` element inside such an SVG does apply, with `@keyframes` and media queries. | Motion is CSS only and is switched off under `prefers-reduced-motion: reduce` (AC-16). |
| P-5 | GitHub treats text between dollar signs as mathematics in ordinary Markdown text. | Every command heading is a code span, where that syntax does not apply (AC-21). |
| P-6 | README images get `max-width: 100%`. | The header has `width="720"` and no `height`, so it scales down on narrow screens (AC-1). |
| P-7 | The repository is public and the README is shown on the owner's profile page. | Nothing in the files may point to a private repository (AC-7). |

## Deliverables

| Path | Action | Commit prefix |
|---|---|---|
| `assets/terminal-dark.svg` | create | `[impl]` |
| `assets/terminal-light.svg` | create | `[impl]` |
| `README.md` | edit: header block, seven heading lines, one link removed | `[impl]` |
| `assets/banner-dark.svg`, `assets/banner-light.svg` | delete | `[impl]` |
| `tests/acceptance/test_*.py` | create | `[test]` |
| `tests/acceptance/fixtures/readme-baseline.md` | create: byte copy of the baseline README | `[test]` |
| `ci/check-paths.sh` | edit: tighter path rules | `[init]` |
| `ci/check-quick.sh` | edit | `[init]` |
| `.github/workflows/checks.yml` | rename of the workflow file; the workflow is named Checks and runs on every branch | `[init]` |
| `.github/CODEOWNERS` | edit: `.github` added | `[init]` |

The four `[init]` rows are one commit, `5742c30`, which is not part of the product. Decision, 2026-12-23: the owner accepted that commit as part of this pull request. No other path changes. No `pyproject.toml` is added at the repository root: `ci/test-acceptance.sh` then runs `uv run --with pytest pytest -q tests/acceptance`, and `ci/test.sh` reports that there is nothing to test.

## Interface 1: the README header block

The file begins with this block, followed by one empty line. The `alt` value is Appendix B of the PRD, written here as `ALT`.

```html
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/terminal-dark.svg">
    <img src="assets/terminal-light.svg" alt="ALT" width="720">
  </picture>
</p>
```

Requirements:

- The alt text contains no double quotation mark, `<`, `>` or `&`, so it needs no escaping.
- The second `<picture>` (the distance figure) and its `<sub>` caption are unchanged, including `width="100%"`.

## Interface 2: README body

The body after the header block is the baseline lines 5 to 124 with edits C-1 to C-8 of the PRD, Appendix C. The file ends with exactly one newline. Line endings are LF. Encoding is UTF-8; the baseline's U+2212 minus signs are kept.

## Interface 3: the SVG files

Both files follow the same structure; only colour values differ (AC-18).

Document:

- Root: `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 528" role="img">`. No `width` or `height` on the root, no `xmlns:xlink`, no XML processing instruction other than an optional XML declaration, no doctype, no comments that mention tooling.
- Children of the root, in this order: `<title>`, `<style>`, then the drawing.
- `<title>` text: `Terminal session: Amos Bunde`.

Drawing elements allowed: `g`, `rect`, `circle`, `line`, `text`, `tspan`, and at most one `path` (the title bar with rounded top corners). Not allowed: everything listed in AC-12, and `filter`, `mask`, `clipPath`, `pattern`, `linearGradient`, `radialGradient`, `symbol`, `defs`.

Text:

- Exactly 18 `<text>` elements, one per rendered line, in the order of the PRD's Appendix A. A line may be split into `<tspan>` children for colour or for column position.
- Where a line has columns (lines 4 to 10, 16 and 17), each column is a `<tspan>` with its own `x`, so that spacing does not depend on white-space handling.
- `font-family` is set once, on a `<g>` that encloses all text: `ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', 'DejaVu Sans Mono', monospace`.
- `font-size`: 16 for all lines except line 1, the window title, which is 14. `font-weight="700"` on line 3 only.
- Colour and font are presentation attributes on elements (`fill`, `stroke`, `font-family`, `font-size`, `font-weight`, `text-anchor`). The style sheet holds motion only (AC-14, AC-16).

Dot motif:

- One `<g aria-hidden="true">` holding the 150 circles of the present banner, taken from `assets/banner-dark.svg` at the baseline commit: the same `cx`, `cy` and `r` values.
- The group carries `transform="translate(100 195) scale(0.7) translate(-1020.25 -129.45)"`, which places the cluster in a 144-unit square centred at (100, 195).
- The 129 circles with `r="3.2"` take the palette colour `dot`; the 21 circles with `r="4.2"` take `patch`.

Style sheet (the only CSS in the file; property values as given):

```css
.r1, .r2, .r3, .r4, .r5 {
  animation-name: reveal;
  animation-duration: 0.3s;
  animation-timing-function: ease-out;
  animation-fill-mode: backwards;
  animation-iteration-count: 1;
}
.r1 { animation-delay: 0s; }
.r2 { animation-delay: 0.4s; }
.r3 { animation-delay: 0.8s; }
.r4 { animation-delay: 1.2s; }
.r5 { animation-delay: 1.6s; }
.cursor {
  animation-name: blink;
  animation-duration: 1s;
  animation-timing-function: steps(1, end);
  animation-delay: 2s;
  animation-iteration-count: 3;
}
@keyframes reveal { from { opacity: 0; } to { opacity: 1; } }
@keyframes blink { 0% { opacity: 1; } 50% { opacity: 0; } 100% { opacity: 1; } }
@media (prefers-reduced-motion: reduce) {
  * { animation: none !important; }
}
```

Reveal groups (`class` on a `<g>`):

| Class | Content |
|---|---|
| `r1` | lines 2 and 3 |
| `r2` | the dot motif and lines 4 to 10 |
| `r3` | lines 11 to 14 |
| `r4` | lines 15 to 17 |
| `r5` | line 18 and the cursor |

The window frame and title bar (line 1 included) are not animated. The cursor is a `<rect class="cursor">` inside the `r5` group.

Timing bound checked by AC-16: largest delay 2 s, plus largest duration 1 s times largest iteration count 3, equals 5 s.

## Dependencies

| Dependency | Use | Version |
|---|---|---|
| Python | acceptance tests | 3.12, as set in `.github/workflows/checks.yml` |
| pytest | test runner | supplied by `uv run --with pytest`; no pin, no lock file |
| Python standard library | `xml.etree.ElementTree`, `html.parser`, `hashlib`, `re`, `pathlib` | n/a |
| uv | runs the tests | provided by the workflow step `astral-sh/setup-uv@v6` |

No runtime dependency exists: the delivered product is three static files. The tests use no network and no third-party parser.

## Test requirements

- Tests live in `tests/acceptance/` and are named `test_*.py`. Each test function names the criterion it covers in its name or docstring, for example `test_ac03_body_kept_line_for_line`.
- Tests read files relative to the repository root, found from the test file's own path, so they pass from any working directory.
- Tests do not call `git` and do not read `origin/main`. The baseline comes from the fixture, whose integrity is checked by computing the git blob hash in Python: SHA-1 over `b"blob 13130\0"` followed by the file bytes, expected `19290a18817dce61a3554023a29ff0ca2a5bba6c`.
- AC-1 to AC-18 each have at least one automated test. AC-11 to AC-17 are parametrised over both SVG files.
- Before implementation the tests fail for the right reason (missing files, old headings), not on import or collection.
- AC-19 to AC-21 are manual and are recorded in the pull request. The evidence is in comment 7994321556 on pull request #14.
- Limits of the automated tests. They do not check layout beyond the bounds of 24 to 696 horizontally and 0 to 528 vertically: where each line sits inside those bounds, and whether any text overlaps the dot motif, are not tested. They do not check the reveal groups `r1` to `r5`. They do not check which colour role a given line has, only that every text fill is one of the four text roles. Layout is covered by the manual check of AC-19. The automated tests are therefore complete for AC-1 to AC-18 as written, not for every statement in `05-design-brief.md`.

## Performance requirements

- Each SVG is at most 40,000 bytes (AC-11). The present banners are 8,998 bytes each; the new files add 18 lines of text and a short style sheet to the same 150 circles.
- The page makes no request to any host other than GitHub's own for the README and its images (AC-8).
- Motion uses `opacity` only, which the browser composites without layout work, and ends within 5 seconds.
- The acceptance suite completes in under 10 seconds on the workflow runner, excluding the time uv takes to fetch pytest.

## Security and privacy requirements

- No script, event handler, embedded document or outside reference in either SVG (AC-12).
- No tracking pixel, counter, badge service or analytics in the README (AC-8, AC-9).
- No link or text that identifies the private repository (AC-7).
- No secret, token or personal datum beyond what the baseline README already publishes. The header repeats only the owner's name, role, employer, city, site, LinkedIn path and ORCID iD, all present in the baseline or approved in the issue (assumption A-2).
- The files contain no mention of how they were produced: no generator comment, editor metadata or tool signature in the SVG source.

## Accessibility requirements

Target: WCAG 2.2 level AA for the parts the owner controls.

| Success criterion | How it is met |
|---|---|
| 1.1.1 Non-text content | Alt text carries the whole header (AC-2). The dot motif is decorative and hidden from assistive technology (AC-17). |
| 1.3.1 Info and relationships | Sections remain real Markdown headings at the baseline levels (AC-4). |
| 1.4.3 Contrast (minimum) | Every text colour is at least 4.5 to 1 against the window and bar colours (AC-15). |
| 1.4.5 Images of text | The header is an image of text by design; its full content is in the alt text and its facts are repeated as real text directly below it. |
| 1.4.10 Reflow | The header scales to the column; no sideways scroll at 360 px (AC-19). |
| 2.2.2 Pause, stop, hide | All motion ends within 5 seconds (AC-16). |
| 2.3.1 Three flashes | The cursor changes state twice a second for three seconds, below the threshold, and covers 10 by 18 units. |
| 2.3.3 Animation from interactions (AAA, adopted) | Motion is removed under `prefers-reduced-motion: reduce` (AC-16, AC-20). |
| 2.4.6 Headings and labels | Each heading keeps the words that name its section (AC-4). |

## Content and style rules

- British spelling in any new wording, matching the baseline.
- No hype and no new claim. The only new wording is in the header image, its alt text and the headings, and all of it is fixed by Appendices A to C of the PRD.
- Commit subjects are imperative sentences with the node prefix. No trailer and no footer on commits or on the pull request.
