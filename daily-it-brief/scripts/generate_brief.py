"""Compile a Nepali Daily IT Brief .docx from structured JSON using the Kokila template."""

import argparse
import json
from pathlib import Path

import docx
from docx.shared import Pt, RGBColor


def add_styled_para(
    doc,
    text: str,
    style_name: str = "Normal",
    font_size: int = 16,
    bold: bool = False,
    color_rgb: tuple[int, int, int] | None = None,
    space_before_pt: float | None = None,
    space_after_pt: float | None = None,
):
    """Append a paragraph styled with the Kokila font."""
    p = doc.add_paragraph(style=style_name)
    if space_before_pt is not None:
        p.paragraph_format.space_before = Pt(space_before_pt)
    if space_after_pt is not None:
        p.paragraph_format.space_after = Pt(space_after_pt)
    r = p.add_run(text)
    r.font.name = "Kokila"
    r.font.size = Pt(font_size)
    r.bold = bold
    if color_rgb is not None:
        r.font.color.rgb = RGBColor(*color_rgb)
    return p


def add_item(doc, title: str, paragraphs: list[str]):
    """Add a Heading 3 sub-item and its body paragraphs."""
    add_styled_para(
        doc,
        title,
        style_name="Heading 3",
        font_size=16,
        bold=True,
        color_rgb=(0, 0, 0),
        space_before_pt=9,
        space_after_pt=2,
    )
    for idx, text in enumerate(paragraphs):
        add_styled_para(
            doc,
            text,
            style_name="Normal",
            font_size=16,
            bold=False,
            space_before_pt=4,
            space_after_pt=(6 if idx == len(paragraphs) - 1 else 2),
        )


def add_analysis_para(doc, lead: str, body_text: str):
    """Add a security analysis paragraph with a bold lead-in label."""
    p = doc.add_paragraph(style="Normal")
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    r1 = p.add_run(lead)
    r1.font.name = "Kokila"
    r1.font.size = Pt(16)
    r1.bold = True
    r2 = p.add_run(" " + body_text)
    r2.font.name = "Kokila"
    r2.font.size = Pt(16)
    r2.bold = False
    return p


def build_brief(data: dict, template_path: Path, out_path: Path) -> None:
    """Populate the template document with the brief JSON payload and save."""
    doc = docx.Document(str(template_path))

    # Clear existing body elements while keeping section properties (sectPr)
    body = doc.element.body
    for child in list(body):
        if not child.tag.endswith("sectPr"):
            body.remove(child)

    # Header date & title
    add_styled_para(
        doc,
        f"मिति: {data['date_nepali']}",
        style_name="Heading 1",
        font_size=18,
        bold=True,
        space_before_pt=12,
        space_after_pt=2,
    )
    add_styled_para(
        doc,
        data.get(
            "title",
            "नेपाल तथा विश्वको IT, Cyber Security, AI एवं Strategic Technology गतिविधि सम्बन्धी दैनिक प्रतिवेदन",
        ),
        style_name="Heading 1",
        font_size=18,
        bold=True,
        space_before_pt=6,
        space_after_pt=10,
    )

    # 1. Executive Summary
    add_styled_para(
        doc,
        "१. समग्र सारांश",
        style_name="Heading 2",
        font_size=18,
        bold=True,
        space_before_pt=8,
        space_after_pt=4,
    )
    add_styled_para(
        doc,
        data["summary"],
        style_name="Normal",
        font_size=16,
        bold=False,
        space_before_pt=4,
        space_after_pt=10,
    )

    # Sections 2..7
    for section in data.get("sections", []):
        add_styled_para(
            doc,
            section["heading"],
            style_name="Heading 2",
            font_size=18,
            bold=True,
            space_before_pt=10,
            space_after_pt=4,
        )
        for item in section.get("items", []):
            add_item(doc, item["title"], item.get("paragraphs", []))

    # 8. Security Analysis
    if data.get("analysis"):
        add_styled_para(
            doc,
            "८. सुरक्षा विश्लेषण",
            style_name="Heading 2",
            font_size=18,
            bold=True,
            space_before_pt=10,
            space_after_pt=4,
        )
        for entry in data["analysis"]:
            add_analysis_para(doc, entry["lead"], entry["body"])

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path))


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate Nepali Daily IT Brief DOCX")
    parser.add_argument("--input", required=True, help="Path to structured brief_data.json")
    parser.add_argument(
        "--template",
        default=str(Path(__file__).resolve().parent.parent / "templates" / "brief_template.docx"),
        help="Path to reference .docx template with Kokila styles",
    )
    parser.add_argument("--out", required=True, help="Output .docx path")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        data = json.load(f)

    build_brief(data, Path(args.template), Path(args.out))
    print(f"Generated: {args.out}")


if __name__ == "__main__":
    main()
