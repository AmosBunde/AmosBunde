"""Small readers used by the acceptance tests. Standard library only."""

import re
from html.parser import HTMLParser
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SVG_NS = "http://www.w3.org/2000/svg"


# ---------------------------------------------------------------- files


def read_text(rel):
    """Read a repository file as UTF-8, failing the test if it is missing."""
    path = ROOT / rel
    assert path.is_file(), f"{rel} does not exist"
    return path.read_text(encoding="utf-8")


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


class Node:
    """An HTML element of a README fragment: name, attributes and children.

    Children are Node objects and text strings, in source order.
    """

    def __init__(self, name, attrs):
        self.name = name
        self.attrs = attrs
        self.children = []

    def elements(self):
        return [c for c in self.children if isinstance(c, Node)]

    def stray_text(self):
        """Text directly inside this element that is not white space."""
        return "".join(c for c in self.children if isinstance(c, str)).strip()

    def __repr__(self):
        return f"<{self.name} {self.attrs}>"


VOID_TAGS = {"img", "source", "br", "hr", "input", "meta", "link", "wbr"}


class _FragmentParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node("#fragment", {})
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, {k.lower(): (v if v is not None else "") for k, v in attrs})
        self.stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        node = Node(tag, {k.lower(): (v if v is not None else "") for k, v in attrs})
        self.stack[-1].children.append(node)

    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        assert len(self.stack) > 1 and self.stack[-1].name == tag, (
            f"</{tag}> does not close the open element "
            f"<{self.stack[-1].name}> in the README block"
        )
        self.stack.pop()

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def parse_fragment(html):
    """Parse an HTML fragment into a Node tree, failing on unbalanced tags."""
    parser = _FragmentParser()
    parser.feed(html)
    parser.close()
    assert len(parser.stack) == 1, (
        f"unclosed element <{parser.stack[-1].name}> in the README block"
    )
    return parser.root


def leading_element(text, start=0):
    """The extent (start, end) of the HTML element that begins at text[start].

    Fails the test if no element starts there or if it is never closed.
    """
    m = TAG_RE.match(text, start)
    assert m and m.group(1) == "", (
        f"expected an HTML element at offset {start}, found {text[start:start + 60]!r}"
    )
    name = m.group(2).lower()
    depth = 0
    for t in TAG_RE.finditer(text, start):
        if t.group(2).lower() != name:
            continue
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return start, t.end()
    raise AssertionError(f"the <{name}> element at offset {start} is never closed")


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


# ---------------------------------------------------------------- SVG checks shared by header and buttons


FORBIDDEN_ELEMENTS = {
    "script", "foreignObject", "image", "iframe", "a", "use",
    "animate", "animateTransform", "animateMotion", "set",
}


def svg_prohibitions(source, root):
    """Every violation of AC-46 in one image, as a list of messages."""
    problems = []
    for e in root.iter():
        if not isinstance(e.tag, str):
            continue
        if local(e.tag) in FORBIDDEN_ELEMENTS:
            problems.append(f"forbidden element <{local(e.tag)}>")
        for attr in e.attrib:
            name = local(attr)
            if name.lower().startswith("on"):
                problems.append(f"event attribute {name} on <{local(e.tag)}>")
            if name.lower() == "href":
                problems.append(f"href attribute {attr} on <{local(e.tag)}>")
    for m in re.finditer(r"url\(", source, re.I):
        if not source[m.end():].lstrip().startswith("#"):
            problems.append(f"external url( at offset {m.start()}")
    for word in ("@import", "@font-face"):
        if word in source.lower():
            problems.append(f"{word} in the source")
    declarations = re.findall(r"""xmlns\s*=\s*(["'])http://www\.w3\.org/2000/svg\1""", source)
    if len(declarations) != 1:
        problems.append(
            f"expected one SVG namespace declaration, found {len(declarations)}"
        )
    rest = re.sub(r"""xmlns\s*=\s*(["'])http://www\.w3\.org/2000/svg\1""", "", source, count=1)
    if "http" in rest.lower():
        i = rest.lower().index("http")
        problems.append(f"'http' outside the namespace declaration: {rest[i:i + 40]!r}")
    return problems


def classes(elem):
    return elem.get("class", "").split()


def has_class(elem, name):
    return name in classes(elem)


def style_attr_decls(elem):
    """(property, value) pairs of an element's style attribute, if any."""
    out = []
    for part in elem.get("style", "").split(";"):
        if ":" in part:
            k, v = part.split(":", 1)
            out.append((k.strip().lower(), v.strip()))
    return out


def paint_values(root):
    """Every (element, property, value) for fill and stroke, from attributes
    and style attributes alike."""
    out = []
    for e in root.iter():
        if not isinstance(e.tag, str):
            continue
        for prop in ("fill", "stroke"):
            if prop in e.attrib:
                out.append((e, prop, e.get(prop).strip()))
        for prop, value in style_attr_decls(e):
            if prop in ("fill", "stroke"):
                out.append((e, prop, value))
    return out


def effective_fill(elem, parents):
    """The element's own fill attribute, or that of its nearest ancestor."""
    for e in [elem] + ancestors(elem, parents):
        if "fill" in e.attrib:
            return e.get("fill").strip()
    return None


def text_pieces(text_elem):
    """The character data of a <text> element as (owner element, string) pairs,
    in reading order. A tspan owns its text; its tail belongs to its parent."""
    out = []

    def visit(elem):
        if elem.text:
            out.append((elem, elem.text))
        for child in elem:
            visit(child)
            if child.tail:
                out.append((elem, child.tail))

    visit(text_elem)
    return out


def masked_sequence(root):
    """The tree in document order with fill and stroke values masked."""
    seq = []
    for e in root.iter():
        if not isinstance(e.tag, str):
            continue
        attrs = {
            k: ("<paint>" if local(k) in ("fill", "stroke") else v)
            for k, v in e.attrib.items()
        }
        seq.append((local(e.tag), sorted(attrs.items()), e.text, e.tail))
    return seq


def same_colour(a, b):
    return a.strip().lower() == b.strip().lower()
