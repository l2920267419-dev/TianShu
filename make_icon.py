# -*- coding: utf-8 -*-
"""生成「天枢」应用图标：黑曜石底 + 黄铜北极星。

纯标准库，4 倍超采样做抗锯齿；输出多尺寸 ICO 和一张 PNG 预览。
"""
import math
import struct
import zlib
from pathlib import Path

OUT = Path(__file__).with_name("app.ico")
PREVIEW = Path(__file__).with_name("icon_preview.png")
SIZES = [256, 128, 64, 48, 32, 24, 16]
SS = 4


def clamp(v, lo=0.0, hi=1.0):
    return lo if v < lo else hi if v > hi else v


def lerp(a, b, t):
    return a + (b - a) * t


def rounded_sdf(x, y, w, h, r):
    """圆角矩形的有符号距离：内部为负，外部为正。"""
    qx = abs(x - w / 2) - (w / 2 - r)
    qy = abs(y - h / 2) - (h / 2 - r)
    return math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - r


def point_in_poly(x, y, pts):
    inside = False
    j = len(pts) - 1
    for i in range(len(pts)):
        xi, yi = pts[i]
        xj, yj = pts[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def star_vertices(n):
    """八芒星：四个长主方向 + 四个短斜方向，带内凹缺口。"""
    cx = cy = n / 2
    pts = []
    for i in range(16):
        ang = -math.pi / 2 + i * math.pi / 8
        if i % 4 == 0:
            rad = n * 0.335
        elif i % 2 == 0:
            rad = n * 0.165
        else:
            rad = n * 0.066
        pts.append((cx + math.cos(ang) * rad, cy + math.sin(ang) * rad))
    return pts


def diamond_vertices(n):
    cx = cy = n / 2
    rad = n * 0.043
    return [(cx, cy - rad), (cx + rad, cy), (cx, cy + rad), (cx - rad, cy)]


def render(size, ss=SS):
    n = size * ss
    margin = n * 0.052
    box = n - margin * 2
    rx = n * 0.235
    border = n * 0.006
    star = star_vertices(n)
    diamond = diamond_vertices(n)
    px = bytearray(n * n * 4)
    cx = cy = n / 2

    for y in range(n):
        fy = y + 0.5
        for x in range(n):
            fx = x + 0.5
            sdf = rounded_sdf(fx - margin, fy - margin, box, box, rx)
            if sdf > 0:
                continue

            # 黑曜石底：左上偏暖，右下近黑
            t = clamp(fx / n * 0.56 + fy / n * 0.44)
            r = int(lerp(25, 5, t))
            g = int(lerp(23, 6, t))
            b = int(lerp(20, 9, t))
            glow = max(0.0, 1 - math.hypot(fx - cx, fy - cy) / (n * 0.63))
            glow *= glow
            r = min(255, r + int(16 * glow))
            g = min(255, g + int(12 * glow))
            b = min(255, b + int(7 * glow))

            # 极细黄铜边，沿圆角轮廓
            if sdf > -border:
                edge = 0.72 + 0.2 * clamp((fy - margin) / box)
                r = int(r * (1 - edge * 0.82) + 202 * edge * 0.82)
                g = int(g * (1 - edge * 0.82) + 160 * edge * 0.82)
                b = int(b * (1 - edge * 0.82) + 105 * edge * 0.82)

            # 外围轨道
            dist = math.hypot(fx - cx, fy - cy)
            ring_r = n * 0.365
            if abs(dist - ring_r) <= n * 0.006:
                a = 0.58
                r = int(r * (1 - a) + 190 * a)
                g = int(g * (1 - a) + 146 * a)
                b = int(b * (1 - a) + 88 * a)

            # 黄铜星体：左上受光，右下压暗
            if point_in_poly(fx, fy, star):
                u = (fx - cx) / (n * 0.335)
                v = (fy - cy) / (n * 0.335)
                lit = clamp(0.58 - 0.32 * u - 0.4 * v)
                r = int(lerp(122, 248, lit))
                g = int(lerp(74, 216, lit))
                b = int(lerp(34, 162, lit))
                spec = clamp(1 - math.hypot(u + 0.34, v + 0.45) / 0.8)
                r = min(255, r + int(27 * spec * spec))
                g = min(255, g + int(20 * spec * spec))
                b = min(255, b + int(8 * spec * spec))

            # 星心压一块黑曜石菱形，增加层次且不抢 16px 的识别
            if point_in_poly(fx, fy, diamond):
                r, g, b = 9, 10, 11

            i = (y * n + x) * 4
            px[i:i + 4] = bytes((r, g, b, 255))

    # 降采样
    out = bytearray(size * size * 4)
    area = ss * ss
    for y in range(size):
        for x in range(size):
            rs = gs = bs = a = 0
            for dy in range(ss):
                base = ((y * ss + dy) * n + x * ss) * 4
                for dx in range(ss):
                    i = base + dx * 4
                    rs += px[i]
                    gs += px[i + 1]
                    bs += px[i + 2]
                    a += px[i + 3]
            o = (y * size + x) * 4
            out[o:o + 4] = bytes((rs // area, gs // area, bs // area, a // area))
    return bytes(out)


def png_bytes(size, rgba):
    raw = b"".join(b"\x00" + rgba[y * size * 4:(y + 1) * size * 4] for y in range(size))

    def chunk(tag, data):
        return (struct.pack(">I", len(data)) + tag + data
                + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def build_ico():
    blobs = []
    for size in SIZES:
        blobs.append((size, png_bytes(size, render(size))))
    count = len(blobs)
    header = struct.pack("<HHH", 0, 1, count)
    offset = 6 + 16 * count
    entries = b""
    body = b""
    for size, data in blobs:
        dim = 0 if size >= 256 else size
        entries += struct.pack("<BBBBHHII", dim, dim, 0, 0, 1, 32, len(data), offset)
        offset += len(data)
        body += data
    OUT.write_bytes(header + entries + body)
    PREVIEW.write_bytes(png_bytes(512, render(512, 2)))
    return OUT, SIZES


if __name__ == "__main__":
    path, sizes = build_ico()
    print("icon ->", path, sizes, path.stat().st_size, "bytes")
    print("preview ->", PREVIEW, PREVIEW.stat().st_size, "bytes")
