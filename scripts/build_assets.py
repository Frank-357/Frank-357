"""Generate the profile's SVG banner and diagrams into ../assets/.

Run from anywhere:  python3 scripts/build_assets.py
Standard library only. Output is deterministic (seeded randomness, no timestamps),
so running the script twice produces byte-identical files.

Where the content comes from
- Text and numbers for each diagram live in the dictionaries near the top of this file.
- Experiment numbers are read from scripts/data/experiment.json, which is copied from the
  experiment project's own results (simulated data). Missing values render as "[TBD]".
- Keep every number traceable to a source before publishing; "[TBD]" must never ship.
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
DATA = HERE / "data"
OUT.mkdir(exist_ok=True)

SANS = "'Avenir Next','Avenir','Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
SERIF = "Georgia,'Times New Roman',Times,serif"
MONO = "'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

# Card palette: one opaque dark surface, so every image reads the same in GitHub light and dark mode.
SURFACE = "#0f1626"
PANEL = "#131d31"
BORDER = "#24304a"
TEXT = "#e8eef5"
TEXT2 = "#aab6c8"
MUTED = "#7c8aa0"
# Categorical slots (validated on #0f1626: CVD dE 8.4, normal vision dE 19.8, all >= 3:1).
BLUE, ORANGE, AQUA, GOLD = "#3987e5", "#d95926", "#199e70", "#c98500"
MAROON = "#800000"
ROSE = "#e07a8a"

# Type scale shared by every diagram (px on the 1200 px canvas; GitHub shows it at about 0.7x on desktop).
T_TITLE, T_SUB, T_BOX, T_DETAIL, T_CAP = 26, 16, 18, 15, 13
CANVAS_W = 1200

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
TBD = "[TBD]"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(name, body):
    (OUT / name).write_text(body.strip() + "\n", encoding="utf-8")
    print("wrote", OUT / name)


def load(name, default):
    p = DATA / name
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else default


def fmt(v, kind="raw"):
    """Format a number for a label; None becomes [TBD]."""
    if v is None or v == "":
        return TBD
    if kind == "pct":  # fraction -> percent with one decimal
        return f"{v * 100:.1f}%"
    if kind == "pct0":
        return f"{v * 100:.0f}%"
    if kind == "int":
        return f"{int(v):,}"
    if kind == "pp":
        return f"{v:g} pp"
    return str(v)


# --------------------------------------------------------------------------- content
STATS = [
    # value, line 1, line 2, source caption, colour
    ("112,475", "company quarters in the backtest", "universe, 2018Q1–2025Q3 (31 quarters)", "Insiders Sell, Funds Buy", BLUE),
    ("47.9M", "fund holding rows in the warehouse,", "one per fund, security and quarter", "Insiders Sell, Funds Buy", BLUE),
    (TBD, "research trials run by the", "factor research harness", "Autonomous Factor Research Harness", AQUA),
    (TBD, "simulated experiments to check", "power and false positive rate", "Payment reminder experiment", GOLD),
    ("~120 s → <1 s", "recurring data queries after moving", "them off an agent loop", "Procurement Pilot", ORANGE),
    ("Faculty Choice", "Award, GW Business Analytics", "Capstone, team of four", "Procurement Pilot", ORANGE),
]

INSIDERS = {
    # Sources: insiders-vs-funds repo at 73a6194 (README, docs/results, git blame, GitHub PR data), checked 2026-12-12.
    "title": "Insiders Sell, Funds Buy: Who Is Right?",
    "sub": "Project Lead / PM · team of four · ADSP 31011 Cloud-Native Data Engineering · Oct – Dec 2026",
    "stages": [  # label, main detail line, optional second line (muted), colour
        ("Research question", "Do stocks that insiders sell", "while funds buy do worse?", ROSE),
        ("Financial data", "SEC Form 4 and 13F filings, prices", "31 quarters, 2018Q1–2025Q3", BLUE),
        ("Data engineering", "47.9M fund holding rows in Snowflake", "GCS, Cloud Run, Cloud SQL, Databricks", BLUE),
        ("Signal construction", "Event date: quarter end + 45 days", "2×2 cells: insiders sell × funds buy", AQUA),
        ("Statistical validation", "Clustered t test, block bootstrap", "11 robustness variants", AQUA),
        ("Findings", "+1.40 pp, p = 0.45, not significant", "winsorized variant: +3.49 pp, p = 0.004", GOLD),
    ],
    "strip_caption": "Who did what",
    "strip": [  # title, up to 3 lines, colour
        ("Project Lead / PM", ["Direction and research design", "Reviewed 61 of 70 teammate PRs", "Merged 100 of the team's 111"], ORANGE),
        ("My technical work", ["Signal spec, data model v1", "Backtest SQL, statistical tests", "Reconciliation, Cloud Run deploy"], BLUE),
        ("Teammates built", ["Form 4 feed and Cloud SQL store", "Databricks 13F pipeline", "Star schema, app, MCP server"], AQUA),
        ("AI assistance", ["Claude Code on most commits", "Drafted 57 of my 97 reviews", "I made design and merge calls"], GOLD),
    ],
}

HARNESS = {
    "trials": None, "families": None, "removed": None, "removed_share": None,
    "split": ("2021", "2022", "2023"),  # discovery, validation, holdout years (pending re-verification)
}

EXPERIMENT_DEFAULT = {
    "design": {"control_rate": None, "treatment_rate": None, "mde_pp": None, "alpha": None,
               "sided": None, "power_target": None, "n_per_group": None, "n_total": None},
    "analysis": {"frequentist": None, "bayesian": None, "decision": None},
    "simulation": {"runs": None},
    "results": [
        {"value": None, "label": "empirical power", "note": None},
        {"value": None, "label": "false positive rate", "note": None},
        {"value": None, "label": "two sided CI coverage", "note": None},
        {"value": None, "label": "one sided bound coverage", "note": None},
    ],
    "power_curve": [],
}


# --------------------------------------------------------------------------- primitives
def card_open(h, title, desc, extra_css="", w=CANVAS_W):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{esc(title)}</title>
<desc id="d">{esc(desc)}</desc>
<style>
text{{font-family:{SANS}}}
.h{{font-size:{T_TITLE}px;font-weight:600;fill:{TEXT}}}
.sub{{font-size:{T_SUB}px;fill:{MUTED};letter-spacing:.3px}}
.lbl{{font-size:{T_SUB}px;fill:{TEXT}}}
.lbl2{{font-size:{T_DETAIL}px;fill:{TEXT2}}}
.cap{{font-size:{T_CAP}px;fill:{MUTED};letter-spacing:1.4px;text-transform:uppercase}}
.num{{font-size:{T_CAP}px;font-weight:700;fill:{MUTED};letter-spacing:1px}}
.mono{{font-family:{MONO};font-size:{T_CAP}px;fill:{TEXT2}}}
{extra_css}
{REDUCED}
@media (prefers-reduced-motion: reduce){{.flow{{display:none}}}}
</style>
<defs>
<linearGradient id="cardbg" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#0c1322"/><stop offset=".7" stop-color="{SURFACE}"/><stop offset="1" stop-color="#1c1020"/>
</linearGradient>
<marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
<path d="M0,0 L10,5 L0,10 z" fill="{TEXT2}"/></marker>
<clipPath id="cardclip"><rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18"/></clipPath>
</defs>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#cardbg)"/>
<rect x="0" y="0" width="{w}" height="5" fill="{MAROON}" clip-path="url(#cardclip)"/>
<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
"""


def header(title, sub):
    return (f'<text x="32" y="52" class="h">{esc(title)}</text>\n'
            f'<text x="32" y="80" class="sub">{esc(sub)}</text>')


def box(x, y, w, h, title, lines=(), color=BLUE, title_size=T_BOX, num=None):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{PANEL}" stroke="{color}" stroke-width="1.6"/>',
           f'<rect x="{x}" y="{y+10}" width="4" height="{h-20}" rx="2" fill="{color}"/>']
    tx = x + 18
    if num is not None:
        out.append(f'<text x="{tx}" y="{y+29}" class="num">{esc(num)}</text>')
        tx += 30
    out.append(f'<text x="{tx}" y="{y+29}" style="font-size:{title_size}px;font-weight:600;fill:{TEXT}">{esc(title)}</text>')
    for i, ln in enumerate(lines):
        out.append(f'<text x="{x+18}" y="{y+54+i*21}" class="lbl2">{esc(ln)}</text>')
    return "\n".join(out)


def arrow(x1, y1, x2, y2, dashed=False):
    d = ' stroke-dasharray="5 5"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{TEXT2}" stroke-width="1.6"{d} marker-end="url(#arr)"/>'


def flow_css(length, dur):
    return (".flow{stroke:%s;stroke-width:3;stroke-linecap:round;stroke-dasharray:14 %d;animation:run %ss linear infinite}"
            "@keyframes run{from{stroke-dashoffset:%d}to{stroke-dashoffset:0}}") % (ROSE, length, dur, length + 14)


# --------------------------------------------------------------------------- banner
def banner():
    W, H = 1600, 500
    rnd = random.Random(357)
    ox, oy = W + 10, 262  # fibers converge at the right edge, like light leaving a cable
    fibers, pulses, dots = [], [], []
    for i in range(46):
        ex = rnd.uniform(820, 1480)
        ey = rnd.uniform(-40, H + 40)
        c1x, c1y = rnd.uniform(1250, 1500), oy + rnd.uniform(-30, 30)
        c2x, c2y = rnd.uniform(800, 1300), ey + rnd.uniform(-120, 120)
        d = f"M{ox:.0f},{oy:.0f} C{c1x:.0f},{c1y:.0f} {c2x:.0f},{c2y:.0f} {ex:.0f},{ey:.0f}"
        op = rnd.uniform(.10, .32)
        fibers.append(f'<path d="{d}" stroke="#ffc9d1" stroke-opacity="{op:.2f}" stroke-width="{rnd.uniform(.6,1.3):.2f}" fill="none"/>')
        if i % 3 == 0:
            dur = rnd.uniform(5, 11)
            delay = rnd.uniform(0, 8)
            pulses.append(f'<path d="{d}" class="pulse" style="animation-duration:{dur:.1f}s;animation-delay:-{delay:.1f}s" fill="none"/>')
        if i % 2 == 0:
            t = rnd.uniform(.45, .9)
            mt = 1 - t  # point on the cubic at t
            px = mt**3*ox + 3*mt*mt*t*c1x + 3*mt*t*t*c2x + t**3*ex
            py = mt**3*oy + 3*mt*mt*t*c1y + 3*mt*t*t*c2y + t**3*ey
            dots.append(f'<circle cx="{px:.0f}" cy="{py:.0f}" r="{rnd.uniform(1.6,3):.1f}" class="dot" style="animation-delay:-{rnd.uniform(0,6):.1f}s"/>')

    # faint candlestick strip: a finance motif, not data
    candles = []
    price = 0.0
    for k in range(64):
        x = 70 + k * 22
        o = price
        price += rnd.gauss(0.1, 1.0)
        c = price
        hi = max(o, c) + abs(rnd.gauss(0, .6))
        lo = min(o, c) - abs(rnd.gauss(0, .6))
        sy = lambda v: 470 - (v + 6) * 4.2
        col = "#7fb3ff" if c >= o else "#ff8a98"
        candles.append(f'<line x1="{x+4}" y1="{sy(hi):.1f}" x2="{x+4}" y2="{sy(lo):.1f}" stroke="{col}"/>'
                       f'<rect x="{x}" y="{sy(max(o,c)):.1f}" width="8" height="{max(abs(sy(o)-sy(c)),1.2):.1f}" fill="{col}"/>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Zijie (Frank) Guo, data systems for investment research and risk</title>
<desc id="d">Banner: Zijie (Frank) Guo. Data systems for investment research and risk. MS in Applied Data Science at the University of Chicago, 2028. George Washington University, CFA Level I, Dongxing Securities, Financial Street Securities.</desc>
<style>
text{{font-family:{SANS}}}
.pulse{{stroke:#fff;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:60 1400;stroke-dashoffset:1460;animation:flow linear infinite;opacity:.75}}
@keyframes flow{{to{{stroke-dashoffset:0}}}}
.dot{{fill:#ffd9df;animation:tw 4.5s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:.95}}}}
.spark{{animation:tw 6s ease-in-out infinite}}
.fade{{opacity:0;animation:in 1.2s ease-out forwards}}
@keyframes in{{to{{opacity:1}}}}
{REDUCED}
@media (prefers-reduced-motion: reduce){{.fade{{opacity:1}}}}
</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="#060a17"/><stop offset=".5" stop-color="#140c1d"/><stop offset=".82" stop-color="#3a0712"/><stop offset="1" stop-color="#5c0d1a"/>
</linearGradient>
<radialGradient id="glow" cx="1" cy=".52" r=".55">
<stop offset="0" stop-color="#ff9aa8" stop-opacity=".55"/><stop offset=".25" stop-color="#b3172e" stop-opacity=".35"/><stop offset="1" stop-color="#800000" stop-opacity="0"/>
</radialGradient>
<linearGradient id="fadeL" x1="0" y1="0" x2="1" y2="0">
<stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset=".78" stop-color="#fff" stop-opacity="1"/>
</linearGradient>
<mask id="fiberMask"><rect width="{W}" height="{H}" fill="url(#fadeL)"/></mask>
<linearGradient id="rule" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="1520" y2="0"><stop offset="0" stop-color="#c9d6e6" stop-opacity=".55"/><stop offset="1" stop-color="#c9d6e6" stop-opacity=".15"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<g opacity=".07">{''.join(candles)}</g>
<g mask="url(#fiberMask)">{''.join(fibers)}{''.join(pulses)}{''.join(dots)}</g>

<g class="fade">
<text x="1530" y="74" text-anchor="end" style="font-family:{SERIF};font-size:21px;letter-spacing:2.2px;fill:#f3f5f8">THE UNIVERSITY OF</text>
<text x="1530" y="128" text-anchor="end" style="font-family:{SERIF};font-size:54px;letter-spacing:1.5px;fill:#f3f5f8">CHICAGO</text>
<line x1="1262" y1="146" x2="1530" y2="146" stroke="#f3f5f8" stroke-opacity=".7"/>
<text x="1530" y="176" text-anchor="end" style="font-size:20px;font-weight:700;letter-spacing:1.2px;fill:#f3f5f8">MS IN APPLIED DATA SCIENCE</text>
</g>

<g class="fade" style="animation-delay:.2s">
<text x="80" y="262" style="font-size:94px;font-weight:300;letter-spacing:3px;fill:#e4f1f4">ZIJIE (FRANK) GUO</text>
<text x="84" y="322" style="font-size:29px;font-weight:400;letter-spacing:3.2px;fill:#d7e2ea">DATA SYSTEMS FOR INVESTMENT RESEARCH AND RISK</text>
<text x="84" y="364" style="font-size:29px;font-weight:400;letter-spacing:3.2px;fill:#d7e2ea">MS APPLIED DATA SCIENCE – UNIVERSITY OF CHICAGO, 2028</text>
</g>
<line x1="84" y1="408" x2="1520" y2="408" stroke="url(#rule)" stroke-width="1.6"/>
<path class="spark" d="M1490,388 q4,16 20,20 q-16,4 -20,20 q-4,-16 -20,-20 q16,-4 20,-20z" fill="#d8dee8" fill-opacity=".55"/>
<text x="84" y="452" class="fade" style="animation-delay:.45s;font-size:20px;letter-spacing:2.4px;fill:#c5d0dc">GEORGE WASHINGTON UNIVERSITY  |  CFA LEVEL I  |  DONGXING SECURITIES  |  FINANCIAL STREET SECURITIES</text>
</svg>"""
    write("banner.svg", svg)


# --------------------------------------------------------------------------- stats
def stats(tiles=STATS):
    rows = (len(tiles) + 2) // 3
    tw, th, gx, gy, x0, y0 = 373, 140, 16, 16, 24, 28
    H = y0 * 2 + rows * th + (rows - 1) * gy
    css = (".big{font-weight:600;fill:%s;letter-spacing:.5px}"
           ".tile{opacity:0;animation:in .8s ease-out forwards}"
           "@keyframes in{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}"
           "@media (prefers-reduced-motion: reduce){.tile{opacity:1}}") % TEXT
    desc = "; ".join(f"{v} {a} {b} ({s})" for v, a, b, s, _ in tiles)
    out = [card_open(H, "At a glance", desc, css)]
    for i, (big, l1, l2, src, col) in enumerate(tiles):
        cx, cy = x0 + (i % 3) * (tw + gx), y0 + (i // 3) * (th + gy)
        size = 40 if len(big) < 9 else 30
        out.append(f'<g class="tile" style="animation-delay:{i*.12:.2f}s">'
                   f'<rect x="{cx}" y="{cy}" width="{tw}" height="{th}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>'
                   f'<rect x="{cx}" y="{cy+16}" width="4" height="{th-32}" rx="2" fill="{col}"/>'
                   f'<text x="{cx+22}" y="{cy+52}" class="big" style="font-size:{size}px">{esc(big)}</text>'
                   f'<text x="{cx+22}" y="{cy+82}" class="lbl2">{esc(l1)}</text>'
                   f'<text x="{cx+22}" y="{cy+102}" class="lbl2">{esc(l2)}</text>'
                   f'<text x="{cx+22}" y="{cy+126}" class="cap" style="font-size:12px">{esc(src)}</text></g>')
    out.append("</svg>")
    write("stats.svg", "\n".join(out))


# --------------------------------------------------------------------------- insiders
def insiders(c=INSIDERS):
    W, H = CANVAS_W, 540
    bw, bh, gap, x0 = 340, 96, 58, 32
    ys = (112, 260)
    xs = [x0 + i * (bw + gap) for i in range(3)]
    # flow path: along row 1, down and back to the start of row 2, along row 2
    y1, y2 = ys[0] + bh / 2, ys[1] + bh / 2
    mid = ys[0] + bh + (ys[1] - ys[0] - bh) / 2
    path = (f"M{xs[0]+40},{y1:.0f} L{xs[2]+bw/2:.0f},{y1:.0f} L{xs[2]+bw/2:.0f},{mid:.0f} "
            f"L{xs[0]+bw/2:.0f},{mid:.0f} L{xs[0]+bw/2:.0f},{y2:.0f} L{xs[2]+bw-40},{y2:.0f}")
    stage_desc = "; ".join(f"{i+1}. {a}: {b}" + (f", {b2}" if b2 else "") for i, (a, b, b2, _) in enumerate(c["stages"]))
    strip_desc = "; ".join(f"{t}: " + ", ".join(lines) for t, lines, _ in c["strip"])
    o = [card_open(H, c["title"], f"Research workflow in six stages. {stage_desc}. Who did what: {strip_desc}.",
                   flow_css(2400, 7))]
    o.append(header(c["title"], c["sub"]))
    o.append(f'<path d="{path}" class="flow" fill="none"/>')
    for i, (label, detail, detail2, col) in enumerate(c["stages"]):
        r, k = divmod(i, 3)
        x, y = xs[k], ys[r]
        o.append(box(x, y, bw, bh, label, [detail], col, num=f"{i+1:02d}"))
        if detail2:
            o.append(f'<text x="{x+18}" y="{y+76}" class="lbl2" style="fill:{MUTED}">{esc(detail2)}</text>')
        if k < 2:
            o.append(arrow(x + bw + 2, y + bh / 2, x + bw + gap - 4, y + bh / 2))
    # connector from the end of row 1 to the start of row 2
    o.append(f'<path d="M{xs[2]+bw/2:.0f},{ys[0]+bh+2} L{xs[2]+bw/2:.0f},{mid:.0f} L{xs[0]+bw/2:.0f},{mid:.0f} '
             f'L{xs[0]+bw/2:.0f},{ys[1]-4}" fill="none" stroke="{TEXT2}" stroke-width="1.6" marker-end="url(#arr)"/>')
    # bottom strip: who did what
    n = len(c["strip"])
    sy, sh, sg = 398, 116, 12
    o.append(f'<text x="32" y="{sy-12}" class="cap">{esc(c["strip_caption"])}</text>')
    sw = (W - 64 - (n - 1) * sg) / n
    for i, (t, lines, col) in enumerate(c["strip"]):
        o.append(box(round(32 + i * (sw + sg)), sy, round(sw), sh, t, lines[:3], col))
    o.append("</svg>")
    write("insiders.svg", "\n".join(o))


# --------------------------------------------------------------------------- harness
def harness(h=HARNESS):
    W, H = CANVAS_W, 486
    d, v, ho = h["split"]
    trials, fam, rem, share = fmt(h["trials"], "int"), fmt(h["families"]), fmt(h["removed"], "int"), fmt(h["removed_share"], "pct0")
    o = [card_open(H, "Autonomous Factor Research Harness",
                   f"An LLM agent proposes factor expressions; a fixed evaluator the agent cannot modify applies discovery {d}, "
                   f"validation {v} and holdout {ho} gates plus correlation deduplication before the factor archive. "
                   f"{trials} cloud trials across {fam} signal families; schema validation removed {rem} factors whose sign "
                   f"flipped out of sample ({share} of the archive).", flow_css(900, 4))]
    o.append(header("Autonomous Factor Research Harness",
                    "Microsoft Qlib · Karpathy's autoresearch loop adapted to factor research · Feb 2026 – present"))
    o.append('<path d="M137,174 L1095,174" class="flow" fill="none"/>')
    o.append(box(32, 122, 210, 104, "LLM agent", ["proposes factor", "expressions"], ROSE))
    o.append(f'<rect x="282" y="104" width="700" height="140" rx="14" fill="none" stroke="{TEXT2}" stroke-opacity=".5" stroke-dasharray="6 6"/>')
    o.append(f'<text x="298" y="127" class="cap">Fixed evaluator the agent cannot modify</text>')
    gates = [("Discovery", d, BLUE), ("Validation", v, BLUE), ("Holdout", ho, BLUE), ("Correlation", "deduplication", AQUA)]
    gx = 300
    for i, (a, b, col) in enumerate(gates):
        o.append(box(gx, 142, 150, 84, a, [b], col))
        if i < 3:
            o.append(arrow(gx + 150, 184, gx + 172, 184))
        gx += 172
    o.append(arrow(242, 174, 298, 174))
    o.append(box(1022, 122, 146, 104, "Factor", ["archive"], GOLD))
    o.append(arrow(982, 174, 1020, 174))
    o.append(f'<path d="M1095,226 C1095,286 137,286 137,228" fill="none" stroke="{TEXT2}" stroke-width="1.4" stroke-dasharray="5 6" marker-end="url(#arr)"/>')
    o.append(f'<text x="600" y="284" text-anchor="middle" class="lbl2">results feed the next proposal</text>')
    finds = [
        ("Scale", [f"{trials} cloud trials", f"across {fam} signal families"], AQUA),
        ("Audit", ["A documented holdout gate was not", "enforced in code; schema validation", f"removed {rem} sign flipped factors", f"({share} of the archive)"], ORANGE),
        ("Attribution", ["Lead strategy showed a significant", "cash and beta contribution, not pure", "alpha; repositioned as a reproducible", "research platform"], GOLD),
    ]
    fx = 32
    for (t, lines, col), w in zip(finds, [318, 418, 418]):
        o.append(box(fx, 316, w - 16, 142, t, lines, col))
        fx += w + 2
    o.append("</svg>")
    write("harness.svg", "\n".join(o))


# --------------------------------------------------------------------------- experiment
def experiment(e=None):
    e = e or load("experiment.json", EXPERIMENT_DEFAULT)
    ds, an, res = e["design"], e["analysis"], e["results"]
    runs = fmt(e["simulation"]["runs"], "int")
    W, H = CANVAS_W, 596
    title = "Can payment reminders reduce credit card delinquency?"
    desc = (f"Simulated A/B experiment. {fmt(ds['n_total'], 'int')} simulated cardholders randomized to control "
            f"(no reminder, on time payment {fmt(ds['control_rate'], 'pct')}) or treatment (reminder, {fmt(ds['treatment_rate'], 'pct')}). "
            f"Minimum detectable effect {fmt(ds['mde_pp'], 'pp')}, alpha {fmt(ds['alpha'])}, target power {fmt(ds['power_target'], 'pct0')}, "
            f"{fmt(ds['n_per_group'], 'int')} per group. Across {runs} simulated experiments: "
            + "; ".join(f"{r['label']} {fmt(r['value'])}" for r in res) + ". All data are simulated.")
    o = [card_open(H, title, desc, flow_css(700, 4))]
    o.append(header(title, "Simulated A/B experiment · ADSP 31014 Statistical Models for Data Science · Dec 2026 · all data simulated"))

    # design: population -> randomize -> two arms
    o.append(f'<text x="32" y="118" class="cap">Experimental design</text>')
    o.append('<path d="M120,198 L440,198" class="flow" fill="none"/>')
    o.append(box(32, 134, 196, 128, "Cardholders", ["simulated", f"N = {fmt(ds['n_total'], 'int')}"], TEXT2))
    o.append(arrow(230, 198, 266, 198))
    o.append(box(268, 150, 150, 96, "Randomize", ["50 / 50"], ROSE))
    o.append(arrow(420, 188, 462, 164))
    o.append(arrow(420, 208, 462, 234))
    o.append(box(464, 130, 256, 66, "Control: no reminder", [f'on time payment {fmt(ds["control_rate"], "pct")}'], BLUE))
    o.append(box(464, 202, 256, 66, "Treatment: reminder", [f'on time payment {fmt(ds["treatment_rate"], "pct")}'], AQUA))

    # sample size and power
    px, py, pw, ph = 752, 130, 416, 138
    o.append(f'<text x="{px}" y="118" class="cap">Sample size and power</text>')
    o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL}" stroke="{GOLD}" stroke-width="1.6"/>')
    o.append(f'<rect x="{px}" y="{py+10}" width="4" height="{ph-20}" rx="2" fill="{GOLD}"/>')
    o.append(f'<text x="{px+18}" y="{py+30}" class="lbl2">MDE {fmt(ds["mde_pp"], "pp")} · α = {fmt(ds["alpha"])} {fmt(ds["sided"]) if ds["sided"] else ""}</text>')
    o.append(f'<text x="{px+18}" y="{py+52}" class="lbl2">target power {fmt(ds["power_target"], "pct0")}</text>')
    o.append(f'<text x="{px+18}" y="{py+92}" style="font-size:30px;font-weight:600;fill:{TEXT}">n = {fmt(ds["n_per_group"], "int")}</text>')
    o.append(f'<text x="{px+18}" y="{py+116}" class="lbl2">per group · {fmt(ds["n_total"], "int")} total</text>')
    curve = e.get("power_curve") or []
    cx0, cy0, cw, chh = px + 236, py + 18, 164, 92
    o.append(f'<line x1="{cx0}" y1="{cy0+chh}" x2="{cx0+cw}" y2="{cy0+chh}" stroke="{BORDER}"/>')
    o.append(f'<line x1="{cx0}" y1="{cy0}" x2="{cx0}" y2="{cy0+chh}" stroke="{BORDER}"/>')
    if len(curve) >= 2:
        nmax = max(n for n, _ in curve)
        pts = " ".join(f"{cx0 + n / nmax * cw:.1f},{cy0 + chh - p * chh:.1f}" for n, p in curve)
        o.append(f'<polyline points="{pts}" fill="none" stroke="{GOLD}" stroke-width="2"/>')
        if ds.get("power_target") is not None:
            ty = cy0 + chh - ds["power_target"] * chh
            o.append(f'<line x1="{cx0}" y1="{ty:.1f}" x2="{cx0+cw}" y2="{ty:.1f}" stroke="{MUTED}" stroke-dasharray="3 3"/>')
        if ds.get("n_per_group") is not None:
            nx = cx0 + ds["n_per_group"] / nmax * cw
            o.append(f'<line x1="{nx:.1f}" y1="{cy0}" x2="{nx:.1f}" y2="{cy0+chh}" stroke="{MUTED}" stroke-dasharray="3 3"/>')
    else:
        o.append(f'<text x="{cx0+cw/2:.0f}" y="{cy0+chh/2+5:.0f}" text-anchor="middle" class="lbl2">power curve {TBD}</text>')
    o.append(f'<text x="{cx0+cw/2:.0f}" y="{cy0+chh+18}" text-anchor="middle" class="cap" style="font-size:11px">power vs n per group</text>')

    # analysis
    ay, ah = 310, 84
    o.append(f'<text x="32" y="{ay-12}" class="cap">Analysis of each simulated experiment</text>')
    aw = (W - 64 - 2 * 16) / 3
    for i, (t, key, col) in enumerate([("Frequentist test", "frequentist", BLUE), ("Bayesian model", "bayesian", AQUA),
                                       ("Business decision", "decision", ORANGE)]):
        o.append(box(round(32 + i * (aw + 16)), ay, round(aw), ah, t, [fmt(an.get(key))], col))
    # results strip
    ry, rh = 442, 106
    o.append(f'<text x="32" y="{ry-12}" class="cap">Across {runs} simulated experiments</text>')
    rw = (W - 64 - 3 * 16) / 4
    for i, r in enumerate(res[:4]):
        x = round(32 + i * (rw + 16))
        o.append(f'<rect x="{x}" y="{ry}" width="{round(rw)}" height="{rh}" rx="12" fill="{PANEL}" stroke="{BORDER}"/>')
        o.append(f'<rect x="{x}" y="{ry+16}" width="4" height="{rh-32}" rx="2" fill="{[GOLD, ORANGE, BLUE, AQUA][i]}"/>')
        o.append(f'<text x="{x+20}" y="{ry+44}" style="font-size:30px;font-weight:600;fill:{TEXT}">{esc(fmt(r["value"]))}</text>')
        o.append(f'<text x="{x+20}" y="{ry+70}" class="lbl2">{esc(r["label"])}</text>')
        o.append(f'<text x="{x+20}" y="{ry+91}" class="lbl2" style="fill:{MUTED}">{esc(fmt(r.get("note")))}</text>')
    o.append(f'<text x="32" y="{H-20}" class="lbl2" style="font-size:13px;fill:{MUTED}">All data are simulated. '
             f'Rates and coverage come from repeated simulation, not from a real bank experiment.</text>')
    o.append("</svg>")
    write("experiment.svg", "\n".join(o))


# --------------------------------------------------------------------------- procurement
def procurement():
    W, H = CANVAS_W, 486
    o = [card_open(H, "Procurement Pilot architecture",
                   "Hybrid LangGraph system: plan review before any agent runs, an LLM for intent and task planning, deterministic "
                   "parsers and direct analytics queries for the steps that drive decisions, analytics and optimization modules built by "
                   "teammates, a Streamlit decision workflow with approve, modify or discard controls for each optimization result, and "
                   "execution traces. Recurring data queries went from about 120 seconds to under one second.", flow_css(1400, 5))]
    o.append(header("Procurement Pilot: hybrid LangGraph decision system",
                    "System Architect · team of four · GW Business Analytics Capstone · Jan – May 2026 · Faculty Choice Award"))
    o.append('<path d="M120,198 L440,198 L470,286 L740,286 L780,220 L1010,198" class="flow" fill="none"/>')
    o.append(box(32, 156, 170, 84, "User request", ["planning question"], TEXT2))
    o.append(box(232, 156, 180, 84, "Plan review", ["before any agent runs"], GOLD))
    o.append(arrow(202, 198, 230, 198))
    o.append(arrow(412, 198, 440, 198))
    o.append(f'<rect x="442" y="110" width="300" height="236" rx="14" fill="none" stroke="{TEXT2}" stroke-opacity=".5" stroke-dasharray="6 6"/>')
    o.append(f'<text x="458" y="133" class="cap">LangGraph router</text>')
    o.append(box(458, 144, 268, 84, "LLM", ["intent and task planning"], ROSE))
    o.append(box(458, 244, 268, 84, "Deterministic parsers", ["steps that drive decisions"], BLUE))
    tools = ["Demand forecasting", "BOM requirements", "Inventory triggers", "Supplier risk scoring", "Executive summary"]
    o.append(f'<text x="782" y="133" class="cap">Modules built by teammates</text>')
    for i, t in enumerate(tools):
        yy = 144 + i * 40
        o.append(f'<rect x="782" y="{yy}" width="200" height="32" rx="8" fill="{PANEL}" stroke="{AQUA}" stroke-width="1.3"/>')
        o.append(f'<text x="796" y="{yy+21}" class="lbl" style="font-size:15px">{esc(t)}</text>')
    o.append(arrow(742, 228, 780, 228))
    o.append(box(1012, 156, 156, 84, "Streamlit", ["decision workflow"], ORANGE))
    o.append(arrow(982, 228, 1010, 206))
    for i, (t, col) in enumerate([("Approve", AQUA), ("Modify", GOLD), ("Discard", ORANGE)]):
        yy = 260 + i * 30
        o.append(f'<rect x="1012" y="{yy}" width="156" height="24" rx="12" fill="none" stroke="{col}" stroke-width="1.4"/>')
        o.append(f'<text x="1090" y="{yy+17}" text-anchor="middle" class="lbl2">{t}</text>')
    o.append(f'<text x="1090" y="{260+3*30+12}" text-anchor="middle" class="cap" style="font-size:11px">human review</text>')
    o.append(f'<rect x="32" y="378" width="700" height="80" rx="12" fill="{PANEL}" stroke="{BORDER}"/>')
    o.append(f'<text x="50" y="406" class="cap">Execution traces</text>')
    o.append(f'<text x="50" y="436" class="lbl">agent selection · parameters · outputs · latency, kept for audit</text>')
    o.append(f'<rect x="752" y="378" width="416" height="80" rx="12" fill="{PANEL}" stroke="{BORDER}"/>')
    o.append(f'<text x="770" y="406" class="cap">Recurring data queries</text>')
    o.append(f'<text x="770" y="442" style="font-size:28px;font-weight:600;fill:{TEXT}">~120 s → under 1 s</text>')
    o.append("</svg>")
    write("procurement.svg", "\n".join(o))


# --------------------------------------------------------------------------- divider
def divider():
    W, H = CANVAS_W, 18
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="divider">
<style>.g{{animation:slide 7s ease-in-out infinite alternate}}@keyframes slide{{from{{transform:translateX(-500px)}}to{{transform:translateX(900px)}}}}{REDUCED}</style>
<defs><linearGradient id="l" x1="0" x2="1"><stop offset="0" stop-color="#800000" stop-opacity="0"/><stop offset=".5" stop-color="#800000"/><stop offset="1" stop-color="#800000" stop-opacity="0"/></linearGradient>
<linearGradient id="s" x1="0" x2="1"><stop offset="0" stop-color="{ROSE}" stop-opacity="0"/><stop offset=".5" stop-color="#ffd9df"/><stop offset="1" stop-color="{ROSE}" stop-opacity="0"/></linearGradient></defs>
<rect x="0" y="8" width="{W}" height="2" fill="url(#l)"/>
<rect class="g" x="0" y="7" width="300" height="4" rx="2" fill="url(#s)"/>
</svg>"""
    write("divider.svg", svg)


if __name__ == "__main__":
    banner(); stats(); insiders(); harness(); experiment(); procurement(); divider()
