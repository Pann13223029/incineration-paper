"""Give the pandoc-built thesis .docx the page layout of a finished thesis.

Pandoc writes paragraph and table styles (`FirstParagraph`, `Compact`, `Table`, ...)
that the course template does not define, so Word falls back to plain text: no table
rules, no page numbers, no page breaks, and an empty table of contents. This module
defines those styles and adds the missing layout. It changes no words of the thesis.
"""

from __future__ import annotations

import io
import re
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
M = "http://schemas.openxmlformats.org/officeDocument/2006/math"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
FOOTER_TYPE = "application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"
FOOTER_REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer"
TEXT_WIDTH = 8640  # template page: Letter, 1.25-inch side margins, in twentieths of a point
HEADINGS = {"1": 1, "21": 2, "31": 3}  # style ids of Heading 1-3 in the course template
NEW_PAGE = ("Abstract", "1. Introduction", "References", "Appendix A.")
FONT = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman" w:eastAsia="MS Mincho"/>'


def q(tag: str) -> str:
    prefix, name = tag.split(":")
    return f"{{{ {'w': W, 'm': M, 'r': R}[prefix] }}}{name}"


def paragraph_style(style_id: str, name: str, ppr: str, rpr: str = "", based: str = "a1", custom: bool = True) -> str:
    flag = ' w:customStyle="1"' if custom else ""
    return (
        f'<w:style w:type="paragraph"{flag} w:styleId="{style_id}"><w:name w:val="{name}"/>'
        f'<w:basedOn w:val="{based}"/><w:qFormat/><w:pPr>{ppr}</w:pPr><w:rPr>{rpr}</w:rPr></w:style>'
    )


def size(points: float) -> str:
    return f'<w:sz w:val="{int(points * 2)}"/><w:szCs w:val="{int(points * 2)}"/>'


BLACK = '<w:color w:val="000000"/>'
STYLES = {
    # Styles the template defines but that need the thesis look.
    "aa": paragraph_style("aa", "Title", '<w:spacing w:before="2600" w:after="160" w:line="264" w:lineRule="auto"/><w:jc w:val="center"/>', FONT + "<w:b/><w:bCs/>" + BLACK + size(24), custom=False),
    "ac": paragraph_style("ac", "Subtitle", '<w:spacing w:before="0" w:after="1200" w:line="264" w:lineRule="auto"/><w:ind w:left="1100" w:right="1100"/><w:jc w:val="center"/>', FONT + BLACK + size(16), custom=False),
    "1": paragraph_style("1", "heading 1", '<w:keepNext/><w:keepLines/><w:spacing w:before="480" w:after="160" w:line="264" w:lineRule="auto"/><w:outlineLvl w:val="0"/>', FONT + "<w:b/><w:bCs/>" + BLACK + size(16), custom=False),
    "21": paragraph_style("21", "heading 2", '<w:keepNext/><w:keepLines/><w:spacing w:before="320" w:after="120" w:line="264" w:lineRule="auto"/><w:outlineLvl w:val="1"/>', FONT + "<w:b/><w:bCs/>" + BLACK + size(13), custom=False),
    "31": paragraph_style("31", "heading 3", '<w:keepNext/><w:keepLines/><w:spacing w:before="240" w:after="100" w:line="264" w:lineRule="auto"/><w:outlineLvl w:val="2"/>', FONT + "<w:b/><w:bCs/>" + BLACK + size(12), custom=False),
    "TOC": paragraph_style("TOC", "TOC Heading", '<w:keepNext/><w:pageBreakBefore/><w:spacing w:before="0" w:after="200"/>', FONT + "<w:b/><w:bCs/>" + BLACK + size(16), custom=False),
    "TOC1": paragraph_style("TOC1", "toc 1", f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_WIDTH}"/></w:tabs><w:spacing w:before="100" w:after="20" w:line="252" w:lineRule="auto"/>', "<w:b/><w:bCs/>", custom=False),
    # Links stay black, as in the PDF.
    "aff9": '<w:style w:type="character" w:styleId="aff9"><w:name w:val="Hyperlink"/><w:basedOn w:val="a2"/><w:uiPriority w:val="99"/><w:rPr>' + BLACK + "</w:rPr></w:style>",
    # Styles pandoc uses and the template lacks.
    "TOC2": paragraph_style("TOC2", "toc 2", f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_WIDTH}"/></w:tabs><w:spacing w:before="0" w:after="20" w:line="252" w:lineRule="auto"/><w:ind w:left="280"/>', custom=False),
    "TOC3": paragraph_style("TOC3", "toc 3", f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_WIDTH}"/></w:tabs><w:spacing w:before="0" w:after="20" w:line="252" w:lineRule="auto"/><w:ind w:left="560"/>', custom=False),
    "Author": paragraph_style("Author", "Author", '<w:spacing w:before="0" w:after="120"/><w:jc w:val="center"/>'),
    "Date": paragraph_style("Date", "Date", '<w:spacing w:before="600" w:after="0"/><w:jc w:val="center"/>', custom=False),
    "FirstParagraph": paragraph_style("FirstParagraph", "First Paragraph", "", based="af"),
    "BlockText": paragraph_style("BlockText", "Block Text", '<w:ind w:left="560" w:right="560"/>', based="af", custom=False),
    "Compact": paragraph_style("Compact", "Compact", '<w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/>'),
    "ThesisTableCell": paragraph_style("ThesisTableCell", "Thesis Table Cell", "", size(10), based="Compact"),
    "CaptionedFigure": paragraph_style("CaptionedFigure", "Captioned Figure", '<w:keepNext/><w:spacing w:before="200" w:after="80" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/>'),
    "ImageCaption": paragraph_style("ImageCaption", "Image Caption", '<w:keepLines/><w:spacing w:before="0" w:after="280" w:line="240" w:lineRule="auto"/>', size(10)),
    "ThesisTableCaption": paragraph_style("ThesisTableCaption", "Thesis Table Caption", '<w:keepNext/><w:keepLines/><w:spacing w:before="280" w:after="80" w:line="240" w:lineRule="auto"/>', size(10.5)),
    "ThesisTableNote": paragraph_style("ThesisTableNote", "Thesis Table Note", '<w:keepLines/><w:spacing w:before="80" w:after="280" w:line="240" w:lineRule="auto"/>', size(10)),
    "ThesisAfterTable": paragraph_style("ThesisAfterTable", "Thesis After Table", '<w:spacing w:before="240"/>', based="af"),
    "ThesisReference": paragraph_style("ThesisReference", "Thesis Reference", '<w:keepLines/><w:spacing w:before="0" w:after="120" w:line="252" w:lineRule="auto"/><w:ind w:left="480" w:hanging="480"/>'),
    "ThesisFooter": paragraph_style("ThesisFooter", "Thesis Footer", '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/>', size(11)),
    "Table": (
        '<w:style w:type="table" w:customStyle="1" w:styleId="Table"><w:name w:val="Thesis Table"/><w:basedOn w:val="a3"/>'
        "<w:qFormat/><w:pPr/><w:rPr>" + size(10) + "</w:rPr>"
        '<w:tblPr><w:tblBorders><w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/></w:tblBorders>'
        '<w:tblCellMar><w:left w:w="70" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar></w:tblPr>'
        '<w:tblStylePr w:type="firstRow"><w:tcPr><w:tcBorders><w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
        "</w:tcBorders></w:tcPr></w:tblStylePr></w:style>"
    ),
}


def set_styles(xml: str) -> str:
    defaults = (
        f"<w:docDefaults><w:rPrDefault><w:rPr>{FONT}{size(12)}"
        '<w:lang w:val="en-US" w:eastAsia="ja-JP" w:bidi="ar-SA"/></w:rPr></w:rPrDefault>'
        '<w:pPrDefault><w:pPr><w:spacing w:after="140" w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>'
    )
    xml, count = re.subn(r"<w:docDefaults>.*?</w:docDefaults>", lambda _: defaults, xml, count=1, flags=re.S)
    if count != 1:
        raise ValueError("The Word template has no default formatting block")
    for style_id, style in STYLES.items():
        pattern = rf'<w:style (?=[^>]*w:styleId="{re.escape(style_id)}")[^>]*>.*?</w:style>'
        existing = re.search(pattern, xml, flags=re.S)
        if existing:
            link = re.search(r"<w:link [^>]*/>", existing.group(0))
            if link:  # keep the pairing with the template's character style
                style = style.replace("<w:qFormat/>", link.group(0) + "<w:qFormat/>", 1)
            xml = xml[: existing.start()] + style + xml[existing.end():]
        else:
            xml = xml.replace("</w:styles>", style + "</w:styles>")
    return xml


def text_of(node: ET.Element) -> str:
    return "".join(t.text or "" for t in node.iter() if t.tag in (q("w:t"), q("m:t")))


def style_of(paragraph: ET.Element) -> str:
    node = paragraph.find(f"{q('w:pPr')}/{q('w:pStyle')}")
    return node.get(q("w:val"), "") if node is not None else ""


def set_style(paragraph: ET.Element, style_id: str) -> None:
    properties = paragraph.find(q("w:pPr"))
    if properties is None:
        properties = ET.Element(q("w:pPr"))
        paragraph.insert(0, properties)
    node = properties.find(q("w:pStyle"))
    if node is None:
        node = ET.Element(q("w:pStyle"))
        properties.insert(0, node)
    node.set(q("w:val"), style_id)


def column_widths(table: ET.Element) -> list[int]:
    """Share the text width by what each column holds, never narrower than its longest word."""
    rows = [[text_of(cell).strip() for cell in row.findall(q("w:tc"))] for row in table.findall(q("w:tr"))]
    columns = max(len(row) for row in rows)
    char, padding = 105, 160  # average width of a 10-point character, and the cell margins
    floor, wanted = [], []
    for index in range(columns):
        cells = [row[index] for row in rows if index < len(row)]
        floor.append(max((len(word) for cell in cells for word in cell.split()), default=1) * char + padding)
        wanted.append(min(max(len(cell) for cell in cells), 60) * char + padding)
    spare = TEXT_WIDTH - sum(floor)
    if spare <= 0:
        return [round(TEXT_WIDTH * width / sum(floor)) for width in floor]
    need = [want - low for want, low in zip(wanted, floor)]
    if sum(need) <= spare:
        extra = (spare - sum(need)) / columns
        return [round(want + extra) for want in wanted]
    return [round(low + spare * gap / sum(need)) for low, gap in zip(floor, need)]


def borders(tag: str, **sizes: int) -> ET.Element:
    node = ET.Element(q(tag))
    for side, thickness in sizes.items():
        ET.SubElement(node, q(f"w:{side}"), {q("w:val"): "single", q("w:sz"): str(thickness), q("w:space"): "0", q("w:color"): "000000"})
    return node


def layout_table(table: ET.Element) -> None:
    widths = column_widths(table)
    # Rules are also set on the table itself, because some viewers ignore table styles.
    table_properties = table.find(q("w:tblPr"))
    for tag in ("w:tblW", "w:tblLayout"):
        for old in table_properties.findall(q(tag)):
            table_properties.remove(old)
    look = table_properties.find(q("w:tblLook"))
    position = len(table_properties) if look is None else list(table_properties).index(look)
    for offset, node in enumerate((
        ET.Element(q("w:tblW"), {q("w:w"): str(TEXT_WIDTH), q("w:type"): "dxa"}),
        borders("w:tblBorders", top=8, bottom=8),
        ET.Element(q("w:tblLayout"), {q("w:type"): "fixed"}),
    )):
        table_properties.insert(position + offset, node)
    grid = table.find(q("w:tblGrid"))
    for column, width in zip(grid.findall(q("w:gridCol")), widths):
        column.set(q("w:w"), str(width))
    rows = table.findall(q("w:tr"))
    for number, row in enumerate(rows):
        properties = row.find(q("w:trPr"))
        if properties is None:
            properties = ET.Element(q("w:trPr"))
            row.insert(0, properties)
        properties.insert(0, ET.Element(q("w:cantSplit")))
        for cell, width in zip(row.findall(q("w:tc")), widths):
            cell_properties = cell.find(q("w:tcPr"))
            if cell_properties is None:
                cell_properties = ET.Element(q("w:tcPr"))
                cell.insert(0, cell_properties)
            for old in cell_properties.findall(q("w:tcW")):
                cell_properties.remove(old)
            cell_properties.insert(0, ET.Element(q("w:tcW"), {q("w:w"): str(width), q("w:type"): "dxa"}))
            if number == 0:
                cell_properties.insert(1, borders("w:tcBorders", bottom=4))
            for paragraph in cell.findall(q("w:p")):
                set_style(paragraph, "ThesisTableCell")
                # Keep a short table on one page: every row but the last stays with the next.
                if len(rows) <= 16 and number < len(rows) - 1:
                    paragraph.find(q("w:pPr")).insert(1, ET.Element(q("w:keepNext")))


def run(text: str | None = None, *children: ET.Element) -> ET.Element:
    node = ET.Element(q("w:r"))
    if text is not None:
        child = ET.SubElement(node, q("w:t"))
        child.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        child.text = text
    node.extend(children)
    return node


def field_char(kind: str, **attributes: str) -> ET.Element:
    return ET.Element(q("w:fldChar"), {q("w:fldCharType"): kind, **{q(f"w:{k}"): v for k, v in attributes.items()}})


def instruction(text: str) -> ET.Element:
    node = ET.Element(q("w:instrText"), {"{http://www.w3.org/XML/1998/namespace}space": "preserve"})
    node.text = text
    return node


def fill_contents(body: ET.Element) -> int:
    """List the headings in the contents field. Word adds page numbers when it updates the field."""
    contents = next(node for node in body.iter(q("w:sdtContent")))
    field = contents.findall(q("w:p"))[1]
    position = list(contents).index(field)
    contents.remove(field)
    entries = [
        (HEADINGS[style_of(node)], text_of(node))
        for node in body.iter(q("w:p"))
        if style_of(node) in HEADINGS
    ]
    paragraphs = []
    for level, text in entries:
        paragraph = ET.Element(q("w:p"))
        set_style(paragraph, f"TOC{level}")
        paragraph.append(run(text))
        paragraphs.append(paragraph)
    start = [run(None, field_char("begin")), run(None, instruction(' TOC \\o "1-3" \\h \\z \\u ')), run(None, field_char("separate"))]
    for offset, node in enumerate(start):
        paragraphs[0].insert(1 + offset, node)
    paragraphs[-1].append(run(None, field_char("end")))
    for offset, paragraph in enumerate(paragraphs):
        contents.insert(position + offset, paragraph)
    return len(entries)


def list_heading(text: str, new_page: bool) -> ET.Element:
    paragraph = ET.Element(q("w:p"))
    set_style(paragraph, "TOC")
    if not new_page:
        properties = paragraph.find(q("w:pPr"))
        properties.append(ET.Element(q("w:pageBreakBefore"), {q("w:val"): "0"}))
        properties.append(ET.Element(q("w:spacing"), {q("w:before"): "480", q("w:after"): "200"}))
    paragraph.append(run(text))
    return paragraph


def list_captions(body: ET.Element, figure_titles: list[str]) -> tuple[int, int]:
    """Add a list of figures and a list of tables after the contents, as in the PDF.

    Each caption gets a hidden entry field (TC) with its list title, and each list is a
    field that collects those entries, so Word can add the page numbers.
    """
    captions = {"F": [], "T": []}
    for node in body.iter(q("w:p")):
        style = style_of(node)
        if style == "ImageCaption":
            title = f"Figure {len(captions['F']) + 1}. {figure_titles[len(captions['F'])]}"
            if not text_of(node).startswith(title.split(". ")[0] + ". "):
                raise ValueError(f"Figure captions are out of order at {text_of(node)[:60]!r}")
            captions["F"].append((title, node))
        elif style == "ThesisTableCaption":
            captions["T"].append((text_of(node), node))
    if len(captions["F"]) != len(figure_titles):
        raise ValueError("The Word file and the PDF have different numbers of figures")
    contents = next(node for node in body if node.tag == q("w:sdt"))
    position = list(body).index(contents) + 1
    for letter, name in (("F", "List of Figures"), ("T", "List of Tables")):
        block = [list_heading(name, new_page=letter == "F")]
        for title, node in captions[letter]:
            for child in (field_char("begin"), instruction(f' TC "{title}" \\f {letter} \\l 2 '), field_char("end")):
                node.append(run(None, child))
            entry = ET.Element(q("w:p"))
            set_style(entry, "TOC2")
            entry.append(run(title))
            block.append(entry)
        start = (field_char("begin"), instruction(f" TOC \\h \\z \\f {letter} "), field_char("separate"))
        for offset, child in enumerate(start):
            block[1].insert(1 + offset, run(None, child))
        block[-1].append(run(None, field_char("end")))
        for node in block:
            body.insert(position, node)
            position += 1
    return len(captions["F"]), len(captions["T"])


def set_document(payload: bytes, figure_titles: list[str]) -> bytes:
    for _, (prefix, uri) in ET.iterparse(io.BytesIO(payload), events=("start-ns",)):
        if prefix:
            ET.register_namespace(prefix, uri)
    root = ET.fromstring(payload)
    body = root.find(q("w:body"))

    in_references, after_table = False, False
    for node in list(body):
        if node.tag == q("w:tbl"):
            layout_table(node)
            after_table = True
            continue
        if node.tag != q("w:p"):
            continue
        style, text = style_of(node), text_of(node)
        if style in HEADINGS:
            in_references = text == "References"
            if text.startswith(NEW_PAGE):
                node.find(q("w:pPr")).insert(1, ET.Element(q("w:pageBreakBefore")))
        elif re.match(r"Table [A-C]?\.?\d+\. ", text) and node.find(f"{q('w:r')}/{q('w:rPr')}/{q('w:b')}") is not None:
            set_style(node, "ThesisTableCaption")
        elif after_table and text.startswith("Note. "):
            set_style(node, "ThesisTableNote")
        elif after_table and style in ("af", "FirstParagraph"):
            set_style(node, "ThesisAfterTable")
        elif in_references:
            set_style(node, "ThesisReference")
        after_table = False

    list_captions(body, figure_titles)
    headings = fill_contents(body)
    if headings < 20:
        raise ValueError(f"Only {headings} headings found for the Word table of contents")

    section = body.find(q("w:sectPr"))
    section.insert(0, ET.Element(q("w:footerReference"), {q("w:type"): "default", q("r:id"): "rIdThesisFooter"}))
    grid = section.find(q("w:docGrid"))
    section.insert(list(section).index(grid), ET.Element(q("w:titlePg")))  # no number on the title page
    return ET.tostring(root, encoding="utf-8", xml_declaration=True)


def footer_xml() -> str:
    return (
        f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr xmlns:w="{W}"><w:p><w:pPr><w:pStyle w:val="ThesisFooter"/></w:pPr>'
        '<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
        '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>1</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>'
    )


def append_child(xml: str, tag: str, attributes: str) -> str:
    """Add an element before the closing root tag, using the root's own prefix."""
    closing = re.search(r"</((?:\w+:)?)(?:Types|Relationships)>\s*$", xml)
    return xml[: closing.start()] + f"<{closing.group(1)}{tag} {attributes} />" + xml[closing.start():]


def en_dashes(markdown: str) -> str:
    """Set number and year ranges with an en dash, as the PDF does; leave web addresses alone."""
    pattern = re.compile(r"(?<![\w./-])((?:FY)?\d[\d.,]*%?)-((?:FY)?\d[\d.,]*%?)(?![\w/-])")
    parts = re.split(r"(https?://\S+|\\\[.*?\\\]|\$[^$]*\$|^\|[:\-| ]+\|$|^date: [^\n]*$)", markdown, flags=re.S | re.M)
    return "".join(part if index % 2 else pattern.sub("\\1\u2013\\2", part) for index, part in enumerate(parts))


def finish(path: Path, figure_titles: list[str]) -> None:
    with zipfile.ZipFile(path) as source:
        entries = {info.filename: source.read(info.filename) for info in source.infolist()}
    entries["word/styles.xml"] = set_styles(entries["word/styles.xml"].decode("utf-8")).encode("utf-8")
    # Pandoc marks text inside formulas twice; Word's schema allows only the first mark.
    entries["word/document.xml"] = re.sub(
        rb"(<m:nor\s*/>)\s*<m:sty\b[^>]*/>", rb"\1", set_document(entries["word/document.xml"], figure_titles)
    )
    # Word then offers to fill in the page numbers of the three lists when the file is opened.
    settings = entries["word/settings.xml"]
    if settings.count(b"<w:compat>") != 1:
        raise ValueError("The Word settings part has no compatibility block to place the update setting before")
    entries["word/settings.xml"] = settings.replace(b"<w:compat>", b'<w:updateFields w:val="true"/><w:compat>')
    entries["word/footer1.xml"] = footer_xml().encode("utf-8")
    types, relations, core = "[Content_Types].xml", "word/_rels/document.xml.rels", "docProps/core.xml"
    entries[types] = append_child(
        entries[types].decode("utf-8"), "Override", f'PartName="/word/footer1.xml" ContentType="{FOOTER_TYPE}"'
    ).encode("utf-8")
    entries[relations] = append_child(
        entries[relations].decode("utf-8"), "Relationship", f'Type="{FOOTER_REL}" Id="rIdThesisFooter" Target="footer1.xml"'
    ).encode("utf-8")
    # Pandoc joins every title-page line into the author property; keep the name only.
    entries[core] = re.sub(
        r"(<dc:creator>)([^;<]*);[^<]*(</dc:creator>)", r"\1\2\3", entries[core].decode("utf-8")
    ).encode("utf-8")
    for name in ("word/document.xml", "word/styles.xml", "word/settings.xml", "word/footer1.xml", types, relations):
        ET.fromstring(entries[name])
    check(entries)
    temp_path = path.with_suffix(".layout.docx")
    with zipfile.ZipFile(temp_path, "w", zipfile.ZIP_DEFLATED) as target:
        for name in sorted(entries, key=lambda part: part != types):  # content types first
            target.writestr(name, entries[name])
    temp_path.replace(path)


def check(entries: dict[str, bytes]) -> None:
    document, styles = entries["word/document.xml"].decode("utf-8"), entries["word/styles.xml"].decode("utf-8")
    used = set(re.findall(r'<w:(?:pStyle|rStyle|tblStyle) w:val="([^"]+)"', document))
    defined = set(re.findall(r'w:styleId="([^"]+)"', styles))
    if used - defined:
        raise ValueError(f"Word file uses undefined styles: {sorted(used - defined)}")
