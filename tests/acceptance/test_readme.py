"""Acceptance tests AC-1 to AC-10: the profile README (docs/spec/01-prd.md)."""

import re

import _spec as spec
from _support import (
    FIXTURES,
    ROOT,
    git_blob_hash,
    header_block,
    html_tags,
    link_targets,
    lines_outside_fences,
    read_text,
    strip_code,
)

README = "README.md"
ALLOWED_TAGS = {"p", "picture", "source", "img", "sub", "a", "details", "summary", "b"}


def readme():
    return read_text(README)


def header_tags():
    """The tags of the header block, checked against the shape in AC-1."""
    head, _ = header_block(readme())
    return html_tags(head)


# ---------------------------------------------------------------- AC-1


def test_ac1_readme_opens_with_picture_header_block():
    tags = header_tags()
    opening = [(c, n) for c, n, _, _ in tags]
    if opening[0] == (False, "p"):
        p_attrs = tags[0][2]
        assert p_attrs == {"align": "center"}, (
            f'the wrapping <p> must be <p align="center">, found attributes {p_attrs}'
        )
        assert opening[-1] == (True, "p"), "the wrapping <p> is not closed after the <picture>"
        inner = tags[1:-1]
    else:
        inner = tags
    shape = [(c, n) for c, n, _, _ in inner]
    assert shape == [(False, "picture"), (False, "source"), (False, "img"), (True, "picture")], (
        "the header block must be <picture> holding exactly one <source> then exactly one "
        f"<img>, and nothing else; found {shape}"
    )
    source, img = inner[1][2], inner[2][2]
    assert source.get("media") == "(prefers-color-scheme: dark)", f"<source media> is {source.get('media')!r}"
    assert source.get("srcset") == "assets/terminal-dark.svg", f"<source srcset> is {source.get('srcset')!r}"
    assert img.get("src") == "assets/terminal-light.svg", f"<img src> is {img.get('src')!r}"
    assert img.get("width") == "720", f"<img width> is {img.get('width')!r}"
    assert "height" not in img, f"<img> has a height attribute ({img['height']!r})"


# ---------------------------------------------------------------- AC-2


def test_ac2_header_alt_text_equals_appendix_b():
    imgs = [attrs for closing, name, attrs, _ in header_tags() if name == "img" and not closing]
    assert len(imgs) == 1, f"expected one <img> in the header block, found {len(imgs)}"
    alt = imgs[0].get("alt")
    assert alt == spec.HEADER_ALT, f"header alt text differs from Appendix B:\n got: {alt!r}\nwant: {spec.HEADER_ALT!r}"


# ---------------------------------------------------------------- AC-3


def expected_body_lines():
    data = (FIXTURES / "readme-baseline.md").read_bytes()
    assert git_blob_hash(data) == spec.BASELINE_BLOB, (
        "tests/acceptance/fixtures/readme-baseline.md is not README.md at "
        f"{spec.BASELINE_COMMIT}; recreate it with git show {spec.BASELINE_COMMIT}:README.md"
    )
    assert len(data) == spec.BASELINE_BYTES
    text = data.decode("utf-8")
    assert text.endswith("\n") and not text.endswith("\n\n")
    lines = text.split("\n")[:-1]
    assert len(lines) == spec.BASELINE_LINES

    edited = {}
    for number, old, new in spec.HEADING_EDITS:
        assert lines[number - 1] == old, f"baseline line {number} is not {old!r}"
        edited[number] = new
    row = lines[spec.LINK_EDIT_LINE - 1]
    assert row.startswith("| " + spec.LINK_EDIT_OLD + " |"), f"baseline line {spec.LINK_EDIT_LINE} is unexpected"
    edited[spec.LINK_EDIT_LINE] = row.replace(spec.LINK_EDIT_OLD, spec.LINK_EDIT_NEW, 1)

    out = []
    for number in range(5, spec.BASELINE_LINES + 1):  # lines 1 to 4 are the old banner
        if number == 6:
            out += [spec.OPENING_HEADING, ""]
        out.append(edited.get(number, lines[number - 1]))
    return out


def test_ac3_body_follows_baseline_line_for_line():
    expected = expected_body_lines()
    _, body = header_block(readme())
    got = body.split("\n")
    want = expected + [""]  # the file ends with exactly one newline
    for i, (g, w) in enumerate(zip(got, want), start=1):
        assert g == w, f"body line {i} after the header block differs:\n got: {g!r}\nwant: {w!r}"
    assert len(got) == len(want), (
        f"body after the header block has {len(got) - 1} lines (counting the final newline), "
        f"expected {len(want) - 1}; the file must end with a single newline"
    )


# ---------------------------------------------------------------- AC-4


def test_ac4_headings_are_the_seven_command_headings():
    headings = [line for line in lines_outside_fences(readme()) if line.startswith("#")]
    assert headings == spec.HEADINGS, f"heading lines differ from Appendix C:\n got: {headings}\nwant: {spec.HEADINGS}"


# ---------------------------------------------------------------- AC-5


def test_ac5_all_101_recorded_facts_present():
    assert len(spec.RECORDED_FACTS) == 101
    text = readme()
    missing = [fact for fact in spec.RECORDED_FACTS if fact not in text]
    assert not missing, f"{len(missing)} recorded facts are missing from README.md: {missing}"


# ---------------------------------------------------------------- AC-6


def test_ac6_link_targets_equal_appendix_e():
    assert len(spec.LINK_TARGETS) == 25
    got = link_targets(readme())
    want = set(spec.LINK_TARGETS)
    assert got == want, (
        f"link targets differ from Appendix E; unexpected: {sorted(got - want)}; missing: {sorted(want - got)}"
    )


# ---------------------------------------------------------------- AC-7


def test_ac7_private_repository_not_named_or_linked():
    for rel in (README, "assets/terminal-dark.svg", "assets/terminal-light.svg"):
        assert spec.PRIVATE_REPO not in read_text(rel), f"{rel} contains {spec.PRIVATE_REPO}"
    prefix = "| Real regression, or a broken measurement? |"
    rows = [line for line in readme().split("\n") if line.startswith(prefix)]
    assert len(rows) == 1, f"expected one table row starting {prefix!r}, found {len(rows)}"
    first_cell = rows[0].split("|")[1]
    assert "](" not in first_cell and "<a" not in first_cell.lower() and "http" not in first_cell, (
        f"the first cell of the row still holds a link: {first_cell!r}"
    )


# ---------------------------------------------------------------- AC-8


def test_ac8_images_are_two_local_pictures_with_alt_text():
    text = readme()
    tags = html_tags(text)
    pictures = [t for t in tags if t[1] == "picture" and not t[0]]
    assert len(pictures) == 2, f"README.md has {len(pictures)} <picture> elements, expected 2"
    assert not re.search(r"!\[[^\]]*\]\s*[\(\[]", strip_code(text)), "README.md uses Markdown image syntax"
    for closing, name, attrs, _ in tags:
        if closing:
            continue
        for key in ("src", "srcset"):
            if key not in attrs:
                continue
            value = attrs[key]
            assert value, f"empty {key} on <{name}>"
            assert ":" not in value and not value.startswith("/"), f"{key}={value!r} is not a relative path"
            assert (ROOT / value).is_file(), f"{key}={value!r} names a file that does not exist"
        if name == "img":
            assert attrs.get("alt", "").strip(), f"<img src={attrs.get('src')!r}> has no alt text"


# ---------------------------------------------------------------- AC-9


def test_ac9_only_allowed_html_tags_and_attributes():
    for closing, name, attrs, _ in html_tags(readme()):
        assert name in ALLOWED_TAGS, f"README.md uses the tag <{name}>, which is not allowed"
        assert "style" not in attrs, f"<{name}> has a style attribute"
        events = [a for a in attrs if a.startswith("on")]
        assert not events, f"<{name}> has event attributes {events}"


# ---------------------------------------------------------------- AC-10


def test_ac10_old_banners_removed():
    for rel in ("assets/banner-dark.svg", "assets/banner-light.svg"):
        assert not (ROOT / rel).exists(), f"{rel} still exists"
    assert "banner-" not in readme(), "README.md still refers to banner-"
