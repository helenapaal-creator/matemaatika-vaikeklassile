#!/usr/bin/env python3
"""Create the teacher's DOCX materials from a JSON file.

Input format: see examples/sample_input.json. Usually provide two steps with
16 exercises each. One step creates 3 documents; two steps create 5.
Requires python-docx (requirements.txt).
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt, RGBColor


BLUE = RGBColor(0x00, 0x55, 0xB8)
FONT_NAME = "Arial"


def clean_name(value: Any) -> str:
    """Return a filename-safe step label."""
    return re.sub(r"[^0-9A-Za-z_-]", "", str(value))


def set_base_style(doc: Document, font_size: int = 12) -> None:
    section = doc.sections[0]
    section.page_width = Cm(21)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(1.5)
    section.bottom_margin = Cm(1.5)
    section.left_margin = Cm(1.8)
    section.right_margin = Cm(1.8)

    normal = doc.styles["Normal"]
    normal.font.name = FONT_NAME
    normal.font.size = Pt(font_size)
    normal.paragraph_format.space_after = Pt(5)


def add_title(doc: Document, text: str) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    run.bold = True
    run.font.name = FONT_NAME
    run.font.size = Pt(16)


def checked_steps(data: dict[str, Any]) -> list[dict[str, Any]]:
    steps = data.get("steps")
    if not isinstance(steps, list) or not 1 <= len(steps) <= 2:
        raise ValueError("Sisendis peab olema üks või kaks sammu.")
    for step in steps:
        for key in ("number", "title", "description", "exercises"):
            if key not in step:
                raise ValueError(f"Sammul puudub kohustuslik väli: {key}")
        exercises = step["exercises"]
        if not isinstance(exercises, list) or len(exercises) != 16:
            raise ValueError(
                f"Samm {step['number']}: esita täpselt 16 harjutusülesannet."
            )
        for index, exercise in enumerate(exercises, start=1):
            if not all(key in exercise for key in ("problem", "answer", "solution_steps")):
                raise ValueError(
                    f"Samm {step['number']}, ülesanne {index}: "
                    "vaja on problem, answer ja solution_steps."
                )
    return steps


def write_theory(steps: list[dict[str, Any]], out_dir: Path) -> Path:
    doc = Document()
    set_base_style(doc, 11)
    labels = [clean_name(step["number"]) for step in steps]
    if len(labels) == 1:
        title = f"VAJA TEADA — samm {labels[0]}"
        filename = f"VAJA_TEADA_samm_nr_{labels[0]}.docx"
    else:
        title = f"VAJA TEADA — sammud {labels[0]} ja {labels[1]}"
        filename = f"VAJA_TEADA_sammud_nr_{labels[0]}_ja_{labels[1]}.docx"
    add_title(doc, title)

    for step in steps:
        heading = doc.add_paragraph()
        heading.paragraph_format.space_before = Pt(3)
        heading.paragraph_format.space_after = Pt(2)
        run = heading.add_run(f"Samm {step['number']}. {step['title']}")
        run.bold = True
        run.font.size = Pt(13)

        p = doc.add_paragraph(str(step["description"]))
        p.paragraph_format.space_after = Pt(5)

        example_label = doc.add_paragraph()
        example_label.paragraph_format.space_after = Pt(1)
        run = example_label.add_run("Õpetaja näited:")
        run.bold = True
        for _ in range(4):
            line = doc.add_paragraph("____________________________________________________________")
            line.paragraph_format.space_after = Pt(2)

    path = out_dir / filename
    doc.save(path)
    return path


def write_exercise(step: dict[str, Any], out_dir: Path, answers: bool) -> Path:
    doc = Document()
    set_base_style(doc, 12)
    number = clean_name(step["number"])
    title = f"Samm {step['number']}: {step['title']}"
    if answers:
        title += " — vastustega"
    add_title(doc, title)

    intro = doc.add_paragraph("Lahenda ülesanded. Kirjuta tehete vahele vajalikud vahekäigud.")
    intro.paragraph_format.space_after = Pt(7)

    for index, exercise in enumerate(step["exercises"]):
        if index == 8:
            doc.add_page_break()
            continuation = doc.add_paragraph(f"Samm {step['number']} — jätkub")
            continuation.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            continuation.paragraph_format.space_after = Pt(4)

        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = answers
        run = p.add_run(str(exercise["problem"]))
        run.font.name = FONT_NAME
        run.font.size = Pt(13)

        if answers:
            answer_p = doc.add_paragraph()
            answer_p.paragraph_format.left_indent = Cm(0.5)
            answer_p.paragraph_format.space_after = Pt(8)
            answer_run = answer_p.add_run("Lahendus: ")
            answer_run.bold = True
            answer_run.font.color.rgb = BLUE
            details = exercise["solution_steps"]
            if isinstance(details, list):
                text = "  →  ".join(str(item) for item in details)
            else:
                text = str(details)
            answer_run = answer_p.add_run(f"{text}  Vastus: {exercise['answer']}")
            answer_run.font.color.rgb = BLUE
        else:
            blank = doc.add_paragraph("Vastus: __________________________________________________")
            blank.paragraph_format.left_indent = Cm(0.5)
            blank.paragraph_format.space_after = Pt(8)

    suffix = "_VASTUSTEGA" if answers else ""
    path = out_dir / f"Harjutusulesanded_samm_{number}{suffix}.docx"
    doc.save(path)
    return path


def main() -> None:
    parser = argparse.ArgumentParser(description="Koosta väikeklassi matemaatika DOCX-materjalid.")
    parser.add_argument("--input", required=True, help="Sisendandmete JSON-fail")
    parser.add_argument("--output-dir", default="valjund", help="DOCX-failide väljundkaust")
    args = parser.parse_args()

    source = Path(args.input)
    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    with source.open("r", encoding="utf-8") as file:
        data = json.load(file)
    steps = checked_steps(data)

    paths = [write_theory(steps, out_dir)]
    for step in steps:
        paths.append(write_exercise(step, out_dir, answers=False))
        paths.append(write_exercise(step, out_dir, answers=True))

    print("Loodud failid:")
    for path in paths:
        print(path)


if __name__ == "__main__":
    main()
