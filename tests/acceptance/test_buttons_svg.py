"""Acceptance test AC-44: the eight button images (docs/spec/01-prd.md)."""

import pytest

import _spec as spec
from _support import (
    ROOT,
    SVG_NS,
    collapse,
    effective_fill,
    load_svg,
    local,
    masked_sequence,
    paint_values,
    parent_map,
    same_colour,
    svg_elements,
    svg_prohibitions,
    text_pieces,
)

CASES = [
    (name, label, width, theme)
    for name, label, width, _ in spec.BUTTONS
    for theme in spec.THEMES
]
IDS = [f"{name}-{theme}" for name, _, _, theme in CASES]
case_param = pytest.mark.parametrize("name,label,width,theme", CASES, ids=IDS)


def button(name, theme):
    return load_svg(spec.button_file(name, theme))


@case_param
def test_ac44_root_viewbox_role_and_size(name, label, width, theme):
    rel = spec.button_file(name, theme)
    _, root = button(name, theme)
    assert root.tag == f"{{{SVG_NS}}}svg", f"{rel}: root is {root.tag}"
    assert root.get("viewBox") == f"0 0 {width} 32", f"{rel}: viewBox is {root.get('viewBox')!r}"
    assert root.get("role") == "img", f"{rel}: role is {root.get('role')!r}"
    assert "width" not in root.attrib and "height" not in root.attrib, (
        f"{rel}: the root has a width or height"
    )
    size = (ROOT / rel).stat().st_size
    assert size <= spec.BUTTON_MAX_BYTES, f"{rel} is {size} bytes"


@case_param
def test_ac44_title_is_first_child(name, label, width, theme):
    _, root = button(name, theme)
    kids = list(root)
    assert kids and local(kids[0].tag) == "title", "the first child is not <title>"
    assert (kids[0].text or "") == label, f"<title> is {kids[0].text!r}, not {label!r}"


@case_param
def test_ac44_prohibitions(name, label, width, theme):
    source, root = button(name, theme)
    problems = svg_prohibitions(source, root)
    for e in root.iter():
        if not isinstance(e.tag, str):
            continue
        if local(e.tag) in ("style", "path"):
            problems.append(f"<{local(e.tag)}> element")
        if "class" in e.attrib:
            problems.append(f"class attribute on <{local(e.tag)}>")
    assert not problems, f"{spec.button_file(name, theme)}: {problems}"


@case_param
def test_ac44_one_text_with_bracketed_label(name, label, width, theme):
    _, root = button(name, theme)
    texts = svg_elements(root, "text")
    assert len(texts) == 1, f"expected one <text>, found {len(texts)}"
    text = texts[0]
    assert collapse("".join(text.itertext())) == f"[ {label} ]"
    assert text.get("font-size") == "14", f"font-size is {text.get('font-size')!r}"
    family = text.get("font-family", "")
    assert family.split(",")[-1].strip().strip("'\"") == "monospace", (
        f"font-family {family!r} does not end with monospace"
    )
    assert text.get("text-anchor") == "middle", f"text-anchor is {text.get('text-anchor')!r}"
    assert abs(float(text.get("x", "nan")) - width / 2) < 1e-9, (
        f"x is {text.get('x')!r}, not {width / 2}"
    )


@case_param
def test_ac44_colours(name, label, width, theme):
    palette = spec.PALETTES[theme]
    _, root = button(name, theme)
    parents = parent_map(root)
    rects = svg_elements(root, "rect")
    assert len(rects) == 1, f"expected one <rect>, found {len(rects)}"
    rect = rects[0]
    assert same_colour(rect.get("fill", ""), palette["window"]), f"rect fill is {rect.get('fill')!r}"
    assert same_colour(rect.get("stroke", ""), palette["border"]), (
        f"rect stroke is {rect.get('stroke')!r}"
    )
    text = svg_elements(root, "text")[0]
    for owner, chunk in text_pieces(text):
        fill = effective_fill(owner, parents) or ""
        for ch in chunk:
            if ch.isspace():
                continue
            role = "muted" if ch in "[]" else "key"
            assert same_colour(fill, palette[role]), (
                f"character {ch!r} is filled {fill!r}, not {role} {palette[role]}"
            )
    allowed = {
        ("fill", palette["window"].lower()),
        ("fill", palette["muted"].lower()),
        ("fill", palette["key"].lower()),
        ("stroke", palette["border"].lower()),
    }
    other = [
        (local(e.tag), prop, value)
        for e, prop, value in paint_values(root)
        if (prop, value.lower()) not in allowed
    ]
    assert not other, f"fill or stroke values outside the button palette: {other}"


@pytest.mark.parametrize("name", [b[0] for b in spec.BUTTONS])
def test_ac44_theme_parity(name):
    _, dark = button(name, "dark")
    _, light = button(name, "light")
    assert masked_sequence(dark) == masked_sequence(light), (
        f"btn-{name}: the two themes differ in more than fill and stroke values"
    )
