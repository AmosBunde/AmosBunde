"""Acceptance tests AC-30 to AC-43, AC-57 to AC-59, AC-61 and AC-62: the profile
README (docs/spec/01-prd.md).

AC-39 is withdrawn (decision D-35) and has no test.
"""

import re

import pytest

import _spec as spec
from _support import (
    ROOT,
    html_tags,
    leading_element,
    link_targets,
    load_svg,
    local,
    parse_fragment,
    read_text,
)

README = "README.md"
ALLOWED_TAGS = {"p", "picture", "source", "img", "a", "details", "summary", "b"}
DARK_MEDIA = "(prefers-color-scheme: dark)"


def readme():
    return read_text(README)


def only_element(node, name, where):
    """The single child element of node, which must be <name>, with no stray text."""
    kids = node.elements()
    assert node.stray_text() == "", f"{where} holds text {node.stray_text()[:60]!r}"
    assert [k.name for k in kids] == [name], (
        f"{where} should hold exactly one <{name}>, found {[k.name for k in kids]}"
    )
    return kids[0]


def check_picture(picture, dark_src, light_src, where):
    """A <picture> with exactly one dark <source> then exactly one <img>."""
    assert picture.stray_text() == "", f"{where}: stray text in <picture>"
    kids = picture.elements()
    assert [k.name for k in kids] == ["source", "img"], (
        f"{where}: <picture> should hold one <source> then one <img>, "
        f"found {[k.name for k in kids]}"
    )
    source, img = kids
    assert source.attrs.get("media") == DARK_MEDIA, (
        f"{where}: <source> media is {source.attrs.get('media')!r}"
    )
    assert source.attrs.get("srcset") == dark_src, (
        f"{where}: <source> srcset is {source.attrs.get('srcset')!r}"
    )
    assert img.attrs.get("src") == light_src, f"{where}: <img> src is {img.attrs.get('src')!r}"
    assert "height" not in img.attrs, f"{where}: <img> has a height attribute"
    return img


def blocks():
    """(header block, link bar block) as parsed fragments, checking their
    positions: the header starts the file and one empty line separates them."""
    text = readme()
    start, end = leading_element(text, 0)
    rest = text[end:]
    assert rest.startswith("\n\n") and rest[2:3] == "<", (
        "the header block should be followed by exactly one empty line and then "
        f"the link bar block; found {rest[:40]!r}"
    )
    s2, e2 = leading_element(text, end + 2)
    return parse_fragment(text[start:end]), parse_fragment(text[s2:e2])


def header_img():
    header, _ = blocks()
    p = only_element(header, "p", "the header block")
    assert p.attrs == {"align": "center"}, f"header <p> attributes are {p.attrs}"
    picture = only_element(p, "picture", 'the header <p align="center">')
    return check_picture(picture, spec.HEADER_FILES["dark"], spec.HEADER_FILES["light"], "header")


def sections():
    """The README split at heading lines: {heading: [lines until the next]}."""
    out = {}
    current = None
    for line in readme().split("\n"):
        if line.startswith("#"):
            current = line
            out[current] = []
        elif current is not None:
            out[current].append(line)
    return out


def section(index):
    heading = spec.HEADINGS[index]
    secs = sections()
    assert heading in secs, f"heading {heading!r} not found in README.md"
    return secs[heading]


def nonempty(lines):
    return [line for line in lines if line.strip()]


def is_item(line):
    return line.startswith("- ")


def markdown_links(text):
    return re.findall(r"\]\(([^)\s]+)\)", text)


def visible_text(text):
    """README text with HTML tags and Markdown link targets removed."""
    text = re.sub(r"<[^<>]*>", " ", text)
    return re.sub(r"\]\([^)]*\)", "]", text)


# ---------------------------------------------------------------- AC-30


def test_ac30_header_block_is_picture_in_centred_paragraph():
    text = readme()
    assert text.startswith("<p"), f"README.md should start with <p, starts with {text[:40]!r}"
    img = header_img()
    assert img.attrs.get("width") == "400", f"header <img> width is {img.attrs.get('width')!r}"


def test_ac30_header_picture_is_not_inside_a_link():
    header, _ = blocks()
    pictures = []

    def walk(node, inside_a):
        for kid in node.elements():
            if kid.name == "picture":
                pictures.append(inside_a)
            walk(kid, inside_a or kid.name == "a")

    walk(header, False)
    assert pictures == [False], (
        f"the header block should hold one <picture> outside any <a>; found {pictures}"
    )


# ---------------------------------------------------------------- AC-31


def test_ac31_header_alt_text_matches_appendix_b():
    alt = header_img().attrs.get("alt")
    assert alt == spec.HEADER_ALT, f"header alt text differs from Appendix B: {alt!r}"


# ---------------------------------------------------------------- AC-32


def test_ac32_link_bar_block_has_four_buttons_in_order():
    _, bar = blocks()
    p = only_element(bar, "p", "the link bar block")
    assert p.attrs == {"align": "center"}, f"link bar <p> attributes are {p.attrs}"
    assert p.stray_text() == "", f"link bar holds text {p.stray_text()!r}"
    links = p.elements()
    assert [a.name for a in links] == ["a"] * 4, (
        f"link bar should hold exactly four <a>, found {[a.name for a in links]}"
    )
    for a, (name, label, width, href) in zip(links, spec.BUTTONS):
        where = f"button {name}"
        assert a.attrs == {"href": href}, f"{where}: <a> attributes are {a.attrs}"
        picture = only_element(a, "picture", f"the <a> of {where}")
        img = check_picture(
            picture,
            spec.button_file(name, "dark"),
            spec.button_file(name, "light"),
            where,
        )
        assert img.attrs.get("alt") == label, f"{where}: alt is {img.attrs.get('alt')!r}"
        assert img.attrs.get("width") == str(width), f"{where}: width is {img.attrs.get('width')!r}"


# ---------------------------------------------------------------- AC-33


def test_ac33_heading_lines_are_the_seven_of_appendix_d():
    headings = [line for line in readme().split("\n") if line.startswith("#")]
    assert headings == spec.HEADINGS


def test_ac33_no_heading_inside_details():
    text = readme()
    assert "<details" in text, "README.md has no <details> element"
    depth = 0
    for n, line in enumerate(text.split("\n"), 1):
        if line.startswith("#"):
            assert depth == 0, f"line {n}, a heading, is inside a <details> element"
        depth += len(re.findall(r"<details\b", line, re.I))
        depth -= len(re.findall(r"</details\s*>", line, re.I))


# ---------------------------------------------------------------- AC-34


def test_ac34_summary_is_one_paragraph():
    lines = nonempty(section(0))
    assert len(lines) == 1, f"summary section has {len(lines)} non-empty lines"
    line = lines[0]
    assert not re.match(r"\s*([-*+>|<#]|\d+[.)])", line), (
        f"summary line is not a plain paragraph: {line[:60]!r}"
    )


def test_ac34_research_is_seven_items_with_links_in_order():
    lines = nonempty(section(1))
    assert len(lines) == 7, f"research section has {len(lines)} non-empty lines, not 7"
    assert all(line.startswith("- **") for line in lines), (
        "every research line should be a list item starting with '- **'"
    )
    targets = []
    for i, line in enumerate(lines, 1):
        if i in spec.LINKED_RESEARCH_ITEMS:
            assert line.startswith("- **["), f"research item {i} does not start with '- **['"
            found = sorted(link_targets(line))
            assert len(markdown_links(line)) == 1 and len(found) == 1, (
                f"research item {i} should contain exactly one link, found {found}"
            )
            targets.append(found[0])
        else:
            assert line.startswith(spec.UNLINKED_RESEARCH_OPENING), (
                f"research item {i} does not open with the fifth study's title"
            )
            assert not link_targets(line) and "http" not in line and "](" not in line, (
                f"research item {i} must contain no link"
            )
    assert targets == spec.LINK_TARGETS[4:10]


def test_ac34_infrastructure_is_three_items_with_links_in_order():
    lines = nonempty(section(2))
    assert len(lines) == 3, f"infrastructure section has {len(lines)} non-empty lines, not 3"
    targets = []
    for i, line in enumerate(lines, 1):
        assert line.startswith("- **["), f"infrastructure item {i} does not start with '- **['"
        found = sorted(all_link_targets(line))
        assert len(markdown_links(line)) == 1 and len(found) == 1, (
            f"infrastructure item {i} should contain exactly one link, found {found}"
        )
        targets.append(found[0])
    assert targets == spec.LINK_TARGETS[11:14]


def test_ac34_experience_roles_labels_and_items():
    lines = nonempty(section(3))
    roles = [i for i, line in enumerate(lines) if line.startswith("**")]
    assert len(roles) == 7, f"experience has {len(roles)} lines starting with '**', not 7"
    for i, opening in zip(roles, spec.ROLE_OPENINGS):
        assert lines[i].startswith(opening), (
            f"role line {lines[i][:70]!r} does not begin with {opening!r}"
        )
    labels = [line for line in lines if re.fullmatch(r"\*[^*\s][^*]*\*", line.strip())]
    assert labels == spec.EXPERIENCE_LABELS
    items = [i for i, line in enumerate(lines) if is_item(line)]
    assert len(items) == 13, f"experience has {len(items)} list items, not 13"
    assert all(i > roles[0] for i in items), "a list item comes before the first role line"
    bounds = roles + [len(lines)]
    per_role = [sum(1 for i in items if bounds[r] < i < bounds[r + 1]) for r in range(7)]
    assert per_role == spec.EXPERIENCE_ITEMS_PER_ROLE


def test_ac34_stack_table_has_four_rows():
    lines = nonempty(section(4))
    table_lines = [i for i, line in enumerate(lines) if line.lstrip().startswith("|")]
    assert table_lines, "stack section has no table"
    assert table_lines == list(range(table_lines[0], table_lines[0] + len(table_lines))), (
        "stack section holds more than one table"
    )
    rows = [lines[i].strip() for i in table_lines]
    assert rows[0] == spec.STACK_HEADER, f"stack table header row is {rows[0]!r}"
    assert len(rows) >= 2 and re.fullmatch(r"\|\s*:?-+:?\s*\|\s*:?-+:?\s*\|", rows[1]), (
        "stack table has no delimiter row after its header"
    )
    data = rows[2:]
    assert len(data) == 4, f"stack table has {len(data)} data rows, not 4"
    assert [row.split("|")[1].strip() for row in data] == spec.STACK_FIRST_CELLS


def test_ac34_writing_is_three_items():
    lines = nonempty(section(5))
    assert len(lines) == 3 and all(is_item(line) for line in lines), (
        f"writing section should be exactly three list items, found {lines}"
    )


def test_ac34_education_items_languages_and_two_details():
    text = "\n".join(section(6))
    details = list(re.finditer(r"<details\b([^>]*)>(.*?)</details\s*>", text, re.S | re.I))
    assert len(details) == 2, f"education section has {len(details)} <details> elements, not 2"
    assert len(re.findall(r"<details\b", text, re.I)) == 2, (
        "a <details> element is nested or unclosed"
    )
    before = text[: details[0].start()]
    between = text[details[0].end(): details[1].start()]
    after = text[details[1].end():]
    assert between.strip() == "" and after.strip() == "", (
        "education section has content between or after the <details> elements"
    )
    lines = nonempty(before.split("\n"))
    assert len(lines) == 3, f"education section before <details> has {len(lines)} lines, not 3"
    assert is_item(lines[0]) and is_item(lines[1]), "education should open with two list items"
    assert lines[2] == spec.LANGUAGES_LINE
    for m, (summary, count) in zip(details, spec.DETAILS_SUMMARIES):
        assert "open" not in m.group(1).lower(), "a <details> element has an open attribute"
        body = m.group(2).strip()
        assert body.startswith(summary), f"<details> does not begin with {summary!r}"
        inner = nonempty(body[len(summary):].split("\n"))
        others = [line for line in inner if not is_item(line)]
        assert not others, f"{summary}: content other than list items: {others}"
        assert len(inner) == count, f"{summary}: {len(inner)} list items, not {count}"


def test_ac34_no_details_outside_education():
    total = len(re.findall(r"<details\b", readme(), re.I))
    inside = len(re.findall(r"<details\b", "\n".join(section(6)), re.I))
    assert total == inside == 2, (
        f"README.md has {total} <details> elements, {inside} in the education section"
    )


# ---------------------------------------------------------------- AC-35


def test_ac35_every_inventory_string_occurs():
    text = readme()
    assert len(spec.FACTS) == 121
    missing = [fact for fact in spec.FACTS if fact not in text]
    assert not missing, f"{len(missing)} inventory strings missing, first: {missing[:5]}"


def test_ac35_no_number_outside_the_inventory():
    numbers = re.findall(r"\d+(?:[.,]\d+)*", visible_text(readme()))
    stray = sorted({n for n in numbers if not any(n in fact for fact in spec.FACTS)})
    assert not stray, f"numbers on the page that are not in the inventory: {stray}"


# ---------------------------------------------------------------- AC-36


def all_link_targets(text):
    targets = set(link_targets(text))
    # Bare web addresses, which GitHub would also turn into links.
    bare = visible_text(text)
    targets |= set(re.findall(r"(?<![\w(<])(?:https?://|www\.)[^\s<>)\]]+", bare))
    return targets


def test_ac36_link_targets_are_exactly_appendix_f():
    found = all_link_targets(readme())
    expected = set(spec.LINK_TARGETS)
    assert found == expected, (
        f"extra: {sorted(found - expected)}; missing: {sorted(expected - found)}"
    )


# ---------------------------------------------------------------- AC-37


def test_ac37_readme_names_no_private_repository():
    text = readme().lower()
    found = [repo for repo in spec.PRIVATE_REPOS if repo.lower() in text]
    assert not found, f"README.md names private repositories: {found}"


@pytest.mark.parametrize("rel", spec.IMAGES)
def test_ac37_images_name_no_private_repository(rel):
    text = read_text(rel).lower()
    found = [repo for repo in spec.PRIVATE_REPOS if repo.lower() in text]
    assert not found, f"{rel} names private repositories: {found}"


# ---------------------------------------------------------------- AC-38


def contact_problems(text):
    problems = []
    for m in re.finditer(spec.EMAIL_PATTERN, text):
        problems.append(f"email-like text at offset {m.start()}")
    for m in re.finditer(spec.PHONE_PATTERN, text):
        problems.append(f"telephone-like digits at offset {m.start()}")
    for scheme in spec.CONTACT_SCHEMES:
        if scheme in text.lower():
            problems.append(f"{scheme} occurs")
    return problems


def test_ac38_readme_has_no_contact_details():
    problems = contact_problems(readme())
    assert not problems, problems


@pytest.mark.parametrize("rel", spec.IMAGES)
def test_ac38_images_have_no_contact_details(rel):
    _, root = load_svg(rel)
    chunks = []
    for e in root.iter():
        if not isinstance(e.tag, str) or local(e.tag) not in ("title", "text", "tspan"):
            continue
        chunks.append(e.text or "")
        for child in e:
            chunks.append(child.tail or "")
    problems = contact_problems("\n".join(chunks))
    assert not problems, f"{rel}: {problems}"


# ---------------------------------------------------------------- AC-40


def test_ac40_earlier_content_removed():
    text = readme()
    found = [s for s in spec.REMOVED_STRINGS if s in text]
    assert not found, f"README.md still contains: {found}"


# ---------------------------------------------------------------- AC-57


def experience_items_by_role():
    """The list items of the experience section, grouped under their role lines."""
    lines = nonempty(section(3))
    roles = [i for i, line in enumerate(lines) if line.startswith("**")]
    bounds = roles + [len(lines)]
    return [
        [line for line in lines[bounds[r] + 1: bounds[r + 1]] if is_item(line)]
        for r in range(len(roles))
    ]


def text_mismatch(actual, expected):
    """Where two strings first differ, described by position and length only,
    so that a failure does not print the page's wording."""
    if actual == expected:
        return None
    first = next(
        (i for i, (a, b) in enumerate(zip(actual, expected)) if a != b),
        min(len(actual), len(expected)),
    )
    return (
        f"first difference at character {first}; "
        f"the page has {len(actual)} characters, the specification {len(expected)}"
    )


def test_ac57_only_the_specified_item_names_the_release_gate():
    items = [line for line in nonempty(section(3)) if is_item(line)]
    holding = [line for line in items if spec.GATE_STRING in line]
    assert len(holding) == 1, (
        f"{len(holding)} items of the experience section contain "
        f"{spec.GATE_STRING!r}, not exactly 1"
    )
    problem = text_mismatch(holding[0], spec.SAFETY_FIX_ITEM)
    assert problem is None, (
        f"the item that contains {spec.GATE_STRING!r} is not the text of "
        f"Appendix G: {problem}"
    )


def test_ac57_fifth_item_after_second_role_is_the_specified_text():
    groups = experience_items_by_role()
    assert len(groups) > spec.SAFETY_FIX_ROLE, "the experience section has no second role line"
    group = groups[spec.SAFETY_FIX_ROLE]
    assert len(group) == 7, f"the second role line is followed by {len(group)} items, not 7"
    problem = text_mismatch(group[spec.SAFETY_FIX_POSITION], spec.SAFETY_FIX_ITEM)
    assert problem is None, (
        f"the fifth item after the second role line is not the text of Appendix G: {problem}"
    )


# ---------------------------------------------------------------- AC-58


@pytest.mark.parametrize("position", range(3), ids=["first", "second", "third"])
def test_ac58_infrastructure_item_states_its_limit(position):
    items = [line for line in nonempty(section(2)) if is_item(line)]
    assert len(items) == 3, f"infrastructure section has {len(items)} list items, not 3"
    limits = spec.INFRASTRUCTURE_LIMITS[position]
    missing = [s for s in limits if s not in items[position]]
    assert not missing, f"infrastructure item {position + 1} does not say: {missing}"


# ---------------------------------------------------------------- AC-59


def summary_paragraph():
    lines = nonempty(section(0))
    assert len(lines) == 1, f"summary section has {len(lines)} non-empty lines, not 1"
    return lines[0]


def test_ac59_summary_opens_with_ai_systems_engineering():
    summary = summary_paragraph()
    assert summary.startswith(spec.SUMMARY_OPENING), (
        f"the summary begins with {summary[:len(spec.SUMMARY_OPENING)]!r}"
    )


def test_ac59_summary_states_the_field_and_the_practice_in_its_own_words():
    summary = summary_paragraph()
    missing = [s for s in spec.SUMMARY_STRINGS if s not in summary]
    assert not missing, f"the summary does not say: {missing}"
    repeated = [s for s in spec.MISSION_SENTENCES if s in summary]
    assert not repeated, f"the summary repeats the header's mission: {repeated}"


# ---------------------------------------------------------------- AC-61


def role_lines():
    """The seven role lines of the experience section, in order."""
    roles = [line for line in section(3) if line.startswith("**")]
    assert len(roles) == 7, f"experience has {len(roles)} lines starting with '**', not 7"
    return roles


def test_ac61_fifth_role_line_is_the_specified_text():
    problem = text_mismatch(role_lines()[spec.ZEALTECH_ROLE], spec.ZEALTECH_ROLE_LINE)
    assert problem is None, f"the fifth role line is not the text of AC-61: {problem}"


def test_ac61_seventh_role_line_is_the_specified_text_and_ends_the_section():
    line = role_lines()[spec.EARLIER_ROLE]
    assert nonempty(section(3))[-1] == line, (
        "the seventh role line is not the last non-empty line of the experience section"
    )
    problem = text_mismatch(line, spec.EARLIER_ROLE_LINE)
    assert problem is None, f"the seventh role line is not the text of AC-61: {problem}"


# ---------------------------------------------------------------- AC-62


def test_ac62_first_education_item_is_the_specified_text_and_names_the_dissertation_once():
    items = [line for line in section(6) if is_item(line)]
    assert items, "the education section has no list item"
    count = readme().count(spec.DISSERTATION_WORD)
    assert count == 1, f"{spec.DISSERTATION_WORD!r} occurs {count} times in README.md, not once"
    problem = text_mismatch(items[0], spec.MASTERS_ITEM)
    assert problem is None, (
        f"the first item of the education section is not the text of AC-62: {problem}"
    )


# ---------------------------------------------------------------- AC-41


def test_ac41_five_pictures_and_no_markdown_images():
    text = readme()
    pictures = [t for t in html_tags(text) if t[1] == "picture" and not t[0]]
    assert len(pictures) == 5, f"README.md has {len(pictures)} <picture> elements, not 5"
    assert not re.search(r"!\[[^\]]*\]\s*[(\[]", text), "README.md uses Markdown image syntax"


def test_ac41_image_sources_are_local_files_with_alt():
    sources = []
    imgs = 0
    for closing, name, attrs, _ in html_tags(readme()):
        if closing:
            continue
        if name == "img":
            imgs += 1
            assert attrs.get("alt", "").strip(), f"<img src={attrs.get('src')!r}> has no alt text"
            sources.append(attrs.get("src", ""))
        if "srcset" in attrs:
            sources.append(attrs["srcset"])
    assert imgs == 5, f"README.md has {imgs} <img> elements, not 5"
    for src in sources:
        assert src.startswith("assets/") and ":" not in src, (
            f"image source {src!r} is not a relative assets/ path"
        )
        assert (ROOT / src).is_file(), f"image source {src!r} does not exist"


# ---------------------------------------------------------------- AC-42


def test_ac42_only_allowed_html_tags_and_attributes():
    text = readme()
    for _, name, attrs, offset in html_tags(text):
        assert name in ALLOWED_TAGS, f"tag <{name}> at offset {offset} is not allowed"
        assert "style" not in attrs, f"<{name}> at offset {offset} has a style attribute"
        on = [a for a in attrs if a.startswith("on")]
        assert not on, f"<{name}> at offset {offset} has event attributes {on}"
    # A second, looser scan for anything after '<' that looks like a tag name.
    names = {m.lower() for m in re.findall(r"</?([A-Za-z][A-Za-z0-9-]*)", text)}
    assert names <= ALLOWED_TAGS, f"disallowed tags: {sorted(names - ALLOWED_TAGS)}"


# ---------------------------------------------------------------- AC-43


def test_ac43_assets_hold_exactly_the_ten_images():
    folder = ROOT / "assets"
    assert folder.is_dir(), "assets/ does not exist"
    found = sorted(
        p.relative_to(ROOT).as_posix()
        for p in folder.rglob("*")
        if p.is_file() or p.is_symlink()
    )
    assert found == spec.IMAGES, (
        f"extra: {sorted(set(found) - set(spec.IMAGES))}; "
        f"missing: {sorted(set(spec.IMAGES) - set(found))}"
    )


def test_ac43_old_header_images_removed():
    present = [rel for rel in spec.OLD_IMAGES if (ROOT / rel).exists()]
    assert not present, f"old images still present: {present}"


def test_ac43_no_fixture_files():
    folder = ROOT / "tests" / "acceptance" / "fixtures"
    files = [p for p in folder.rglob("*") if p.is_file()] if folder.exists() else []
    assert not files, f"files under tests/acceptance/fixtures/: {files}"
