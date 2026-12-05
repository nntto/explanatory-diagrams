#!/usr/bin/env python3
"""draw.io diagram helper CLI for explanatory-diagrams.

Zero-dependency Python 3 standard-library toolkit providing:
  - check:         Validate .drawio / .drawio.svg / .drawio.png for export settings,
                   dark-mode safety, WCAG contrast, text/box collisions, edge piercings,
                   814px PR readability, and diagram-practice anti-patterns.
  - extract-xml:   Extract embedded <mxfile> XML from .drawio.svg or .drawio.png
                   instantly without launching the draw.io Electron app.
  - image-info:    Inspect PNG dimensions, file size, and pixel hex colors at (x, y).
  - crop-png:      Crop and optionally downscale PNG screenshots in pure Python
                   (works inside restricted sandboxes without sips or Pillow).
  - inject-images: Replace {{IMAGE:path/to/img.png}} placeholders in .drawio XML with
                   valid draw.io data URIs (data:image/png,<base64>) and aspect-locked sizes.
  - find-drawio:   Locate the draw.io desktop CLI executable on macOS, Linux, or Windows.
"""
from __future__ import annotations

import argparse
import base64
import html
import json
import math
import os
import re
import shutil
import struct
import sys
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path
from typing import Any

PNG_SIG = b"\x89PNG\r\n\x1a\n"

# Allowed HTML tags inside draw.io html=1 labels (unrecognized <Tag> gets stripped by browser!)
ALLOWED_HTML_TAGS = {
    "b", "strong", "i", "em", "u", "s", "strike", "del", "sub", "sup",
    "br", "hr", "div", "span", "p", "font", "code", "pre", "blockquote",
    "ul", "ol", "li", "table", "thead", "tbody", "tr", "th", "td", "a", "img",
}

# Stroke-only palette colors from references/drawio-style.md that fail 4.5:1 on white/light fills
STROKE_ONLY_PALETTE_HEX = {
    "#e86b10": ("secondary orange (3.21:1 on white)", "Use #9a3d00 for warm bold text (5.8:1) or #263238/#64717d for labels"),
    "#9aa5b1": ("light gray (2.50:1 on white)", "Use #64717d for supplementary text/symbols (5.0:1)"),
    "#8a96a3": ("gray border (3.00:1 on white)", "Use #64717d for supplementary text/symbols (5.0:1)"),
    "#d5dce5": ("frame border (1.38:1 on white)", "Use #64717d or #263238 for text"),
}


# ==============================================================================
# Style, Color & Contrast Helpers
# ==============================================================================

def parse_style(style_str: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for part in (style_str or "").split(";"):
        part = part.strip()
        if not part:
            continue
        if "=" in part:
            k, v = part.split("=", 1)
            out[k.strip()] = v.strip()
        else:
            out[part] = "1"
    return out


def normalize_hex(color: str | None) -> str | None:
    if not color:
        return None
    c = color.strip().lower()
    if c in ("none", "transparent", "default", "inherit", ""):
        return None
    m_rgb = re.match(r"rgb\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\)", c)
    if m_rgb:
        r, g, b = (min(255, int(m_rgb.group(i))) for i in (1, 2, 3))
        return f"#{r:02x}{g:02x}{b:02x}"
    if c.startswith("#"):
        h = c[1:]
        if len(h) == 3 and all(ch in "0123456789abcdef" for ch in h):
            h = "".join(ch * 2 for ch in h)
        if len(h) == 6 and all(ch in "0123456789abcdef" for ch in h):
            return f"#{h}"
    return None


def hex_to_rgb(hex_color: str | None) -> tuple[int, int, int] | None:
    h = normalize_hex(hex_color)
    if not h:
        return None
    return int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16)


def relative_luminance(rgb: tuple[int, int, int]) -> float:
    def lin(v: int) -> float:
        x = v / 255.0
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * lin(rgb[0]) + 0.7152 * lin(rgb[1]) + 0.0722 * lin(rgb[2])


def contrast_ratio(fg_hex: str | None, bg_hex: str | None) -> float | None:
    fg, bg = hex_to_rgb(fg_hex), hex_to_rgb(bg_hex)
    if not fg or not bg:
        return None
    l1, l2 = relative_luminance(fg), relative_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


# ==============================================================================
# Pure-Python PNG Utilities (IHDR, Pixel Sampling, Cropping, Downscaling)
# ==============================================================================

def _png_chunks(data: bytes) -> list[tuple[bytes, bytes]]:
    if not data.startswith(PNG_SIG):
        raise ValueError("Not a valid PNG file (bad signature)")
    pos = 8
    chunks: list[tuple[bytes, bytes]] = []
    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos : pos + 8])
        body = data[pos + 8 : pos + 8 + length]
        chunks.append((ctype, body))
        pos += 12 + length
        if ctype == b"IEND":
            break
    return chunks


def _make_png_chunk(ctype: bytes, body: bytes) -> bytes:
    crc = zlib.crc32(ctype + body) & 0xFFFFFFFF
    return struct.pack(">I4s", len(body), ctype) + body + struct.pack(">I", crc)


def png_dimensions(path: Path) -> tuple[int, int, int, int]:
    data = path.read_bytes()
    if not data.startswith(PNG_SIG):
        raise ValueError(f"{path}: not a PNG file")
    length, ctype = struct.unpack(">I4s", data[8:16])
    if ctype != b"IHDR" or length < 13:
        raise ValueError(f"{path}: missing IHDR chunk")
    w, h, bit_depth, color_type = struct.unpack(">IIBB", data[16:26])
    return w, h, bit_depth, color_type


def _decode_png_rgba(data: bytes) -> tuple[int, int, list[bytearray]]:
    """Decode an 8-bit non-interlaced PNG into rows of RGBA bytes (pure stdlib)."""
    chunks = _png_chunks(data)
    w = h = bit_depth = color_type = interlace = 0
    palette: list[tuple[int, int, int, int]] = []
    trns: bytes = b""
    idat_parts: list[bytes] = []

    for ctype, body in chunks:
        if ctype == b"IHDR":
            w, h, bit_depth, color_type, _comp, _filt, interlace = struct.unpack(">IIBBBBB", body[:13])
        elif ctype == b"PLTE":
            for i in range(0, len(body), 3):
                palette.append((body[i], body[i + 1], body[i + 2], 255))
        elif ctype == b"tRNS":
            trns = body
        elif ctype == b"IDAT":
            idat_parts.append(body)

    if bit_depth != 8 or interlace != 0:
        raise ValueError(f"Pure-Python PNG decoder supports 8-bit non-interlaced PNGs (got bit_depth={bit_depth}, interlace={interlace})")

    if color_type == 3 and trns:
        for idx, alpha in enumerate(trns):
            if idx < len(palette):
                r, g, b, _ = palette[idx]
                palette[idx] = (r, g, b, alpha)

    bpp_map = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}
    if color_type not in bpp_map:
        raise ValueError(f"Unsupported PNG color_type={color_type}")
    bpp = bpp_map[color_type]
    stride = w * bpp
    raw = zlib.decompress(b"".join(idat_parts))

    recon_rows: list[bytearray] = []
    prev = bytearray(stride)
    pos = 0
    for _y in range(h):
        ftype = raw[pos]
        pos += 1
        row_in = raw[pos : pos + stride]
        pos += stride
        cur = bytearray(stride)
        if ftype == 0:
            cur[:] = row_in
        elif ftype == 1:
            for i in range(stride):
                left = cur[i - bpp] if i >= bpp else 0
                cur[i] = (row_in[i] + left) & 0xFF
        elif ftype == 2:
            for i in range(stride):
                cur[i] = (row_in[i] + prev[i]) & 0xFF
        elif ftype == 3:
            for i in range(stride):
                left = cur[i - bpp] if i >= bpp else 0
                cur[i] = (row_in[i] + ((left + prev[i]) >> 1)) & 0xFF
        elif ftype == 4:
            for i in range(stride):
                left = cur[i - bpp] if i >= bpp else 0
                up = prev[i]
                up_left = prev[i - bpp] if i >= bpp else 0
                p = left + up - up_left
                pa, pb, pc = abs(p - left), abs(p - up), abs(p - up_left)
                pr = left if (pa <= pb and pa <= pc) else (up if pb <= pc else up_left)
                cur[i] = (row_in[i] + pr) & 0xFF
        else:
            raise ValueError(f"Unknown PNG filter type {ftype}")
        recon_rows.append(cur)
        prev = cur

    # Convert each row to RGBA (4 bytes per pixel)
    rgba_rows: list[bytearray] = []
    for cur in recon_rows:
        out = bytearray(w * 4)
        if color_type == 6:
            out[:] = cur
        elif color_type == 2:
            for x in range(w):
                out[x * 4 : x * 4 + 4] = bytes((cur[x * 3], cur[x * 3 + 1], cur[x * 3 + 2], 255))
        elif color_type == 0:
            for x in range(w):
                g = cur[x]
                out[x * 4 : x * 4 + 4] = bytes((g, g, g, 255))
        elif color_type == 4:
            for x in range(w):
                g, a = cur[x * 2], cur[x * 2 + 1]
                out[x * 4 : x * 4 + 4] = bytes((g, g, g, a))
        elif color_type == 3:
            for x in range(w):
                idx = cur[x]
                r, g, b, a = palette[idx] if idx < len(palette) else (0, 0, 0, 255)
                out[x * 4 : x * 4 + 4] = bytes((r, g, b, a))
        rgba_rows.append(out)
    return w, h, rgba_rows


def _encode_png_rgba(w: int, h: int, rgba_rows: list[bytearray]) -> bytes:
    """Encode RGBA rows into a compact 8-bit PNG (uses RGB if all alpha == 255)."""
    opaque = all(row[x * 4 + 3] == 255 for row in rgba_rows for x in range(w))
    color_type = 2 if opaque else 6
    bpp = 3 if opaque else 4
    stride = w * bpp

    raw_buf = bytearray()
    for row in rgba_rows:
        if opaque:
            packed = bytearray(stride)
            for x in range(w):
                packed[x * 3 : x * 3 + 3] = row[x * 4 : x * 4 + 3]
        else:
            packed = row
        # Sub filter (type 1) compresses UI screenshots very cleanly
        raw_buf.append(1)
        for i in range(stride):
            left = packed[i - bpp] if i >= bpp else 0
            raw_buf.append((packed[i] - left) & 0xFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, color_type, 0, 0, 0)
    idat = zlib.compress(bytes(raw_buf), level=9)
    return (
        PNG_SIG
        + _make_png_chunk(b"IHDR", ihdr)
        + _make_png_chunk(b"IDAT", idat)
        + _make_png_chunk(b"IEND", b"")
    )


def crop_and_scale_png(
    src: Path,
    dst: Path,
    rect: tuple[int, int, int, int] | None = None,
    scale_max_width: int | None = None,
) -> tuple[int, int]:
    """Crop and/or downscale a PNG file. Uses Pillow if installed, else pure stdlib."""
    try:
        from PIL import Image  # type: ignore
        with Image.open(src) as im:
            im = im.convert("RGBA")
            if rect is not None:
                cx, cy, cw, ch = rect
                cx = max(0, min(cx, im.width - 1))
                cy = max(0, min(cy, im.height - 1))
                cw = max(1, min(cw, im.width - cx))
                ch = max(1, min(ch, im.height - cy))
                im = im.crop((cx, cy, cx + cw, cy + ch))
            if scale_max_width and im.width > scale_max_width:
                new_h = max(1, round(im.height * (scale_max_width / im.width)))
                im = im.resize((scale_max_width, new_h), Image.Resampling.LANCZOS)
            dst.parent.mkdir(parents=True, exist_ok=True)
            im.save(dst, format="PNG", optimize=True)
            return im.width, im.height
    except ImportError:
        pass

    w, h, rows = _decode_png_rgba(src.read_bytes())
    if rect is not None:
        cx, cy, cw, ch = rect
        cx = max(0, min(cx, w - 1))
        cy = max(0, min(cy, h - 1))
        cw = max(1, min(cw, w - cx))
        ch = max(1, min(ch, h - cy))
        rows = [bytearray(r[cx * 4 : (cx + cw) * 4]) for r in rows[cy : cy + ch]]
        w, h = cw, ch

    if scale_max_width and w > scale_max_width:
        new_w = scale_max_width
        new_h = max(1, round(h * (new_w / w)))
        scaled_rows: list[bytearray] = []
        for ny in range(new_h):
            y0 = int(ny * h / new_h)
            y1 = max(y0 + 1, int((ny + 1) * h / new_h))
            out_row = bytearray(new_w * 4)
            for nx in range(new_w):
                x0 = int(nx * w / new_w)
                x1 = max(x0 + 1, int((nx + 1) * w / new_w))
                sr = sg = sb = sa = cnt = 0
                for sy in range(y0, min(y1, h)):
                    srow = rows[sy]
                    for sx in range(x0, min(x1, w)):
                        off = sx * 4
                        sr += srow[off]
                        sg += srow[off + 1]
                        sb += srow[off + 2]
                        sa += srow[off + 3]
                        cnt += 1
                out_row[nx * 4 : nx * 4 + 4] = bytes(
                    (sr // cnt, sg // cnt, sb // cnt, sa // cnt)
                )
            scaled_rows.append(out_row)
        rows = scaled_rows
        w, h = new_w, new_h

    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(_encode_png_rgba(w, h, rows))
    return w, h


# ==============================================================================
# Embedded XML Extraction (.drawio, .drawio.svg, .drawio.png)
# ==============================================================================

def extract_mxfile_xml(path: Path) -> str:
    """Extract the <mxfile> (or <mxGraphModel>) XML string from .drawio/.svg/.png."""
    suffix = path.name.lower()
    if suffix.endswith(".png"):
        data = path.read_bytes()
        for ctype, body in _png_chunks(data):
            if ctype in (b"zTXt", b"tEXt", b"iTXt") and b"\x00" in body:
                key, rest = body.split(b"\x00", 1)
                k_str = key.decode("latin1", errors="replace")
                if k_str not in ("mxGraphModel", "mxfile"):
                    continue
                if ctype == b"zTXt":
                    txt = zlib.decompress(rest[1:]).decode("utf-8", errors="replace")
                elif ctype == b"tEXt":
                    txt = rest.decode("utf-8", errors="replace")
                else:
                    # iTXt: comp_flag(1), comp_method(1), lang\0, trans_key\0, text
                    comp_flag = rest[0]
                    after_flags = rest[2:]
                    _lang, after_lang = after_flags.split(b"\x00", 1)
                    _tkey, payload = after_lang.split(b"\x00", 1)
                    txt = (
                        zlib.decompress(payload).decode("utf-8", errors="replace")
                        if comp_flag == 1
                        else payload.decode("utf-8", errors="replace")
                    )
                decoded = urllib.parse.unquote(txt)
                if "<mxfile" in decoded or "<mxGraphModel" in decoded:
                    return decoded
        raise ValueError(f"{path}: no embedded draw.io XML found in PNG metadata (-e missing)")

    text = path.read_text(encoding="utf-8", errors="replace")
    if suffix.endswith(".svg"):
        root = ET.fromstring(text)
        content = root.attrib.get("content", "")
        if not content or ("<mxfile" not in content and "<mxGraphModel" not in content):
            raise ValueError(f"{path}: no embedded draw.io XML in <svg content='...'> (-e missing)")
        return content

    if "<mxfile" in text or "<mxGraphModel" in text:
        return text
    raise ValueError(f"{path}: unrecognized draw.io file format")


# ==============================================================================
# Text & Geometry Modeling for Linting
# ==============================================================================

def _char_em_width(ch: str, monospace: bool) -> float:
    eaw = unicodedata.east_asian_width(ch)
    if eaw in ("F", "W"):
        return 1.02
    if monospace:
        return 0.61
    if ch in "il.,:;!|'`()[]{}/- ":
        return 0.36
    if ch in "mwMW@%":
        return 0.82
    return 0.57


def _visual_lines_from_html(val: str, is_html: bool) -> list[tuple[str, float | None, bool]]:
    """Split cell value into visual lines: [(plain_text, inline_font_size, inline_bold)]."""
    if not val:
        return []
    if not is_html:
        return [(line, None, False) for line in val.splitlines() if line.strip()]

    # Detect outer wrapper font-size (e.g. <div style='font-size:14px'>...<br>...</div>)
    wrapper_fs_match = re.match(r"^\s*<\s*(?:div|span|p)\b[^>]*font-size\s*:\s*([0-9.]+)\s*px", val, flags=re.I)
    wrapper_fs = float(wrapper_fs_match.group(1)) if wrapper_fs_match else None

    # Normalize block/break tags to newline markers
    norm = re.sub(r"<\s*br\s*/?\s*>", "\n", val, flags=re.I)
    norm = re.sub(r"</\s*(div|p|tr|li|h[1-6])\s*>", "\n", norm, flags=re.I)
    norm = re.sub(r"<\s*(div|p|tr|li|h[1-6])\b[^>]*>", "\n", norm, flags=re.I)

    out: list[tuple[str, float | None, bool]] = []
    for raw_line in norm.splitlines():
        fs_match = re.search(r"font-size\s*:\s*([0-9.]+)\s*px", raw_line, flags=re.I)
        inline_fs = float(fs_match.group(1)) if fs_match else wrapper_fs
        inline_bold = bool(
            re.search(r"<\s*(b|strong)\b", raw_line, flags=re.I)
            or re.search(r"font-weight\s*:\s*(bold|[6-9]00)", raw_line, flags=re.I)
        )
        plain = html.unescape(re.sub(r"<[^>]+>", "", raw_line)).replace("\xa0", " ").strip()
        if plain:
            out.append((plain, inline_fs, inline_bold))
    return out


def estimate_text_bbox(
    abs_rect: tuple[float, float, float, float],
    st: dict[str, str],
    val: str,
) -> tuple[tuple[float, float, float, float] | None, bool]:
    """Return (estimated_text_rect, overflowed_flag) in mxGraphModel coordinates."""
    is_html = st.get("html", "0") == "1"
    lines = _visual_lines_from_html(val, is_html)
    if not lines:
        return None, False

    bx, by, bw, bh = abs_rect
    base_fs = float(st.get("fontSize", "12") or 12)
    font_style = int(st.get("fontStyle", "0") or 0) if st.get("fontStyle", "0").isdigit() else 0
    base_bold = bool(font_style & 1)
    ff = st.get("fontFamily", "").lower()
    monospace = any(m in ff for m in ("menlo", "monaco", "consolas", "courier", "mono"))
    wrap = st.get("whiteSpace", "") == "wrap"
    shape = st.get("shape", "")

    # Determine container region where label actually lives
    v_label_pos = st.get("verticalLabelPosition", "middle")
    h_label_pos = st.get("labelPosition", "center")

    pad = float(st.get("spacing", "2" if "text" not in st else "0") or 0)
    pad_l = float(st.get("spacingLeft", "0") or 0) + pad
    pad_r = float(st.get("spacingRight", "0") or 0) + pad
    pad_t = float(st.get("spacingTop", "0") or 0) + pad
    pad_b = float(st.get("spacingBottom", "0") or 0) + pad

    # Measure unwrapped line widths & heights
    line_metrics: list[tuple[float, float]] = []
    for text, inline_fs, inline_bold in lines:
        fs = inline_fs or base_fs
        bold_mult = 1.06 if (base_bold or inline_bold) else 1.0
        w_px = sum(_char_em_width(ch, monospace) for ch in text) * fs * bold_mult
        line_metrics.append((w_px, fs * 1.25))

    # External labels (e.g., AWS icons with verticalLabelPosition=bottom)
    if v_label_pos in ("bottom", "top") or h_label_pos in ("left", "right"):
        tw = max(m[0] for m in line_metrics)
        th = sum(m[1] for m in line_metrics)
        align = st.get("align", "center")
        if h_label_pos == "right":
            tx = bx + bw + max(4.0, pad_l)
        elif h_label_pos == "left":
            tx = bx - tw - max(4.0, pad_r)
        elif align == "left":
            tx = bx
        elif align == "right":
            tx = bx + bw - tw
        else:
            tx = bx + (bw - tw) / 2.0

        if v_label_pos == "bottom":
            ty = by + bh + max(2.0, pad_t)
        elif v_label_pos == "top":
            ty = by - th - max(2.0, pad_b)
        else:
            ty = by + (bh - th) / 2.0
        return (tx, ty, tw, th), False

    # Special shapes whose label occupies only the header strip / tab
    rx, ry, rw, rh = bx, by, bw, bh
    v_align = st.get("verticalAlign", "middle")
    align = st.get("align", "center")
    if shape in ("swimlane", "table") or "swimlane" in st or st.get("childLayout") == "tableLayout":
        start_size = float(st.get("startSize", "28") or 28)
        if st.get("horizontal", "1") == "0":
            rw = min(rw, start_size)
        else:
            rh = min(rh, start_size)
    elif shape == "umlFrame":
        rw = min(rw, max(64.0, float(st.get("width", "64") or 64)))
        rh = min(rh, 28.0)
        v_align = "middle"
        align = "center"

    iw = max(1.0, rw - pad_l - pad_r)
    ih = max(1.0, rh - pad_t - pad_b)

    total_h = 0.0
    max_w = 0.0
    for w_px, lh in line_metrics:
        if wrap and iw > 12.0 and w_px > iw:
            n_wrapped = math.ceil(w_px / iw)
            total_h += n_wrapped * lh
            max_w = max(max_w, iw)
        else:
            total_h += lh
            max_w = max(max_w, w_px)

    overflowed = False
    is_bordered_box = normalize_hex(st.get("strokeColor")) is not None and "text" not in st
    if is_bordered_box and shape not in ("swimlane", "umlFrame"):
        if total_h > ih + 8.0:
            overflowed = True
        if not wrap and max_w > iw + 10.0:
            overflowed = True

    tw = min(max_w, rw) if wrap else max_w
    th = total_h

    if align == "left":
        tx = rx + pad_l
    elif align == "right":
        tx = rx + rw - pad_r - tw
    else:
        tx = rx + pad_l + (iw - tw) / 2.0

    if v_align == "top":
        ty = ry + pad_t
    elif v_align == "bottom":
        ty = ry + rh - pad_b - th
    else:
        ty = ry + pad_t + (ih - th) / 2.0

    return (tx, ty, max(1.0, tw), max(1.0, th)), overflowed


def _rect_intersection_area(a: tuple[float, float, float, float], b: tuple[float, float, float, float]) -> float:
    ix = max(0.0, min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
    return ix * iy


def _rect_contains(outer: tuple[float, float, float, float], inner: tuple[float, float, float, float], tol: float = 4.0) -> bool:
    return (
        inner[0] >= outer[0] - tol
        and inner[1] >= outer[1] - tol
        and (inner[0] + inner[2]) <= (outer[0] + outer[2] + tol)
        and (inner[1] + inner[3]) <= (outer[1] + outer[3] + tol)
    )


def _segment_intersects_rect(
    p1: tuple[float, float],
    p2: tuple[float, float],
    rect: tuple[float, float, float, float],
) -> bool:
    """Liang-Barsky segment-vs-AABB intersection."""
    rx, ry, rw, rh = rect
    if rw <= 0 or rh <= 0:
        return False
    x0, y0 = p1
    dx, dy = p2[0] - x0, p2[1] - y0
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x0 - rx), (dx, rx + rw - x0), (-dy, y0 - ry), (dy, ry + rh - y0)):
        if abs(p) < 1e-9:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                if t > t1:
                    return False
                if t > t0:
                    t0 = t
            else:
                if t < t0:
                    return False
                if t < t1:
                    t1 = t
    return t0 <= t1


def _svg_path_segments(d_attr: str) -> list[tuple[tuple[float, float], tuple[float, float]]]:
    """Parse SVG path 'M x y L x y Q cx cy x y C ...' into approximate line segments."""
    tokens = re.findall(r"[MLHVQCZmlhvqcz]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?", d_attr)
    segs: list[tuple[tuple[float, float], tuple[float, float]]] = []
    idx = 0
    cx = cy = sx = sy = 0.0
    cmd = ""
    while idx < len(tokens):
        tok = tokens[idx]
        if tok.isalpha():
            cmd = tok
            idx += 1
            if cmd in ("Z", "z"):
                if (cx, cy) != (sx, sy):
                    segs.append(((cx, cy), (sx, sy)))
                cx, cy = sx, sy
            continue
        if cmd == "M":
            nx, ny = float(tokens[idx]), float(tokens[idx + 1])
            cx, cy = sx, sy = nx, ny
            idx += 2
            cmd = "L"
        elif cmd == "L":
            nx, ny = float(tokens[idx]), float(tokens[idx + 1])
            segs.append(((cx, cy), (nx, ny)))
            cx, cy = nx, ny
            idx += 2
        elif cmd == "H":
            nx = float(tokens[idx])
            segs.append(((cx, cy), (nx, cy)))
            cx = nx
            idx += 1
        elif cmd == "V":
            ny = float(tokens[idx])
            segs.append(((cx, cy), (cx, ny)))
            cy = ny
            idx += 1
        elif cmd == "Q":
            qx, qy = float(tokens[idx]), float(tokens[idx + 1])
            nx, ny = float(tokens[idx + 2]), float(tokens[idx + 3])
            mid = (0.25 * cx + 0.5 * qx + 0.25 * nx, 0.25 * cy + 0.5 * qy + 0.25 * ny)
            segs.append(((cx, cy), mid))
            segs.append((mid, (nx, ny)))
            cx, cy = nx, ny
            idx += 4
        elif cmd == "C":
            nx, ny = float(tokens[idx + 4]), float(tokens[idx + 5])
            segs.append(((cx, cy), (nx, ny)))
            cx, cy = nx, ny
            idx += 6
        else:
            idx += 1
    return segs


# ==============================================================================
# Core Diagram Checker
# ==============================================================================

def check_diagram(path: Path) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    warnings: list[dict[str, str]] = []

    def add_err(code: str, msg: str, cell_id: str = "") -> None:
        errors.append({"code": code, "cell": cell_id, "message": msg})

    def add_warn(code: str, msg: str, cell_id: str = "") -> None:
        warnings.append({"code": code, "cell": cell_id, "message": msg})

    size_kb = round(path.stat().st_size / 1024.0, 1)
    name_lower = path.name.lower()
    svg_root: ET.Element | None = None
    canvas_w = canvas_h = 0.0

    # 1. Container format checks (.svg / .png / .drawio)
    if name_lower.endswith(".svg"):
        raw_svg = path.read_text(encoding="utf-8", errors="replace")
        try:
            svg_root = ET.fromstring(raw_svg)
        except ET.ParseError as exc:
            add_err("invalid_svg", f"SVG XML parse failed: {exc}")
            return {"path": str(path), "size_kb": size_kb, "errors": errors, "warnings": warnings}

        canvas_w = float(re.sub(r"[^0-9.]", "", svg_root.attrib.get("width", "")) or 0)
        canvas_h = float(re.sub(r"[^0-9.]", "", svg_root.attrib.get("height", "")) or 0)
        svg_style = svg_root.attrib.get("style", "")
        if "color-scheme: light" not in svg_style:
            add_err("missing_light_theme", "SVG lacks 'color-scheme: light' — pass '--theme light' to draw.io export")
        if "#ffffff" not in svg_style.lower() and "rgb(255, 255, 255)" not in svg_style.lower():
            add_err("missing_svg_white_bg", "SVG style lacks white background — set background='#ffffff' on <mxGraphModel>")
        if "@font-face" in raw_svg and "data:font/" in raw_svg:
            add_err("embedded_svg_fonts_bloat", "SVG embeds font binaries — pass '--embed-svg-fonts false' to draw.io export")

    try:
        mx_xml = extract_mxfile_xml(path)
    except ValueError as exc:
        add_err("missing_embedded_xml", str(exc))
        return {"path": str(path), "size_kb": size_kb, "errors": errors, "warnings": warnings}

    try:
        mx_root = ET.fromstring(mx_xml)
    except ET.ParseError as exc:
        add_err("invalid_mxfile_xml", f"Embedded mxfile XML parse failed: {exc}")
        return {"path": str(path), "size_kb": size_kb, "errors": errors, "warnings": warnings}

    gm = mx_root.find(".//mxGraphModel") if mx_root.tag != "mxGraphModel" else mx_root
    if gm is not None:
        bg_attr = gm.attrib.get("background", "")
        if normalize_hex(bg_attr) != "#ffffff":
            add_err("missing_white_background", f"<mxGraphModel background={bg_attr!r}> must be '#ffffff' for dark-mode safety")

    # 2. Gather cells, hierarchy, styles, and geometries
    cells = mx_root.findall(".//mxCell")
    cell_by_id: dict[str, ET.Element] = {}
    parent_by_id: dict[str, str] = {}
    style_by_id: dict[str, dict[str, str]] = {}
    rel_geom: dict[str, tuple[float, float, float, float]] = {}
    vertices: list[str] = []
    edges: list[str] = []

    for c in cells:
        cid = c.attrib.get("id", "")
        cell_by_id[cid] = c
        parent_by_id[cid] = c.attrib.get("parent", "")
        st = parse_style(c.attrib.get("style", ""))
        style_by_id[cid] = st
        g = c.find("mxGeometry")
        if c.attrib.get("vertex") == "1":
            vertices.append(cid)
            if g is not None and g.attrib.get("relative") != "1":
                rel_geom[cid] = (
                    float(g.attrib.get("x", 0) or 0),
                    float(g.attrib.get("y", 0) or 0),
                    float(g.attrib.get("width", 0) or 0),
                    float(g.attrib.get("height", 0) or 0),
                )
        elif c.attrib.get("edge") == "1":
            edges.append(cid)

    def abs_rect(cid: str) -> tuple[float, float, float, float] | None:
        if cid not in rel_geom:
            return None
        x, y, w, h = rel_geom[cid]
        p = parent_by_id.get(cid, "")
        seen: set[str] = set()
        while p and p not in ("0", "1") and p not in seen:
            seen.add(p)
            if p in rel_geom:
                px, py, _, _ = rel_geom[p]
                x += px
                y += py
            p = parent_by_id.get(p, "")
        return (x, y, w, h)

    abs_rects: dict[str, tuple[float, float, float, float]] = {}
    for vid in vertices:
        r = abs_rect(vid)
        if r is not None and r[2] > 0 and r[3] > 0:
            abs_rects[vid] = r

    if canvas_w <= 0 and abs_rects:
        min_x = min(r[0] for r in abs_rects.values())
        max_x = max(r[0] + r[2] for r in abs_rects.values())
        min_y = min(r[1] for r in abs_rects.values())
        max_y = max(r[1] + r[3] for r in abs_rects.values())
        canvas_w = max_x - min_x + 40.0
        canvas_h = max_y - min_y + 40.0

    scale_814 = min(1.0, 814.0 / canvas_w) if canvas_w > 0 else 1.0

    # Determine container nesting (spatial containment in visual draw order)
    draw_index = {cid: idx for idx, cid in enumerate(vertices)}
    children_inside: dict[str, list[str]] = {vid: [] for vid in abs_rects}
    enclosing_bg: dict[str, str] = {}

    for vid, rect in abs_rects.items():
        # Find tightest earlier-drawn opaque box containing vid
        best_bg = "#ffffff"
        best_area = float("inf")
        for cand_id, cand_rect in abs_rects.items():
            if cand_id == vid or draw_index[cand_id] >= draw_index[vid]:
                continue
            if _rect_contains(cand_rect, rect, tol=4.0):
                children_inside[cand_id].append(vid)
                cand_st = style_by_id[cand_id]
                cand_fill = (
                    normalize_hex(cand_st.get("swimlaneFillColor"))
                    if (cand_st.get("shape") == "swimlane" or "swimlane" in cand_st)
                    else normalize_hex(cand_st.get("fillColor"))
                )
                area = cand_rect[2] * cand_rect[3]
                if cand_fill and area < best_area:
                    best_area = area
                    best_bg = cand_fill
        enclosing_bg[vid] = best_bg

    # 3. Per-cell syntax, image, contrast, readability, and text-bbox checks
    text_bboxes: dict[str, tuple[float, float, float, float]] = {}
    plain_by_id: dict[str, str] = {}
    small_font_cells: list[str] = []
    top_legend_hits: list[str] = []
    prose_box_count = 0

    for c in cells:
        cid = c.attrib.get("id", "")
        if cid in ("0", "1"):
            continue
        raw_style = c.attrib.get("style", "")
        st = style_by_id[cid]
        val = c.attrib.get("value", "")
        is_html = st.get("html", "0") == "1"

        # Image data URI & placeholder checks
        if "data:image/png;base64," in raw_style or "data:image/jpeg;base64," in raw_style:
            add_err(
                "invalid_image_data_uri",
                "draw.io requires 'image=data:image/png,<base64>' WITHOUT ';base64' (including ';base64' renders blank)",
                cid,
            )
        if "{{IMAGE:" in raw_style or c.attrib.get("image_src"):
            add_err(
                "uninjected_image_placeholder",
                "Unresolved image placeholder — run 'drawio_tool.py inject-images' before exporting",
                cid,
            )

        # Edge endpoint checks
        if c.attrib.get("edge") == "1":
            src_id = c.attrib.get("source", "")
            tgt_id = c.attrib.get("target", "")
            if src_id and src_id not in cell_by_id:
                add_err("dangling_edge_source", f"Edge references missing source={src_id!r}", cid)
            if tgt_id and tgt_id not in cell_by_id:
                add_err("dangling_edge_target", f"Edge references missing target={tgt_id!r}", cid)
            g = c.find("mxGeometry")
            has_pts = g is not None and (
                g.find("mxPoint[@as='sourcePoint']") is not None
                or g.find("mxPoint[@as='targetPoint']") is not None
            )
            if not src_id and not tgt_id and not has_pts:
                add_err("floating_edge_without_points", "Edge has neither source/target cells nor sourcePoint/targetPoint", cid)

        if not val:
            continue

        # Check unescaped <Type> tags in html=1 labels
        if is_html:
            for m_tag in re.finditer(r"<\s*/?\s*([A-Za-z_][A-Za-z0-9_-]*)\b[^>]*>", val):
                tag_name = m_tag.group(1).lower()
                if tag_name not in ALLOWED_HTML_TAGS:
                    add_err(
                        "unescaped_html_tag",
                        f"html=1 label contains '<{m_tag.group(1)}>' which browsers strip as an unknown HTML tag; double-escape as '&amp;lt;{m_tag.group(1)}&amp;gt;' in XML",
                        cid,
                    )

        lines = _visual_lines_from_html(val, is_html)
        plain = " ".join(t for t, _, _ in lines).strip()
        plain_by_id[cid] = plain
        if not plain:
            continue

        # Resolve effective background color behind this label's text
        v_lpos = st.get("verticalLabelPosition", "middle")
        h_lpos = st.get("labelPosition", "center")
        lbl_bg = normalize_hex(st.get("labelBackgroundColor"))
        own_fill = normalize_hex(st.get("fillColor"))

        if lbl_bg:
            effective_bg = lbl_bg
        elif c.attrib.get("edge") == "1" or v_lpos in ("bottom", "top") or h_lpos in ("left", "right"):
            effective_bg = enclosing_bg.get(cid, "#ffffff")
        elif own_fill:
            effective_bg = own_fill
        else:
            effective_bg = enclosing_bg.get(cid, "#ffffff")

        # Contrast checks (outer fontColor + inline HTML colors)
        fg_candidates: list[tuple[str, str]] = []
        outer_fc = normalize_hex(st.get("fontColor", "#000000"))
        # Only check outer_fc if there is text not completely overridden by inline color spans
        stripped_colored = re.sub(
            r"<(span|font|b|div)\b[^>]*\bcolor\b[^>]*>.*?</\1>", "", val, flags=re.I | re.S
        )
        if html.unescape(re.sub(r"<[^>]+>", "", stripped_colored)).strip() and outer_fc:
            fg_candidates.append(("fontColor", outer_fc))
        if is_html:
            for m_col in re.finditer(r"(?:(?<![-\w])color\s*:\s*|color\s*=\s*[\"'])(#[0-9a-fA-F]{3,6}|rgb\([^)]+\))", val, flags=re.I):
                ic = normalize_hex(m_col.group(1))
                if ic:
                    fg_candidates.append(("inline color", ic))

        for kind, fg_hex in fg_candidates:
            cr = contrast_ratio(fg_hex, effective_bg)
            if cr is None:
                continue
            if fg_hex in STROKE_ONLY_PALETTE_HEX and cr < 4.5:
                desc, hint = STROKE_ONLY_PALETTE_HEX[fg_hex]
                add_err(
                    "palette_text_low_contrast",
                    f"{kind} {fg_hex} on {effective_bg} has {cr:.2f}:1 contrast ({desc}). {hint}",
                    cid,
                )
            elif cr < 1.15:
                add_err(
                    "invisible_text",
                    f"{kind} {fg_hex} on {effective_bg} is unreadable ({cr:.2f}:1) '{plain[:24]}'",
                    cid,
                )
            elif cr < 4.5:
                add_warn(
                    "text_low_contrast",
                    f"{kind} {fg_hex} on {effective_bg} has {cr:.2f}:1 contrast (< 4.5:1 WCAG AA) '{plain[:24]}' (ignore only if illustrating an actual UI color specimen)",
                    cid,
                )

        # Readability at GitHub PR display width (814px)
        try:
            fs_val = float(st.get("fontSize", "12") or 12)
            rendered_sizes = [fs if fs is not None else fs_val for _, fs, _ in lines]
            min_fs = min(rendered_sizes) if rendered_sizes else fs_val
            eff_px = min_fs * scale_814
            if eff_px < 9.2:
                min_needed = math.ceil(10.0 / scale_814)
                small_font_cells.append(f"{cid}(fs={min_fs:.0f}->eff={eff_px:.1f}px, need>={min_needed}px)")
        except ValueError:
            pass

        # Compute text bounding box for vertices
        if cid in abs_rects:
            tb, overflowed = estimate_text_bbox(abs_rects[cid], st, val)
            if tb is not None:
                text_bboxes[cid] = tb
            if overflowed:
                add_warn(
                    "text_overflow",
                    f"Estimated text size exceeds box {abs_rects[cid][2]:.0f}x{abs_rects[cid][3]:.0f}px for '{plain[:28]}'",
                    cid,
                )

            # Check top-of-diagram diff legend anti-pattern
            ry = abs_rects[cid][1]
            if ry < 170 and (
                re.search(r"(^|[-_])(leg|lg|legend)", cid, re.I)
                or "凡例" in plain
            ) and any(kw in plain for kw in ("追加", "削除", "消した", "変更前", "変更後", "Added", "Removed")):
                top_legend_hits.append(f"{cid}('{plain[:20]}')")

            # Count paragraph-style prose boxes
            cjk_len = sum(1 for ch in plain if unicodedata.east_asian_width(ch) in ("F", "W"))
            if (cjk_len >= 55 or len(plain) >= 115) and "text" not in st and normalize_hex(st.get("strokeColor")):
                prose_box_count += 1

    if small_font_cells:
        add_warn(
            "small_font_at_pr_width",
            f"At 814px PR width (scale={scale_814:.2f}, canvas_w={canvas_w:.0f}px), {len(small_font_cells)} label(s) shrink below 9.2px: {', '.join(small_font_cells[:4])}",
        )
    if top_legend_hits:
        add_warn(
            "top_diff_legend",
            f"Top legend bar defines one-off diff meanings ({', '.join(top_legend_hits[:3])}); prefer direct labels beside changed items (practices/direct-labels)",
        )
    if prose_box_count >= 3 and len(edges) <= 1:
        add_warn(
            "prose_in_boxes",
            f"{prose_box_count} boxes contain paragraph prose with {len(edges)} edge(s); express structure via containment/alignment/arrows rather than text cards (practices/relations-not-text)",
        )

    # 4. Container center-label collisions & text-on-text overlaps
    for outer_id, inner_ids in children_inside.items():
        if not inner_ids or outer_id not in text_bboxes:
            continue
        ost = style_by_id[outer_id]
        if ost.get("shape") in ("swimlane", "umlFrame", "table") or "swimlane" in ost:
            continue
        if ost.get("verticalAlign", "middle") == "middle" and ost.get("verticalLabelPosition", "middle") == "middle":
            otb = text_bboxes[outer_id]
            for iid in inner_ids:
                if iid in abs_rects and _rect_intersection_area(otb, abs_rects[iid]) > 20.0:
                    add_err(
                        "container_center_collision",
                        f"Container '{plain_by_id.get(outer_id, outer_id)[:20]}' uses default verticalAlign=middle while child '{iid}' overlaps its center label; set verticalAlign=top on the container",
                        outer_id,
                    )
                    break

    tb_ids = list(text_bboxes.keys())
    for i in range(len(tb_ids)):
        for j in range(i + 1, len(tb_ids)):
            a, b = tb_ids[i], tb_ids[j]
            if parent_by_id.get(a) == b or parent_by_id.get(b) == a:
                continue
            ta, tb = text_bboxes[a], text_bboxes[b]
            ov = _rect_intersection_area(ta, tb)
            min_a = min(ta[2] * ta[3], tb[2] * tb[3])
            if ov > 32.0 and min_a > 0 and (ov / min_a) > 0.16:
                add_err(
                    "text_overlap",
                    f"Text overlap ({ov:.0f}px², {ov / min_a:.0%}) between {a}('{plain_by_id.get(a, '')[:18]}') and {b}('{plain_by_id.get(b, '')[:18]}')",
                    f"{a},{b}",
                )

    # 5. SVG-level routed edge checks (edge piercing unrelated box / striking transparent text)
    if svg_root is not None and abs_rects:
        # Calibrate exact SVG <-> mxGraphModel offset using vertex <rect> elements
        offset_dx = offset_dy = None
        ns_re = re.compile(r"^\{[^}]+\}")
        cell_groups: dict[str, ET.Element] = {}
        for elem in svg_root.iter():
            dcid = elem.attrib.get("data-cell-id")
            if dcid:
                cell_groups[dcid] = elem

        for vid, mrect in abs_rects.items():
            grp = cell_groups.get(vid)
            if grp is None:
                continue
            for sub in grp.iter():
                if ns_re.sub("", sub.tag) == "rect" and "x" in sub.attrib and "y" in sub.attrib:
                    sx = float(sub.attrib["x"])
                    sy = float(sub.attrib["y"])
                    sw = float(sub.attrib.get("width", 0) or 0)
                    if abs(sw - mrect[2]) < 2.0:
                        offset_dx = sx - mrect[0]
                        offset_dy = sy - mrect[1]
                        break
            if offset_dx is not None:
                break

        if offset_dx is not None and offset_dy is not None:
            # Leaf opaque component boxes that edges should never cut across
            obstacle_boxes: dict[str, tuple[float, float, float, float]] = {}
            for vid, r in abs_rects.items():
                vst = style_by_id[vid]
                if children_inside.get(vid):
                    continue  # group / layer band / container
                if "text" in vst or normalize_hex(vst.get("strokeColor")) is None:
                    continue
                if normalize_hex(vst.get("fillColor")) is None and not plain_by_id.get(vid):
                    continue  # empty dotted placeholder slot (arrows may intentionally cross)
                if r[2] < 48.0 or r[3] < 32.0:
                    continue  # small step badges / markers intentionally sit on edges
                # Inset by 6px so touching boundaries/ports don't false-trigger
                obstacle_boxes[vid] = (r[0] + 6.0, r[1] + 6.0, r[2] - 12.0, r[3] - 12.0)

            for eid in edges:
                egrp = cell_groups.get(eid)
                if egrp is None:
                    continue
                ecell = cell_by_id[eid]
                src_id = ecell.attrib.get("source", "")
                tgt_id = ecell.attrib.get("target", "")
                # Ignore decorative divider lines / brackets / X marks without arrowheads
                est = style_by_id[eid]
                if est.get("endArrow", "classic") == "none" and est.get("startArrow", "none") == "none":
                    continue

                segs: list[tuple[tuple[float, float], tuple[float, float]]] = []
                for sub in egrp.iter():
                    if ns_re.sub("", sub.tag) == "path" and sub.attrib.get("fill") == "none":
                        for p1, p2 in _svg_path_segments(sub.attrib.get("d", "")):
                            mp1 = (p1[0] - offset_dx, p1[1] - offset_dy)
                            mp2 = (p2[0] - offset_dx, p2[1] - offset_dy)
                            if math.hypot(mp2[0] - mp1[0], mp2[1] - mp1[1]) >= 8.0:
                                segs.append((mp1, mp2))

                if not segs:
                    continue

                # Also exempt boxes touching the start/end point of floating edges
                ep_start, ep_end = segs[0][0], segs[-1][1]
                for bid, orect in obstacle_boxes.items():
                    if bid in (src_id, tgt_id):
                        continue
                    full_r = abs_rects[bid]
                    if _rect_contains(full_r, (ep_start[0], ep_start[1], 0, 0), tol=8.0) or _rect_contains(
                        full_r, (ep_end[0], ep_end[1], 0, 0), tol=8.0
                    ):
                        continue
                    if any(_segment_intersects_rect(s1, s2, orect) for s1, s2 in segs):
                        add_warn(
                            "edge_pierces_box",
                            f"Edge '{eid}' routes across unrelated box '{bid}' ('{plain_by_id.get(bid, '')[:18]}'); adjust waypoints or ports",
                            eid,
                        )

                # Check if edge strikes through an unrelated transparent-background text label
                for tid, tbox in text_bboxes.items():
                    if tid in (src_id, tgt_id) or children_inside.get(tid):
                        continue
                    if plain_by_id.get(tid, "").strip() in {"×", "✕", "✗", "✘", "x", "X"}:
                        continue
                    tst = style_by_id[tid]
                    if normalize_hex(tst.get("fillColor")) is not None or normalize_hex(tst.get("labelBackgroundColor")) is not None:
                        continue
                    if normalize_hex(tst.get("strokeColor")) is not None:
                        continue
                    inset_t = (tbox[0] + 2.0, tbox[1] + 2.0, max(1.0, tbox[2] - 4.0), max(1.0, tbox[3] - 4.0))
                    if any(_segment_intersects_rect(s1, s2, inset_t) for s1, s2 in segs):
                        add_warn(
                            "edge_strikes_text",
                            f"Edge '{eid}' crosses transparent label '{tid}' ('{plain_by_id.get(tid, '')[:18]}'); move label or set fillColor/labelBackgroundColor",
                            f"{eid},{tid}",
                        )

    return {
        "path": str(path),
        "size_kb": size_kb,
        "canvas": f"{canvas_w:.0f}x{canvas_h:.0f}",
        "scale_814": round(scale_814, 2),
        "vertices": len(vertices),
        "edges": len(edges),
        "errors": errors,
        "warnings": warnings,
    }


# ==============================================================================
# CLI Subcommands
# ==============================================================================

def cmd_check(args: argparse.Namespace) -> int:
    results = [check_diagram(Path(p)) for p in args.files]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for res in results:
            errs, warns = res["errors"], res["warnings"]
            status = "PASS" if (not errs and (not args.strict or not warns)) else "FAIL"
            meta = f"{res.get('canvas', '?')}px, {res['size_kb']}KB, 814px-scale={res.get('scale_814', '?')}"
            print(f"[{status}] {res['path']} ({meta}) — {len(errs)} error(s), {len(warns)} warning(s)")
            for e in errs:
                loc = f" [cell={e['cell']}]" if e.get("cell") else ""
                print(f"  ERROR {e['code']}{loc}: {e['message']}")
            for w in warns:
                loc = f" [cell={w['cell']}]" if w.get("cell") else ""
                print(f"  WARN  {w['code']}{loc}: {w['message']}")
    has_failure = any(r["errors"] or (args.strict and r["warnings"]) for r in results)
    return 1 if has_failure else 0


def cmd_extract_xml(args: argparse.Namespace) -> int:
    xml_str = extract_mxfile_xml(Path(args.input))
    if args.output:
        out_p = Path(args.output)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(xml_str, encoding="utf-8")
        print(f"Wrote {out_p} ({len(xml_str)} bytes)")
    else:
        sys.stdout.write(xml_str + ("\n" if not xml_str.endswith("\n") else ""))
    return 0


def cmd_image_info(args: argparse.Namespace) -> int:
    p = Path(args.image)
    w, h, bit_depth, color_type = png_dimensions(p)
    size_kb = round(p.stat().st_size / 1024.0, 1)
    info: dict[str, Any] = {
        "path": str(p),
        "width": w,
        "height": h,
        "aspect_ratio": round(w / h, 4) if h else None,
        "bit_depth": bit_depth,
        "color_type": color_type,
        "size_kb": size_kb,
    }
    if args.sample:
        _, _, rows = _decode_png_rgba(p.read_bytes())
        samples: dict[str, str] = {}
        for spec in args.sample:
            sx_s, sy_s = spec.split(",", 1)
            sx, sy = int(sx_s), int(sy_s)
            if 0 <= sx < w and 0 <= sy < h:
                r, g, b, _a = rows[sy][sx * 4 : sx * 4 + 4]
                samples[f"{sx},{sy}"] = f"#{r:02x}{g:02x}{b:02x}"
            else:
                samples[f"{sx},{sy}"] = "out_of_bounds"
        info["samples"] = samples
    print(json.dumps(info, ensure_ascii=False, indent=2))
    return 0


def cmd_crop_png(args: argparse.Namespace) -> int:
    rect = None
    if args.rect:
        parts = [int(v.strip()) for v in args.rect.split(",")]
        if len(parts) != 4:
            sys.exit("--rect must be x,y,width,height")
        rect = (parts[0], parts[1], parts[2], parts[3])
    src = Path(args.input)
    dst = Path(args.output)
    w, h = crop_and_scale_png(src, dst, rect=rect, scale_max_width=args.scale_max_width)
    size_kb = round(dst.stat().st_size / 1024.0, 1)
    disp_w = args.display_width or w
    disp_h = round(h * (disp_w / w)) if w else h
    print(
        json.dumps(
            {
                "output": str(dst),
                "width": w,
                "height": h,
                "size_kb": size_kb,
                "mxGeometry": {"width": disp_w, "height": disp_h},
                "placeholder_style": f"shape=image;html=1;imageAspect=0;image={{{{IMAGE:{dst}}}}};",
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


def cmd_inject_images(args: argparse.Namespace) -> int:
    in_path = Path(args.input)
    out_path = Path(args.output)
    base_dir = in_path.parent
    raw = in_path.read_text(encoding="utf-8")

    # Support both {{IMAGE:path/to/file.png}} in style and image_src="path/to/file.png" on mxCell
    total_b64_bytes = 0
    injected_count = 0

    def encode_uri(img_ref: str) -> tuple[str, int, int]:
        nonlocal total_b64_bytes, injected_count
        img_path = Path(img_ref)
        if not img_path.is_absolute():
            img_path = (base_dir / img_path).resolve()
        if not img_path.exists():
            raise FileNotFoundError(f"Image not found: {img_path}")
        w, h, _, _ = png_dimensions(img_path)
        b64 = base64.b64encode(img_path.read_bytes()).decode("ascii")
        total_b64_bytes += len(b64)
        injected_count += 1
        # draw.io syntax: data:image/png,<base64> (NO ;base64!)
        return f"data:image/png,{b64}", w, h

    # Parse XML so we can also auto-fill height="0" or verify aspect ratio cleanly
    root = ET.fromstring(raw)
    placeholder_re = re.compile(r"\{\{IMAGE:([^}]+)\}\}")

    for cell in root.findall(".//mxCell"):
        st_raw = cell.attrib.get("style", "")
        img_src = cell.attrib.pop("image_src", None)
        w = h = None
        if img_src:
            uri, w, h = encode_uri(img_src)
            st_raw = st_raw.rstrip(";") + f";image={uri};"
            cell.attrib["style"] = st_raw
        elif "{{IMAGE:" in st_raw:
            def _repl(m: re.Match[str]) -> str:
                nonlocal w, h
                uri, iw, ih = encode_uri(m.group(1).strip())
                w, h = iw, ih
                return uri
            cell.attrib["style"] = placeholder_re.sub(_repl, st_raw)

        if w and h:
            geom = cell.find("mxGeometry")
            if geom is not None:
                gw = float(geom.attrib.get("width", 0) or 0)
                gh = float(geom.attrib.get("height", 0) or 0)
                if gw > 0 and gh <= 0:
                    geom.attrib["height"] = str(round(gw * (h / w)))
                elif gh > 0 and gw <= 0:
                    geom.attrib["width"] = str(round(gh * (w / h)))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    xml_out = ET.tostring(root, encoding="unicode")
    out_path.write_text(xml_out, encoding="utf-8")
    b64_kb = round(total_b64_bytes / 1024.0, 1)
    print(f"Injected {injected_count} image(s) into {out_path} (base64 payload: {b64_kb} KB)")
    if total_b64_bytes > 850 * 1024:
        print(
            "WARN: Total base64 payload exceeds 850 KB (.drawio.svg stores embedded images twice). "
            "Consider cropping tighter or passing --scale-max-width to crop-png.",
            file=sys.stderr,
        )
    return 0


def find_drawio_binary() -> str | None:
    env_bin = os.environ.get("DRAWIO_CLI")
    if env_bin and Path(env_bin).exists():
        return env_bin
    candidates = [
        "/Applications/draw.io.app/Contents/MacOS/draw.io",
        str(Path.home() / "Applications/draw.io.app/Contents/MacOS/draw.io"),
        shutil.which("drawio") or "",
        shutil.which("draw.io") or "",
        "/usr/bin/drawio",
        "/snap/bin/drawio",
        r"C:\Program Files\draw.io\draw.io.exe",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    return None


def cmd_find_drawio(_args: argparse.Namespace) -> int:
    found = find_drawio_binary()
    if not found:
        print("draw.io desktop CLI not found", file=sys.stderr)
        return 1
    print(found)
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="command", required=True)

    c_chk = sub.add_parser("check", help="Validate .drawio / .drawio.svg / .drawio.png files")
    c_chk.add_argument("files", nargs="+", help="Diagram file path(s)")
    c_chk.add_argument("--json", action="store_true", help="Output structured JSON")
    c_chk.add_argument("--strict", action="store_true", help="Treat warnings as non-zero exit")
    c_chk.set_defaults(func=cmd_check)

    c_ext = sub.add_parser("extract-xml", help="Extract <mxfile> XML from .drawio.svg or .drawio.png")
    c_ext.add_argument("input", help="Input .drawio.svg / .drawio.png / .drawio")
    c_ext.add_argument("-o", "--output", help="Output .drawio XML path (default: stdout)")
    c_ext.set_defaults(func=cmd_extract_xml)

    c_inf = sub.add_parser("image-info", help="Print PNG dimensions, size, and optional pixel hex samples")
    c_inf.add_argument("image", help="Input PNG path")
    c_inf.add_argument("--sample", nargs="*", metavar="X,Y", help="Pixel coordinates to sample as #rrggbb")
    c_inf.set_defaults(func=cmd_image_info)

    c_crp = sub.add_parser("crop-png", help="Crop and/or downscale a PNG screenshot without external deps")
    c_crp.add_argument("input", help="Input PNG path")
    c_crp.add_argument("-o", "--output", required=True, help="Output cropped PNG path")
    c_crp.add_argument("--rect", help="Crop rectangle x,y,width,height in pixels")
    c_crp.add_argument("--scale-max-width", type=int, help="Downscale if cropped width exceeds this pixel width")
    c_crp.add_argument("--display-width", type=int, help="Compute aspect-locked mxGeometry height for this width")
    c_crp.set_defaults(func=cmd_crop_png)

    c_inj = sub.add_parser("inject-images", help="Inject {{IMAGE:path.png}} placeholders into .drawio XML")
    c_inj.add_argument("input", help="Input .drawio XML containing {{IMAGE:...}} or image_src='...'")
    c_inj.add_argument("-o", "--output", required=True, help="Output .drawio XML ready for draw.io export")
    c_inj.set_defaults(func=cmd_inject_images)

    c_fnd = sub.add_parser("find-drawio", help="Locate draw.io desktop CLI executable")
    c_fnd.set_defaults(func=cmd_find_drawio)

    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
