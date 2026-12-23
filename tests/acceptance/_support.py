"""Small readers used by the acceptance tests. Standard library only."""

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).resolve().parent / "fixtures"
SVG_NS = "http://www.w3.org/2000/svg"


# ---------------------------------------------------------------- files


def read_text(rel):
    """Read a repository file as UTF-8, failing the test if it is missing."""
    path = ROOT / rel
    assert path.is_file(), f"{rel} does not exist"
    return path.read_text(encoding="utf-8")


def git_blob_hash(data):
    """The git blob id of a byte string, computed without calling git."""
    return hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()


# ---------------------------------------------------------------- README


TAG_RE = re.compile(r"<(/?)([A-Za-z][A-Za-z0-9-]*)((?:\s[^<>]*)?)(/?)>")
ATTR_RE = re.compile(
    r"""([^\s=/"'<>]+)(?:\s*=\s*(?:"([^"]*)"|'([^']*)'|([^\s"'=<>`]+)))?"""
)


def parse_attrs(raw):
    """Attribute names (lower case) mapped to values; a bare name maps to ''."""
    attrs = {}
    for m in ATTR_RE.finditer(raw or ""):
        name = m.group(1).lower()
        value = next((g for g in m.group(2, 3, 4) if g is not None), "")
        attrs[name] = value
    return attrs


def strip_code(text):
    """Blank out fenced code blocks and inline code spans, keeping line breaks."""
    out = []
    fence = None
    for line in text.split("\n"):
        stripped = line.lstrip()
        if fence:
            if stripped.startswith(fence):
                fence = None
            out.append("")
            continue
        m = re.match(r"(`{3,}|~{3,})", stripped)
        if m:
            fence = m.group(1)
            out.append("")
            continue
        out.append(line)
    joined = "\n".join(out)
    # Inline code spans: a run of N backticks up to the next run of exactly N.
    return re.sub(
        r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)",
        lambda m: " " * len(m.group(0)),
        joined,
    )


def html_tags(text):
    """Every HTML tag outside code, as (closing, name, attrs, offset)."""
    clean = strip_code(text)
    return [
        (m.group(1) == "/", m.group(2).lower(), parse_attrs(m.group(3)), m.start())
        for m in TAG_RE.finditer(clean)
    ]


def lines_outside_fences(text):
    """The lines of the text that are not inside a fenced code block."""
    out = []
    fence = None
    for line in text.split("\n"):
        stripped = line.lstrip()
        if fence:
            if stripped.startswith(fence):
                fence = None
            continue
        m = re.match(r"(`{3,}|~{3,})", stripped)
        if m:
            fence = m.group(1)
            continue
        out.append(line)
    return out


def header_block(text):
    """Split the README into (header block, body).

    The header block is the first element: a <picture>, alone or wrapped in a
    <p>. It runs to the end of the line holding its closing tag; the body is
    everything after that line break. Fails the test if the file does not open
    with such an element.
    """
    tags = html_tags(text)
    assert tags, "README.md contains no HTML element"
    closing, name, _, offset = tags[0]
    assert text[:offset].strip() == "", (
        "README.md does not start with an HTML element; it starts with "
        f"{text[:offset].strip()[:60]!r}"
    )
    assert not closing and name in ("picture", "p"), (
        f"the first element of README.md is <{name}>, not <picture> or <p>"
    )
    end_name = name
    end = None
    depth = 0
    for closing, tname, _, off in tags:
        if tname != end_name:
            continue
        depth += -1 if closing else 1
        if depth == 0:
            end = text.index(">", off) + 1
            break
    assert end is not None, f"the first <{end_name}> in README.md is never closed"
    nl = text.find("\n", end)
    if nl == -1:
        return text, ""
    return text[: nl + 1], text[nl + 1 :]


def link_targets(text):
    """Targets of Markdown links, Markdown autolinks and href attributes."""
    clean = strip_code(text)
    targets = set()
    for m in re.finditer(r"\]\(\s*<?([^)\s>]+)>?(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)", clean):
        targets.add(m.group(1))
    for m in re.finditer(r"^\s{0,3}\[[^\]]+\]:\s*<?(\S+?)>?(?:\s|$)", clean, re.M):
        targets.add(m.group(1))
    for m in re.finditer(r"<((?:https?|mailto|ftp):[^\s<>]+)>", clean):
        targets.add(m.group(1))
    for _, _, attrs, _ in html_tags(text):
        if "href" in attrs:
            targets.add(attrs["href"])
    return targets


# ---------------------------------------------------------------- SVG


def local(name):
    """Local part of a namespaced ElementTree name."""
    return name.rsplit("}", 1)[-1]


def load_svg(rel):
    """(source text, root element) of an SVG in the repository."""
    source = read_text(rel)
    root = ET.fromstring(source.encode("utf-8"))
    return source, root


def parent_map(root):
    return {child: parent for parent in root.iter() for child in parent}


def ancestors(elem, parents):
    out = []
    while elem in parents:
        elem = parents[elem]
        out.append(elem)
    return out


def svg_elements(root, name):
    return [e for e in root.iter() if e.tag == f"{{{SVG_NS}}}{name}"]


def collapse(s):
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------- CSS


def strip_css_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def parse_css(css):
    """Parse a style sheet into nested nodes.

    A node is a dict with "prelude" (selector or at-rule text), and either
    "children" (nested rules, for @media, @supports and @keyframes) or
    "decls" (a list of (property, value) pairs). A statement such as @import
    is a node with "statement": True.
    """
    css = strip_css_comments(css)
    nodes, pos = _parse_block(css, 0, nested=True)
    rest = css[pos:].strip()
    assert rest == "", f"unparsed style sheet text: {rest[:60]!r}"
    return nodes


def _parse_block(css, pos, nested):
    nodes = []
    buf = []
    while pos < len(css):
        ch = css[pos]
        if ch == "}":
            break
        if ch == ";":
            prelude = "".join(buf).strip()
            if prelude:
                nodes.append({"prelude": prelude, "statement": True})
            buf = []
            pos += 1
            continue
        if ch == "{":
            prelude = "".join(buf).strip()
            buf = []
            pos += 1
            lower = prelude.lower()
            if lower.startswith(("@media", "@supports", "@keyframes", "@-webkit-keyframes", "@document", "@layer")):
                children, pos = _parse_block(css, pos, nested=True)
                nodes.append({"prelude": prelude, "children": children})
            else:
                end = _matching_brace(css, pos)
                nodes.append({"prelude": prelude, "decls": _parse_decls(css[pos:end])})
                pos = end
            assert pos < len(css) and css[pos] == "}", f"unclosed block {prelude!r}"
            pos += 1
            continue
        buf.append(ch)
        pos += 1
    tail = "".join(buf).strip()
    if tail:
        nodes.append({"prelude": tail, "statement": True})
    return nodes, pos


def _matching_brace(css, pos):
    depth = 0
    while pos < len(css):
        if css[pos] == "{":
            depth += 1
        elif css[pos] == "}":
            if depth == 0:
                return pos
            depth -= 1
        pos += 1
    raise AssertionError("unbalanced braces in the style sheet")


def _parse_decls(text):
    decls = []
    for part in text.split(";"):
        if ":" not in part:
            assert part.strip() == "", f"malformed declaration {part.strip()!r}"
            continue
        prop, value = part.split(":", 1)
        decls.append((prop.strip().lower(), value.strip()))
    return decls


def walk_css(nodes, context=()):
    """Yield (context preludes, node) for every rule with declarations."""
    for node in nodes:
        if "children" in node:
            yield from walk_css(node["children"], context + (node["prelude"],))
        else:
            yield context, node


def css_time_seconds(value):
    m = re.fullmatch(r"\s*(-?\d*\.?\d+)(ms|s)\s*", value)
    assert m, f"not a CSS time: {value!r}"
    n = float(m.group(1))
    return n / 1000 if m.group(2) == "ms" else n


# ---------------------------------------------------------------- colour


def relative_luminance(hex_colour):
    h = hex_colour.lstrip("#")
    channels = [int(h[i : i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(a, b):
    la, lb = sorted((relative_luminance(a), relative_luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)
