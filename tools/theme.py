# -*- coding: utf-8 -*-
"""Design-system helpers for the original, unofficial probation-review deck."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree

SLIDE_W = 13.333
SLIDE_H = 7.5
M = 0.72
R = 12.613
CW = R - M

# ---- Palette: crimson + deep navy. This is an original visual direction loosely
# inspired by the colour mood of public corporate IR decks. It is NOT an official
# Hikvision brand palette, and this project is not affiliated with Hikvision. ----
INK = "0A1830"
INK_CARD = "112744"
INK_CARD_2 = "142D4F"
INK_LINE = "274461"
RED = "B40015"
RED_DARK = "9A0010"
RED_BRIGHT = "FF5664"
RED_PALE = "FFF0F2"
RED_WASH = "FCE7EA"
WHITE = "FFFFFF"
PAPER = "F4F7FB"
SOFT_BLUE = "E9F0F8"
LINE = "DCE4EF"
TEXT = "14223A"
MUTED = "5E7088"
MUTED_2 = "8393A8"
ON_DARK = "C8D6E8"
ON_DARK_MUTED = "90A8C4"
BLUE = "2F5497"
NAVY = "17365E"

FONT_CN = "微软雅黑"
FONT_NUM = "Bahnschrift"


def rgb(h):
    return RGBColor.from_string(h)


def _set_fill_alpha(shape, transparency):
    if not transparency:
        return
    solid = shape.fill._xPr.find(qn("a:solidFill"))
    srgb = solid.find(qn("a:srgbClr"))
    alpha = etree.SubElement(srgb, qn("a:alpha"))
    alpha.set("val", str(int((100 - transparency) * 1000)))


def _set_line_alpha(shape, transparency):
    if not transparency:
        return
    ln = shape.line._get_or_add_ln()
    solid = ln.find(qn("a:solidFill"))
    if solid is None:
        return
    srgb = solid.find(qn("a:srgbClr"))
    if srgb is None:
        return
    alpha = etree.SubElement(srgb, qn("a:alpha"))
    alpha.set("val", str(int((100 - transparency) * 1000)))


def rect(slide, x, y, w, h, fill=None, line=None, lw=0.75,
         rounded=False, radius=0.08, alpha=0, line_alpha=0, rot=None,
         kind=None):
    if kind is None:
        kind = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    shp = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if rounded and kind == MSO_SHAPE.ROUNDED_RECTANGLE:
        try:
            shp.adjustments[0] = radius
        except Exception:
            pass
    if fill is None:
        shp.fill.background()
    else:
        shp.fill.solid()
        shp.fill.fore_color.rgb = rgb(fill)
        _set_fill_alpha(shp, alpha)
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(lw)
        _set_line_alpha(shp, line_alpha)
    try:
        shp.shadow.inherit = False
    except Exception:
        pass
    if rot is not None:
        shp.rotation = rot
    return shp


def oval(slide, x, y, w, h, fill=None, line=None, lw=1.0, alpha=0, line_alpha=0):
    return rect(slide, x, y, w, h, fill=fill, line=line, lw=lw, alpha=alpha,
                line_alpha=line_alpha, kind=MSO_SHAPE.OVAL)


def line(slide, x1, y1, x2, y2, color, lw=1.0, alpha=0):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                      Inches(x2), Inches(y2))
    conn.line.color.rgb = rgb(color)
    conn.line.width = Pt(lw)
    _set_line_alpha(conn, alpha)
    return conn


def polygon(slide, pts, fill, alpha=0, line=None, lw=0.75):
    """pts are (x, y) values in inches."""
    fb = slide.shapes.build_freeform(pts[0][0], pts[0][1], scale=914400)
    fb.add_line_segments(pts[1:], close=True)
    shp = fb.convert_to_shape()
    shp.fill.solid()
    shp.fill.fore_color.rgb = rgb(fill)
    _set_fill_alpha(shp, alpha)
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(lw)
    try:
        shp.shadow.inherit = False
    except Exception:
        pass
    return shp


def _style_run(run, text, size, color, bold, font_cn, font_en, italic, spc):
    run.text = text
    f = run.font
    f.size = Pt(size)
    f.bold = bool(bold)
    f.italic = bool(italic)
    f.color.rgb = rgb(color)
    f.name = font_en or font_cn
    rPr = run._r.get_or_add_rPr()
    # East-Asian + complex-script typefaces; latin is already set by f.name.
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", font_cn)
    if spc:
        rPr.set("spc", str(int(spc * 100)))


def rich(slide, x, y, w, h, paras, size=16, color=TEXT, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, line_spacing=1.18, space_after=0, font_cn=FONT_CN,
         font_en=None, italic=False, spc=0, margins=(0, 0, 0, 0), wrap=True):
    """paras: list of paragraphs; each paragraph is a str, a run tuple, or a list of run tuples.
    A run tuple is (text, overrides_dict). Each paragraph may also be a dict:
      {"runs": [...], "align": ..., "space_after": ..., "space_before": ..., "line_spacing": ...}
    """
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.clear()
    tf.word_wrap = wrap
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(margins[0])
    tf.margin_right = Inches(margins[1])
    tf.margin_top = Inches(margins[2])
    tf.margin_bottom = Inches(margins[3])
    first = True
    for para in paras:
        p_opts = {}
        if isinstance(para, dict):
            p_opts = para
            para = para.get("runs", [])
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = p_opts.get("align", align)
        p.line_spacing = p_opts.get("line_spacing", line_spacing)
        p.space_after = Pt(p_opts.get("space_after", space_after))
        p.space_before = Pt(p_opts.get("space_before", 0))
        if isinstance(para, str):
            para = [(para, {})]
        elif isinstance(para, tuple):
            para = [para]
        for text, ov in para:
            r = p.add_run()
            _style_run(r, text, ov.get("size", size), ov.get("color", color),
                       ov.get("bold", bold), ov.get("font_cn", font_cn),
                       ov.get("font_en", font_en), ov.get("italic", italic),
                       ov.get("spc", spc))
    return tb


def text(slide, x, y, w, h, s, size=16, color=TEXT, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, line_spacing=1.18, space_after=0, font_cn=FONT_CN,
         font_en=None, italic=False, spc=0, margins=(0, 0, 0, 0)):
    paras = [ln for ln in s.split("\n")]
    return rich(slide, x, y, w, h, paras, size=size, color=color, bold=bold, align=align,
                anchor=anchor, line_spacing=line_spacing, space_after=space_after,
                font_cn=font_cn, font_en=font_en, italic=italic, spc=spc, margins=margins)


def bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(color)


def new_deck():
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    return prs


def blank(prs, color=WHITE):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s, color)
    return s


def header(slide, section, title, subtitle=None, dark=False, title_size=30):
    accent = RED_BRIGHT if dark else RED
    c_title = WHITE if dark else TEXT
    c_sub = ON_DARK if dark else MUTED
    rect(slide, M, 0.535, 0.11, 0.11, fill=accent)
    text(slide, M + 0.21, 0.445, 9.5, 0.28, section, size=11, color=accent, bold=True, spc=0.8,
         font_en=FONT_NUM)
    text(slide, M - 0.015, 0.885, 11.4, 0.62, title, size=title_size, color=c_title, bold=True,
         line_spacing=1.05)
    if subtitle:
        text(slide, M, 1.535, 11.55, 0.34, subtitle, size=12.3, color=c_sub, line_spacing=1.1)


def footer(slide, page, total=15, dark=False, line_start=M, left_note=None):
    c_line = INK_LINE if dark else LINE
    c_text = ON_DARK_MUTED if dark else MUTED_2
    line(slide, line_start, 6.975, R, 6.975, c_line, 0.75)
    note = left_note or "PROBATION REVIEW  ·  原创非官方模板  ·  示例内容请替换"
    text(slide, line_start, 7.045, 9.0, 0.22, note, size=8.3, color=c_text, spc=0.35, font_en=FONT_NUM)
    if page is not None:
        rich(slide, R - 1.2, 7.035, 1.2, 0.24,
             [[(f"{page:02d}", {"size": 9.5, "bold": True, "color": RED_BRIGHT if dark else RED, "font_en": FONT_NUM}),
               (f" / {total:02d}", {"size": 8.5, "color": c_text, "font_en": FONT_NUM})]],
             align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.TOP)


def set_notes(slide, s):
    slide.notes_slide.notes_text_frame.text = s


def rings(slide, cx, cy, radii, colors, widths, transparency=0, fill_center=None):
    for r, col, w in zip(radii, colors, widths):
        oval(slide, cx - r, cy - r, 2 * r, 2 * r, fill=None, line=col, lw=w, line_alpha=transparency)
