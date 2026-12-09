#!/usr/bin/env python3
"""Faithful vector PDF/PNG renderer directly from a `python-pptx` `.pptx` slide.

Reads EMU coordinates, shape types, rounded corner radii, fills, borders,
OpenXML dash styles, triangle arrowheads, groups, and text runs directly from
the first slide of a `.pptx` file, emitting a 1:1 vector `.pdf` (Type 42 fonts)
and high-DPI `.png` preview.
"""

from __future__ import annotations

import argparse
from math import cos, radians, sin
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager as fm
import matplotlib.patches as mpatches
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.path import Path as MplPath
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE
from pptx.enum.text import PP_ALIGN

EMU_PER_INCH = 914400.0
NS_A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def _resolve_diagram_font() -> str:
    for root in (
        Path.home() / ".local/share/fonts",
        Path("/usr/share/fonts"),
        Path("/usr/local/share/fonts"),
    ):
        if not root.is_dir():
            continue
        for ttf in sorted(root.rglob("arial*.ttf")) + sorted(root.rglob("Arial*.ttf")):
            try:
                fm.fontManager.addfont(str(ttf))
            except Exception:
                continue
    if any("arial" in f.name.lower() for f in fm.fontManager.ttflist):
        return "Arial"
    return "DejaVu Sans"


DEFAULT_FONT = _resolve_diagram_font()
plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42})


def rgb_hex(color_obj) -> str | None:
    if color_obj is None or color_obj.type is None:
        return None
    try:
        return f"#{color_obj.rgb}"
    except Exception:
        return None


def get_fill_color(shape) -> str | None:
    try:
        if shape.fill.type is None:
            return None
        return rgb_hex(shape.fill.fore_color)
    except Exception:
        return None


def get_line_style(shape):
    ln = shape._element.find(f".//{NS_A}ln")
    if ln is None or ln.find(f"{NS_A}noFill") is not None:
        return None, 0.0, "solid", False, False
    color = None
    solid = ln.find(f"{NS_A}solidFill")
    if solid is not None:
        srgb = solid.find(f"{NS_A}srgbClr")
        if srgb is not None:
            color = f"#{srgb.get('val')}"
    w_emu = ln.get("w")
    lw_pt = (int(w_emu) / 12700.0) if w_emu else 1.0
    dash = "solid"
    prst = ln.find(f"{NS_A}prstDash")
    if prst is not None and prst.get("val") != "solid":
        dash = (0, (4.2, 2.8))
    tail = ln.find(f"{NS_A}tailEnd") is not None
    head = ln.find(f"{NS_A}headEnd") is not None
    return color, lw_pt, dash, head, tail


def add_shape_patch(ax, patch, shape) -> None:
    shadow = shape._element.find(f".//{NS_A}effectLst/{NS_A}outerShdw")
    if shadow is not None and int(shadow.get("blurRad", 0)) == 0:
        color = shadow.find(f"{NS_A}srgbClr")
        if color is not None:
            distance = int(shadow.get("dist", 0)) / 12700
            angle = radians(int(shadow.get("dir", 0)) / 60000)
            opacity = color.find(f"{NS_A}alpha")
            patch.set_path_effects([
                pe.SimplePatchShadow(
                    offset=(distance * cos(angle), -distance * sin(angle)),
                    shadow_rgbFace=f"#{color.get('val')}",
                    alpha=int(opacity.get("val")) / 100000 if opacity is not None else 1,
                ),
                pe.Normal(),
            ])
    ax.add_patch(patch)


def draw_freeform(ax, shape, x: float, y: float, w: float, h: float, zorder: float) -> None:
    fc = get_fill_color(shape)
    lc, lw, dash, _, _ = get_line_style(shape)
    for path in shape._element.findall(f".//{NS_A}pathLst/{NS_A}path"):
        path_w, path_h = int(path.get("w", 0)), int(path.get("h", 0))
        if not path_w or not path_h:
            continue
        sx, sy = w / path_w, h / path_h
        vertices, codes = [], []
        for command in path:
            if command.tag == f"{NS_A}close":
                vertices.append((0, 0))
                codes.append(MplPath.CLOSEPOLY)
            elif command.tag in (f"{NS_A}moveTo", f"{NS_A}lnTo"):
                point = command.find(f"{NS_A}pt")
                vertices.append((x + int(point.get("x")) * sx, y + int(point.get("y")) * sy))
                codes.append(MplPath.MOVETO if command.tag == f"{NS_A}moveTo" else MplPath.LINETO)
            else:
                break
        else:
            if vertices:
                patch = mpatches.PathPatch(
                    MplPath(vertices, codes),
                    facecolor=fc or "none",
                    edgecolor=lc or "none",
                    linewidth=lw if lc else 0,
                    linestyle=dash,
                    zorder=zorder,
                )
                add_shape_patch(ax, patch, shape)


def draw_text_frame(ax, x: float, y: float, w: float, h: float, tf) -> None:
    paras = []
    for p in tf.paragraphs:
        runs = []
        for r in p.runs:
            txt = r.text
            if not txt:
                continue
            pt = r.font.size.pt if r.font.size else 10.0
            bold = bool(r.font.bold)
            italic = bool(r.font.italic)
            col = rgb_hex(r.font.color) or "#0F172A"
            runs.append((txt, pt, bold, italic, col))
        if runs:
            align = p.alignment or PP_ALIGN.LEFT
            ls = p.line_spacing if isinstance(p.line_spacing, (int, float)) else 1.12
            paras.append((runs, align, ls))
    if not paras:
        return

    line_heights = [(max(r[1] for r in runs) / 72.0) * ls * 1.18 for runs, _, ls in paras]
    cur_y = y + (h - sum(line_heights)) / 2.0

    for (runs, align, _), lh in zip(paras, line_heights):
        cy = cur_y + lh / 2.0
        if len(runs) == 1:
            txt, pt, bold, italic, col = runs[0]
            if align == PP_ALIGN.CENTER:
                tx, ha = x + w / 2.0, "center"
            elif align == PP_ALIGN.RIGHT:
                tx, ha = x + w - 0.03, "right"
            else:
                tx, ha = x + 0.02, "left"
            ax.text(
                tx, cy, txt,
                fontfamily=DEFAULT_FONT, fontsize=pt,
                fontweight="bold" if bold else "normal",
                fontstyle="italic" if italic else "normal",
                color=col, ha=ha, va="center", zorder=10,
            )
        else:
            tx = x + 0.02
            fig = ax.figure
            fig.canvas.draw()
            renderer = fig.canvas.get_renderer()
            inv = ax.transData.inverted()
            for txt, pt, bold, italic, col in runs:
                t_obj = ax.text(
                    tx, cy, txt,
                    fontfamily=DEFAULT_FONT, fontsize=pt,
                    fontweight="bold" if bold else "normal",
                    fontstyle="italic" if italic else "normal",
                    color=col, ha="left", va="center", zorder=10,
                )
                bb = t_obj.get_window_extent(renderer=renderer)
                p0 = inv.transform((bb.x0, bb.y0))
                p1 = inv.transform((bb.x1, bb.y1))
                tx += (p1[0] - p0[0]) + (0.04 if txt.endswith(" ") else 0.0)
        cur_y += lh


def iter_group_shapes(shapes, tx=0, ty=0, sx=1, sy=1):
    for shape in shapes:
        if shape.shape_type != MSO_SHAPE_TYPE.GROUP:
            yield shape, tx, ty, sx, sy
            continue
        xf = shape._element.grpSpPr.xfrm
        if xf is None or not xf.chExt.cx or not xf.chExt.cy:
            continue
        scale_x, scale_y = xf.ext.cx / xf.chExt.cx, xf.ext.cy / xf.chExt.cy
        yield from iter_group_shapes(
            shape.shapes,
            tx + sx * (xf.off.x - xf.chOff.x * scale_x),
            ty + sy * (xf.off.y - xf.chOff.y * scale_y),
            sx * scale_x,
            sy * scale_y,
        )


def render_pptx(
    pptx_path: Path,
    pdf_path: Path,
    png_path: Path,
    *,
    pad_inches: float = 0.02,
    arrowhead_scale: float = 11.5,
    dpi: int = 300,
) -> None:
    prs = Presentation(str(pptx_path))
    width_in = prs.slide_width / EMU_PER_INCH
    height_in = prs.slide_height / EMU_PER_INCH
    slide = prs.slides[0]

    fig = plt.figure(figsize=(width_in, height_in))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, width_in)
    ax.set_ylim(height_in, 0)
    ax.axis("off")
    fig.patch.set_facecolor("white")
    ax.set_facecolor("white")

    for z_idx, (shape, tx, ty, sx, sy) in enumerate(iter_group_shapes(slide.shapes)):
        x = (tx + sx * shape.left) / EMU_PER_INCH
        y = (ty + sy * shape.top) / EMU_PER_INCH
        w = sx * shape.width / EMU_PER_INCH
        h = sy * shape.height / EMU_PER_INCH

        if shape.shape_type == MSO_SHAPE_TYPE.LINE:
            bx = (tx + sx * shape.begin_x) / EMU_PER_INCH
            by = (ty + sy * shape.begin_y) / EMU_PER_INCH
            ex = (tx + sx * shape.end_x) / EMU_PER_INCH
            ey = (ty + sy * shape.end_y) / EMU_PER_INCH
            lc, lw, dash, head, tail = get_line_style(shape)
            if lc is None:
                continue
            if head or tail:
                arrowstyle = "<|-|>" if (head and tail) else ("-|>" if tail else "<|-")
                ax.add_patch(
                    mpatches.FancyArrowPatch(
                        (bx, by), (ex, ey),
                        arrowstyle=arrowstyle,
                        mutation_scale=arrowhead_scale,
                        color=lc, linewidth=lw, linestyle=dash,
                        shrinkA=0, shrinkB=0,
                        zorder=5 + z_idx * 0.01,
                    )
                )
            else:
                ax.plot(
                    [bx, ex], [by, ey],
                    color=lc, linewidth=lw, linestyle=dash,
                    solid_capstyle="butt", zorder=2 + z_idx * 0.01,
                )
            continue

        if shape.shape_type == MSO_SHAPE_TYPE.FREEFORM:
            draw_freeform(ax, shape, x, y, w, h, 3 + z_idx * 0.01)
            if shape.has_text_frame:
                draw_text_frame(ax, x, y, w, h, shape.text_frame)
            continue

        if shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE:
            fc = get_fill_color(shape)
            lc, lw, dash, _, _ = get_line_style(shape)
            if shape.auto_shape_type == MSO_SHAPE.OVAL:
                patch = mpatches.Ellipse(
                    (x + w / 2.0, y + h / 2.0), w, h,
                    facecolor=fc or "none", edgecolor=lc or "none",
                    linewidth=lw if lc else 0.0, linestyle=dash,
                    zorder=3 + z_idx * 0.01,
                )
            elif shape.auto_shape_type == MSO_SHAPE.ROUNDED_RECTANGLE:
                adj = shape.adjustments[0] if len(shape.adjustments) > 0 else 0.15
                rad = min(w, h) * adj
                patch = mpatches.FancyBboxPatch(
                    (x + rad, y + rad), max(w - 2 * rad, 1e-4), max(h - 2 * rad, 1e-4),
                    boxstyle=f"round,pad={rad},rounding_size={rad}",
                    facecolor=fc or "none", edgecolor=lc or "none",
                    linewidth=lw if lc else 0.0, linestyle=dash,
                    zorder=3 + z_idx * 0.01,
                )
            else:
                patch = mpatches.Rectangle(
                    (x, y), w, h,
                    facecolor=fc or "none", edgecolor=lc or "none",
                    linewidth=lw if lc else 0.0, linestyle=dash,
                    zorder=3 + z_idx * 0.01,
                )
            add_shape_patch(ax, patch, shape)
            if shape.has_text_frame:
                draw_text_frame(ax, x, y, w, h, shape.text_frame)
            continue

        if shape.shape_type == MSO_SHAPE_TYPE.TEXT_BOX and shape.has_text_frame:
            draw_text_frame(ax, x, y, w, h, shape.text_frame)

    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    png_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(pdf_path, bbox_inches="tight", pad_inches=pad_inches)
    fig.savefig(png_path, dpi=dpi, bbox_inches="tight", pad_inches=pad_inches)
    plt.close(fig)
    print(f"Rendered {pptx_path} -> {pdf_path}, {png_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Render a python-pptx slide to vector PDF and PNG.")
    parser.add_argument("pptx", type=Path, help="Input .pptx file")
    parser.add_argument("--pdf", type=Path, default=None, help="Output .pdf path (default: <stem>.pdf)")
    parser.add_argument("--png", type=Path, default=None, help="Output .png path (default: <stem>.png)")
    parser.add_argument("--dpi", type=int, default=300, help="PNG preview DPI (default: 300)")
    parser.add_argument("--pad", type=float, default=0.02, help="Tight bbox padding in inches")
    args = parser.parse_args()

    pdf_out = args.pdf or args.pptx.with_suffix(".pdf")
    png_out = args.png or args.pptx.with_suffix(".png")
    render_pptx(args.pptx, pdf_out, png_out, pad_inches=args.pad, dpi=args.dpi)


if __name__ == "__main__":
    main()
