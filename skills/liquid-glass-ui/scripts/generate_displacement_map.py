#!/usr/bin/env python3
"""Generate Snell's-law RGBA PNG displacement maps and SVG filters for Web Liquid Glass UI.

Standard library only (no Pillow/NumPy required).
Encodes X displacement in the Red channel and Y displacement in the Green channel
(128 = zero displacement, Alpha = 255 fixed to prevent premultiplied-alpha dark rings).
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import struct
import zlib


def clamp(val: float, lo: float, hi: float) -> float:
    return lo if val < lo else (hi if val > hi else val)


def bezel_height_and_slope(t: float, profile: str) -> tuple[float, float]:
    """Return normalized height h(t) and derivative dh/dt for t in (0, 1)."""
    t = clamp(t, 1e-4, 1.0 - 1e-4)
    u = 1.0 - t
    if profile == "circle":
        h = math.sqrt(max(1e-8, 1.0 - u * u))
        dh = u / h
        return h, dh
    if profile == "lip":
        phase = t * math.pi * 1.15
        norm = math.sin(math.pi * 0.5)
        h = math.sin(min(phase, math.pi * 0.85)) / norm
        dh = (math.pi * 1.15 * math.cos(phase)) / norm
        taper = 1.0 - t * t
        return h, dh * taper
    # squircle (default)
    inner = max(1e-8, 1.0 - (u ** 4))
    h = inner ** 0.25
    dh = (u ** 3) / (inner ** 0.75)
    return h, dh


def rounded_rect_inward_distance_and_dir(
    x: float, y: float, width: float, height: float, radius: float
) -> tuple[float, float, float]:
    """Return (inward_distance, inward_dir_x, inward_dir_y) for point (x, y)."""
    cx = width * 0.5
    cy = height * 0.5
    hx = width * 0.5 - radius
    hy = height * 0.5 - radius

    px = x - cx
    py = y - cy
    ax = abs(px) - hx
    ay = abs(py) - hy

    sx = 1.0 if px >= 0.0 else -1.0
    sy = 1.0 if py >= 0.0 else -1.0

    if ax > 0.0 and ay > 0.0:
        dist_corner = math.hypot(ax, ay)
        sdf = dist_corner - radius
        if dist_corner > 1e-6:
            out_x = (ax / dist_corner) * sx
            out_y = (ay / dist_corner) * sy
        else:
            out_x, out_y = sx * 0.70710678, sy * 0.70710678
    else:
        if ax > ay:
            sdf = ax - radius
            out_x, out_y = sx, 0.0
        else:
            sdf = ay - radius
            out_x, out_y = 0.0, sy

    inward_dist = -sdf
    return inward_dist, -out_x, -out_y


def refract_offset(slope: float, ior: float, depth_px: float) -> float:
    """Compute lateral ray displacement using 2D Snell's law (air n1=1.0 -> glass n2=ior)."""
    if abs(slope) < 1e-6:
        return 0.0
    theta_i = math.atan(slope)
    sin_i = math.sin(theta_i)
    sin_r = clamp(sin_i / ior, -0.999, 0.999)
    theta_r = math.asin(sin_r)
    deflection = theta_i - theta_r
    return math.tan(deflection) * depth_px


def encode_png_rgba(width: int, height: int, rgba_rows: list[bytes]) -> bytes:
    """Encode raw RGBA rows into a valid PNG byte stream using stdlib only."""

    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    raw = b"".join(b"\x00" + row for row in rgba_rows)
    compressed = zlib.compress(raw, level=9)
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", compressed)
        + chunk(b"IEND", b"")
    )


def build_displacement_map(
    width: int,
    height: int,
    radius: float,
    bezel: float,
    profile: str = "squircle",
    ior: float = 1.5,
    thickness: float = 1.0,
) -> tuple[str, float]:
    """Return (png_data_uri, recommended_svg_scale)."""
    max_r = min(width, height) * 0.5
    radius = clamp(radius, 0.0, max_r)
    bezel = clamp(bezel, 1.0, max_r)
    depth_px = bezel * thickness

    vectors: list[list[tuple[float, float]]] = []
    max_abs = 1e-6

    for iy in range(height):
        y = iy + 0.5
        row_vecs: list[tuple[float, float]] = []
        for ix in range(width):
            x = ix + 0.5
            d, in_x, in_y = rounded_rect_inward_distance_and_dir(x, y, width, height, radius)
            if d <= 0.0 or d >= bezel:
                row_vecs.append((0.0, 0.0))
                continue
            t = d / bezel
            h, dh_dt = bezel_height_and_slope(t, profile)
            slope = dh_dt * thickness
            local_depth = depth_px * max(0.15, h)
            shift = refract_offset(slope, ior, local_depth)
            dx = in_x * shift
            dy = in_y * shift
            max_abs = max(max_abs, abs(dx), abs(dy))
            row_vecs.append((dx, dy))
        vectors.append(row_vecs)

    scale = round(max_abs * 2.0, 2)
    rgba_rows: list[bytes] = []
    for row_vecs in vectors:
        buf = bytearray(width * 4)
        offset = 0
        for dx, dy in row_vecs:
            nx = clamp(dx / max_abs, -1.0, 1.0)
            ny = clamp(dy / max_abs, -1.0, 1.0)
            r = int(round(128.0 + nx * 127.0))
            g = int(round(128.0 + ny * 127.0))
            buf[offset] = int(clamp(r, 0, 255))
            buf[offset + 1] = int(clamp(g, 0, 255))
            buf[offset + 2] = 128
            buf[offset + 3] = 255
            offset += 4
        rgba_rows.append(bytes(buf))

    png_bytes = encode_png_rgba(width, height, rgba_rows)
    b64 = base64.b64encode(png_bytes).decode("ascii")
    return f"data:image/png;base64,{b64}", scale


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate Snell's-law SVG feDisplacementMap assets for Liquid Glass UI."
    )
    parser.add_argument("--width", type=int, default=240, help="Element width in CSS px")
    parser.add_argument("--height", type=int, default=52, help="Element height in CSS px")
    parser.add_argument("--radius", type=float, default=26.0, help="Corner radius in CSS px")
    parser.add_argument("--bezel", type=float, default=14.0, help="Curved bezel width in CSS px")
    parser.add_argument(
        "--profile",
        choices=["squircle", "circle", "lip"],
        default="squircle",
        help="Bezel curvature profile",
    )
    parser.add_argument("--ior", type=float, default=1.5, help="Refractive index (glass=1.5)")
    parser.add_argument("--thickness", type=float, default=1.0, help="Relative optical thickness")
    parser.add_argument("--filter-id", default="lg-pill-refract", help="SVG filter id")
    parser.add_argument(
        "--format",
        choices=["svg", "data-uri", "json"],
        default="svg",
        help="Output format",
    )
    args = parser.parse_args()

    data_uri, scale = build_displacement_map(
        width=args.width,
        height=args.height,
        radius=args.radius,
        bezel=args.bezel,
        profile=args.profile,
        ior=args.ior,
        thickness=args.thickness,
    )

    if args.format == "data-uri":
        print(data_uri)
        return

    if args.format == "json":
        print(
            json.dumps(
                {
                    "filterId": args.filter_id,
                    "width": args.width,
                    "height": args.height,
                    "radius": args.radius,
                    "bezel": args.bezel,
                    "profile": args.profile,
                    "scale": scale,
                    "dataUri": data_uri,
                },
                indent=2,
            )
        )
        return

    svg = f"""<svg width="0" height="0" aria-hidden="true" style="position:absolute;pointer-events:none">
  <defs>
    <filter id="{args.filter_id}" primitiveUnits="userSpaceOnUse" x="0" y="0" width="{args.width}" height="{args.height}" color-interpolation-filters="sRGB">
      <feImage href="{data_uri}" result="dispMap" x="0" y="0" width="{args.width}" height="{args.height}" />
      <feDisplacementMap in="SourceGraphic" in2="dispMap" scale="{scale}" xChannelSelector="R" yChannelSelector="G" />
    </filter>
  </defs>
</svg>"""
    print(svg)


if __name__ == "__main__":
    main()
