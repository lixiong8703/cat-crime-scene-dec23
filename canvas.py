"""Tiny deterministic raster canvas (stdlib only).

Draws vector shapes at 2x supersampling into an RGB buffer, then
downsamples and writes a 1024x1024 PNG. No randomness, no assets.
"""
import math
import struct
import zlib

SS = 2
W = H = 1024
CW = W * SS


def C(hexs):
    return bytes((int(hexs[1:3], 16), int(hexs[3:5], 16), int(hexs[5:7], 16)))


class Canvas:
    def __init__(self, bg):
        self.px = bytearray(bg * (CW * CW))

    def _row(self, y, x0, x1, col, alpha=255):
        if y < 0 or y >= CW:
            return
        x0 = max(0, x0)
        x1 = min(CW - 1, x1)
        if x1 < x0:
            return
        i = (y * CW + x0) * 3
        n = x1 - x0 + 1
        if alpha >= 255:
            self.px[i:i + n * 3] = col * n
        else:
            a = alpha / 255.0
            b = 1.0 - a
            px = self.px
            for k in range(n):
                j = i + k * 3
                px[j] = int(px[j] * b + col[0] * a)
                px[j + 1] = int(px[j + 1] * b + col[1] * a)
                px[j + 2] = int(px[j + 2] * b + col[2] * a)

    def rect(self, x, y, w, h, col, alpha=255):
        for yy in range(int(y * SS), int((y + h) * SS)):
            self._row(yy, int(x * SS), int((x + w) * SS) - 1, col, alpha)

    def ellipse(self, cx, cy, rx, ry, col, alpha=255):
        for yy in range(int((cy - ry) * SS), int((cy + ry) * SS) + 1):
            fy = (yy / SS - cy) / ry
            if abs(fy) > 1:
                continue
            dx = rx * math.sqrt(1 - fy * fy)
            self._row(yy, int((cx - dx) * SS), int((cx + dx) * SS), col, alpha)

    def disc(self, cx, cy, r, col, alpha=255):
        self.ellipse(cx, cy, r, r, col, alpha)

    def poly(self, pts, col, alpha=255):
        ys = [p[1] for p in pts]
        for yy in range(int(min(ys) * SS), int(max(ys) * SS) + 1):
            fy = yy / SS
            xs = []
            for i in range(len(pts)):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % len(pts)]
                if (y1 <= fy < y2) or (y2 <= fy < y1):
                    xs.append(x1 + (fy - y1) * (x2 - x1) / (y2 - y1))
            xs.sort()
            for k in range(0, len(xs) - 1, 2):
                self._row(yy, int(xs[k] * SS), int(xs[k + 1] * SS), col, alpha)

    def line(self, x1, y1, x2, y2, width, col, alpha=255):
        """Thick line with round caps (stamped discs along the segment)."""
        dist = math.hypot(x2 - x1, y2 - y1)
        steps = max(1, int(dist * SS / 2))
        r = width / 2.0
        for i in range(steps + 1):
            t = i / steps
            self.disc(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, r, col, alpha)

    def path(self, pts, width, col, alpha=255):
        for i in range(len(pts) - 1):
            self.line(pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1],
                      width, col, alpha)

    def bezier(self, p0, p1, p2, width, col, alpha=255, taper=1.0):
        """Quadratic bezier stroke, width tapering to width*taper at end."""
        steps = 60
        prev = p0
        for i in range(1, steps + 1):
            t = i / steps
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
            w = width * (1 - t + t * taper)
            self.line(prev[0], prev[1], x, y, w, col, alpha)
            prev = (x, y)

    def arc(self, cx, cy, rx, ry, a0, a1, width, col, alpha=255):
        steps = max(8, int(abs(a1 - a0) * 40))
        prev = None
        for i in range(steps + 1):
            a = a0 + (a1 - a0) * i / steps
            p = (cx + rx * math.cos(a), cy + ry * math.sin(a))
            if prev:
                self.line(prev[0], prev[1], p[0], p[1], width, col, alpha)
            prev = p

    # -- outlined variants: ink underlay slightly larger, then fill --
    def oellipse(self, cx, cy, rx, ry, col, ink, ow=5):
        self.ellipse(cx, cy, rx + ow, ry + ow, ink)
        self.ellipse(cx, cy, rx, ry, col)

    def opoly(self, pts, col, ink, ow=9):
        self.poly(pts, col)
        self.path(list(pts) + [pts[0]], ow, ink)

    def save_png(self, path):
        # downsample 2x (box filter) to 1024x1024
        out = bytearray(W * H * 3)
        px = self.px
        for y in range(H):
            src = (2 * y) * CW * 3
            dst = y * W * 3
            for x in range(W):
                i = src + 2 * x * 3
                j = i + CW * 3
                o = dst + x * 3
                out[o] = (px[i] + px[i + 3] + px[j] + px[j + 3]) >> 2
                out[o + 1] = (px[i + 1] + px[i + 4] + px[j + 1] + px[j + 4]) >> 2
                out[o + 2] = (px[i + 2] + px[i + 5] + px[j + 2] + px[j + 5]) >> 2
        raw = bytearray()
        stride = W * 3
        for y in range(H):
            raw.append(0)
            raw += out[y * stride:(y + 1) * stride]

        def chunk(tag, data):
            c = struct.pack(">I", len(data)) + tag + data
            return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

        png = (b"\x89PNG\r\n\x1a\n"
               + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
               + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
               + chunk(b"IEND", b""))
        with open(path, "wb") as f:
            f.write(png)
        return len(png)
