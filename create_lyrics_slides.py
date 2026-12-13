#!/usr/bin/env python3
"""Create Keynote-compatible church lyric slides (PPTX)."""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

# Widescreen 16:9 — ideal for projectors / Keynote
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

BG_COLOR = RGBColor(0x0A, 0x0A, 0x12)  # near-black
TITLE_COLOR = RGBColor(0xF5, 0xD0, 0x6A)  # soft gold
LYRIC_COLOR = RGBColor(0xFF, 0xFF, 0xFF)
SUBTITLE_COLOR = RGBColor(0xB8, 0xC0, 0xD0)
ACCENT_COLOR = RGBColor(0x6E, 0xA8, 0xFE)


def set_slide_background(slide, color: RGBColor) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_centered_textbox(slide, left, top, width, height, lines, font_size, color, bold=False):
    box = slide.shapes.add_textbox(left, top, width, height)
    tf = box.text_frame
    tf.word_wrap = True

    # Vertical center
    try:
        tf._txBody.bodyPr.set("anchor", "ctr")
    except Exception:
        pass

    first = True
    for line in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = PP_ALIGN.CENTER
        run = p.add_run()
        run.text = line
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = "Arial"
        p.space_before = Pt(8)
        p.space_after = Pt(8)
    return box


def add_title_slide(prs, title, subtitle=""):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    set_slide_background(slide, BG_COLOR)

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        Inches(5.5),
        Inches(2.6),
        Inches(2.3),
        Inches(0.08),
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT_COLOR
    bar.line.fill.background()

    add_centered_textbox(
        slide,
        Inches(0.8),
        Inches(2.8),
        Inches(11.7),
        Inches(1.5),
        [title],
        font_size=36,
        color=TITLE_COLOR,
        bold=True,
    )
    if subtitle:
        add_centered_textbox(
            slide,
            Inches(0.8),
            Inches(4.3),
            Inches(11.7),
            Inches(0.8),
            [subtitle],
            font_size=22,
            color=SUBTITLE_COLOR,
        )


def add_lyric_slide(prs, lines, font_size=36):
    """One unique verse per slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide, BG_COLOR)

    n = len(lines)
    longest = max(len(line) for line in lines)

    if n >= 5 or longest > 55:
        font_size = min(font_size, 28)
    elif n == 4 or longest > 45:
        font_size = min(font_size, 32)
    elif n == 1 and longest <= 20:
        font_size = max(font_size, 48)

    add_centered_textbox(
        slide,
        Inches(0.7),
        Inches(0.6),
        Inches(11.9),
        Inches(6.3),
        lines,
        font_size=font_size,
        color=LYRIC_COLOR,
    )


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    # ---------- Song 1 ----------
    add_title_slide(prs, "En mi angustia / Tu amor rompe cadenas", "Canción 1")

    # Unique verses only — repeated sections are not duplicated as slides
    song1_verses = [
        [
            "En mi angustia yo clamé a ti",
            "No te veo pero te puedo sentir",
            "Tú estás aquí",
        ],
        [
            "Te puedo sentir",
        ],
        [
            "Y si Pablo y Silas te adoraron",
            "Y las cadenas les fueron quitadas",
            "Así quiero adorarte",
        ],
        [
            "Tu amor rompe cadenas",
            "No tiene fronteras",
            "Tu luz rompe condenas",
            "No tiene barreras",
        ],
        [
            "Dios, Dios, Dios",
        ],
        [
            "El velo que impedía",
            "Tu presencia en mi vida",
            "Se rompió",
            "Se rompió",
        ],
        [
            "Llegó Jesús el que pelea mis batallas",
            "Llegó Jesús el que mueve las montañas",
            "Llegó mi amado",
            "Llegó mi amado",
            "Llegó mi amado",
        ],
    ]

    for verse in song1_verses:
        add_lyric_slide(prs, verse)

    # ---------- Song 2 ----------
    add_title_slide(prs, "Algo está pasando / Tu gloria", "Canción 2")

    song2_verses = [
        [
            "Algo está pasando, los cielos se están abriendo",
            "Ángeles están cantando y los demonios están huyendo",
            "No hay enfermedad, no hay cautividad",
            "Donde está el espíritu de Dios, ahí hay libertad",
        ],
        [
            "Oh-oh-oh-oh-oh",
        ],
        [
            "Tú gloria está en este lugar",
            "Se mueve y me envuelve más",
        ],
    ]

    for verse in song2_verses:
        add_lyric_slide(prs, verse)

    out = "Letras_Iglesia_Proyector.pptx"
    prs.save(out)
    print(f"Saved: {out}")
    print(f"Total slides: {len(prs.slides)}")


if __name__ == "__main__":
    main()
