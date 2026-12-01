#!/usr/bin/env python3
"""WinnerProxy brand asset generator (LOGO-SPEC-20261202).

Run from anywhere: python3 build_winnerproxy.py
Outputs into <repo>/brand next to this tools/ directory.
"""
import json, os, re, subprocess, sys
from pathlib import Path
import cairosvg

ROOT = Path(os.environ.get("WP_REPO_ROOT", str(Path(__file__).resolve().parents[2])))  # repo root
BRAND = ROOT / "brand"
PRODUCT = "winnerproxy"
NAME = "Armorial Winner Proxy"
DATE = "2026-12-02"

PRIMARY = "#B35C00"
INK = "#151A20"
PAPER = "#F5F7F9"
BLACK = "#000000"

# ---------- geometry ----------
# Symbol ink box: x 140..860 (W=720), y 236..764 (H=528)
SYM_W, SYM_H = 720, 528
C = 264
G = 120
GS = 100
WORD_W = 2078
H_TOTAL = 540
W_TOTAL = 2920
STACK_W = 2080
STACK_H = 900

GLYPHS = {
    "W": (200, [(24, 0), (62, 240), (100, 24), (138, 240), (176, 0)]),
    "I": (48, [(24, 0), (24, 264)]),
    "N": (160, [(24, 264), (24, 24), (136, 240), (136, 0)]),
    "E": (140, [(140, 24), (24, 24), (24, 240), (140, 240)]),
    "R": (160, [(24, 264), (24, 24), (136, 24), (136, 140), (24, 140)]),
    "P": (150, [(24, 264), (24, 24), (126, 24), (126, 140), (24, 140)]),
    "O": (170, None),
    "X": (160, None),
    "Y": (170, None),
}
ORDER = "WINNERPROXY"


def wordmark_parts(color, dx=0, dy=0):
    strokes, fills = [], []
    x = 0
    for ch in ORDER:
        w, pts = GLYPHS[ch]
        if ch == "O":
            strokes.append(
                f'<ellipse cx="{x+85+dx}" cy="{132+dy}" rx="61" ry="108" '
                f'fill="none" stroke="{color}" stroke-width="48"/>'
            )
        elif ch == "X":
            strokes.append(
                f'<path d="M{x+24+dx},{dy} L{x+136+dx},{264+dy} '
                f'M{x+136+dx},{dy} L{x+24+dx},{264+dy}" fill="none" stroke="{color}" '
                f'stroke-width="48" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="3"/>'
            )
        elif ch == "Y":
            strokes.append(
                f'<path d="M{x+24+dx},{dy} L{x+85+dx},{132+dy} L{x+146+dx},{dy} '
                f'M{x+85+dx},{132+dy} L{x+85+dx},{264+dy}" fill="none" stroke="{color}" '
                f'stroke-width="48" stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="3"/>'
            )
        else:
            d = "M" + " L".join(f"{x+px+dx},{py+dy}" for px, py in pts)
            strokes.append(
                f'<path d="{d}" fill="none" stroke="{color}" stroke-width="48" '
                f'stroke-linecap="butt" stroke-linejoin="miter" stroke-miterlimit="3"/>'
            )
        if ch == "E":
            strokes.append(
                f'<path d="M{x+24+dx},{132+dy} L{x+120+dx},{132+dy}" fill="none" '
                f'stroke="{color}" stroke-width="48" stroke-linecap="butt"/>'
            )
        if ch == "R":
            strokes.append(
                f'<path d="M{x+102+dx},{146+dy} L{x+136+dx},{264+dy}" fill="none" '
                f'stroke="{color}" stroke-width="48" stroke-linecap="butt"/>'
            )
        if ch == "N":
            fills.append(
                f'<path d="M{x+dx},{dy} h48 v48 h-48 z '
                f'M{x+112+dx},{216+dy} h48 v48 h-48 z" fill="{color}" stroke="none"/>'
            )
        if ch == "W":
            fills.append(
                f'<path d="M{x+76+dx},{dy} h48 v48 h-48 z '
                f'M{x+38+dx},{216+dy} h48 v48 h-48 z '
                f'M{x+114+dx},{216+dy} h48 v48 h-48 z" fill="{color}" stroke="none"/>'
            )
        x += w + 40
    return strokes, fills


def wordmark_body(color, dx=0, dy=0):
    strokes, fills = wordmark_parts(color, dx, dy)
    return '<g fill="none">' + "".join(strokes) + '</g><g>' + "".join(fills) + '</g>'


def symbol_parts(primary, other, dx=0, dy=0, sw=48):
    main = f"M{140+dx},{740+dy} H{320+dx} L{560+dx},{500+dy} H{860+dx}"
    upper = f"M{164+dx},{260+dy} H{320+dx} L{560+dx},{500+dy}"
    return (
        f'<path d="{main}" fill="none" stroke="{primary}" stroke-width="{sw}" '
        f'stroke-linecap="butt" stroke-linejoin="round"/>'
        f'<path d="{upper}" fill="none" stroke="{other}" stroke-width="{sw}" '
        f'stroke-linecap="round" stroke-linejoin="round"/>'
    )


def svg_doc(w, h, body, title, desc=None):
    desc_el = f"<desc>{desc}</desc>" if desc else ""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w}" height="{h}" role="img" aria-label="{NAME}">'
        f"<title>{title}</title>{desc_el}{body}</svg>"
    )


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(data, encoding="utf-8")


def build_svg_assets():
    # masters
    write(
        BRAND / "master" / f"{PRODUCT}-symbol-master.svg",
        svg_doc(1000, 1000, symbol_parts(PRIMARY, PRIMARY), f"{NAME} symbol (master)"),
    )
    h_body = symbol_parts(PRIMARY, PRIMARY, dx=-139, dy=-230) + wordmark_body(INK, dx=841, dy=138)
    write(
        BRAND / "master" / f"{PRODUCT}-horizontal-master.svg",
        svg_doc(W_TOTAL, H_TOTAL, h_body, f"{NAME} horizontal lockup (master)"),
    )
    s_body = symbol_parts(PRIMARY, PRIMARY, dx=540, dy=-232) + wordmark_body(INK, dx=1, dy=632)
    write(
        BRAND / "master" / f"{PRODUCT}-stacked-master.svg",
        svg_doc(STACK_W, STACK_H, s_body, f"{NAME} stacked lockup (master)"),
    )
    # variants
    variants = {
        "primary-color": (PRIMARY, INK),
        "mono-black": (BLACK, BLACK),
        "reverse-white": (PAPER, PAPER),
    }
    for name, (sym_c, word_c) in variants.items():
        # symbol: 1000 canvas
        write(
            BRAND / "svg" / f"{PRODUCT}-symbol-{name}.svg",
            svg_doc(1000, 1000, symbol_parts(sym_c, sym_c), f"{NAME} symbol ({name})"),
        )
        # horizontal
        body = symbol_parts(sym_c, sym_c, dx=-139, dy=-230) + wordmark_body(word_c, dx=841, dy=138)
        write(
            BRAND / "svg" / f"{PRODUCT}-horizontal-{name}.svg",
            svg_doc(W_TOTAL, H_TOTAL, body, f"{NAME} horizontal lockup ({name})"),
        )
        # stacked
        body = symbol_parts(sym_c, sym_c, dx=540, dy=-232) + wordmark_body(word_c, dx=1, dy=632)
        write(
            BRAND / "svg" / f"{PRODUCT}-stacked-{name}.svg",
            svg_doc(STACK_W, STACK_H, body, f"{NAME} stacked lockup ({name})"),
        )


# ---------- pixel-adapted symbol ----------
PIXEL = {
    16: dict(left=2, turn=6, merge=9, end=14, top=4, bot=12, sw=2),
    24: dict(left=3, turn=9, merge=14, end=21, top=6, bot=18, sw=2),
    32: dict(left=4, turn=12, merge=19, end=28, top=8, bot=24, sw=2),
}


def pixel_symbol_svg(size, color):
    p = PIXEL[size]
    main = f"M{p['left']},{p['bot']} H{p['turn']} L{p['merge']},{(p['top']+p['bot'])//2} H{p['end']}"
    upper = f"M{p['left']},{p['top']} H{p['turn']} L{p['merge']},{(p['top']+p['bot'])//2}"
    body = (
        f'<g shape-rendering="crispEdges">'
        f'<path d="{main}" fill="none" stroke="{color}" stroke-width="{p["sw"]}" '
        f'stroke-linecap="butt" stroke-linejoin="miter"/>'
        f'<path d="{upper}" fill="none" stroke="{color}" stroke-width="{p["sw"]}" '
        f'stroke-linecap="butt" stroke-linejoin="miter"/></g>'
    )
    return svg_doc(size, size, body, f"{NAME} symbol {size}px")


def png(svg_text, path, w, h=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    cairosvg.svg2png(bytestring=svg_text.encode(), write_to=str(path), output_width=w, output_height=h or w)


def build_png_assets():
    # symbol sizes/variants
    for name, color in (("primary-color", PRIMARY), ("mono-black", BLACK), ("reverse-white", PAPER)):
        for size in (16, 24, 32, 48, 64, 128, 256, 512, 1024):
            if size in PIXEL:
                s = pixel_symbol_svg(size, color)
            else:
                s = svg_doc(1000, 1000, symbol_parts(color, color), f"{NAME} symbol")
            png(s, BRAND / "png" / f"{PRODUCT}-symbol-{name}-{size}.png", size)
    # horizontal sizes
    for name, (sym_c, word_c) in (
        ("primary-color", (PRIMARY, INK)),
        ("mono-black", (BLACK, BLACK)),
        ("reverse-white", (PAPER, PAPER)),
    ):
        body = symbol_parts(sym_c, sym_c, dx=-139, dy=-230) + wordmark_body(word_c, dx=841, dy=138)
        s = svg_doc(W_TOTAL, H_TOTAL, body, f"{NAME} horizontal")
        for size in (96, 160, 320, 640, 1280):
            png(s, BRAND / "png" / f"{PRODUCT}-horizontal-{name}-{size}.png", size, round(size * H_TOTAL / W_TOTAL))
    # stacked sizes
    for name, (sym_c, word_c) in (
        ("primary-color", (PRIMARY, INK)),
        ("mono-black", (BLACK, BLACK)),
        ("reverse-white", (PAPER, PAPER)),
    ):
        body = symbol_parts(sym_c, sym_c, dx=540, dy=-232) + wordmark_body(word_c, dx=1, dy=632)
        s = svg_doc(STACK_W, STACK_H, body, f"{NAME} stacked")
        for size in (64, 96, 192, 384, 768):
            png(s, BRAND / "png" / f"{PRODUCT}-stacked-{name}-{size}.png", size, round(size * STACK_H / STACK_W))


# ---------- favicon / maskable ----------
def icon_svg(size, bg=None, fg=PRIMARY, frac=None, maskable=False):
    frac = frac or (0.56 if maskable else 0.68)
    # symbol ink box is 720x528; frac is the fraction of canvas width it spans
    scale = size * frac / 720.0
    sx = (size - 720 * scale) / 2
    sy = (size - 528 * scale) / 2
    body = ""
    if bg:
        body += f'<rect width="{size}" height="{size}" fill="{bg}"/>'
    body += (
        f'<g transform="translate({sx:.2f},{sy:.2f}) scale({scale:.5f}) '
        f'translate(-140,-236)">{symbol_parts(fg, fg)}</g>'
    )
    return svg_doc(size, size, body, f"{NAME} icon {size}px")


def build_icons():
    # favicon PNG sources (16/24/32 pixel, 48 master), transparent
    for size in (16, 32, 48):
        s = pixel_symbol_svg(size, PRIMARY) if size in PIXEL else svg_doc(1000, 1000, symbol_parts(PRIMARY, PRIMARY), f"{NAME} symbol")
        png(s, BRAND / "favicon" / f"._fav-{size}.png", size)
    subprocess.run(
        ["magick", str(BRAND / "favicon" / "._fav-16.png"), str(BRAND / "favicon" / "._fav-32.png"),
         str(BRAND / "favicon" / "._fav-48.png"), str(BRAND / "favicon" / "favicon.ico")],
        check=True,
    )
    for f in (BRAND / "favicon").glob("._fav-*.png"):
        f.unlink()
    png(icon_svg(180, bg=PRIMARY, fg=PAPER, frac=0.68), BRAND / "favicon" / f"{PRODUCT}-appicon-180.png", 180)
    png(icon_svg(192, bg=PRIMARY, fg=PAPER, frac=0.58, maskable=True), BRAND / "favicon" / f"{PRODUCT}-maskable-192.png", 192)
    png(icon_svg(512, bg=PRIMARY, fg=PAPER, frac=0.58, maskable=True), BRAND / "favicon" / f"{PRODUCT}-maskable-512.png", 512)


# ---------- print ----------
def build_print():
    # horizontal primary + mono
    for name, (sym_c, word_c) in (("primary-color", (PRIMARY, INK)), ("mono-black", (BLACK, BLACK))):
        body = symbol_parts(sym_c, sym_c, dx=-139, dy=-230) + wordmark_body(word_c, dx=841, dy=138)
        s = svg_doc(W_TOTAL, H_TOTAL, body, f"{NAME} horizontal {name}")
        pdf = BRAND / "print" / f"{PRODUCT}-horizontal-{name}.pdf"
        pdf.parent.mkdir(parents=True, exist_ok=True)
        cairosvg.svg2pdf(bytestring=s.encode(), write_to=str(pdf))
        cmyk = pdf.with_suffix(".cmyk.pdf")
        conv = (["-sColorConversionStrategy=Gray"]
                if name == "mono-black" else
                ["-sColorConversionStrategy=CMYK"])
        subprocess.run(
            ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=pdfwrite", *conv,
             f"-sOutputFile={cmyk}", str(pdf)],
            check=True,
        )
        cmyk.replace(pdf)
        subprocess.run(
            ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=eps2write",
             f"-sOutputFile={BRAND/'print'/f'{PRODUCT}-horizontal-{name}.eps'}", str(pdf)],
            check=True,
        )
    # symbol print
    for name, c in (("primary-color", PRIMARY), ("mono-black", BLACK)):
        s = svg_doc(1000, 1000, symbol_parts(c, c), f"{NAME} symbol {name}")
        pdf = BRAND / "print" / f"{PRODUCT}-symbol-{name}.pdf"
        cairosvg.svg2pdf(bytestring=s.encode(), write_to=str(pdf))
        cmyk = pdf.with_suffix(".cmyk.pdf")
        conv = (["-sColorConversionStrategy=Gray"]
                if name == "mono-black" else
                ["-sColorConversionStrategy=CMYK"])
        subprocess.run(
            ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=pdfwrite", *conv,
             f"-sOutputFile={cmyk}", str(pdf)],
            check=True,
        )
        cmyk.replace(pdf)
        subprocess.run(
            ["gs", "-q", "-dNOPAUSE", "-dBATCH", "-sDEVICE=eps2write",
             f"-sOutputFile={BRAND/'print'/f'{PRODUCT}-symbol-{name}.eps'}", str(pdf)],
            check=True,
        )


if __name__ == "__main__":
    BRAND.mkdir(parents=True, exist_ok=True)
    build_svg_assets()
    build_png_assets()
    build_icons()
    build_print()
    print("generated", sum(1 for _ in BRAND.rglob("*") if _.is_file()), "files")
