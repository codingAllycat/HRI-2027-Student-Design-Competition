"""Draw the Jay St-MetroTech R platform (top-down) as SVG (+ PNG via headless Chromium).
Usage: python3 draw_platform.py [output_basename]
Edit platform_data.py for positions; edit this file only to change style.
"""
import os, sys, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("platform_data", os.path.join(HERE, "platform_data.py"))
D = importlib.util.module_from_spec(spec); spec.loader.exec_module(D)

S = 12            # pixels per unit
MX = 40           # left/right margin (px)
TRACK_H = 64      # track band height (px)
TOP = 60          # space above the top track (street labels)
W = (D.PLATFORM_LENGTH - D.PLATFORM_START) * S
PW = D.PLATFORM_WIDTH * S
Y_TRACK1 = TOP
Y_PLAT = Y_TRACK1 + TRACK_H
Y_TRACK2 = Y_PLAT + PW
Y_BOTTOM = Y_TRACK2 + TRACK_H
WIDTH = W + 2 * MX
HEIGHT = Y_BOTTOM + 188

def X(u): return MX + (u - D.PLATFORM_START) * S
def Y(u): return Y_PLAT + u * S

def train(y, direction, label, label_xs=None):
    label_xs = label_xs or [MX + W / 2]
    """Track only (rails + ties) with the travel direction; no train cars (user 19:06 ET)."""
    out = []
    out.append(f'<rect x="0" y="{y}" width="{WIDTH}" height="{TRACK_H}" fill="#eeeeee"/>')
    r1, r2 = y + TRACK_H / 2 - 9, y + TRACK_H / 2 + 9
    tx = 0.0
    while tx < WIDTH:   # sleepers / ties
        out.append(f'<rect x="{tx:.1f}" y="{r1-6:.1f}" width="4" height="{r2-r1+12:.1f}" fill="#b8a88f"/>')
        tx += 14
    for ry in (r1, r2):   # rails
        out.append(f'<line x1="0" y1="{ry:.1f}" x2="{WIDTH}" y2="{ry:.1f}" stroke="#555" stroke-width="2.5"/>')
    mid = y + TRACK_H / 2
    # direction arrows along the track
    step = 240
    ax = MX + 60
    while ax < MX + W - 60:
        if all(abs(ax - lx_) > 150 for lx_ in label_xs):
            a0, a1 = (ax + 30, ax - 30) if direction < 0 else (ax - 30, ax + 30)
            out.append(f'<line x1="{a0}" y1="{mid}" x2="{a1}" y2="{mid}" stroke="#1d3550" stroke-width="3" marker-end="url(#dir)"/>')
        ax += step
    arrow = "\u2190 " + label if direction < 0 else label + " \u2192"
    for cx in label_xs:
        out.append(f'<rect x="{cx-110}" y="{mid-13}" width="220" height="26" rx="4" fill="#ffffff" stroke="#2f4f75" stroke-width="1.2"/>')
        out.append(f'<text x="{cx}" y="{mid+5}" font-size="15" text-anchor="middle" fill="#1d3550">{arrow}</text>')
    return out

def build(show_questions=True, label_xs=None):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH:.0f} {HEIGHT:.0f}" width="{WIDTH:.0f}" height="{HEIGHT:.0f}" font-family="Helvetica, Arial, sans-serif">',
         '<defs><marker id="dir" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#1d3550"/></marker>',
         '<marker id="face" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#7a5a2e"/></marker><marker id="up" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#c0392b"/></marker>\n<pattern id="keep" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="6" height="6" fill="#f8c9c9"/><line x1="0" y1="0" x2="0" y2="6" stroke="#d62728" stroke-width="2"/></pattern><pattern id="hatch" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="4" height="4" fill="#9a9a9a"/><line x1="0" y1="0" x2="0" y2="4" stroke="#333" stroke-width="1.6"/></pattern>',
         '<pattern id="safety" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#f5c400"/><circle cx="4" cy="4" r="1.2" fill="#c99f00"/></pattern></defs>',
         f'<rect width="{WIDTH:.0f}" height="{HEIGHT:.0f}" fill="#ffffff"/>']
    # street references
    for x, name in D.STREETS:
        o.append(f'<line x1="{X(x)}" y1="{TOP-14}" x2="{X(x)}" y2="{TOP}" stroke="#555" stroke-width="1.5" stroke-dasharray="3 2"/>')
        o.append(f'<text x="{X(x)}" y="{TOP-20}" font-size="14" text-anchor="middle" fill="#444">{name} (street above)</text>')
    o.append(f'<text x="{X(D.PLATFORM_START)}" y="22" font-size="17" font-weight="bold" fill="#222">Jay St–MetroTech, R line platform (top-down)</text>')
    o += train(Y_TRACK1, -1, "R train to Court St", label_xs)
    o += train(Y_TRACK2, +1, "R train to DeKalb Av", label_xs)
    for sx in D.SCREENS:   # screens on the tunnel walls, outer side of each track (user 19:35 ET)
        for yy in (Y_TRACK1 + 1, Y_TRACK2 + TRACK_H - 11):
            o.append(f'<rect x="{X(sx):.1f}" y="{yy}" width="{D.SCREEN_LENGTH*S:.1f}" height="10" rx="1.5" fill="#1f2a44" stroke="#0d1424" stroke-width="1"/>')
            o.append(f'<rect x="{X(sx)+3:.1f}" y="{yy+2.5}" width="{D.SCREEN_LENGTH*S-6:.1f}" height="5" fill="#7fb7e6"/>')
    # platform
    o.append(f'<rect x="{X(D.PLATFORM_START)}" y="{Y_PLAT}" width="{W}" height="{PW}" fill="#f4f4f4" stroke="#555" stroke-width="2"/>')
    o.append(f'<rect x="{X(D.PLATFORM_START)}" y="{Y_PLAT}" width="{W}" height="{D.YELLOW_W*S}" fill="url(#safety)"/>')
    o.append(f'<rect x="{X(D.PLATFORM_START)}" y="{Y_PLAT+PW-D.YELLOW_W*S}" width="{W}" height="{D.YELLOW_W*S}" fill="url(#safety)"/>')
    for a_, b_ in D.GOOD_ZONES:   # green: good place for the robot to step in
        gy0 = Y(D.ROW_TOP_Y - D.COLUMN_SIZE / 2); gy1 = Y(D.ROW_BOTTOM_Y + D.COLUMN_SIZE / 2)
        o.append(f'<rect x="{X(a_):.1f}" y="{gy0:.1f}" width="{(b_-a_)*S:.1f}" height="{gy1-gy0:.1f}" fill="#bfe5bf" stroke="#2e8b3e" stroke-width="1.4"/>')
    # stairs / escalators / elevator
    for i, item in enumerate(sorted(D.STAIRS, key=lambda t: t[1])):
        kind, a, b, label, up = item[:5]
        side = item[5] if len(item) > 5 else None
        if side == "wide":   # fills the white area except 0.5 from each yellow strip
            sd = (D.WHITE_WIDTH - 1.0) * S
            sy = Y(D.YELLOW_W + 0.5)
        elif side:
            half = D.WHITE_WIDTH / 2 * S
            sd = half - 4
            sy = Y(D.YELLOW_W) + 2 + (half if side == "bottom" else 0)
        else:
            sd = D.STAIR_DEPTH * S; sy = Y_PLAT + (PW - sd) / 2
        x0, w = X(a), (b - a) * S
        if kind == "elevator":
            o.append(f'<rect x="{x0}" y="{sy}" width="{w}" height="{sd}" fill="#d9e8d4" stroke="#3d6b35" stroke-width="1.8"/>')
            o.append(f'<line x1="{x0}" y1="{sy}" x2="{x0+w}" y2="{sy+sd}" stroke="#3d6b35" stroke-width="1.2"/><line x1="{x0+w}" y1="{sy}" x2="{x0}" y2="{sy+sd}" stroke="#3d6b35" stroke-width="1.2"/>')
        else:
            if kind == "stairs":
                o.append(f'<rect x="{x0}" y="{sy}" width="{w}" height="{sd}" fill="#dedede" stroke="#555" stroke-width="1.6"/>')
                xx = x0 + 4
                while xx < x0 + w - 1:
                    o.append(f'<line x1="{xx:.1f}" y1="{sy}" x2="{xx:.1f}" y2="{sy+sd}" stroke="#777" stroke-width="0.8"/>')
                    xx += 4
            else:  # escalator: blue body with dark handrails on both long sides and fine comb lines
                rail = max(2.5, sd * 0.18)
                o.append(f'<rect x="{x0}" y="{sy}" width="{w}" height="{sd}" rx="3" fill="#cfe3f5" stroke="#2f5f8a" stroke-width="1.6"/>')
                o.append(f'<rect x="{x0}" y="{sy}" width="{w}" height="{rail}" rx="2" fill="#2f5f8a"/>')
                o.append(f'<rect x="{x0}" y="{sy+sd-rail}" width="{w}" height="{rail}" rx="2" fill="#2f5f8a"/>')
                xx = x0 + 2.5
                while xx < x0 + w - 1:
                    o.append(f'<line x1="{xx:.1f}" y1="{sy+rail}" x2="{xx:.1f}" y2="{sy+sd-rail}" stroke="#8fb3d4" stroke-width="0.6"/>')
                    xx += 2.5
        entry = up if kind != "elevator" else ("left" if D.ELEVATOR_DOOR == "right" else "right")   # red at the TAIL end of the UP arrow (user 19:30 ET)
        if entry and kind in D.KEEP_CLEAR_KINDS:   # red no-blocking zone in front of the entrance (lower end / door)
            kl = D.KEEP_CLEAR_LENGTH * S
            side_ = next((v for k_, v in D.KEEP_CLEAR_SIDE_OVERRIDE.items() if abs(k_ - a) < 1e-6), None)
            if side_: entry = "left" if side_ == "right" else "right"
            kx = x0 + w if entry == "left" else x0 - kl
            o.append(f'<rect x="{kx:.1f}" y="{sy}" width="{kl:.1f}" height="{sd}" fill="url(#keep)" stroke="#d62728" stroke-width="1.4"/>')
        if up:
            ym = sy + sd / 2; pad = 3
            xa, xb = (x0 + w - pad, x0 + pad) if up == "left" else (x0 + pad, x0 + w - pad)
            o.append(f'<line x1="{xa}" y1="{ym}" x2="{xb}" y2="{ym}" stroke="#c0392b" stroke-width="2.2" marker-end="url(#up)"/>')
            o.append(f'<text x="{x0+w/2}" y="{sy-3}" font-size="9" font-weight="bold" text-anchor="middle" fill="#c0392b">UP</text>')
        o.append(f'<text x="{x0+w/2}" y="{Y_BOTTOM+20+14*(i%2)}" font-size="12" text-anchor="middle" fill="#222">{label}</text>')
        o.append(f'<line x1="{x0+w/2}" y1="{sy+sd}" x2="{x0+w/2}" y2="{Y_BOTTOM+8+14*(i%2)}" stroke="#999" stroke-width="0.8" stroke-dasharray="2 2"/>')
    import math
    for sx, sy_ in D.STARS:   # star markers (user 20:19 ET)
        cx, cy, R, r = X(sx), Y(sy_), 11, 4.6
        pts = " ".join(f"{cx + (R if k % 2 == 0 else r) * math.sin(math.pi * k / 5):.1f},{cy - (R if k % 2 == 0 else r) * math.cos(math.pi * k / 5):.1f}" for k in range(10))
        o.append(f'<polygon points="{pts}" fill="#ffb000" stroke="#7a4a00" stroke-width="1.4"/>')
    # benches, info boards, bins
    for a, b, yc, d, facing in D.BENCHES:
        o.append(f'<rect x="{X(a)}" y="{Y(yc-d/2)}" width="{(b-a)*S}" height="{d*S}" rx="2" fill="#e3c9a0" stroke="#7a5a2e" stroke-width="1.5"/>')
        n = D.SEATS_PER_BENCH
        for k in range(1, n):
            xs = X(a) + (b - a) * S * k / n
            o.append(f'<line x1="{xs:.1f}" y1="{Y(yc-d/2)}" x2="{xs:.1f}" y2="{Y(yc+d/2)}" stroke="#7a5a2e" stroke-width="1"/>')
        if facing:
            xm = X((a + b) / 2); sgn = 1 if facing == "down" else -1
            y0 = Y(yc + sgn * d / 2) + sgn * 1; y1 = y0 + sgn * 9
            o.append(f'<line x1="{xm}" y1="{y0}" x2="{xm}" y2="{y1}" stroke="#7a5a2e" stroke-width="1.6" marker-end="url(#face)"/>')
    for a, b, yc, d in D.INFO_BOARDS:
        o.append(f'<rect x="{X(a)}" y="{Y(yc-d/2)}" width="{(b-a)*S}" height="{max(d*S,3)}" fill="#2b2b2b"/>')
    for x, y in D.BINS:
        o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{D.BIN_DIAMETER*S/2}" fill="#4f7f5a" stroke="#22402a" stroke-width="1.2"/>')
    # columns
    c = D.COLUMN_SIZE * S
    def col(x, y, hatched):
        fill = "url(#hatch)" if hatched else "#5a5a5a"
        o.append(f'<rect x="{X(x)-c/2}" y="{Y(y)-c/2}" width="{c}" height="{c}" fill="{fill}" stroke="#222" stroke-width="1"/>')
    for x, ht, hb in D.COLUMN_PAIRS:
        col(x, D.ROW_TOP_Y, ht); col(x, D.ROW_BOTTOM_Y, hb)
    for x in D.SINGLE_COLUMNS:
        col(x, D.CENTER_Y, False)
    # questions
    if show_questions:
        for n, x, y in D.QUESTIONS:
            o.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="9" fill="#e4572e"/><text x="{X(x)}" y="{Y(y)+4.5}" font-size="12" font-weight="bold" text-anchor="middle" fill="#fff">{n}</text>')
    # end labels
    o.append(f'<text x="{X(D.PLATFORM_START)}" y="{Y_BOTTOM+56}" font-size="13" fill="#444">◀ Left (west) end</text>')
    o.append(f'<text x="{X(D.PLATFORM_LENGTH)}" y="{Y_BOTTOM+56}" font-size="13" text-anchor="end" fill="#444">Right (east) end ▶</text>')
    # ruler + scale bar
    ry = Y_BOTTOM + 74
    o.append(f'<line x1="{X(D.PLATFORM_START)}" y1="{ry}" x2="{X(D.PLATFORM_LENGTH)}" y2="{ry}" stroke="#999" stroke-width="1"/>')
    for d in range(0, int(D.PLATFORM_LENGTH - D.PLATFORM_START) + 1, 10):
        u = D.PLATFORM_START + d
        o.append(f'<line x1="{X(u)}" y1="{ry-4}" x2="{X(u)}" y2="{ry+4}" stroke="#999"/><text x="{X(u)}" y="{ry+17}" font-size="11" text-anchor="middle" fill="#666">{d}</text>')
    m10 = 50 * 1000 / D.UNIT_MM  # units in 50 m
    bx = X(D.PLATFORM_LENGTH) - m10 * S
    o.append(f'<text x="{X(D.PLATFORM_START)}" y="{ry+34}" font-size="12" fill="#444">Ruler: distance from left end in floor tiles (1 tile = 280 \u00d7 4 mm = {D.UNIT_MM:,} mm)</text>')
    o.append(f'<rect x="{bx}" y="{ry+52}" width="{m10*S}" height="6" fill="#333"/><text x="{bx+m10*S/2}" y="{ry+50}" font-size="12" text-anchor="middle" fill="#333">50 m</text>')
    # legend
    lx = X(D.PLATFORM_START) + 470; ly = ry + 32
    items = [("stairs", "Stairs"), ("esc", "Escalator"), ("col", "Column"), ("hcol", "Column (hatched)"), ("bench", "Bench"), ("bin", "Trash bin"), ("info", "Info board"), ("keep", "Keep clear (robot must not block)"), ("good", "Good spot for the robot"), ("screen", "Screen (tunnel wall)")]
    for i, (k, t) in enumerate(items):
        x = lx + (i % 4) * 190; ly_ = ly + (i // 4) * 20
        if k == "stairs": o.append(f'<rect x="{x-4}" y="{ly_-7}" width="16" height="10" fill="#dedede" stroke="#555"/>')
        if k == "esc": o.append(f'<rect x="{x-4}" y="{ly_-7}" width="16" height="10" rx="2" fill="#cfe3f5" stroke="#2f5f8a"/><rect x="{x-4}" y="{ly_-7}" width="16" height="2.5" fill="#2f5f8a"/><rect x="{x-4}" y="{ly_+0.5}" width="16" height="2.5" fill="#2f5f8a"/>')
        if k == "col": o.append(f'<rect x="{x}" y="{ly_-6}" width="8" height="8" fill="#5a5a5a"/>')
        if k == "hcol": o.append(f'<rect x="{x}" y="{ly_-6}" width="8" height="8" fill="url(#hatch)" stroke="#222"/>')
        if k == "bench": o.append(f'<rect x="{x-4}" y="{ly_-6}" width="16" height="8" fill="#e3c9a0" stroke="#7a5a2e"/>')
        if k == "bin": o.append(f'<circle cx="{x+4}" cy="{ly_-2}" r="4.5" fill="#4f7f5a"/>')
        if k == "keep": o.append(f'<rect x="{x-4}" y="{ly_-7}" width="16" height="10" fill="url(#keep)" stroke="#d62728"/>')
        if k == "good": o.append(f'<rect x="{x-4}" y="{ly_-7}" width="16" height="10" fill="#bfe5bf" stroke="#2e8b3e"/>')
        if k == "screen": o.append(f'<rect x="{x-4}" y="{ly_-7}" width="16" height="9" rx="1.5" fill="#1f2a44"/><rect x="{x-2}" y="{ly_-5}" width="12" height="5" fill="#7fb7e6"/>')
        if k == "info": o.append(f'<rect x="{x-4}" y="{ly_-4}" width="16" height="4" fill="#2b2b2b"/>')
        o.append(f'<text x="{x+18}" y="{ly_+2}" font-size="12" fill="#333">{t}</text>')
    o.append('</svg>')
    return "\n".join(o)

def to_png(svg_path, png_path, vw=None):
    vw = int(vw or WIDTH)
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:  # fall back to Node.js Playwright
        import subprocess, json
        js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();"
              f"const p=await b.newPage({{viewport:{{width:{vw},height:{int(HEIGHT)}}},deviceScaleFactor:2}});"
              f"await p.goto('file://'+{json.dumps(os.path.abspath(svg_path))});await p.screenshot({{path:{json.dumps(png_path)}}});await b.close();}})();")
        subprocess.run(["node", "-e", js], check=True, cwd="/tmp")
        return
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": vw, "height": int(HEIGHT)}, device_scale_factor=2)
        pg.goto("file://" + os.path.abspath(svg_path)); pg.screenshot(path=png_path, full_page=True); b.close()

if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "jay_st_r_platform_v1")
    for suffix, q in (("_review", True), ("", False)):
        svg = base + suffix + ".svg"
        open(svg, "w").write(build(q))
        try: to_png(svg, base + suffix + ".png")
        except Exception as e: print("PNG skipped:", e)
        print("wrote", svg)
    # two-part version (left half / right half), same scale, cut in an empty stretch
    xs_ = X(D.SPLIT_X)
    full = build(False, [xs_ / 2, (xs_ + WIDTH) / 2])
    head_end = full.index(">") + 1
    xs = X(D.SPLIT_X); pad = 20
    for k, (a, b, note) in enumerate(((0, xs + pad, "continues on part 2 \u2192"), (xs - pad, WIDTH, "\u2190 continued from part 1")), start=1):
        w = b - a
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{a:.1f} 0 {w:.1f} {HEIGHT:.0f}" width="{w:.0f}" height="{HEIGHT:.0f}" '
                'font-family="Helvetica, Arial, sans-serif">')
        tx = b - 10 if k == 1 else a + 10
        anchor = "end" if k == 1 else "start"
        extra = (f'<rect x="{a:.1f}" y="0" width="{w:.1f}" height="{HEIGHT:.0f}" fill="none"/>'
                 f'<line x1="{xs:.1f}" y1="{Y_TRACK1-6}" x2="{xs:.1f}" y2="{Y_BOTTOM+6}" stroke="#888" stroke-width="1.2" stroke-dasharray="6 4"/>'
                 f'<text x="{tx:.1f}" y="{Y_TRACK1-12}" font-size="13" text-anchor="{anchor}" fill="#555">Part {k}/2 \u2014 {note}</text>')
        body = full[head_end:].replace("</svg>", extra + "</svg>")
        svg = base + f"_part{k}.svg"
        open(svg, "w").write(head + body)
        try: to_png(svg, base + f"_part{k}.png", w)
        except Exception as e: print("PNG skipped:", e)
        print("wrote", svg)
