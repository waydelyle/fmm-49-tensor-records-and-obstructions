#!/usr/bin/env python3
"""
Reproducible figure generator for the 49 Exact Matrix Multiplication Tensor
World Records and Algebraic Obstructions repository.

Reads data/FINAL_PORTFOLIO.json directly (zero hardcoded paths) and generates:
  - figures/fig1_world_records_overview.png
  - figures/fig2_obstructions_and_synthesis.png

Uses macOS CoreGraphics (via swift) for crisp anti-aliased vector rendering,
followed by pure-Python adaptive 256-color PNG-8 palette optimization with
zlib level-9 compression so both figures remain visually razor-sharp and
under 150,000 bytes.

Usage:
  python3 figures/make_figures.py
"""

import json
import pathlib
import struct
import subprocess
import tempfile
import zlib


def _png_chunk(tag: bytes, payload: bytes) -> bytes:
    crc = zlib.crc32(tag + payload) & 0xFFFFFFFF
    return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", crc)


def _decode_png_rgba(png_bytes: bytes) -> tuple[int, int, bytes]:
    """Decode an uncompressed/filtered 8-bit RGB or RGBA PNG into raw RGBA bytes."""
    assert png_bytes[:8] == b"\x89PNG\r\n\x1a\n"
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
    assert bit_depth == 8 and color_type in (2, 6), f"Unexpected PNG format: {bit_depth}/{color_type}"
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


def optimize_png_palette(path: pathlib.Path, max_bytes: int = 150000) -> int:
    """Quantize clean vector PNG into an optimal 256-color indexed PNG-8."""
    raw_png = path.read_bytes()
    if len(raw_png) <= max_bytes:
        return len(raw_png)
    w, h, rgba = _decode_png_rgba(raw_png)

    # Quantize to 5-bit per channel histogram for median-cut / popularity palette
    hist: dict[tuple[int, int, int], int] = {}
    exact_counts: dict[tuple[int, int, int], int] = {}
    mv = memoryview(rgba)
    for i in range(0, len(mv), 4):
        rgb = (mv[i], mv[i + 1], mv[i + 2])
        exact_counts[rgb] = exact_counts.get(rgb, 0) + 1

    # Keep top exact solid colors first, then median-cut buckets for anti-aliasing ramps
    if len(exact_counts) <= 256:
        palette = list(exact_counts.keys())
    else:
        # Median-cut on unique colors weighted by frequency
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

        # Preserve top 32 exact high-frequency colors directly, median-cut the rest into 224
        items.sort(key=lambda it: -it[1])
        pinned = [c for c, _ in items[:32]]
        rest = items[32:]
        boxes = [rest]
        while len(boxes) < 224:
            # Pick box with largest weighted color range and > 1 color
            best_idx = -1
            best_score = -1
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

    # Build fast nearest-palette lookup cache for all unique colors in image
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

    # Encode indexed scanlines (filter 0 or Sub filter 1 per row, pick smaller)
    # Using filter 0 is typically optimal for flat indexed vector charts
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
let records = root["global_world_records"] as! [[String: Any]]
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
    case "ZT":     return CGColor(red: 0.06, green: 0.60, blue: 0.42, alpha: 1.0)
    case "Z":      return CGColor(red: 0.14, green: 0.44, blue: 0.84, alpha: 1.0)
    case "Z[1/2]": return CGColor(red: 0.88, green: 0.50, blue: 0.10, alpha: 1.0)
    default:       return CGColor(red: 0.50, green: 0.30, blue: 0.76, alpha: 1.0)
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
// FIGURE 1: 49 Global Matrix Multiplication Tensor World Records Overview
// =========================================================================
do {
    let W = 1800, H = 1120
    let (ctx, rep) = makeContext(width: W, height: H)

    // Header banner
    drawRoundedRect(ctx, rect: CGRect(x: 36, y: 24, width: W - 72, height: 90), radius: 11,
                    fill: CGColor(red: 0.09, green: 0.14, blue: 0.24, alpha: 1.0), stroke: nil)
    drawText(ctx, "Forty-Nine Exact Matrix Multiplication Tensor World Records",
             x: 60, y: 38, size: 26, bold: true, color: .white, maxWidth: 1680)
    drawText(ctx, "Certified across 497,444,863 exact Brent equations (0 errors) vs live worldwide char-0 & incl-F2 32-cube closure (+2 pure-ternary ZT records)",
             x: 60, y: 76, size: 14.5, bold: false,
             color: NSColor(calibratedRed: 0.80, green: 0.87, blue: 0.96, alpha: 1.0), maxWidth: 1680)

    // KPI Cards Row
    let totalWR = summary["total_global_world_records"] as! Int
    let classicN = summary["classic_le16_count"] as! Int
    let largeN = summary["large_17_32_count"] as! Int
    let savedM = summary["total_mults_saved_vs_benchmark"] as! Int
    let savedL = summary["total_mults_saved_vs_loo_mutual"] as! Int
    let kpis: [(String, String, CGColor)] = [
        ("\(totalWR) Global WRs", "+2 Pure-Ternary ZT Records (51 Total)", CGColor(red: 0.06, green: 0.60, blue: 0.42, alpha: 1.0)),
        ("\(classicN) Classic / \(largeN) Large", "Format Scope (<=16 / 17..32)", CGColor(red: 0.14, green: 0.44, blue: 0.84, alpha: 1.0)),
        ("-\(savedM) (-\(savedL) LOO)", "Exact Multiplications Saved", CGColor(red: 0.88, green: 0.50, blue: 0.10, alpha: 1.0)),
        ("497,444,863", "Global Exact Brent Equations (0 Errors)", CGColor(red: 0.50, green: 0.30, blue: 0.76, alpha: 1.0))
    ]
    let cardW: CGFloat = 414
    for (idx, kpi) in kpis.enumerated() {
        let cx = 36 + CGFloat(idx) * (cardW + 24)
        drawRoundedRect(ctx, rect: CGRect(x: cx, y: 130, width: cardW, height: 80), radius: 10,
                        fill: CGColor(red: 0.96, green: 0.97, blue: 0.99, alpha: 1.0),
                        stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
        drawRoundedRect(ctx, rect: CGRect(x: cx, y: 130, width: 8, height: 80), radius: 3, fill: kpi.2, stroke: nil)
        drawText(ctx, kpi.0, x: cx + 20, y: 142, size: 24, bold: true,
                 color: NSColor(calibratedRed: 0.10, green: 0.13, blue: 0.20, alpha: 1.0), maxWidth: cardW - 30)
        drawText(ctx, kpi.1, x: cx + 20, y: 176, size: 13.5, bold: false,
                 color: NSColor(calibratedRed: 0.35, green: 0.40, blue: 0.48, alpha: 1.0), maxWidth: cardW - 30)
    }

    // Legend row
    let ringCounts = summary["ring_counts"] as! [String: Int]
    let legendItems: [(String, String)] = [
        ("ZT", "Pure Ternary {-1, 0, +1} (\(ringCounts["ZT"]!) WRs)"),
        ("Z", "Pure Integer Z (\(ringCounts["Z"]!) WRs)"),
        ("Z[1/2]", "Pure Dyadic Z[1/2] (\(ringCounts["Z[1/2]"]!) WRs)"),
        ("Q", "Exact Rational Q (\(ringCounts["Q"]!) WRs)")
    ]
    var lx: CGFloat = 52
    for (rk, lbl) in legendItems {
        drawRoundedRect(ctx, rect: CGRect(x: lx, y: 228, width: 18, height: 18), radius: 4, fill: ringColor(rk), stroke: nil)
        drawText(ctx, lbl, x: lx + 26, y: 226, size: 14.5, bold: true,
                 color: NSColor(calibratedRed: 0.20, green: 0.24, blue: 0.30, alpha: 1.0), maxWidth: 340)
        lx += 340
    }
    drawText(ctx, "69.4% ternary / integer / dyadic", x: CGFloat(W - 46), y: 227, size: 14, bold: true,
             color: NSColor(calibratedRed: 0.06, green: 0.48, blue: 0.34, alpha: 1.0), align: .right, maxWidth: 320)

    // Panel A (Left): All 9 Classic <= 16 World Records
    let pA = CGRect(x: 36, y: 262, width: 816, height: 822)
    drawRoundedRect(ctx, rect: pA, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "A. All 9 Classic (max dim <= 16) Global World Records",
             x: pA.minX + 22, y: pA.minY + 18, size: 19, bold: true, maxWidth: 770)
    drawText(ctx, "Strict improvements below live char-0 & incl-F2 32-cube closure",
             x: pA.minX + 22, y: pA.minY + 45, size: 13.5, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 770)

    let classics = records.filter { ($0["classic_le16"] as! Bool) }
        .sorted { a, b in
            let ga = -(a["gain_vs_benchmark"] as! Int)
            let gb = -(b["gain_vs_benchmark"] as! Int)
            if ga != gb { return ga > gb }
            return (a["rank"] as! Int) < (b["rank"] as! Int)
        }

    let chartAX: CGFloat = pA.minX + 136
    let chartAW: CGFloat = 385
    let maxClassicSave: CGFloat = 5.5
    for g in 0...5 {
        let gx = chartAX + (CGFloat(g) / maxClassicSave) * chartAW
        ctx.setStrokeColor(CGColor(red: 0.91, green: 0.93, blue: 0.96, alpha: 1.0))
        ctx.setLineWidth(1.0)
        ctx.move(to: CGPoint(x: gx, y: pA.minY + 82))
        ctx.addLine(to: CGPoint(x: gx, y: pA.maxY - 50))
        ctx.strokePath()
        drawText(ctx, g == 0 ? "0" : "-\(g)", x: gx, y: pA.maxY - 42, size: 12.5, bold: false,
                 color: NSColor(calibratedRed: 0.42, green: 0.47, blue: 0.54, alpha: 1.0), align: .center, maxWidth: 50)
    }
    drawText(ctx, "Multiplications Saved vs Closed Benchmark", x: chartAX + chartAW / 2, y: pA.maxY - 22, size: 13, bold: true,
             color: NSColor(calibratedRed: 0.25, green: 0.30, blue: 0.38, alpha: 1.0), align: .center, maxWidth: 420)

    let rowHA: CGFloat = 72
    for (i, rec) in classics.enumerated() {
        let ry = pA.minY + 96 + CGFloat(i) * rowHA
        let fmt = rec["format"] as! String
        let rk = rec["rank"] as! Int
        let prev = rec["benchmark_char0_closed"] as! Int
        let save = prev - rk
        let ring = rec["ring"] as! String
        let omOld = rec["omega_prev"] as! Double
        let omNew = rec["omega_new"] as! Double

        drawText(ctx, fmt, x: chartAX - 14, y: ry + 8, size: 17, bold: true, align: .right, maxWidth: 118)
        drawText(ctx, ring, x: chartAX - 14, y: ry + 30, size: 12, bold: false,
                 color: NSColor(calibratedRed: 0.45, green: 0.50, blue: 0.58, alpha: 1.0), align: .right, maxWidth: 118)

        let bw = max(14, (CGFloat(save) / maxClassicSave) * chartAW)
        drawRoundedRect(ctx, rect: CGRect(x: chartAX, y: ry + 9, width: bw, height: 32), radius: 5,
                        fill: ringColor(ring), stroke: nil)

        let extraZT = (fmt == "5x7x14") ? " (-5 ZT)" : ""
        let label = "-\(save)\(extraZT)  (\(prev) -> \(rk))"
        drawText(ctx, label, x: chartAX + bw + 11, y: ry + 6, size: 14.5, bold: true, maxWidth: 290)
        let omStr = String(format: "omega: %.5f -> %.5f", omOld, omNew)
        drawText(ctx, omStr, x: chartAX + bw + 11, y: ry + 26, size: 11.5, bold: false,
                 color: NSColor(calibratedRed: 0.42, green: 0.47, blue: 0.55, alpha: 1.0), maxWidth: 280)
    }

    // Panel B (Right): Top 18 Large (17..32) Global World Records
    let pB = CGRect(x: 874, y: 262, width: 890, height: 822)
    drawRoundedRect(ctx, rect: pB, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "B. Top 18 Large (17..32) Global World Records (of 40 Total)",
             x: pB.minX + 22, y: pB.minY + 18, size: 19, bold: true, maxWidth: 845)
    drawText(ctx, "Ranked by multiplications saved vs closed benchmark (LOO mutual shown where tighter)",
             x: pB.minX + 22, y: pB.minY + 45, size: 13.5, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 845)

    let larges = records.filter { !($0["classic_le16"] as! Bool) }
        .sorted { a, b in
            let ga = -(a["gain_vs_benchmark"] as! Int)
            let gb = -(b["gain_vs_benchmark"] as! Int)
            if ga != gb { return ga > gb }
            return (a["rank"] as! Int) < (b["rank"] as! Int)
        }
    let topLarge = Array(larges.prefix(18))
    let chartBX: CGFloat = pB.minX + 132
    let chartBW: CGFloat = 468
    let maxLargeSave: CGFloat = 35.0

    for g in stride(from: 0, through: 35, by: 5) {
        let gx = chartBX + (CGFloat(g) / maxLargeSave) * chartBW
        ctx.setStrokeColor(CGColor(red: 0.91, green: 0.93, blue: 0.96, alpha: 1.0))
        ctx.setLineWidth(1.0)
        ctx.move(to: CGPoint(x: gx, y: pB.minY + 78))
        ctx.addLine(to: CGPoint(x: gx, y: pB.maxY - 50))
        ctx.strokePath()
        drawText(ctx, g == 0 ? "0" : "-\(g)", x: gx, y: pB.maxY - 42, size: 12.5, bold: false,
                 color: NSColor(calibratedRed: 0.42, green: 0.47, blue: 0.54, alpha: 1.0), align: .center, maxWidth: 50)
    }
    drawText(ctx, "Multiplications Saved vs Closed Benchmark", x: chartBX + chartBW / 2, y: pB.maxY - 22, size: 13, bold: true,
             color: NSColor(calibratedRed: 0.25, green: 0.30, blue: 0.38, alpha: 1.0), align: .center, maxWidth: 420)

    let rowHB: CGFloat = 38.0
    for (i, rec) in topLarge.enumerated() {
        let ry = pB.minY + 84 + CGFloat(i) * rowHB
        let fmt = rec["format"] as! String
        let rk = rec["rank"] as! Int
        let prev = rec["benchmark_char0_closed"] as! Int
        let loo = rec["loo_mutual_char0"] as! Int
        let save = prev - rk
        let looSave = loo - rk
        let ring = rec["ring"] as! String

        drawText(ctx, fmt, x: chartBX - 12, y: ry + 5, size: 14, bold: true, align: .right, maxWidth: 112)
        let bw = max(12, (CGFloat(save) / maxLargeSave) * chartBW)
        drawRoundedRect(ctx, rect: CGRect(x: chartBX, y: ry + 4, width: bw, height: 22), radius: 4,
                        fill: ringColor(ring), stroke: nil)
        let lbl = (looSave != save)
            ? "-\(save) (LOO -\(looSave)) | \(prev) -> \(rk) [\(ring)]"
            : "-\(save) | \(prev) -> \(rk) [\(ring)]"
        drawText(ctx, lbl, x: chartBX + bw + 10, y: ry + 6, size: 12.5, bold: true, maxWidth: 320)
    }

    try savePNG(rep, to: "\(outDir)/fig1_world_records_overview.png")
}

// =========================================================================
// FIGURE 2: Synthesis Structure, Ring Profile & Exact Algebraic Obstructions
// =========================================================================
do {
    let W = 1800, H = 1040
    let (ctx, rep) = makeContext(width: W, height: H)

    drawRoundedRect(ctx, rect: CGRect(x: 36, y: 24, width: W - 72, height: 86), radius: 11,
                    fill: CGColor(red: 0.09, green: 0.14, blue: 0.24, alpha: 1.0), stroke: nil)
    drawText(ctx, "Portfolio Ring & Synthesis Profile and Exact Algebraic Obstructions",
             x: 60, y: 38, size: 25.5, bold: true, color: .white, maxWidth: 1680)
    drawText(ctx, "Left: Exact ring distribution & savings across 49 global + 2 ZT records | Right: Proved 2-adic, 3-adic & mod-4 lift barriers",
             x: 60, y: 74, size: 14.5, bold: false,
             color: NSColor(calibratedRed: 0.80, green: 0.87, blue: 0.96, alpha: 1.0), maxWidth: 1680)

    // Panel A (Left): Ring Distribution & Synthesis Breakdown (zero label overlaps!)
    let pA = CGRect(x: 36, y: 130, width: 850, height: 874)
    drawRoundedRect(ctx, rect: pA, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "A. Ring Profile & Savings by Construction Class",
             x: pA.minX + 22, y: pA.minY + 18, size: 19, bold: true, maxWidth: 800)
    drawText(ctx, "49 global all-field world records (-411 mults / -405 LOO) + 2 pure-ternary ZT records",
             x: pA.minX + 22, y: pA.minY + 46, size: 13.5, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 800)

    // Sub-chart A1: Exact Ring Distribution (Classic <= 16 vs Large 17..32)
    drawText(ctx, "A1. Coefficient Ring Distribution across 49 Global World Records",
             x: pA.minX + 24, y: pA.minY + 86, size: 16, bold: true, maxWidth: 800)

    // Legend for Classic vs Large
    drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 24, y: pA.minY + 114, width: 15, height: 15), radius: 3,
                    fill: CGColor(red: 0.16, green: 0.24, blue: 0.36, alpha: 1.0), stroke: nil)
    drawText(ctx, "Classic (<=16) segment (shaded dark)   |   Full bar = Total WRs in ring",
             x: pA.minX + 46, y: pA.minY + 113, size: 12.5, bold: false,
             color: NSColor(calibratedRed: 0.35, green: 0.40, blue: 0.48, alpha: 1.0), maxWidth: 740)

    let ringOrder = ["Z[1/2]", "Q", "Z", "ZT"]
    let ringLabels: [String: String] = [
        "ZT": "Pure Ternary ZT",
        "Z": "Pure Integer Z",
        "Z[1/2]": "Pure Dyadic Z[1/2]",
        "Q": "Exact Rational Q"
    ]
    let a1X = pA.minX + 180
    let a1W: CGFloat = 390
    let maxRingCnt: CGFloat = 28.0
    for (idx, rk) in ringOrder.enumerated() {
        let ry = pA.minY + 148 + CGFloat(idx) * 58
        let subset = records.filter { ($0["ring"] as! String) == rk }
        let totalC = subset.count
        let classicC = subset.filter { ($0["classic_le16"] as! Bool) }.count
        let largeC = totalC - classicC
        let saved = subset.reduce(0) { $0 - ($1["gain_vs_benchmark"] as! Int) }

        drawText(ctx, ringLabels[rk]!, x: a1X - 12, y: ry + 8, size: 14, bold: true, align: .right, maxWidth: 162)
        let bwTotal = max(14, (CGFloat(totalC) / maxRingCnt) * a1W)
        drawRoundedRect(ctx, rect: CGRect(x: a1X, y: ry + 5, width: bwTotal, height: 28), radius: 5,
                        fill: ringColor(rk), stroke: nil)
        if classicC > 0 {
            let bwClassic = (CGFloat(classicC) / maxRingCnt) * a1W
            drawRoundedRect(ctx, rect: CGRect(x: a1X, y: ry + 5, width: max(8, bwClassic), height: 28), radius: 5,
                            fill: CGColor(red: 0.08, green: 0.12, blue: 0.20, alpha: 0.32), stroke: nil)
        }
        let detail = "\(totalC) WRs (\(classicC) classic, \(largeC) large)  |  -\(saved) mults"
        drawText(ctx, detail, x: a1X + bwTotal + 12, y: ry + 10, size: 12.5, bold: true, maxWidth: 260)
    }

    // Divider inside Panel A
    ctx.setStrokeColor(CGColor(red: 0.87, green: 0.90, blue: 0.94, alpha: 1.0))
    ctx.setLineWidth(1.2)
    ctx.move(to: CGPoint(x: pA.minX + 24, y: pA.minY + 394))
    ctx.addLine(to: CGPoint(x: pA.maxX - 24, y: pA.minY + 394))
    ctx.strokePath()

    // Sub-chart A2: Construction Methods & Key Structural Properties
    drawText(ctx, "A2. Synthesis Mechanisms & Verified Portfolio Scope",
             x: pA.minX + 24, y: pA.minY + 414, size: 16, bold: true, maxWidth: 800)

    let methodCards: [(String, String, String, CGColor)] = [
        ("Lane-Independent Oblique Shared-Factor Block Synthesis",
         "46 global WRs (8 classic <=16, 38 large 17..32; -352 mults saved, -346 LOO).",
         "Projects outer block factors with independent lane hyperplanes prior to inner instantiation.",
         CGColor(red: 0.88, green: 0.50, blue: 0.10, alpha: 1.0)),
        ("Shared-U Pair Pure-Integer Block Synthesis (from 7x7x16:496 ZT)",
         "2 large pure-integer Z WRs: 14x28x32:6896 (-32) & 21x21x32:7416 (-24), max |coeff|=2.",
         "Combines 24 disjoint shared-U pairs (448*14+24*26 and 448*15+24*29); 356.50M Brent eqs.",
         CGColor(red: 0.14, green: 0.44, blue: 0.84, alpha: 1.0)),
        ("Depth-2 Oblique Hyperplane Projection + Pure-Ternary ZT Records",
         "5x7x14:346 ZT (-3 all-field / -5 ZT, indecomposable 346/346/346) + 2 ring-specific ZT records.",
         "6x15x15:867 ZT (-1 vs Z/ZT 868) & 3x14x15:462 ZT (-6 vs ZT 468, ties global 462 Z).",
         CGColor(red: 0.06, green: 0.60, blue: 0.42, alpha: 1.0))
    ]
    for (idx, mc) in methodCards.enumerated() {
        let cy = pA.minY + 450 + CGFloat(idx) * 136
        drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 24, y: cy, width: pA.width - 48, height: 120), radius: 10,
                        fill: CGColor(red: 0.965, green: 0.975, blue: 0.992, alpha: 1.0),
                        stroke: CGColor(red: 0.83, green: 0.87, blue: 0.93, alpha: 1.0), lineWidth: 1.2)
        drawRoundedRect(ctx, rect: CGRect(x: pA.minX + 24, y: cy, width: 9, height: 120), radius: 3, fill: mc.3, stroke: nil)
        drawText(ctx, mc.0, x: pA.minX + 46, y: cy + 13, size: 15, bold: true,
                 color: NSColor(calibratedRed: 0.10, green: 0.18, blue: 0.34, alpha: 1.0), maxWidth: pA.width - 80)
        drawText(ctx, mc.1, x: pA.minX + 46, y: cy + 42, size: 13.5, bold: true,
                 color: NSColor(calibratedRed: 0.16, green: 0.22, blue: 0.30, alpha: 1.0), maxWidth: pA.width - 80)
        drawText(ctx, mc.2, x: pA.minX + 46, y: cy + 72, size: 13, bold: false,
                 color: NSColor(calibratedRed: 0.34, green: 0.40, blue: 0.48, alpha: 1.0), maxWidth: pA.width - 80)
    }

    // Panel B (Right): Exact Algebraic Obstruction Landscape
    let pB = CGRect(x: 910, y: 130, width: 854, height: 874)
    drawRoundedRect(ctx, rect: pB, radius: 11, fill: .white,
                    stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
    drawText(ctx, "B. Exact Algebraic Obstruction Landscape",
             x: pB.minX + 22, y: pB.minY + 18, size: 19, bold: true, maxWidth: 810)
    drawText(ctx, "Proved GL(Qbar)^3 x (Qbar*)^R cyclic trace invariants & exact mod-4 Hensel barriers",
             x: pB.minX + 22, y: pB.minY + 46, size: 13.5, bold: false,
             color: NSColor(calibratedRed: 0.40, green: 0.45, blue: 0.52, alpha: 1.0), maxWidth: 810)

    // Sub-chart B1: Cyclic Trace Invariant Obstructions
    drawText(ctx, "B1. Cyclic Trace-Invariant Orbit Obstructions: v_p(tr(T_r T_s)) < 0",
             x: pB.minX + 24, y: pB.minY + 86, size: 16, bold: true, maxWidth: 800)

    let obRows: [(String, Int, Int, Int, String)] = [
        ("4x4x4:48 (Lille Z[1/2])", 128, 0, 0, "128 / 1128 halves (axes 0, 1) -> 2-adic obstructed over O_K"),
        ("4x4x6:72 (compxed Q)", 384, 0, 0, "384 / 2556 halves (axes 0, 1) -> 2-adic obstructed over O_K"),
        ("6x6x6:151 (compxed Q)", 288, 72, 216, "288 halves + 72 quarters + 216 thirds (all axes) -> 2- & 3-adic")
    ]
    let b1X = pB.minX + 206
    let b1W: CGFloat = 460
    let maxObs: CGFloat = 600.0
    for (i, row) in obRows.enumerated() {
        let ry = pB.minY + 124 + CGFloat(i) * 76
        drawText(ctx, row.0, x: b1X - 12, y: ry + 8, size: 13.5, bold: true, align: .right, maxWidth: 185)
        let w1 = (CGFloat(row.1) / maxObs) * b1W
        let w2 = (CGFloat(row.2) / maxObs) * b1W
        let w3 = (CGFloat(row.3) / maxObs) * b1W
        if w1 > 0 {
            drawRoundedRect(ctx, rect: CGRect(x: b1X, y: ry + 4, width: w1, height: 26), radius: 4,
                            fill: CGColor(red: 0.84, green: 0.26, blue: 0.22, alpha: 1.0), stroke: nil)
        }
        if w2 > 0 {
            drawRoundedRect(ctx, rect: CGRect(x: b1X + w1 + 2, y: ry + 4, width: w2, height: 26), radius: 4,
                            fill: CGColor(red: 0.90, green: 0.52, blue: 0.12, alpha: 1.0), stroke: nil)
        }
        if w3 > 0 {
            drawRoundedRect(ctx, rect: CGRect(x: b1X + w1 + w2 + 4, y: ry + 4, width: w3, height: 26), radius: 4,
                            fill: CGColor(red: 0.50, green: 0.30, blue: 0.76, alpha: 1.0), stroke: nil)
        }
        drawText(ctx, row.4, x: b1X, y: ry + 36, size: 12.5, bold: false,
                 color: NSColor(calibratedRed: 0.30, green: 0.35, blue: 0.42, alpha: 1.0), maxWidth: 620)
    }

    // Mini legend for B1 denominators
    let b1Leg: [(String, CGColor)] = [
        ("denom = 2 (halves)", CGColor(red: 0.84, green: 0.26, blue: 0.22, alpha: 1.0)),
        ("denom = 4 (quarters)", CGColor(red: 0.90, green: 0.52, blue: 0.12, alpha: 1.0)),
        ("denom = 3 (thirds)", CGColor(red: 0.50, green: 0.30, blue: 0.76, alpha: 1.0))
    ]
    var blx = b1X
    for (lbl, col) in b1Leg {
        drawRoundedRect(ctx, rect: CGRect(x: blx, y: pB.minY + 354, width: 14, height: 14), radius: 3, fill: col, stroke: nil)
        drawText(ctx, lbl, x: blx + 20, y: pB.minY + 352, size: 12, bold: true,
                 color: NSColor(calibratedRed: 0.28, green: 0.33, blue: 0.40, alpha: 1.0), maxWidth: 165)
        blx += 170
    }

    // Divider inside Panel B
    ctx.setStrokeColor(CGColor(red: 0.87, green: 0.90, blue: 0.94, alpha: 1.0))
    ctx.setLineWidth(1.2)
    ctx.move(to: CGPoint(x: pB.minX + 24, y: pB.minY + 394))
    ctx.addLine(to: CGPoint(x: pB.maxX - 24, y: pB.minY + 394))
    ctx.strokePath()

    // Sub-chart B2: Exact Mod-4 Hensel Liftability Survey at 4x4x4
    drawText(ctx, "B2. Exact Mod-4 Hensel Liftability at 4x4x4 (F_2 -> Z/4Z)",
             x: pB.minX + 24, y: pB.minY + 414, size: 16, bold: true, maxWidth: 800)

    let liftRows: [(String, String, String, String, CGColor)] = [
        ("Binary Strassen^2 (4x4x4:49 mod 2)", "1 / 1 LIFTED",
         "jac = 2101, aug = 2101 -> lifts to Z/4Z & Z/8Z",
         "Positive control (both rank-49 integral schemes reduce to binary Strassen^2)",
         CGColor(red: 0.06, green: 0.60, blue: 0.42, alpha: 1.0)),
        ("4x4x4:48 F_2 (403-Scheme Sample)", "0 / 403 LIFTED",
         "jac in [2141, 2159], aug = jac + 1 (104/403 at observed max 2159, gauge 141)",
         "Deterministic clean-room survey (all 403 XOR-certified; 2159 is sample max, <= 2163)",
         CGColor(red: 0.84, green: 0.26, blue: 0.22, alpha: 1.0)),
        ("AlphaTensor 4x4x4:47 F_2", "0 / 1 LIFTED",
         "jac = 2117, aug = 2118, dim(gauge) = 139 inside ker(J)",
         "Exact 491-equation GF(2) XOR Farkas certificate (certificates/mod4_certificate.json)",
         CGColor(red: 0.70, green: 0.16, blue: 0.24, alpha: 1.0))
    ]
    for (i, lr) in liftRows.enumerated() {
        let cy = pB.minY + 450 + CGFloat(i) * 124
        drawRoundedRect(ctx, rect: CGRect(x: pB.minX + 24, y: cy, width: pB.width - 48, height: 108), radius: 10,
                        fill: CGColor(red: 0.968, green: 0.978, blue: 0.994, alpha: 1.0),
                        stroke: CGColor(red: 0.84, green: 0.87, blue: 0.92, alpha: 1.0), lineWidth: 1.2)
        drawRoundedRect(ctx, rect: CGRect(x: pB.minX + 24, y: cy, width: 9, height: 108), radius: 3, fill: lr.4, stroke: nil)
        drawText(ctx, lr.0, x: pB.minX + 46, y: cy + 12, size: 15.5, bold: true, maxWidth: 500)
        drawRoundedRect(ctx, rect: CGRect(x: pB.maxX - 206, y: cy + 12, width: 164, height: 28), radius: 6, fill: lr.4, stroke: nil)
        drawText(ctx, lr.1, x: pB.maxX - 124, y: cy + 16, size: 14, bold: true, color: .white, align: .center, maxWidth: 158)
        drawText(ctx, lr.2, x: pB.minX + 46, y: cy + 46, size: 13.5, bold: true,
                 color: NSColor(calibratedRed: 0.18, green: 0.23, blue: 0.30, alpha: 1.0), maxWidth: pB.width - 80)
        drawText(ctx, lr.3, x: pB.minX + 46, y: cy + 72, size: 12.2, bold: false,
                 color: NSColor(calibratedRed: 0.38, green: 0.43, blue: 0.50, alpha: 1.0), maxWidth: pB.width - 80)
    }

    drawText(ctx, "Takeaway: Breaking 4x4x4:49 -> 48 over Z/ZT cannot arise from GL_4(Qbar)^3 clearing of Lille 48, nor from any of the 403 sampled F_2 rank-48 schemes.",
             x: pB.minX + 26, y: pB.maxY - 46, size: 12.5, bold: true,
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
        opt_sz = optimize_png_palette(fpath, max_bytes=150000)
        assert opt_sz <= 150000, f"{fname} exceeded 150,000 bytes: {opt_sz}"
        print(f"Generated {fname}: {raw_sz} -> {opt_sz} bytes (<= 150,000 PASS)")


if __name__ == "__main__":
    main()
