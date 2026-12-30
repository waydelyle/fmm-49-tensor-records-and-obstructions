#!/usr/bin/env python3
"""
Reproducible figure generator for Exact Matrix Multiplication Tensor Records
(51 Certified Schemes), Cyclic Pair-Trace Histograms, and Mod-4 Obstruction
Certificate (v1.0.2).

Reads data/FINAL_PORTFOLIO.json directly (zero hardcoded paths) and generates:
  - figures/fig1_world_records_overview.png
  - figures/fig2_obstructions_and_synthesis.png

Uses macOS CoreGraphics (via swift) for crisp anti-aliased vector rendering,
followed by pure-Python adaptive 256-color PNG-8 palette optimization with
zlib level-9 compression so both figures remain visually sharp and compact.
All validation checks use explicit exceptions so they remain enforced under
`python3 -O`.

Usage:
  python3 figures/make_figures.py
"""

import pathlib
import struct
import subprocess
import tempfile
import zlib


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def _png_chunk(tag: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(tag + payload) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", crc)


def _decode_png_rgba(png_bytes: bytes) -> tuple[int, int, bytes]:
    """Decode an uncompressed/filtered 8-bit RGB or RGBA PNG into raw RGBA bytes."""
    _require(png_bytes[:8] == b"\x89PNG\r\n\x1a\n", "Invalid PNG signature")
    pos = 8
    width = height = bit_depth = color_type = 0
    idat = bytearray()
    while pos < len(png_bytes):
        length = struct.unpack(">I", png_bytes[pos : pos + 4])[0]
        ctype = png_bytes[pos + 4 : pos + 8]
        data = png_bytes[pos + 8 : pos + 8 + length]
        pos += 12 + length
        if ctype == b"IHDR":
            width, height, bit_depth, color_type = struct.unpack(">IIBB", data[:10])
        elif ctype == b"IDAT":
            idat.extend(data)
        elif ctype == b"IEND":
            break
    _require(
        bit_depth == 8 and color_type in (2, 6),
        f"Unexpected PNG format: {bit_depth}/{color_type}",
    )
    bpp = 3 if color_type == 2 else 4
    stride = width * bpp
    raw = zlib.decompress(bytes(idat))
    out = bytearray(width * height * bpp)

    def paeth(a: int, b: int, c: int) -> int:
        p = a + b - c
        pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
        if pa <= pb and pa <= pc:
            return a
        return b if pb <= pc else c

    in_off = 0
    for y in range(height):
        flt = raw[in_off]
        in_off += 1
        row_off = y * stride
        prev_off = (y - 1) * stride
        for x in range(stride):
            v = raw[in_off + x]
            a = out[row_off + x - bpp] if x >= bpp else 0
            b = out[prev_off + x] if y > 0 else 0
            c = out[prev_off + x - bpp] if (y > 0 and x >= bpp) else 0
            if flt == 0:
                val = v
            elif flt == 1:
                val = (v + a) & 0xFF
            elif flt == 2:
                val = (v + b) & 0xFF
            elif flt == 3:
                val = (v + ((a + b) >> 1)) & 0xFF
            elif flt == 4:
                val = (v + paeth(a, b, c)) & 0xFF
            else:
                raise RuntimeError(f"Unknown PNG filter {flt}")
            out[row_off + x] = val
        in_off += stride

    if bpp == 4:
        return width, height, bytes(out)
    rgba = bytearray(width * height * 4)
    for i in range(width * height):
        rgba[4 * i : 4 * i + 3] = out[3 * i : 3 * i + 3]
        rgba[4 * i + 3] = 255
    return width, height, bytes(rgba)


def optimize_png_palette(path: pathlib.Path, max_bytes: int = 180000) -> int:
    """Quantize clean vector PNG into an optimal 256-color indexed PNG-8."""
    raw_png = path.read_bytes()
    if len(raw_png) <= max_bytes:
        return len(raw_png)
    w, h, rgba = _decode_png_rgba(raw_png)

    exact_counts: dict[tuple[int, int, int], int] = {}
    mv = memoryview(rgba)
    for i in range(0, len(mv), 4):
        rgb = (mv[i], mv[i + 1], mv[i + 2])
        exact_counts[rgb] = exact_counts.get(rgb, 0) + 1

    if len(exact_counts) <= 256:
        palette = list(exact_counts.keys())
    else:
        items = list(exact_counts.items())

        def split_box(box: list[tuple[tuple[int, int, int], int]]) -> tuple[list, list]:
            rs = [c[0] for c, _ in box]
            gs = [c[1] for c, _ in box]
            bs = [c[2] for c, _ in box]
            ranges = (max(rs) - min(rs), max(gs) - min(gs), max(bs) - min(bs))
            ch = ranges.index(max(ranges))
            box.sort(key=lambda it: it[0][ch])
            total_w = sum(wt for _, wt in box)
            acc = 0
            cut = 1
            for idx, (_, wt) in enumerate(box):
                acc += wt
                if acc >= total_w // 2:
                    cut = max(1, min(len(box) - 1, idx + 1))
                    break
            return box[:cut], box[cut:]

        items.sort(key=lambda it: -it[1])
        pinned = [c for c, _ in items[:32]]
        rest = items[32:]
        boxes = [rest]
        while len(boxes) < 224:
            best_idx = -1
            best_score = -1.0
            for bi, bx in enumerate(boxes):
                if len(bx) <= 1:
                    continue
                rs = [c[0] for c, _ in bx]
                gs = [c[1] for c, _ in bx]
                bs = [c[2] for c, _ in bx]
                rng = max(max(rs) - min(rs), max(gs) - min(gs), max(bs) - min(bs))
                score = rng * (len(bx) ** 0.5)
                if score > best_score:
                    best_score = score
                    best_idx = bi
            if best_idx < 0:
                break
            b1, b2 = split_box(boxes.pop(best_idx))
            boxes.append(b1)
            boxes.append(b2)
        palette = list(pinned)
        for bx in boxes:
            tw = sum(wt for _, wt in bx)
            r = round(sum(c[0] * wt for c, wt in bx) / tw)
            g = round(sum(c[1] * wt for c, wt in bx) / tw)
            b = round(sum(c[2] * wt for c, wt in bx) / tw)
            palette.append((r, g, b))

    pal_map: dict[tuple[int, int, int], int] = {}
    pal_exact = {c: idx for idx, c in enumerate(palette)}
    for rgb in exact_counts:
        if rgb in pal_exact:
            pal_map[rgb] = pal_exact[rgb]
        else:
            r, g, b = rgb
            best_i = 0
            best_d = 10**9
            for pi, (pr, pg, pb) in enumerate(palette):
                d = (r - pr) * (r - pr) + (g - pg) * (g - pg) + (b - pb) * (b - pb)
                if d < best_d:
                    best_d = d
                    best_i = pi
            pal_map[rgb] = best_i

    indexed = bytearray(h * (w + 1))
    out_pos = 0
    in_pos = 0
    for _y in range(h):
        indexed[out_pos] = 0
        out_pos += 1
        for _x in range(w):
            indexed[out_pos] = pal_map[(mv[in_pos], mv[in_pos + 1], mv[in_pos + 2])]
            out_pos += 1
            in_pos += 4

    plte = bytearray()
    for r, g, b in palette:
        plte.extend((r, g, b))

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 3, 0, 0, 0)
    idat = zlib.compress(bytes(indexed), level=9)
    final_png = (
        b"\x89PNG\r\n\x1a\n"
        + _png_chunk(b"IHDR", ihdr)
        + _png_chunk(b"PLTE", bytes(plte))
        + _png_chunk(b"IDAT", idat)
        + _png_chunk(b"IEND", b"")
    )
    path.write_bytes(final_png)
    return len(final_png)


SWIFT_RENDERER = r"""
import Foundation
import AppKit
import CoreGraphics

let args = CommandLine.arguments
guard args.count >= 3 else {
    fputs("Usage: swift renderer.swift <portfolio.json> <out_dir>\n", stderr)
    exit(2)
}
let portfolioPath = args[1]
let outDir = args[2]
let data = try Data(contentsOf: URL(fileURLWithPath: portfolioPath))
let root = try JSONSerialization.jsonObject(with: data) as! [String: Any]
let records = root["global_schemes"] as! [[String: Any]]
let summary = root["summary"] as! [String: Any]

func makeContext(width: Int, height: Int) -> (CGContext, NSBitmapImageRep) {
    let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil,
        pixelsWide: width,
        pixelsHigh: height,
        bitsPerSample: 8,
        samplesPerPixel: 4,
        hasAlpha: true,
        isPlanar: false,
        colorSpaceName: .deviceRGB,
        bytesPerRow: 0,
        bitsPerPixel: 0
    )!
    let ctx = NSGraphicsContext(bitmapImageRep: rep)!.cgContext
    ctx.translateBy(x: 0, y: CGFloat(height))
    ctx.scaleBy(x: 1, y: -1)
    ctx.setFillColor(CGColor(red: 0.985, green: 0.988, blue: 0.994, alpha: 1.0))
    ctx.fill(CGRect(x: 0, y: 0, width: width, height: height))
    return (ctx, rep)
}

func savePNG(_ rep: NSBitmapImageRep, to path: String) throws {
    let pngData = rep.representation(using: .png, properties: [:])!
    try pngData.write(to: URL(fileURLWithPath: path))
}

func drawText(_ ctx: CGContext, _ text: String, x: CGFloat, y: CGFloat, size: CGFloat,
              bold: Bool = false,
              color: NSColor = NSColor(calibratedRed: 0.12, green: 0.15, blue: 0.20, alpha: 1.0),
              align: NSTextAlignment = .left, maxWidth: CGFloat = 1000) {
    NSGraphicsContext.saveGraphicsState()
    let nsCtx = NSGraphicsContext(cgContext: ctx, flipped: true)
    NSGraphicsContext.current = nsCtx
    let font = bold ? NSFont.systemFont(ofSize: size, weight: .bold) : NSFont.systemFont(ofSize: size, weight: .regular)
    let para = NSMutableParagraphStyle()
    para.alignment = align
    para.lineSpacing = 2.0
    let attrs: [NSAttributedString.Key: Any] = [
        .font: font,
        .foregroundColor: color,
        .paragraphStyle: para
    ]
    let str = NSAttributedString(string: text, attributes: attrs)
    var drawX = x
    if align == .right { drawX = x - maxWidth }
    else if align == .center { drawX = x - maxWidth / 2.0 }
    str.draw(in: CGRect(x: drawX, y: y, width: maxWidth, height: 140))
    NSGraphicsContext.restoreGraphicsState()
}

func ringColor(_ ring: String) -> CGColor {
    switch ring {
    case "ZT":     return CGColor(red: 0.06, green: 0.58, blue: 0.40, alpha: 1.0)
    case "Z":      return CGColor(red: 0.14, green: 0.44, blue: 0.84, alpha: 1.0)
    case "Z[1/2]": return CGColor(red: 0.86, green: 0.48, blue: 0.10, alpha: 1.0)
    default:       return CGColor(red: 0.48, green: 0.28, blue: 0.74, alpha: 1.0)
    }
}

func drawRoundedRect(_ ctx: CGContext, rect: CGRect, radius: CGFloat, fill: CGColor?, stroke: CGColor?, lineWidth: CGFloat = 1.2) {
    let path = CGPath(roundedRect: rect, cornerWidth: radius, cornerHeight: radius, transform: nil)
    ctx.addPath(path)
    if let f = fill, let s = stroke {
        ctx.setFillColor(f); ctx.setStrokeColor(s); ctx.setLineWidth(lineWidth)
        ctx.drawPath(using: .fillStroke)
    } else if let f = fill {
        ctx.setFillColor(f); ctx.fillPath()
    } else if let s = stroke {
        ctx.setStrokeColor(s); ctx.setLineWidth(lineWidth); ctx.strokePath()
    }
}

// =========================================================================
// FIGURE 1: Competitive Ledger & Surviving Global Matrix Multiplication Records
// =========================================================================
do {
    let W = 1800, H = 1140
    let (ctx, rep) = makeContext(width: W, height: H)

    // Header banner
    drawRoundedRect(ctx, rect: CGRect(x: 36, y: 24, width: W - 72, height: 90), radius: 11,
                    fill: CGColor(red: 0.09, green: 0.14, blue: 0.24, alpha: 1.0), stroke: nil)
    drawText(ctx, "Exact Matrix Multiplication Tensor Improvements (51 Certified Schemes, v1.0.2)",
             x: 60, y: 38, size: 25.5, bold: true, color: .white, maxWidth: 1680)
    drawText(ctx, "42 strict global improvements at release (Dec 29) | 39 surviving strict global records live (Dec 30) | 499,664,263 exact Brent eqs (0 errors)",
             x: 60, y: 76, size: 14.2, bold: false,
             color: NSColor(calibratedRed: 0.80, green: 0.87, blue: 0.96, alpha: 1.0), maxWidth: 1680)

    // KPI Cards Row
    let relN = summary["strict_global_improvements_at_release_dec29"] as! Int
    let liveN = summary["strict_global_records_live_dec30"] as! Int
    let relSaveB = summary["strict_winner_mults_saved_release_benchmark"] as! Int
    let relSaveL = summary["strict_winner_mults_saved_release_loo"] as! Int
    let liveSaveB = summary["strict_winner_mults_saved_live_dec30_benchmark"] as! Int
    let liveSaveL = summary["strict_winner_mults_saved_live_dec30_loo"] as! Int
    let kpis: [(String, String, CGColor)] = [
        ("\(relN) Rel. / \(liveN) Live", "Strict Global Records (+3 Ring-Specific ZT)", CGColor(red: 0.06, green: 0.58, blue: 0.40, alpha: 1.0)),
        ("-\(relSaveB) / -\(liveSaveB) Mults", "Strict-Winner Savings (-\(relSaveL) / -\(liveSaveL) LOO)", CGColor(red: 0.14, green: 0.44, blue: 0.84, alpha: 1.0)),
        ("7 Pre-Rel. / 3 Dec 30", "Putumbaka 02e49b74 (6 Lower, 1 Tie) + compxed Ties", CGColor(red: 0.84, green: 0.34, blue: 0.16, alpha: 1.0)),
        ("51 Certs / 499.7M", "Exact Brent Equations Certified (0 Mismatches)", CGColor(red: 0.48, green: 0.28, blue: 0.74, alpha: 1.0))
    ]
    let cardW: CGFloat = 414
    for (idx, kpi) in kpis.enumerated() {
        let cx = 36 + CGFloat(idx) * (cardW + 24)
        drawRoundedRect(ctx, rect: CGRect(x: cx, y: 130, width: cardW, height: 80), radius: 10,
                        fill: CGColor(red: 0.96, green: 0.97, blue: 0.99, alpha: 1.0),
                        stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
        drawRoundedRect(ctx, rect: CGRect(x: cx, y: 130, width: 8, height: 80), radius: 3, fill: kpi.2, stroke: nil)
        drawText(ctx, kpi.0, x: cx + 20, y: 142, size: 23, bold: true,
                 color: NSColor(calibratedRed: 0.10, green: 0.13, blue: 0.20, alpha: 1.0), maxWidth: cardW - 30)
        drawText(ctx, kpi.1, x: cx + 20, y: 176, size: 13.0, bold: false,
                 color: NSColor(calibratedRed: 0.35, green: 0.40, blue: 0.48, alpha: 1.0), maxWidth: cardW - 30)
    }

    // Legend row
    let liveRings = summary["live_39_ring_counts"] as! [String: Int]
    let relRings = summary["release_42_ring_counts"] as! [String: Int]
    let legendItems: [(String, String)] = [
        ("ZT", "Pure Ternary ZT (\(relRings["ZT"]!) rel., 3 ring-ZT)"),
        ("Z", "Pure Integer Z (\(liveRings["Z"]!) live / \(relRings["Z"]!) rel.)"),
        ("Z[1/2]", "Pure Dyadic Z[1/2] (\(liveRings["Z[1/2]"]!) live / \(relRings["Z[1/2]"]!) rel.)"),
        ("Q", "Exact Rational Q (\(liveRings["Q"]!) live / \(relRings["Q"]!) rel.)")
    ]
    var lx: CGFloat = 46
    for (rk, lbl) in legendItems {
        drawRoundedRect(ctx, rect: CGRect(x: lx, y: 228, width: 17, height: 17), radius: 4, fill: ringColor(rk), stroke: nil)
        drawText(ctx, lbl, x: lx + 24, y: 226, size: 13.8, bold: true,
                 color: NSColor(calibratedRed: 0.20, green: 0.24, blue: 0.30, alpha: 1.0), maxWidth: 335)
        lx += 348
    }
    drawText(ctx, "69.2% integer / dyadic (live 39)", x: CGFloat(W - 44), y: 227, size: 13.5, bold: true,
             color: NSColor(calibratedRed: 0.06, green: 0.48, blue: 0.34, alpha: 1.0), align: .right, maxWidth: 310)

    // Panel A (Left): All 9 Classic <= 16 Competitive Ledger + 3 Ring-ZT Summary
    let pA = CGRect(x: 36, y: 262, width: 816, height: 846)
    drawRoundedRect(ctx, rect: pA, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "A. All 9 Classic (<= 16) Archived Schemes: Competitive Ledger",
             x: pA.minX + 22, y: pA.minY + 18, size: 18.5, bold: true, maxWidth: 770)
    drawText(ctx, "Includes Putumbaka (02e49b74, Dec 29 22:00 UTC) & compxed (f69b65c6, Dec 30)",
             x: pA.minX + 22, y: pA.minY + 45, size: 13.0, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 770)

    struct ClassicRow {
        let fmt: String
        let ring: String
        let badge: String
        let badgeColor: CGColor
        let line1: String
        let line2: String
    }
    let cRows: [ClassicRow] = [
        ClassicRow(fmt: "4x11x13", ring: "Z[1/2]", badge: "STRICT LIVE",
                   badgeColor: CGColor(red: 0.06, green: 0.56, blue: 0.38, alpha: 1.0),
                   line1: "Rank 395 vs 396 expanded Dec 29 & live Dec 30 (-1)",
                   line2: "omega: 2.82625 -> 2.82505 | 327,184 exact Brent equations"),
        ClassicRow(fmt: "5x7x14", ring: "ZT", badge: "TIE DEC 30",
                   badgeColor: CGColor(red: 0.14, green: 0.44, blue: 0.84, alpha: 1.0),
                   line1: "Rank 346 vs 349 at release (-3 global / -5 ZT); tied compxed Dec 30",
                   line2: "Connected 346/346/346; compxed SOURCES.md acknowledges Lyle"),
        ClassicRow(fmt: "7x9x13", ring: "ZT", badge: "STRICT ZT",
                   badgeColor: CGColor(red: 0.06, green: 0.52, blue: 0.56, alpha: 1.0),
                   line1: "Rank 559 vs 563 ZT (-4 ZT); superseded globally by Putumbaka 557",
                   line2: "Retained as ring-specific pure-ternary record (valid over every ring)"),
        ClassicRow(fmt: "8x11x14", ring: "Z[1/2]", badge: "PRIOR TIE",
                   badgeColor: CGColor(red: 0.72, green: 0.48, blue: 0.10, alpha: 1.0),
                   line1: "Rank 796 tied Putumbaka 796 pre-release (orig. bench 798)",
                   line2: "sriputumbaka/fmm-verified-table commit 02e49b74 (Dec 29 22:00 UTC)"),
        ClassicRow(fmt: "5x13x15", ring: "Z[1/2]", badge: "SUPERSEDED",
                   badgeColor: CGColor(red: 0.76, green: 0.24, blue: 0.22, alpha: 1.0),
                   line1: "Rank 667 vs Putumbaka 666 pre-release (orig. bench 671)",
                   line2: "sriputumbaka/fmm-verified-table commit 02e49b74 (dyadic)"),
        ClassicRow(fmt: "7x12x16", ring: "Q", badge: "SUPERSEDED",
                   badgeColor: CGColor(red: 0.76, green: 0.24, blue: 0.22, alpha: 1.0),
                   line1: "Rank 870 vs Putumbaka 868 pre-release (orig. bench 872)",
                   line2: "sriputumbaka/fmm-verified-table commit 02e49b74 (dyadic)"),
        ClassicRow(fmt: "9x11x13", ring: "Z[1/2]", badge: "SUPERSEDED",
                   badgeColor: CGColor(red: 0.76, green: 0.24, blue: 0.22, alpha: 1.0),
                   line1: "Rank 830 vs Putumbaka 828 pre-release (orig. bench 831)",
                   line2: "sriputumbaka/fmm-verified-table commit 02e49b74 (dyadic)"),
        ClassicRow(fmt: "9x13x13", ring: "Z[1/2]", badge: "SUPERSEDED",
                   badgeColor: CGColor(red: 0.76, green: 0.24, blue: 0.22, alpha: 1.0),
                   line1: "Rank 972 vs Putumbaka 969 pre-release (orig. bench 977)",
                   line2: "sriputumbaka/fmm-verified-table commit 02e49b74 (dyadic)"),
        ClassicRow(fmt: "5x16x16", ring: "Q", badge: "SUPERSEDED",
                   badgeColor: CGColor(red: 0.76, green: 0.24, blue: 0.22, alpha: 1.0),
                   line1: "Rank 863 vs Putumbaka 858 pre-release (orig. bench 864)",
                   line2: "sriputumbaka/fmm-verified-table commit 02e49b74 (integral Z)")
    ]

    for (i, row) in cRows.enumerated() {
        let ry = pA.minY + 76 + CGFloat(i) * 70
        let bg = (i < 3)
            ? CGColor(red: 0.96, green: 0.985, blue: 0.975, alpha: 1.0)
            : CGColor(red: 0.985, green: 0.986, blue: 0.992, alpha: 1.0)
        drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 20, y: ry, width: pA.width - 40, height: 62), radius: 7,
                        fill: bg, stroke: CGColor(red: 0.87, green: 0.90, blue: 0.94, alpha: 1.0), lineWidth: 1.0)
        drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 20, y: ry, width: 7, height: 62), radius: 3,
                        fill: ringColor(row.ring), stroke: nil)
        drawText(ctx, row.fmt, x: pA.minX + 36, y: ry + 8, size: 15.5, bold: true, maxWidth: 92)
        drawText(ctx, row.ring, x: pA.minX + 36, y: ry + 32, size: 11.5, bold: true,
                 color: NSColor(calibratedRed: 0.42, green: 0.47, blue: 0.55, alpha: 1.0), maxWidth: 92)
        drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 126, y: ry + 17, width: 108, height: 26), radius: 5,
                        fill: row.badgeColor, stroke: nil)
        drawText(ctx, row.badge, x: pA.minX + 180, y: ry + 22, size: 11.2, bold: true,
                 color: .white, align: .center, maxWidth: 104)
        drawText(ctx, row.line1, x: pA.minX + 246, y: ry + 10, size: 12.6, bold: true,
                 color: NSColor(calibratedRed: 0.14, green: 0.18, blue: 0.25, alpha: 1.0), maxWidth: 530)
        drawText(ctx, row.line2, x: pA.minX + 246, y: ry + 33, size: 11.5, bold: false,
                 color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 530)
    }

    // Ring-specific ZT callout at bottom of Panel A
    let ztBox = CGRect(x: pA.minX + 20, y: pA.minY + 718, width: pA.width - 40, height: 108)
    drawRoundedRect(ctx, rect: ztBox, radius: 8,
                    fill: CGColor(red: 0.94, green: 0.98, blue: 0.96, alpha: 1.0),
                    stroke: CGColor(red: 0.62, green: 0.84, blue: 0.74, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "Ring-Specific Pure-Ternary (ZT) Records (Separate certificates/ternary_2/ + 7x9x13)",
             x: ztBox.minX + 14, y: ztBox.minY + 10, size: 13.5, bold: true,
             color: NSColor(calibratedRed: 0.05, green: 0.36, blue: 0.25, alpha: 1.0), maxWidth: ztBox.width - 28)
    drawText(ctx, "1. 6x15x15:867 ZT  - Strict ZT record (-1 vs 868 Z/ZT; global 855 Q; 1.82M Brent eqs)",
             x: ztBox.minX + 14, y: ztBox.minY + 34, size: 12.2, bold: false,
             color: NSColor(calibratedRed: 0.14, green: 0.24, blue: 0.20, alpha: 1.0), maxWidth: ztBox.width - 28)
    drawText(ctx, "2. 7x9x13:559 ZT   - Strict ZT record (-4 vs 563 ZT; superseded globally by Putumbaka 557)",
             x: ztBox.minX + 14, y: ztBox.minY + 56, size: 12.2, bold: false,
             color: NSColor(calibratedRed: 0.14, green: 0.24, blue: 0.20, alpha: 1.0), maxWidth: ztBox.width - 28)
    drawText(ctx, "3. 3x14x15:462 ZT  - Strict ZT at release (-6 vs 468 ZT, tied 462 Z); tied in ZT Dec 30 by compxed",
             x: ztBox.minX + 14, y: ztBox.minY + 78, size: 12.2, bold: false,
             color: NSColor(calibratedRed: 0.14, green: 0.24, blue: 0.20, alpha: 1.0), maxWidth: ztBox.width - 28)

    // Panel B (Right): Top 18 Large (17..32) Global Improvements
    let pB = CGRect(x: 874, y: 262, width: 890, height: 846)
    drawRoundedRect(ctx, rect: pB, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "B. Top 18 Large (17..32) Global Improvements (40 Release / 38 Live)",
             x: pB.minX + 22, y: pB.minY + 18, size: 18.5, bold: true, maxWidth: 845)
    drawText(ctx, "All 40 strict at release (Dec 29); 2 later tied Dec 30 (5x21x24, 7x12x17). LOO shown where tighter.",
             x: pB.minX + 22, y: pB.minY + 45, size: 13.0, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 845)

    let larges = records.filter { !($0["classic_le16"] as! Bool) }
        .sorted { a, b in
            let ga = (a["expanded_dec29_closed"] as! Int) - (a["rank"] as! Int)
            let gb = (b["expanded_dec29_closed"] as! Int) - (b["rank"] as! Int)
            if ga != gb { return ga > gb }
            return (a["rank"] as! Int) < (b["rank"] as! Int)
        }
    let topLarge = Array(larges.prefix(18))
    let chartBX: CGFloat = pB.minX + 126
    let chartBW: CGFloat = 415
    let maxLargeSave: CGFloat = 35.0

    // Crisp x-axis rule and y-baseline (no vertical gridlines crossing bar value labels)
    ctx.setStrokeColor(CGColor(red: 0.80, green: 0.84, blue: 0.90, alpha: 1.0))
    ctx.setLineWidth(1.0)
    ctx.move(to: CGPoint(x: chartBX, y: pB.minY + 78))
    ctx.addLine(to: CGPoint(x: chartBX, y: pB.maxY - 56))
    ctx.move(to: CGPoint(x: chartBX, y: pB.maxY - 56))
    ctx.addLine(to: CGPoint(x: chartBX + chartBW, y: pB.maxY - 56))
    ctx.strokePath()

    for g in stride(from: 0, through: 35, by: 5) {
        let gx = chartBX + (CGFloat(g) / maxLargeSave) * chartBW
        ctx.setStrokeColor(CGColor(red: 0.72, green: 0.76, blue: 0.84, alpha: 1.0))
        ctx.setLineWidth(1.0)
        ctx.move(to: CGPoint(x: gx, y: pB.maxY - 56))
        ctx.addLine(to: CGPoint(x: gx, y: pB.maxY - 51))
        ctx.strokePath()
        drawText(ctx, g == 0 ? "0" : "-\(g)", x: gx, y: pB.maxY - 48, size: 12.2, bold: false,
                 color: NSColor(calibratedRed: 0.42, green: 0.47, blue: 0.54, alpha: 1.0), align: .center, maxWidth: 50)
    }
    drawText(ctx, "Multiplications Saved vs Expanded Dec 29 Closure", x: chartBX + chartBW / 2, y: pB.maxY - 26, size: 12.8, bold: true,
             color: NSColor(calibratedRed: 0.25, green: 0.30, blue: 0.38, alpha: 1.0), align: .center, maxWidth: 440)

    let rowHB: CGFloat = 39.2
    for (i, rec) in topLarge.enumerated() {
        let ry = pB.minY + 84 + CGFloat(i) * rowHB
        let fmt = rec["format"] as! String
        let rk = rec["rank"] as! Int
        let prev = rec["expanded_dec29_closed"] as! Int
        let loo = rec["loo_mutual_char0"] as! Int
        let save = prev - rk
        let looSave = loo - rk
        let ring = rec["ring"] as! String
        let st30 = rec["status_live_dec30"] as! String
        let isTie = (st30 == "later_tie_dec30")

        drawText(ctx, fmt, x: chartBX - 12, y: ry + 5, size: 13.8, bold: true, align: .right, maxWidth: 108)
        let bw = max(12, (CGFloat(save) / maxLargeSave) * chartBW)
        if isTie {
            drawRoundedRect(ctx, rect: CGRect(x: chartBX, y: ry + 4, width: bw, height: 22), radius: 4,
                            fill: CGColor(red: 0.86, green: 0.82, blue: 0.94, alpha: 1.0),
                            stroke: ringColor(ring), lineWidth: 1.8)
        } else {
            drawRoundedRect(ctx, rect: CGRect(x: chartBX, y: ry + 4, width: bw, height: 22), radius: 4,
                            fill: ringColor(ring), stroke: nil)
        }
        let lbl: String
        if isTie {
            lbl = "-\(save) rel. | \(prev) -> \(rk) [\(ring)] (TIE DEC 30)"
        } else if looSave != save {
            lbl = "-\(save) (LOO -\(looSave)) | \(prev) -> \(rk) [\(ring)]"
        } else {
            lbl = "-\(save) | \(prev) -> \(rk) [\(ring)]"
        }
        drawText(ctx, lbl, x: chartBX + bw + 10, y: ry + 6, size: 12.2, bold: true,
                 color: isTie
                    ? NSColor(calibratedRed: 0.36, green: 0.24, blue: 0.56, alpha: 1.0)
                    : NSColor(calibratedRed: 0.14, green: 0.18, blue: 0.25, alpha: 1.0),
                 maxWidth: 340)
    }

    try savePNG(rep, to: "\(outDir)/fig1_world_records_overview.png")
}

// =========================================================================
// FIGURE 2: Competitive Ring Profile, Cyclic Pair-Trace Histograms & Mod-4
// =========================================================================
do {
    let W = 1800, H = 1080
    let (ctx, rep) = makeContext(width: W, height: H)

    drawRoundedRect(ctx, rect: CGRect(x: 36, y: 24, width: W - 72, height: 86), radius: 11,
                    fill: CGColor(red: 0.09, green: 0.14, blue: 0.24, alpha: 1.0), stroke: nil)
    drawText(ctx, "Portfolio Competitive Ring Profile, Cyclic Pair-Trace Histograms & Mod-4 Witness",
             x: 60, y: 38, size: 24.5, bold: true, color: .white, maxWidth: 1680)
    drawText(ctx, "Left: Surviving 39 live / 42 release strict global records (+3 ring-ZT) | Right: Exact histograms under GL(Qbar)^3 x (Qbar*)^(2R) & mod-4 witness",
             x: 60, y: 74, size: 13.8, bold: false,
             color: NSColor(calibratedRed: 0.80, green: 0.87, blue: 0.96, alpha: 1.0), maxWidth: 1680)

    // Panel A (Left): Ring Distribution & Archive Breakdown
    let pA = CGRect(x: 36, y: 126, width: 850, height: 924)
    drawRoundedRect(ctx, rect: pA, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "A. Ring Profile of Strict Global Improvements & Archive Scope",
             x: pA.minX + 22, y: pA.minY + 18, size: 18.5, bold: true, maxWidth: 800)
    drawText(ctx, "39 surviving live records (-375 / -369 LOO) from 42 at release (-395 / -389 LOO)",
             x: pA.minX + 22, y: pA.minY + 46, size: 13.0, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 800)

    // Sub-chart A1: Exact Ring Distribution (Live 39 vs Release 42)
    drawText(ctx, "A1. Coefficient Rings: Live 39 (Solid) vs Dec 30 Ties (Light Extension)",
             x: pA.minX + 24, y: pA.minY + 78, size: 15.5, bold: true, maxWidth: 800)
    drawText(ctx, "Coefficient-qualified: ZT & Z hold over every ring; Z[1/2] needs char != 2; Q needs char 0 (or coprime primes).",
             x: pA.minX + 24, y: pA.minY + 102, size: 11.8, bold: false,
             color: NSColor(calibratedRed: 0.36, green: 0.41, blue: 0.49, alpha: 1.0), maxWidth: 800)

    let ringOrder = ["Z[1/2]", "Q", "Z", "ZT"]
    let ringLabels: [String: String] = [
        "ZT": "Pure Ternary ZT",
        "Z": "Pure Integer Z",
        "Z[1/2]": "Pure Dyadic Z[1/2]",
        "Q": "Exact Rational Q"
    ]
    let a1X = pA.minX + 178
    let a1W: CGFloat = 330
    let maxRingCnt: CGFloat = 24.0
    for (idx, rk) in ringOrder.enumerated() {
        let ry = pA.minY + 134 + CGFloat(idx) * 56
        let relSub = records.filter {
            ($0["ring"] as! String) == rk && ($0["status_at_release_dec29"] as! String) == "strict_global_improvement"
        }
        let liveSub = records.filter {
            ($0["ring"] as! String) == rk && ($0["status_live_dec30"] as! String) == "strict_global_record"
        }
        let relC = relSub.count
        let liveC = liveSub.count
        let relSaved = relSub.reduce(0) { $0 + (($1["expanded_dec29_closed"] as! Int) - ($1["rank"] as! Int)) }
        let liveSaved = liveSub.reduce(0) { $0 + (($1["live_dec30_closed"] as! Int) - ($1["rank"] as! Int)) }

        drawText(ctx, ringLabels[rk]!, x: a1X - 12, y: ry + 8, size: 13.8, bold: true, align: .right, maxWidth: 162)
        let bwRel = max(12, (CGFloat(relC) / maxRingCnt) * a1W)
        if relC > liveC {
            drawRoundedRect(ctx, rect: CGRect(x: a1X, y: ry + 5, width: bwRel, height: 28), radius: 5,
                            fill: CGColor(red: 0.88, green: 0.90, blue: 0.94, alpha: 1.0),
                            stroke: ringColor(rk), lineWidth: 1.6)
        }
        if liveC > 0 {
            let bwLive = max(12, (CGFloat(liveC) / maxRingCnt) * a1W)
            drawRoundedRect(ctx, rect: CGRect(x: a1X, y: ry + 5, width: bwLive, height: 28), radius: 5,
                            fill: ringColor(rk), stroke: nil)
        }
        let detail = (rk == "ZT")
            ? "0 live (1 rel.: -3) | +3 ring-ZT records"
            : "\(liveC) live (\(relC) rel.) | -\(liveSaved) live (-\(relSaved) rel.)"
        drawText(ctx, detail, x: a1X + bwRel + 12, y: ry + 10, size: 12.2, bold: true, maxWidth: 320)
    }

    // Divider inside Panel A
    ctx.setStrokeColor(CGColor(red: 0.87, green: 0.90, blue: 0.94, alpha: 1.0))
    ctx.setLineWidth(1.2)
    ctx.move(to: CGPoint(x: pA.minX + 24, y: pA.minY + 362))
    ctx.addLine(to: CGPoint(x: pA.maxX - 24, y: pA.minY + 362))
    ctx.strokePath()

    // Sub-chart A2: Construction Families & Verified Archive Scope
    drawText(ctx, "A2. Concrete Construction Families & 51-Scheme Archive Integrity",
             x: pA.minX + 24, y: pA.minY + 378, size: 15.5, bold: true, maxWidth: 800)
    drawText(ctx, "No method-novelty claim: shared-factor block recombination already existed in prior work.",
             x: pA.minX + 24, y: pA.minY + 402, size: 11.8, bold: false,
             color: NSColor(calibratedRed: 0.36, green: 0.41, blue: 0.49, alpha: 1.0), maxWidth: 800)

    let methodCards: [(String, String, String, CGColor)] = [
        ("Shared-Factor Block Recombination (37 Live / 39 Release Strict)",
         "Surviving concrete schemes across 4x11x13 and 36 large formats (17..32).",
         "Pre-instantiation lane projection with exact rational, dyadic, integer, or ternary factors.",
         CGColor(red: 0.86, green: 0.48, blue: 0.10, alpha: 1.0)),
        ("Shared-U Pair Pure-Integer Lifting (2 Live Strict Z Records)",
         "14x28x32:6896 (-32) & 21x21x32:7416 (-24), max |coeff|=2; 356.50M exact Brent eqs.",
         "Lifted from 7x7x16:496 ZT via 24 disjoint shared-U pairs (448*14+24*26 & 448*15+24*29).",
         CGColor(red: 0.14, green: 0.44, blue: 0.84, alpha: 1.0)),
        ("Ring-Specific Pure-Ternary (ZT) & 51-Certificate Integrity",
         "6x15x15:867 ZT (strict) & 7x9x13:559 ZT (strict ZT vs 563); 3x14x15:462 ZT (Dec 30 tie).",
         "All 51 tensor certificates & mod4_certificate.json remain 100% byte-identical to v1.0.1.",
         CGColor(red: 0.06, green: 0.58, blue: 0.40, alpha: 1.0))
    ]
    for (idx, mc) in methodCards.enumerated() {
        let cy = pA.minY + 432 + CGFloat(idx) * 136
        drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 24, y: cy, width: pA.width - 48, height: 120), radius: 10,
                        fill: CGColor(red: 0.965, green: 0.975, blue: 0.992, alpha: 1.0),
                        stroke: CGColor(red: 0.83, green: 0.87, blue: 0.93, alpha: 1.0), lineWidth: 1.2)
        drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 24, y: cy, width: 9, height: 120), radius: 3, fill: mc.3, stroke: nil)
        drawText(ctx, mc.0, x: pA.minX + 46, y: cy + 13, size: 14.8, bold: true,
                 color: NSColor(calibratedRed: 0.10, green: 0.18, blue: 0.34, alpha: 1.0), maxWidth: pA.width - 80)
        drawText(ctx, mc.1, x: pA.minX + 46, y: cy + 42, size: 13.0, bold: true,
                 color: NSColor(calibratedRed: 0.16, green: 0.22, blue: 0.30, alpha: 1.0), maxWidth: pA.width - 80)
        drawText(ctx, mc.2, x: pA.minX + 46, y: cy + 72, size: 12.5, bold: false,
                 color: NSColor(calibratedRed: 0.34, green: 0.40, blue: 0.48, alpha: 1.0), maxWidth: pA.width - 80)
    }

    drawText(ctx, "Signed net savings across all 49 archived global-candidate schemes: -380 (-374 LOO) at release, -360 (-354 LOO) live Dec 30.",
             x: pA.minX + 26, y: pA.maxY - 56, size: 12.0, bold: true,
             color: NSColor(calibratedRed: 0.24, green: 0.30, blue: 0.38, alpha: 1.0), maxWidth: pA.width - 52)

    // Panel B (Right): Cyclic Pair-Trace Histograms & Mod-4 Liftability
    let pB = CGRect(x: 910, y: 126, width: 854, height: 924)
    drawRoundedRect(ctx, rect: pB, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "B. Exact Cyclic Pair-Trace Histograms & Mod-4 Obstruction",
             x: pB.minX + 22, y: pB.minY + 18, size: 18.5, bold: true, maxWidth: 810)
    drawText(ctx, "GL(Qbar)^3 x (Qbar*)^(2R) denominator histograms & 491-row XOR dual witness",
             x: pB.minX + 22, y: pB.minY + 46, size: 13.0, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 810)

    // Sub-chart B1: Cyclic Trace Denominator Histograms
    drawText(ctx, "B1. Cyclic Pair-Trace Denominator Histograms: v_p(tr(T_r T_s)) < 0",
             x: pB.minX + 24, y: pB.minY + 78, size: 15.5, bold: true, maxWidth: 800)
    drawText(ctx, "Prior art (barrier & 4x4x4:48): Moran-Schwartz-Yuan (arXiv:2602.13171) & Aghilliotti (2026); histograms & 4x4x6/6x6x6 here.",
             x: pB.minX + 24, y: pB.minY + 102, size: 11.4, bold: false,
             color: NSColor(calibratedRed: 0.36, green: 0.41, blue: 0.49, alpha: 1.0), maxWidth: 806)

    let obRows: [(String, Int, Int, Int, String)] = [
        ("4x4x4:48 (Lille Z[1/2])", 128, 0, 0, "128 / 1,128 pairs with tr = 1/2 (axes 0, 1) -> 2-adic obstructed over O_K"),
        ("4x4x6:72 (compxed Q)", 384, 0, 0, "384 / 2,556 pairs with denom 2 (axes 0, 1) -> 2-adic obstructed over O_K"),
        ("6x6x6:151 (compxed Q)", 288, 72, 216, "288 denom-2 + 72 denom-4 + 216 denom-3 (all axes) -> 2- & 3-adic")
    ]
    let b1X = pB.minX + 206
    let b1W: CGFloat = 460
    let maxObs: CGFloat = 600.0
    for (i, row) in obRows.enumerated() {
        let ry = pB.minY + 132 + CGFloat(i) * 66
        drawText(ctx, row.0, x: b1X - 12, y: ry + 6, size: 13.2, bold: true, align: .right, maxWidth: 185)
        let w1 = (CGFloat(row.1) / maxObs) * b1W
        let w2 = (CGFloat(row.2) / maxObs) * b1W
        let w3 = (CGFloat(row.3) / maxObs) * b1W
        if w1 > 0 {
            drawRoundedRect(ctx, rect: CGRect(x: b1X, y: ry + 4, width: w1, height: 24), radius: 4,
                            fill: CGColor(red: 0.84, green: 0.26, blue: 0.22, alpha: 1.0), stroke: nil)
        }
        if w2 > 0 {
            drawRoundedRect(ctx, rect: CGRect(x: b1X + w1 + 2, y: ry + 4, width: w2, height: 24), radius: 4,
                            fill: CGColor(red: 0.88, green: 0.50, blue: 0.10, alpha: 1.0), stroke: nil)
        }
        if w3 > 0 {
            drawRoundedRect(ctx, rect: CGRect(x: b1X + w1 + w2 + 4, y: ry + 4, width: w3, height: 24), radius: 4,
                            fill: CGColor(red: 0.48, green: 0.28, blue: 0.74, alpha: 1.0), stroke: nil)
        }
        drawText(ctx, row.4, x: b1X, y: ry + 33, size: 12.0, bold: false,
                 color: NSColor(calibratedRed: 0.30, green: 0.35, blue: 0.42, alpha: 1.0), maxWidth: 620)
    }

    // Mini legend for B1 denominators
    let b1Leg: [(String, CGColor)] = [
        ("reduced denom = 2", CGColor(red: 0.84, green: 0.26, blue: 0.22, alpha: 1.0)),
        ("reduced denom = 4", CGColor(red: 0.88, green: 0.50, blue: 0.10, alpha: 1.0)),
        ("reduced denom = 3", CGColor(red: 0.48, green: 0.28, blue: 0.74, alpha: 1.0))
    ]
    var blx = b1X
    for (lbl, col) in b1Leg {
        drawRoundedRect(ctx, rect: CGRect(x: blx, y: pB.minY + 334, width: 13, height: 13), radius: 3, fill: col, stroke: nil)
        drawText(ctx, lbl, x: blx + 19, y: pB.minY + 332, size: 11.8, bold: true,
                 color: NSColor(calibratedRed: 0.28, green: 0.33, blue: 0.40, alpha: 1.0), maxWidth: 165)
        blx += 172
    }

    // Divider inside Panel B
    ctx.setStrokeColor(CGColor(red: 0.87, green: 0.90, blue: 0.94, alpha: 1.0))
    ctx.setLineWidth(1.2)
    ctx.move(to: CGPoint(x: pB.minX + 24, y: pB.minY + 362))
    ctx.addLine(to: CGPoint(x: pB.maxX - 24, y: pB.minY + 362))
    ctx.strokePath()

    // Sub-chart B2: Mod-4 Hensel Liftability at 4x4x4
    drawText(ctx, "B2. Mod-4 Hensel Liftability at 4x4x4 (F_2 -> Z/4Z)",
             x: pB.minX + 24, y: pB.minY + 378, size: 15.5, bold: true, maxWidth: 800)
    drawText(ctx, "Prior art: Kauers-Moosbauer (arXiv:2212.01175), Cloudroom (2026 Thm 4: 2117/2118/139), Stapleton (2026: 0/332, max 2159).",
             x: pB.minX + 24, y: pB.minY + 402, size: 11.4, bold: false,
             color: NSColor(calibratedRed: 0.36, green: 0.41, blue: 0.49, alpha: 1.0), maxWidth: 806)

    let liftRows: [(String, String, String, String, CGColor)] = [
        ("Binary Strassen^2 (4x4x4:49 mod 2)", "1 / 1 LIFTED",
         "jac = 2101, aug = 2101 -> lifts to Z/4Z & Z/8Z",
         "One distinct binary positive control (both named rank-49 integral schemes reduce to it)",
         CGColor(red: 0.06, green: 0.58, blue: 0.40, alpha: 1.0)),
        ("4x4x4:48 F_2 (403-Scheme Survey)", "REPORTED ONLY",
         "0 / 403 lifted; jac in [2141, 2159], 104/403 at observed max 2159 (gauge 141 <= 2163)",
         "Empirical summary only (samples/seeds/witnesses not bundled); Stapleton prior 0/332, max 2159",
         CGColor(red: 0.78, green: 0.44, blue: 0.10, alpha: 1.0)),
        ("AlphaTensor 4x4x4:47 F_2", "491-ROW WITNESS",
         "jac = 2117, aug = 2118, dim(gauge) = 139 inside ker(J) (verified here)",
         "Explicit reproducible 491-row GF(2) XOR Farkas witness (certificates/mod4_certificate.json)",
         CGColor(red: 0.70, green: 0.16, blue: 0.24, alpha: 1.0))
    ]
    for (i, lr) in liftRows.enumerated() {
        let cy = pB.minY + 432 + CGFloat(i) * 136
        drawRoundedRect(ctx, rect: CGRect(x: pB.minX + 24, y: cy, width: pB.width - 48, height: 120), radius: 10,
                        fill: CGColor(red: 0.968, green: 0.978, blue: 0.994, alpha: 1.0),
                        stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
        drawRoundedRect(ctx, rect: CGRect(x: pB.minX + 24, y: cy, width: 9, height: 120), radius: 3, fill: lr.4, stroke: nil)
        drawText(ctx, lr.0, x: pB.minX + 46, y: cy + 13, size: 15.0, bold: true, maxWidth: 485)
        drawRoundedRect(ctx, rect: CGRect(x: pB.maxX - 216, y: cy + 12, width: 174, height: 28), radius: 6, fill: lr.4, stroke: nil)
        drawText(ctx, lr.1, x: pB.maxX - 129, y: cy + 17, size: 13.0, bold: true, color: .white, align: .center, maxWidth: 168)
        drawText(ctx, lr.2, x: pB.minX + 46, y: cy + 48, size: 13.0, bold: true,
                 color: NSColor(calibratedRed: 0.18, green: 0.23, blue: 0.30, alpha: 1.0), maxWidth: pB.width - 80)
        drawText(ctx, lr.3, x: pB.minX + 46, y: cy + 78, size: 11.8, bold: false,
                 color: NSColor(calibratedRed: 0.38, green: 0.43, blue: 0.50, alpha: 1.0), maxWidth: pB.width - 80)
    }

    drawText(ctx, "Torus dimension correction: rescaling (a_r, b_r, c_r) with a_r b_r c_r = 1 has 2 free parameters per term -> (Qbar*)^(2R).",
             x: pB.minX + 26, y: pB.maxY - 56, size: 12.0, bold: true,
             color: NSColor(calibratedRed: 0.20, green: 0.26, blue: 0.34, alpha: 1.0), maxWidth: pB.width - 52)

    try savePNG(rep, to: "\(outDir)/fig2_obstructions_and_synthesis.png")
}
"""


def main() -> None:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    portfolio = repo_root / "data" / "FINAL_PORTFOLIO.json"
    out_dir = repo_root / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile("w", suffix=".swift", delete=False) as tf:
        tf.write(SWIFT_RENDERER)
        swift_path = pathlib.Path(tf.name)

    try:
        subprocess.run(
            ["swift", str(swift_path), str(portfolio), str(out_dir)],
            check=True,
        )
    finally:
        swift_path.unlink(missing_ok=True)

    for fname in (
        "fig1_world_records_overview.png",
        "fig2_obstructions_and_synthesis.png",
    ):
        fpath = out_dir / fname
        raw_sz = fpath.stat().st_size
        opt_sz = optimize_png_palette(fpath, max_bytes=180000)
        _require(opt_sz <= 180000, f"{fname} exceeded 180,000 bytes: {opt_sz}")
        print(f"Generated {fname}: {raw_sz} -> {opt_sz} bytes (<= 180,000 PASS)")


if __name__ == "__main__":
    main()
