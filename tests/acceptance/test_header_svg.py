"""Acceptance tests AC-45 to AC-53 and AC-60: the two header images (docs/spec/01-prd.md)."""

import re

import pytest

import _spec as spec
from _support import (
    ROOT,
    SVG_NS,
    ancestors,
    classes,
    collapse,
    contrast_ratio,
    css_time_seconds,
    effective_fill,
    has_class,
    load_svg,
    local,
    masked_sequence,
    paint_values,
    parent_map,
    parse_css,
    same_colour,
    svg_elements,
    svg_prohibitions,
    text_pieces,
    walk_css,
)

theme_param = pytest.mark.parametrize("theme", spec.THEMES)

NO_DRAWING = {
    "clipPath", "mask", "filter", "pattern", "defs", "symbol",
    "linearGradient", "radialGradient",
}
LONGHANDS = {
    "animation-name", "animation-duration", "animation-delay",
    "animation-timing-function", "animation-fill-mode", "animation-iteration-count",
}
REDUCED = re.compile(r"@media\s*\(\s*prefers-reduced-motion\s*:\s*reduce\s*\)\s*$", re.I)
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def svg(theme):
    return load_svg(spec.HEADER_FILES[theme])


def elements(root):
    return [e for e in root.iter() if isinstance(e.tag, str)]


def style_text(root):
    styles = svg_elements(root, "style")
    assert len(styles) == 1, f"expected one <style> element, found {len(styles)}"
    return "".join(styles[0].itertext())


def numbers(value):
    parts = value.replace(",", " ").split()
    for p in parts:
        assert NUMBER.fullmatch(p), f"coordinate {value!r} is not a plain number list"
    return [float(p) for p in parts]


def is_keyframes(prelude):
    return prelude.lower().lstrip().startswith(("@keyframes", "@-webkit-keyframes"))


# ---------------------------------------------------------------- AC-45


@theme_param
def test_ac45_well_formed_svg_with_viewbox_and_size(theme):
    rel = spec.HEADER_FILES[theme]
    path = ROOT / rel
    assert path.is_file(), f"{rel} does not exist"
    size = path.stat().st_size
    assert size <= spec.HEADER_MAX_BYTES, f"{rel} is {size} bytes"
    _, root = svg(theme)
    assert root.tag == f"{{{SVG_NS}}}svg", f"root element is {root.tag}"
    assert root.get("viewBox") == spec.HEADER_VIEWBOX, f"viewBox is {root.get('viewBox')!r}"
    assert "width" not in root.attrib and "height" not in root.attrib, (
        "the root has a width or height attribute"
    )


# ---------------------------------------------------------------- AC-46


@theme_param
def test_ac46_nothing_executable_or_external(theme):
    source, root = svg(theme)
    problems = svg_prohibitions(source, root)
    assert not problems, problems


# ---------------------------------------------------------------- AC-47


@theme_param
def test_ac47_twenty_text_lines_match_appendix_a(theme):
    _, root = svg(theme)
    texts = svg_elements(root, "text")
    lines = [collapse("".join(t.itertext())) for t in texts]
    assert lines == spec.HEADER_LINES


@theme_param
def test_ac47_no_paths_beyond_title_bar_and_no_defs(theme):
    _, root = svg(theme)
    paths = svg_elements(root, "path")
    assert len(paths) <= 1, f"found {len(paths)} <path> elements; at most one is allowed"
    found = sorted({local(e.tag) for e in elements(root)} & NO_DRAWING)
    assert not found, f"forbidden elements: {found}"


# ---------------------------------------------------------------- AC-48


@theme_param
def test_ac48_font_and_colour_are_not_in_the_style_sheet(theme):
    _, root = svg(theme)
    for context, node in walk_css(parse_css(style_text(root))):
        for prop, _ in node.get("decls", []):
            assert not (prop.startswith("font") or prop in ("fill", "stroke", "color")), (
                f"the style sheet sets {prop} in {node['prelude']!r}"
            )


@theme_param
def test_ac48_font_size_and_family(theme):
    _, root = svg(theme)
    sizes = [e.get("font-size") for e in elements(root) if "font-size" in e.attrib]
    families = [e.get("font-family") for e in elements(root) if "font-family" in e.attrib]
    assert sizes and families, "no font-size or font-family attribute in the file"
    for value in sizes:
        assert NUMBER.fullmatch(value.strip()) and float(value) >= 14, (
            f"font-size {value!r} is not a plain number of at least 14"
        )
    for value in families:
        last = value.split(",")[-1].strip().strip("'\"")
        assert last == "monospace", f"font-family {value!r} does not end with monospace"


@theme_param
def test_ac48_text_positions_inside_the_window(theme):
    _, root = svg(theme)
    for e in svg_elements(root, "text") + svg_elements(root, "tspan"):
        for x in numbers(e.get("x", "")):
            assert 16 <= x <= 384, f"<{local(e.tag)}> x={x} is outside 16 to 384"
        for y in numbers(e.get("y", "")):
            assert 0 <= y <= 486, f"<{local(e.tag)}> y={y} is outside 0 to 486"
    long_lines = [line for line in spec.HEADER_LINES if len(line) > 41]
    assert not long_lines, long_lines


@theme_param
def test_ac48_opacity_only_on_carets(theme):
    _, root = svg(theme)
    for e in elements(root):
        name = local(e.tag)
        if "opacity" in e.attrib:
            assert name == "rect" and has_class(e, "caret"), (
                f"<{name} class={e.get('class')!r}> has an opacity attribute"
            )
        for attr in ("fill-opacity", "visibility", "display", "style"):
            assert attr not in e.attrib, f"<{name}> has a {attr} attribute"
    assert any(has_class(e, "caret") for e in svg_elements(root, "rect")), "no caret rects"


# ---------------------------------------------------------------- AC-49


@theme_param
def test_ac49_paint_values_from_palette(theme):
    palette = spec.PALETTES[theme]
    _, root = svg(theme)
    allowed = {c.lower() for c in palette.values()} | {"none"}
    values = paint_values(root)
    assert values, "no fill or stroke values in the file"
    bad = [(local(e.tag), p, v) for e, p, v in values if v.lower() not in allowed]
    assert not bad, f"colours outside the {theme} palette: {bad}"


@theme_param
def test_ac49_text_fills_use_text_roles(theme):
    palette = spec.PALETTES[theme]
    roles = {palette[r].lower() for r in spec.TEXT_ROLES}
    _, root = svg(theme)
    parents = parent_map(root)
    for e in svg_elements(root, "text") + svg_elements(root, "tspan"):
        fill = (effective_fill(e, parents) or "").lower()
        assert fill in roles, (
            f"<{local(e.tag)}> {collapse(''.join(e.itertext()))!r} is filled {fill!r}"
        )


@theme_param
def test_ac49_caret_and_cursor_fill_is_text_colour(theme):
    palette = spec.PALETTES[theme]
    _, root = svg(theme)
    parents = parent_map(root)
    marks = [r for r in svg_elements(root, "rect") if has_class(r, "caret") or has_class(r, "cursor")]
    assert marks, "no caret or cursor rects"
    for r in marks:
        fill = effective_fill(r, parents) or ""
        assert same_colour(fill, palette["text"]), (
            f"<rect class={r.get('class')!r}> is filled {fill!r}, not {palette['text']}"
        )


@theme_param
def test_ac49_text_colours_meet_contrast(theme):
    svg(theme)  # the image must exist for its palette to be in use
    palette = spec.PALETTES[theme]
    for role in spec.TEXT_ROLES:
        for ground in ("window", "bar"):
            ratio = contrast_ratio(palette[role], palette[ground])
            assert ratio >= 4.5, f"{theme} {role} on {ground}: {ratio:.2f}"


# ---------------------------------------------------------------- AC-50


def split_rules(root):
    """(reduced-motion rules, keyframe rules, other rules) of the style sheet."""
    reduced, frames, other = [], [], []
    for context, node in walk_css(parse_css(style_text(root))):
        if any(is_keyframes(c) for c in context):
            frames.append(node)
        elif any(REDUCED.match(c) for c in context):
            reduced.append(node)
        else:
            other.append((context, node))
    return reduced, frames, other


@theme_param
def test_ac50_reduced_motion_rule(theme):
    _, root = svg(theme)
    reduced, _, _ = split_rules(root)
    ok = any(
        node.get("prelude", "").strip() == "*"
        and any(
            prop == "animation" and re.sub(r"\s+", " ", value.strip()) == "none !important"
            for prop, value in node.get("decls", [])
        )
        for node in reduced
    )
    assert ok, "no `* { animation: none !important }` inside @media (prefers-reduced-motion: reduce)"


@theme_param
def test_ac50_only_animation_longhands_outside(theme):
    _, root = svg(theme)
    _, frames, other = split_rules(root)
    assert other, "the style sheet has no rules outside the reduced-motion block"
    for context, node in other:
        assert "decls" in node, f"statement {node['prelude']!r} in the style sheet"
        for prop, _ in node["decls"]:
            assert prop in LONGHANDS, f"{node['prelude']!r} declares {prop}"
    for node in frames:
        assert "decls" in node, f"statement {node['prelude']!r} inside @keyframes"
        for prop, _ in node["decls"]:
            assert prop in ("opacity", "fill-opacity"), f"@keyframes changes {prop}"


@theme_param
def test_ac50_runs_once_and_ends_within_five_seconds(theme):
    source, root = svg(theme)
    assert "infinite" not in source.lower(), "the word infinite occurs"
    _, _, other = split_rules(root)
    delays, durations = [], []
    for _, node in other:
        for prop, value in node.get("decls", []):
            if prop == "animation-iteration-count":
                assert value.strip() == "1", f"animation-iteration-count is {value!r}"
            if prop == "animation-delay":
                delays += [css_time_seconds(v) for v in value.split(",")]
            if prop == "animation-duration":
                durations += [css_time_seconds(v) for v in value.split(",")]
    assert delays and durations, "no animation-delay or animation-duration declared"
    total = max(delays) + max(durations)
    assert total <= spec.MAX_MOTION_SECONDS + 1e-9, (
        f"largest delay plus largest duration is {total:.3f} s"
    )


# ---------------------------------------------------------------- AC-51


@theme_param
def test_ac51_role_and_title(theme):
    _, root = svg(theme)
    assert root.get("role") == "img", f"root role is {root.get('role')!r}"
    kids = list(root)
    assert kids and local(kids[0].tag) == "title", "the first child of the root is not <title>"
    assert (kids[0].text or "") == spec.HEADER_TITLE, f"<title> is {kids[0].text!r}"


# ---------------------------------------------------------------- AC-52


def test_ac52_themes_differ_only_in_paint():
    _, dark = svg("dark")
    _, light = svg("light")
    a, b = masked_sequence(dark), masked_sequence(light)
    assert len(a) == len(b), f"dark has {len(a)} elements, light {len(b)}"
    for i, (x, y) in enumerate(zip(a, b)):
        assert x == y, f"element {i} differs beyond fill and stroke: {x[0]} vs {y[0]}"


# ---------------------------------------------------------------- AC-53


class Header:
    """The parts of one header image that AC-53 reads."""

    def __init__(self, theme):
        _, self.root = svg(theme)
        self.parents = parent_map(self.root)
        self.texts = svg_elements(self.root, "text")
        assert len(self.texts) == 20, f"expected 20 <text> elements, found {len(self.texts)}"
        self.rules = {}
        for context, node in walk_css(parse_css(style_text(self.root))):
            if not context and "decls" in node:
                self.rules.setdefault(node["prelude"].strip(), []).append(node["decls"])
        self.all = elements(self.root)

    def timing(self, elem, kind):
        """The N of the element's one `kind-N` class, or None."""
        found = [c for c in classes(elem) if re.fullmatch(rf"{kind}-\d+", c)]
        assert len(found) <= 1, f"<{local(elem.tag)}> has several {kind}- classes: {found}"
        return int(found[0].split("-")[1]) if found else None

    def delay(self, elem):
        d = self.timing(elem, "at")
        assert d is not None, f"<{local(elem.tag)} class={elem.get('class')!r}> has no at- class"
        return d

    def duration(self, elem):
        d = self.timing(elem, "for")
        assert d is not None, f"<{local(elem.tag)} class={elem.get('class')!r}> has no for- class"
        return d

    def command(self, k):
        idx = spec.COMMAND_LINES[k]
        return idx, spec.HEADER_LINES[idx][2:]

    def keys(self, k):
        idx, _ = self.command(k)
        return [e for e in self.texts[idx].iter() if has_class(e, "key")]

    def carets(self):
        return [r for r in svg_elements(self.root, "rect") if has_class(r, "caret")]

    def outs(self):
        return [g for g in svg_elements(self.root, "g") if has_class(g, "out")]


def x_for(position):
    return spec.KEY_X0 + spec.KEY_ADVANCE * (2 + position)


@theme_param
def test_ac53_timing_classes_have_matching_rules(theme):
    h = Header(theme)
    used = {"at": set(), "for": set()}
    for e in h.all:
        for kind in used:
            n = h.timing(e, kind)
            if n is not None:
                used[kind].add(n)
    assert used["at"] and used["for"], "no at- or for- classes in the file"
    for kind, prop in (("at", "animation-delay"), ("for", "animation-duration")):
        for n in sorted(used[kind]):
            rules = h.rules.get(f".{kind}-{n}")
            assert rules, f"no style rule .{kind}-{n}"
            for decls in rules:
                assert len(decls) == 1 and decls[0][0] == prop, (
                    f".{kind}-{n} should declare only {prop}, declares {decls}"
                )
                ms = css_time_seconds(decls[0][1]) * 1000
                assert abs(ms - n) < 1e-6, f".{kind}-{n} sets {decls[0][1]}"


@theme_param
def test_ac53_keys(theme):
    h = Header(theme)
    all_keys = [e for e in h.all if has_class(e, "key")]
    assert len(all_keys) == 20, f"expected 20 elements of class key, found {len(all_keys)}"
    in_commands = []
    for k in (0, 1):
        idx, cmd = h.command(k)
        keys = h.keys(k)
        positions = [j for j, ch in enumerate(cmd) if ch != " "]
        assert len(keys) == len(positions), (
            f"command {cmd!r} has {len(keys)} keys, not {len(positions)}"
        )
        for key, j in zip(keys, positions):
            assert local(key.tag) == "tspan", f"key {cmd[j]!r} is a <{local(key.tag)}>"
            assert len(key) == 0 and key.text == cmd[j], (
                f"key at position {j} of {cmd!r} holds {key.text!r}, not only {cmd[j]!r}"
            )
            assert h.timing(key, "for") is None, f"key {cmd[j]!r} has a for- class"
            h.delay(key)
            assert abs(float(key.get("x", "nan")) - x_for(j)) <= 0.05, (
                f"key {cmd[j]!r} at position {j}: x={key.get('x')}, expected {x_for(j):.2f}"
            )
        in_commands += keys
    assert len(in_commands) == 20, "some elements of class key are outside the two commands"
    delays = [h.delay(k) for k in in_commands]
    assert all(a < b for a, b in zip(delays, delays[1:])), f"key delays do not increase: {delays}"


@theme_param
def test_ac53_carets(theme):
    h = Header(theme)
    carets = h.carets()
    assert len(carets) == 23, f"expected 23 caret rects, found {len(carets)}"
    outs = h.outs()
    assert len(outs) == 2, f"expected 2 output groups, found {len(outs)}"
    end = h.delay(outs[1])
    i = 0
    by_command = []
    for k in (0, 1):
        idx, cmd = h.command(k)
        y_cmd = numbers(h.texts[idx].get("y", ""))
        assert len(y_cmd) == 1, f"the <text> of {cmd!r} needs one y"
        mine = carets[i: i + len(cmd) + 1]
        i += len(cmd) + 1
        for pos, c in enumerate(mine):
            where = f"caret {pos} of {cmd!r}"
            assert abs(float(c.get("x", "nan")) - x_for(pos)) <= 0.05, f"{where}: x={c.get('x')}"
            assert float(c.get("width", "nan")) == 8 and float(c.get("height", "nan")) == 16, (
                f"{where}: size {c.get('width')} by {c.get('height')}"
            )
            assert abs(float(c.get("y", "nan")) - (y_cmd[0] - 13)) < 1e-9, f"{where}: y={c.get('y')}"
            assert c.get("opacity") == "0", f"{where}: opacity={c.get('opacity')!r}"
            h.delay(c)
            h.duration(c)
        by_command.append(mine)
    assert h.delay(carets[0]) == 0, "the first caret does not start at 0"
    for a, b in zip(carets, carets[1:]):
        assert h.delay(a) + h.duration(a) == h.delay(b), (
            f"carets do not tile: {h.delay(a)} + {h.duration(a)} != {h.delay(b)}"
        )
    last = carets[-1]
    assert h.delay(last) + h.duration(last) == end, (
        "the last caret does not end at the second output group"
    )
    for k in (0, 1):
        _, cmd = h.command(k)
        keys = iter(h.keys(k))
        for j, ch in enumerate(cmd):
            if ch == " ":
                continue
            key = next(keys)
            assert h.delay(key) == h.delay(by_command[k][j + 1]), (
                f"key {ch!r} at {j} and caret {j + 1} of {cmd!r} start at different times"
            )


@theme_param
def test_ac53_output_groups(theme):
    h = Header(theme)
    outs = h.outs()
    assert len(outs) == 2, f"expected 2 output groups, found {len(outs)}"
    for g in outs:
        h.delay(g)
        assert h.timing(g, "for") is None, "an output group has a for- class"
    for n, text in enumerate(h.texts):
        inside = [g for g in outs if g in ancestors(text, h.parents)]
        if n in spec.OUTPUT_GROUP_LINES[0]:
            expected = [outs[0]]
        elif n in spec.OUTPUT_GROUP_LINES[1]:
            expected = [outs[1]]
        else:
            expected = []
        assert inside == expected, f"line {n + 1} is in the wrong output group"
    ps = [e for e in h.texts[13].iter() if has_class(e, "ps")]
    assert len(ps) == 1 and local(ps[0].tag) == "tspan" and (ps[0].text or "").strip() == "$", (
        "the $ of line 14 should be a <tspan> of class ps"
    )
    assert h.delay(ps[0]) == h.delay(outs[0]), "the ps of line 14 is not timed with the first output"
    for n in (1, 19):
        owners = [owner for owner, chunk in text_pieces(h.texts[n]) if "$" in chunk]
        assert owners, f"line {n + 1} has no $"
        assert not owners[0].get("class"), f"the $ of line {n + 1} has a class"
    k1, k2 = h.keys(0), h.keys(1)
    o1, o2 = h.delay(outs[0]), h.delay(outs[1])
    assert h.delay(k1[-1]) < o1 < h.delay(k2[0]), "first output group is not between the commands"
    assert o2 > h.delay(k2[-1]), "second output group does not follow the second command"


@theme_param
def test_ac53_cursor(theme):
    h = Header(theme)
    cursors = [r for r in svg_elements(h.root, "rect") if has_class(r, "cursor")]
    assert len(cursors) == 1, f"expected one cursor rect, found {len(cursors)}"
    cursor = cursors[0]
    outs = h.outs()
    assert len(outs) == 2, f"expected 2 output groups, found {len(outs)}"
    assert outs[1] in ancestors(cursor, h.parents), "the cursor is not in the second output group"
    assert "opacity" not in cursor.attrib, "the cursor has an opacity attribute"
    assert h.delay(cursor) == h.delay(outs[1]), "the cursor is not timed with the second output"
    h.duration(cursor)


@theme_param
def test_ac53_pace(theme):
    h = Header(theme)
    outs = h.outs()
    assert len(outs) == 2, f"expected 2 output groups, found {len(outs)}"
    k = [[h.delay(e) for e in h.keys(n)] for n in (0, 1)]
    assert k[0] and k[1], "a command has no keys"
    assert k[0][0] >= 200, f"the first key starts at {k[0][0]} ms"
    for delays in k:
        steps = [b - a for a, b in zip(delays, delays[1:])]
        assert all(40 <= s <= 250 for s in steps), f"key steps out of 40 to 250 ms: {steps}"
    o1, o2 = h.delay(outs[0]), h.delay(outs[1])
    assert 150 <= o1 - k[0][-1] <= 600, f"first command to output: {o1 - k[0][-1]} ms"
    assert 150 <= o2 - k[1][-1] <= 600, f"second command to output: {o2 - k[1][-1]} ms"
    assert 200 <= k[1][0] - o1 <= 800, f"first output to second command: {k[1][0] - o1} ms"


# ---------------------------------------------------------------- AC-60


def header_line(root, number):
    """The <text> element of one line of Appendix A, by its number there."""
    texts = svg_elements(root, "text")
    assert len(texts) == 20, f"expected 20 <text> elements, found {len(texts)}"
    return texts[number - 1]


def assert_coordinate(elem, name, expected, where):
    value = elem.get(name)
    assert value is not None, f"{where}: no {name} on the <{local(elem.tag)}>"
    found = numbers(value)
    assert len(found) == 1 and abs(found[0] - expected) <= spec.COORDINATE_TOLERANCE, (
        f"{where}: {name}={value!r}, expected {expected}"
    )


@theme_param
def test_ac60_each_line_of_the_block_is_on_its_row(theme):
    _, root = svg(theme)
    for number, y in spec.KEY_BLOCK_Y.items():
        where = f"line {number}"
        text = header_line(root, number)
        found = collapse("".join(text.itertext()))
        assert found == spec.HEADER_LINES[number - 1], f"{where} reads {found!r}"
        assert_coordinate(text, "y", y, where)
        for tspan in svg_elements(text, "tspan"):
            moved = [a for a in ("y", "dy") if a in tspan.attrib]
            assert not moved, f"{where}: a <tspan> leaves the row with {moved}"


@theme_param
def test_ac60_keyed_lines_hold_a_key_and_a_value(theme):
    _, root = svg(theme)
    key_colour = spec.PALETTES[theme]["key"]
    for number, (key, value) in spec.KEYED_ROWS.items():
        where = f"line {number}"
        text = header_line(root, number)
        assert "x" not in text.attrib, f"{where}: the <text> has x={text.get('x')!r}"
        tspans = svg_elements(text, "tspan")
        assert len(tspans) == 2, (
            f"{where} ({collapse(''.join(text.itertext()))!r}) has {len(tspans)} <tspan>, not 2"
        )
        first, second = tspans
        assert "".join(first.itertext()) == key, f"{where}: the key is {first.text!r}, not {key!r}"
        assert "".join(second.itertext()) == value, (
            f"{where}: the value is {second.text!r}, not {value!r}"
        )
        assert_coordinate(first, "x", spec.KEY_X0, f"{where}, key")
        assert_coordinate(second, "x", spec.VALUE_X, f"{where}, value")
        assert same_colour(first.get("fill", ""), key_colour), (
            f"{where}: the key is filled {first.get('fill')!r}, not {key_colour}"
        )
        assert "fill" not in second.attrib, f"{where}: the value has a fill attribute"


@theme_param
def test_ac60_continuation_lines_stand_in_the_value_column(theme):
    _, root = svg(theme)
    for number, value in spec.CONTINUATION_ROWS.items():
        where = f"line {number}"
        text = header_line(root, number)
        found = "".join(text.itertext())
        assert found == value, f"{where} holds {found!r}, not {value!r}"
        assert not svg_elements(text, "tspan"), f"{where} has a <tspan>"
        assert_coordinate(text, "x", spec.VALUE_X, where)
        for attr in ("class", "fill"):
            assert attr not in text.attrib, f"{where}: the <text> has a {attr} attribute"
