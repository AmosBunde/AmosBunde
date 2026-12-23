"""Acceptance tests AC-11 to AC-18: the two header images (docs/spec/01-prd.md)."""

import re
import xml.etree.ElementTree as ET

import pytest

import _spec as spec
from _support import (
    ROOT,
    SVG_NS,
    ancestors,
    collapse,
    contrast_ratio,
    css_time_seconds,
    load_svg,
    local,
    parent_map,
    parse_css,
    svg_elements,
    walk_css,
)

THEMES = sorted(spec.THEME_FILES)
theme_param = pytest.mark.parametrize("theme", THEMES)

FORBIDDEN_ELEMENTS = {
    "script", "foreignObject", "image", "iframe", "a", "use",
    "animate", "animateTransform", "animateMotion", "set",
}
STYLE_ONLY_FORBIDDEN = {"opacity", "visibility", "display", "fill", "stroke", "font-size", "font-family"}
NUMBER = r"-?\d+(?:\.\d+)?"


def svg(theme):
    return load_svg(spec.THEME_FILES[theme])


def style_text(root):
    styles = svg_elements(root, "style")
    assert len(styles) == 1, f"expected one <style> element, found {len(styles)}"
    return "".join(styles[0].itertext())


def numbers(value):
    parts = value.replace(",", " ").split()
    for p in parts:
        assert re.fullmatch(NUMBER, p), f"coordinate {value!r} is not a plain number list"
    return [float(p) for p in parts]


# ---------------------------------------------------------------- AC-11


@theme_param
def test_ac11_well_formed_svg_with_viewbox_and_size(theme):
    rel = spec.THEME_FILES[theme]
    path = ROOT / rel
    assert path.is_file(), f"{rel} does not exist"
    size = path.stat().st_size
    assert size <= 40000, f"{rel} is {size} bytes, more than 40,000"
    try:
        root = ET.parse(path).getroot()
    except ET.ParseError as exc:
        pytest.fail(f"{rel} is not well-formed XML: {exc}")
    assert root.tag == f"{{{SVG_NS}}}svg", f"root element is {root.tag}, not svg in the SVG namespace"
    assert root.get("viewBox") == "0 0 720 528", f"viewBox is {root.get('viewBox')!r}"


# ---------------------------------------------------------------- AC-12


@theme_param
def test_ac12_nothing_executable_or_external(theme):
    source, root = svg(theme)
    for elem in root.iter():
        name = local(elem.tag)
        assert name not in FORBIDDEN_ELEMENTS, f"forbidden element <{name}>"
        for attr in elem.attrib:
            aname = local(attr)
            assert not aname.lower().startswith("on"), f"event attribute {aname} on <{name}>"
            assert aname.lower() != "href", f"href attribute ({attr}) on <{name}>"
    bad_urls = re.findall(r"url\(\s*(?!#)[^)]*\)?", source, flags=re.I)
    assert not bad_urls, f"url() that is not a fragment reference: {bad_urls}"
    assert "@import" not in source.lower(), "@import in the file"
    assert "@font-face" not in source.lower(), "@font-face in the file"
    http = [m.start() for m in re.finditer("http", source, flags=re.I)]
    assert len(http) == 1, f"'http' occurs {len(http)} times; only the SVG namespace declaration may contain it"
    assert re.search(r"""xmlns\s*=\s*["']http://www\.w3\.org/2000/svg["']""", source), (
        "the one 'http' is not the SVG namespace declaration"
    )
    assert source.find("http") in [
        m.start() + m.group(0).index("http")
        for m in re.finditer(r"""xmlns\s*=\s*["']http://www\.w3\.org/2000/svg["']""", source)
    ]


# ---------------------------------------------------------------- AC-13


@theme_param
def test_ac13_text_lines_equal_appendix_a_and_no_glyph_paths(theme):
    _, root = svg(theme)
    texts = svg_elements(root, "text")
    lines = [collapse("".join(t.itertext())) for t in texts]
    assert len(texts) == 18, f"expected 18 <text> elements, found {len(texts)}: {lines}"
    for i, (got, want) in enumerate(zip(lines, spec.HEADER_LINES), start=1):
        assert got == want, f"text line {i} differs from Appendix A:\n got: {got!r}\nwant: {want!r}"
    paths = svg_elements(root, "path")
    assert len(paths) <= 1, f"{len(paths)} <path> elements; at most one (the title bar) is allowed"


# ---------------------------------------------------------------- AC-14


@theme_param
def test_ac14_legible_type_set_by_presentation_attributes(theme):
    _, root = svg(theme)
    parents = parent_map(root)
    for elem in root.iter():
        name = local(elem.tag)
        style_attr = elem.get("style", "")
        for prop in ("font-size", "font-family", "fill", "stroke"):
            assert not re.search(rf"(^|;)\s*{prop}\s*:", style_attr), (
                f"<{name}> sets {prop} in a style attribute, not a presentation attribute"
            )
        if "font-size" in elem.attrib:
            value = elem.get("font-size")
            assert re.fullmatch(NUMBER, value.strip()), f"font-size {value!r} is not a plain number"
            assert float(value) >= 14, f"font-size {value} is below 14"
        if "font-family" in elem.attrib:
            last = elem.get("font-family").split(",")[-1].strip().strip("'\"")
            assert last == "monospace", f"font-family {elem.get('font-family')!r} does not end with monospace"
        if name in ("text", "tspan"):
            for x in numbers(elem.get("x", "")):
                assert 24 <= x <= 696, f"<{name}> x={x} is outside 24 to 696"
            for y in numbers(elem.get("y", "")):
                assert 0 <= y <= 528, f"<{name}> y={y} is outside 0 to 528"
    texts = svg_elements(root, "text")
    assert texts, "the file has no <text> elements"
    for t in texts:
        for e in [t] + ancestors(t, parents):
            for attr in ("opacity", "visibility", "display"):
                assert attr not in e.attrib, (
                    f"<{local(e.tag)}> holding the text {collapse(''.join(t.itertext()))!r} has a {attr} attribute"
                )


# ---------------------------------------------------------------- AC-15


@theme_param
def test_ac15_colours_from_theme_palette_with_contrast(theme):
    palette = {role: value.upper() for role, value in spec.PALETTES[theme].items()}
    allowed = set(palette.values())
    text_colours = {palette[r] for r in spec.TEXT_ROLES}
    for role in spec.TEXT_ROLES:
        for ground in ("window", "bar"):
            ratio = contrast_ratio(palette[role], palette[ground])
            assert ratio >= 4.5, f"{theme} {role} against {ground} has contrast {ratio:.2f}, below 4.5"

    _, root = svg(theme)
    parents = parent_map(root)
    for elem in root.iter():
        for attr in ("fill", "stroke"):
            if attr in elem.attrib:
                value = elem.get(attr).strip()
                assert value == "none" or value.upper() in allowed, (
                    f"<{local(elem.tag)}> {attr}={value!r} is not in the {theme} palette"
                )
    runs = svg_elements(root, "text") + svg_elements(root, "tspan")
    assert runs, "the file has no <text> elements"
    for run in runs:
        fill = next((e.get("fill") for e in [run] + ancestors(run, parents) if "fill" in e.attrib), None)
        assert fill is not None and fill.strip().upper() in text_colours, (
            f"<{local(run.tag)}> {collapse(''.join(run.itertext()))!r} has effective fill {fill!r}, "
            "not one of the text, prompt, key or muted colours"
        )


# ---------------------------------------------------------------- AC-16


def reduced_motion_ok(nodes):
    for node in nodes:
        if "children" not in node:
            continue
        prelude = re.sub(r"\s+", " ", node["prelude"].lower()).strip()
        if prelude == "@media (prefers-reduced-motion: reduce)":
            for child in node["children"]:
                if child.get("decls") is not None and child["prelude"].strip() == "*":
                    decls = [(p, re.sub(r"\s+", " ", v.lower())) for p, v in child["decls"]]
                    if ("animation", "none !important") in decls:
                        return True
    return False


@theme_param
def test_ac16_motion_is_short_and_honours_reduced_motion(theme):
    source, root = svg(theme)
    assert "infinite" not in source, "the word 'infinite' occurs in the file"
    nodes = parse_css(style_text(root))
    assert reduced_motion_ok(nodes), (
        "no '@media (prefers-reduced-motion: reduce)' block with a '*' rule declaring 'animation: none !important'"
    )
    statements = [n["prelude"] for n in nodes if n.get("statement")]
    assert not statements, f"unexpected style sheet statements: {statements}"

    delays, durations, counts = [0.0], [0.0], [1.0]
    for context, node in walk_css(nodes):
        ctx = [re.sub(r"\s+", " ", c.lower()) for c in context]
        in_keyframes = any(c.startswith(("@keyframes", "@-webkit-keyframes")) for c in ctx)
        in_reduced = "@media (prefers-reduced-motion: reduce)" in ctx
        for prop, value in node["decls"]:
            if in_keyframes:
                assert prop == "opacity", f"@keyframes changes {prop}; only opacity is allowed"
                continue
            assert prop not in STYLE_ONLY_FORBIDDEN, f"rule {node['prelude']!r} declares {prop}"
            if prop == "animation":
                assert in_reduced, f"rule {node['prelude']!r} uses the animation shorthand"
            elif prop == "animation-delay":
                delays += [css_time_seconds(v) for v in value.split(",")]
            elif prop == "animation-duration":
                durations += [css_time_seconds(v) for v in value.split(",")]
            elif prop == "animation-iteration-count":
                for v in value.split(","):
                    assert re.fullmatch(r"\s*\d*\.?\d+\s*", v), f"animation-iteration-count {v!r} is not a number"
                    counts.append(float(v))
    total = max(delays) + max(durations) * max(counts)
    assert total <= 5, f"motion may last {total:.2f} s (delay {max(delays)} + {max(durations)} x {max(counts)}), more than 5 s"


# ---------------------------------------------------------------- AC-17


@theme_param
def test_ac17_accessible_name_and_hidden_motif(theme):
    _, root = svg(theme)
    assert root.get("role") == "img", f"root role is {root.get('role')!r}, not 'img'"
    children = list(root)
    assert children and children[0].tag == f"{{{SVG_NS}}}title", "the first child of the root is not <title>"
    assert (children[0].text or "").strip() == "Terminal session: Amos Bunde", (
        f"<title> text is {children[0].text!r}"
    )
    # The dot motif is drawn in the palette's dot and patch colours.
    motif = {spec.PALETTES[theme][r].upper() for r in spec.MOTIF_ROLES}
    parents = parent_map(root)
    motif_elems = [
        e for e in root.iter()
        if any((e.get(a) or "").strip().upper() in motif for a in ("fill", "stroke"))
    ]
    assert motif_elems, "no element is drawn in the dot or patch colour"
    for e in motif_elems:
        holders = [g for g in [e] + ancestors(e, parents) if g.tag == f"{{{SVG_NS}}}g"]
        assert any(g.get("aria-hidden") == "true" for g in holders), (
            f"<{local(e.tag)}> of the dot motif is not inside a <g aria-hidden=\"true\">"
        )


# ---------------------------------------------------------------- AC-18


def masked(root):
    out = []
    for elem in root.iter():
        attrs = {k: ("<colour>" if local(k) in ("fill", "stroke") else v) for k, v in elem.attrib.items()}
        out.append((elem.tag, sorted(attrs.items()), elem.text or "", elem.tail or ""))
    return out


def test_ac18_themes_differ_only_in_colour():
    _, dark = svg("dark")
    _, light = svg("light")
    dark_names = [e.tag for e in dark.iter()]
    light_names = [e.tag for e in light.iter()]
    assert dark_names == light_names, "the two files have different element sequences"
    dark_text = ["".join(t.itertext()) for t in dark.iter()]
    light_text = ["".join(t.itertext()) for t in light.iter()]
    assert dark_text == light_text, "the two files have different text content"
    for i, (d, l) in enumerate(zip(masked(dark), masked(light))):
        assert d == l, f"element {i} <{local(d[0])}> differs in more than fill and stroke:\n dark: {d}\nlight: {l}"
