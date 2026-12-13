"""Generate the profile's SVG banner and diagrams into ../assets/.

Run from anywhere:  python3 scripts/build_assets.py
Standard library only. Output is deterministic (seeded randomness, no timestamps),
so running the script twice produces byte-identical files.

Where the content comes from
- Text and numbers for each diagram live in the dictionaries near the top of this file.
- Diagrams carry no title or subtitle: the README heading and credit line above each one do that.
- Experiment numbers are read from scripts/data/experiment.json, which is copied from the
  experiment project's own results (simulated data). A missing value stops the build
  instead of rendering a placeholder.
- Keep every number traceable to a source before publishing.
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"
DATA = HERE / "data"
OUT.mkdir(exist_ok=True)

SANS = "'Avenir Next','Avenir','Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"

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
# Colour roles, the same in every diagram: ROSE question or input, BLUE data and pipeline,
# AQUA checks and validation, GOLD results, ORANGE decisions and human review, TEXT2 neutral.
T_BOX, T_DETAIL, T_CAP, T_NOTE = 18, 15, 15, 16  # floor: nothing below 15 px
CANVAS_W = 1200

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def write(name, body):
    (OUT / name).write_text(body.strip() + "\n", encoding="utf-8")
    print("wrote", OUT / name)


def load(name):
    return json.loads((DATA / name).read_text(encoding="utf-8"))


def fmt(v, kind="raw"):
    """Format a number for a label; a missing value is an error, never a placeholder."""
    if v is None or v == "":
        raise ValueError("missing value for a diagram label")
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
# Sources: claims tables of the profile upgrade (insiders-vs-funds repo at 73a6194; private harness repo audit;
# experiment results in scripts/data/experiment.json; procurement team repo commits), checked 2026-12-12.
INSIDERS = {
    "stages": [  # label, main line, second line (muted), colour
        ("Research question", "Among stocks funds were buying,", "do insider sales predict worse returns?", ROSE),
        ("Financial data", "SEC Form 4 and 13F filings, prices", "31 quarters, 2018Q1–2025Q3", BLUE),
        ("Data engineering", "47.9M fund holding rows in Snowflake", "GCS, Cloud Run, Cloud SQL, Databricks", BLUE),
        ("Signal construction", "Event date: quarter end + 45 days", "2×2 cells: insiders sell × funds buy", BLUE),
        ("Statistical validation", "Clustered t test, block bootstrap", "11 robustness variants", AQUA),
        ("Findings", "Sell + buy vs buy only: +1.40 pp", "p = 0.45, not significant", GOLD),
    ],
    "strip_caption": "Who did what",
    "strip": [  # title, up to 3 lines, colour
        ("Project Lead / PM", ["Direction and research design", "Rules, data freeze, scope calls", "Merged 100 of 111 team PRs"], ORANGE),
        ("My technical work", ["Signal spec, data model v1", "Backtest SQL, statistical tests", "Reconciliation, Cloud Run deploy"], BLUE),
        ("Teammates built", ["Form 4 feed, Cloud SQL store", "Databricks 13F pipeline", "Star schema, app, MCP server"], BLUE),
        ("AI assistance", ["Claude Code on most commits", "Drafted most of my reviews", "Design and merge calls: mine"], TEXT2),
    ],
}

HARNESS = {
    "evaluator": "Evaluation module (agent not allowed to edit)",
    "gates": [("Discovery", "2021"), ("Validation", "2022"), ("Correlation", "screen vs archive"), ("Holdout", "2023")],
    "findings": [  # title, lines, colour
        ("Agent trials", ["Trial counter reached 4,622;", "about 2,850 trials have records,", "across 19 factor families"], BLUE),
        ("Audit", ["A documented holdout rule was never", "enforced in code. Enforcing it removed",
                   "197 of 670 archived factors (29%);", "it is now a schema check."], AQUA),
        ("Attribution", ["Headline return to volatility ratio came", "mostly from cash, market and style",
                         "exposure, not stock selection;", "no significant alpha."], GOLD),
    ],
    "footnote": "A later review found the 2023 holdout was reused during the search, so results are exploratory.",
}


# --------------------------------------------------------------------------- primitives
def card_open(h, title, desc, extra_css="", w=CANVAS_W):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">
<title id="t">{esc(title)}</title>
<desc id="d">{esc(desc)}</desc>
<style>
text{{font-family:{SANS}}}
.lbl{{font-size:{T_DETAIL}px;fill:{TEXT}}}
.lbl2{{font-size:{T_DETAIL}px;fill:{TEXT2}}}
.note{{font-size:{T_NOTE}px;fill:{MUTED}}}
.cap{{font-size:{T_CAP}px;fill:{MUTED};letter-spacing:1.4px;text-transform:uppercase}}
.num{{font-size:{T_CAP}px;font-weight:700;fill:{MUTED};letter-spacing:1px}}
{extra_css}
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


def box(x, y, w, h, title, lines=(), color=BLUE, num=None, muted_from=None):
    """Neutral panel with one coloured accent bar; the colour carries the role, not the border."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.4"/>',
           f'<rect x="{x}" y="{y+12}" width="4" height="{h-24}" rx="2" fill="{color}"/>']
    tx = x + 20
    if num is not None:
        out.append(f'<text x="{tx}" y="{y+30}" class="num">{esc(num)}</text>')
        tx += 32
    out.append(f'<text x="{tx}" y="{y+30}" style="font-size:{T_BOX}px;font-weight:600;fill:{TEXT}">{esc(title)}</text>')
    for i, ln in enumerate(lines):
        style = f' style="fill:{MUTED}"' if muted_from is not None and i >= muted_from else ""
        out.append(f'<text x="{x+20}" y="{y+56+i*22}" class="lbl2"{style}>{esc(ln)}</text>')
    return "\n".join(out)


def arrow(x1, y1, x2, y2, dashed=False):
    d = ' stroke-dasharray="5 5"' if dashed else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{TEXT2}" stroke-width="1.6"{d} marker-end="url(#arr)"/>'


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
<desc id="d">Banner: Zijie (Frank) Guo. Data systems for investment research and risk. MS in Applied Data Science at the University of Chicago, expected 2028. George Washington University, CFA Level I, Dongxing Securities, Financial Street Securities.</desc>
<style>
text{{font-family:{SANS}}}
.pulse{{stroke:#fff;stroke-width:1.6;stroke-linecap:round;stroke-dasharray:60 1400;stroke-dashoffset:1460;animation:flow linear infinite;opacity:.75}}
@keyframes flow{{to{{stroke-dashoffset:0}}}}
.dot{{fill:#ffd9df;animation:tw 4.5s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:.95}}}}
.spark{{animation:tw 6s ease-in-out infinite}}
{REDUCED}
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
<filter id="soft" x="-20%" y="-50%" width="140%" height="200%"><feGaussianBlur stdDeviation="22"/></filter>
<mask id="fiberMask"><rect width="{W}" height="{H}" fill="url(#fadeL)"/><g filter="url(#soft)" fill="#000"><rect x="40" y="170" width="1240" height="220"/><rect x="40" y="420" width="1420" height="50"/></g></mask>
<linearGradient id="rule" gradientUnits="userSpaceOnUse" x1="84" y1="0" x2="1520" y2="0"><stop offset="0" stop-color="#c9d6e6" stop-opacity=".55"/><stop offset="1" stop-color="#c9d6e6" stop-opacity=".15"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>
<g opacity=".07">{''.join(candles)}</g>
<g mask="url(#fiberMask)">{''.join(fibers)}{''.join(pulses)}{''.join(dots)}</g>

<g>
<text x="80" y="262" style="font-size:94px;font-weight:300;letter-spacing:3px;fill:#e4f1f4">ZIJIE (FRANK) GUO</text>
<text x="84" y="322" style="font-size:29px;font-weight:400;letter-spacing:3.2px;fill:#d7e2ea">DATA SYSTEMS FOR INVESTMENT RESEARCH AND RISK</text>
<text x="84" y="364" style="font-size:24px;font-weight:400;letter-spacing:2.6px;fill:#d7e2ea">MS IN APPLIED DATA SCIENCE  ·  UNIVERSITY OF CHICAGO  ·  EXPECTED 2028</text>
</g>
<line x1="84" y1="408" x2="1520" y2="408" stroke="url(#rule)" stroke-width="1.6"/>
<path class="spark" d="M1490,388 q4,16 20,20 q-16,4 -20,20 q-4,-16 -20,-20 q16,-4 20,-20z" fill="#d8dee8" fill-opacity=".55"/>
<text x="84" y="452" style="font-size:20px;letter-spacing:2.4px;fill:#c5d0dc">GEORGE WASHINGTON UNIVERSITY  ·  CFA LEVEL I  ·  DONGXING SECURITIES  ·  FINANCIAL STREET SECURITIES</text>
</svg>"""
    write("banner.svg", svg)


# --------------------------------------------------------------------------- insiders
def insiders(c=INSIDERS):
    W, H = CANVAS_W, 476
    bw, bh, gap, x0 = 340, 104, 58, 32
    ys = (28, 180)
    xs = [x0 + i * (bw + gap) for i in range(3)]
    mid = ys[0] + bh + (ys[1] - ys[0] - bh) / 2
    stage_desc = "; ".join(f"{i+1}. {a}: {b.rstrip(',')}, {b2}" for i, (a, b, b2, _) in enumerate(c["stages"]))
    strip_desc = "; ".join(f"{t}: " + ", ".join(lines) for t, lines, _ in c["strip"])
    o = [card_open(H, "Insiders Sell, Funds Buy: research workflow and who did what",
                   f"Research workflow in six stages. {stage_desc}. Who did what. {strip_desc}.")]
    for i, (label, detail, detail2, col) in enumerate(c["stages"]):
        r, k = divmod(i, 3)
        x, y = xs[k], ys[r]
        o.append(box(x, y, bw, bh, label, [detail, detail2], col, num=f"{i+1:02d}", muted_from=1))
        if k < 2:
            o.append(arrow(x + bw + 2, y + bh / 2, x + bw + gap - 4, y + bh / 2))
    o.append(f'<path d="M{xs[2]+bw/2:.0f},{ys[0]+bh+2} L{xs[2]+bw/2:.0f},{mid:.0f} L{xs[0]+bw/2:.0f},{mid:.0f} '
             f'L{xs[0]+bw/2:.0f},{ys[1]-4}" fill="none" stroke="{TEXT2}" stroke-width="1.6" marker-end="url(#arr)"/>')
    n = len(c["strip"])
    sy, sh, sg = 336, 116, 12
    o.append(f'<text x="32" y="{sy-14}" class="cap">{esc(c["strip_caption"])}</text>')
    sw = (W - 64 - (n - 1) * sg) / n
    for i, (t, lines, col) in enumerate(c["strip"]):
        o.append(box(round(32 + i * (sw + sg)), sy, round(sw), sh, t, lines[:3], col))
    o.append("</svg>")
    write("insiders.svg", "\n".join(o))


# --------------------------------------------------------------------------- harness
def harness(h=HARNESS):
    W, H = CANVAS_W, 452
    finds = h["findings"]
    gate_desc = ", ".join(f"{a} {b}" for a, b in h["gates"])
    find_desc = " ".join(f"{t}: " + " ".join(lines).rstrip(".") + "." for t, lines, _ in finds)
    o = [card_open(H, "Autonomous Factor Research Harness: loop and audit findings",
                   f"An LLM agent proposes factor expressions; an evaluation module the agent was not allowed to edit scores "
                   f"each candidate in order: {gate_desc}; kept candidates go to the factor archive, and results feed the "
                   f"next proposal. {find_desc} {h['footnote']}")]
    o.append(box(32, 40, 180, 104, "LLM agent", ["proposes factor", "expressions"], ROSE))
    o.append(f'<rect x="236" y="22" width="756" height="140" rx="14" fill="none" stroke="{TEXT2}" stroke-opacity=".5" stroke-dasharray="6 6"/>')
    o.append(f'<text x="252" y="46" class="cap">{esc(h["evaluator"])}</text>')
    gw, gg, gx = 164, 22, 254
    for i, (a, b) in enumerate(h["gates"]):
        o.append(box(gx, 58, gw, 84, a, [b], AQUA))
        if i < 3:
            o.append(arrow(gx + gw + 1, 100, gx + gw + gg - 3, 100))
        gx += gw + gg
    o.append(arrow(213, 92, 252, 92))
    o.append(box(1016, 40, 152, 104, "Archive", ["kept factors"], GOLD))
    o.append(arrow(976, 92, 1014, 92))
    o.append(f'<path d="M1092,146 C1092,214 122,214 122,148" fill="none" stroke="{TEXT2}" stroke-width="1.4" stroke-dasharray="5 6" marker-end="url(#arr)"/>')
    o.append(f'<text x="607" y="226" text-anchor="middle" class="lbl2">results feed the next proposal</text>')
    fx = 32
    for (t, lines, col), w in zip(finds, [300, 402, 402]):
        o.append(box(fx, 252, w, 146, t, lines, col))
        fx += w + 16
    o.append(f'<text x="32" y="{H-22}" class="note">{esc(h["footnote"])}</text>')
    o.append("</svg>")
    write("harness.svg", "\n".join(o))


# --------------------------------------------------------------------------- experiment
def experiment(e=None):
    """Simulated A/B test. Every number comes from scripts/data/experiment.json (simulated data)."""
    e = e or load("experiment.json")
    ds, one, res, bay, dec = e["design"], e["single_experiment"], e["results"], e["bayesian_pt"], e["decision"]
    weak = bay["weak_prior_N(0,5pt)"]
    pct = lambda x: fmt(x, "pct")
    pct0 = lambda x: fmt(x, "pct0")
    n, n_tot, runs = fmt(ds["n_per_group"], "int"), fmt(ds["n_total"], "int"), fmt(res["runs"], "int")
    lift = f"+{ds['mde_pt']:g} pp"
    base, treat = pct0(ds["baseline_payment_rate"]), pct0(ds["treatment_payment_rate"])
    be = f"{dec['break_even_pt']:g} pp"
    lb = f"+{one['lower_bound_one_sided_pt']:.2f} pp"
    tiles = [
        (pct(res["empirical_power"]["rate"]), "empirical power", f"design {pct0(res['empirical_power']['design'])}"),
        (pct(res["false_positive_rate"]["rate"]), "false positive rate",
         f"{runs} A/A tests · design {pct0(res['false_positive_rate']['design'])}"),
        (pct(res["coverage_one_sided"]["rate"]), "one sided bound coverage", f"design {pct0(res['coverage_one_sided']['design'])}"),
        (pct(res["coverage_two_sided"]["rate"]), "two sided CI coverage", f"design {pct0(res['coverage_two_sided']['design'])}"),
    ]
    analysis = [
        ("Frequentist test", [f"estimate +{one['tau_hat_pt']:.2f} pp, one sided p = {one['p_one_sided']:g}",
                              f"95% lower bound {lb}"], GOLD),
        ("Bayesian model (PyMC)", [f"posterior mean +{weak['mean']:.2f} pp (weak prior)",
                                   f"95% credible interval {weak['ci95'][0]:.2f} to {weak['ci95'][1]:.2f} pp",
                                   f"skeptical prior: P(effect > {be}) ≈ {dec['skeptical_p_above_break_even']:g}"], GOLD),
        ("Business decision", [f"lower bound {lb} is far above", f"the {be} needed to cover the", "reminder cost (costs assumed)"], ORANGE),
    ]
    outcome = "Payment rate = share who paid at least the minimum within 30 days after the due date"
    design_lines = [f"one sided, alpha {ds['alpha_one_sided']:g}, power {pct0(ds['target_power'])}",
                    f"planned lift {lift} ({base} → {treat})"]
    half = pct0(ds["power_at_half_mde"])
    desc = (f"Simulated A/B experiment on a credit risk question; all data are simulated. {n_tot} simulated cardholders "
            f"randomized 50/50 to no reminder or an app push plus SMS three days before the due date. {outcome}. Design: "
            + ", ".join(design_lines) + f", {n} per group; {half} power if the true lift is +0.5 pp. "
            f"One simulated experiment (true effect +{one['true_effect_pt']:.2f} pp): "
            + "; ".join(f"{t}: " + ", ".join(lines) for t, lines, _ in analysis)
            + f". Across {runs} simulated experiments: " + "; ".join(f"{lab} {v} ({note})" for v, lab, note in tiles) + ".")
    W, H = CANVAS_W, 616
    o = [card_open(H, "Payment reminder experiment (simulated data)", desc)]
    o.append(f'<rect x="988" y="18" width="180" height="30" rx="15" fill="none" stroke="{GOLD}" stroke-width="1.6"/>'
             f'<text x="1078" y="38" text-anchor="middle" style="font-size:15px;font-weight:700;letter-spacing:1.4px;fill:{GOLD}">SIMULATED DATA</text>')
    # design
    o.append('<text x="32" y="42" class="cap">Experimental design</text>')
    o.append(box(32, 76, 170, 96, "Cardholders", [f"N = {n_tot}"], ROSE))
    o.append(arrow(204, 124, 230, 124))
    o.append(box(232, 82, 124, 84, "Randomize", ["50 / 50"], TEXT2))
    o.append(arrow(358, 114, 388, 96))
    o.append(arrow(358, 134, 388, 192))
    o.append(box(392, 56, 316, 84, "Control: no reminder", [f"assumed payment rate {base}"], BLUE))
    o.append(box(392, 152, 316, 84, "Treatment: push + SMS", ["3 days before the due date"], BLUE))
    px, py, pw, ph = 740, 56, 428, 180
    o.append(f'<text x="{px}" y="42" class="cap">Sample size and power</text>')
    o.append(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.4"/>')
    o.append(f'<rect x="{px}" y="{py+12}" width="4" height="{ph-24}" rx="2" fill="{ORANGE}"/>')
    for i, t in enumerate(design_lines):
        o.append(f'<text x="{px+20}" y="{py+32+i*24}" class="lbl2">{esc(t)}</text>')
    o.append(f'<text x="{px+20}" y="{py+116}" style="font-size:30px;font-weight:600;fill:{TEXT}">n = {n} per group</text>')
    o.append(f'<text x="{px+20}" y="{py+148}" class="lbl2">{n_tot} total · {half} power if the true lift is +0.5 pp</text>')
    o.append(f'<text x="32" y="270" class="note">{esc(outcome)}</text>')
    # one simulated experiment
    ay, ah = 316, 112
    o.append(f'<text x="32" y="{ay-14}" class="cap">One simulated experiment (true effect +{one["true_effect_pt"]:.2f} pp)</text>')
    aw = (W - 64 - 2 * 16) / 3
    for i, (t, lines, col) in enumerate(analysis):
        o.append(box(round(32 + i * (aw + 16)), ay, round(aw), ah, t, lines, col))
    # repeated simulation
    ry, rh = 478, 98
    o.append(f'<text x="32" y="{ry-14}" class="cap">Across {runs} repeated simulated experiments</text>')
    rw = (W - 64 - 3 * 16) / 4
    for i, (v, lab, note) in enumerate(tiles):
        x = round(32 + i * (rw + 16))
        o.append(f'<rect x="{x}" y="{ry}" width="{round(rw)}" height="{rh}" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.4"/>')
        o.append(f'<rect x="{x}" y="{ry+12}" width="4" height="{rh-24}" rx="2" fill="{AQUA}"/>')
        o.append(f'<text x="{x+20}" y="{ry+38}" style="font-size:28px;font-weight:600;fill:{TEXT}">{esc(v)}</text>')
        o.append(f'<text x="{x+20}" y="{ry+62}" class="lbl2">{esc(lab)}</text>')
        o.append(f'<text x="{x+20}" y="{ry+84}" class="lbl2" style="fill:{MUTED}">{esc(note)}</text>')
    o.append(f'<text x="32" y="{H-14}" class="note">All data are simulated; this is not a real bank experiment. '
             f'Each rate is within Monte Carlo error of its design value.</text>')
    o.append("</svg>")
    write("experiment.svg", "\n".join(o))


# --------------------------------------------------------------------------- procurement
def procurement():
    W, H = CANVAS_W, 448
    tools = ["Demand forecasting", "Bill of materials", "Inventory triggers", "Supplier risk scoring"]
    o = [card_open(H, "Procurement Pilot architecture",
                   "Hybrid LangGraph system: plan review before any agent runs; a router sends intent and task planning to an LLM "
                   "and the steps that drive decisions to deterministic parsers; both call the modules built by teammates ("
                   + ", ".join(tools) + "); results go to a Streamlit decision workflow where a person approves, modifies or "
                   "discards each optimization result, and approved runs feed an executive summary built with a teammate. Execution traces record agent choice, parameters, outputs and latency in "
                   "session history. Recurring data queries moved out of the agent loop into prebuilt SQL went from about 120 s "
                   "to under 1 s in a developer timing.")]
    o.append(box(32, 106, 170, 84, "User request", ["planning question"], ROSE))
    o.append(box(232, 106, 180, 84, "Plan review", ["before any agent runs"], ORANGE))
    o.append(arrow(202, 148, 230, 148))
    o.append(arrow(412, 148, 440, 148))
    o.append(f'<rect x="442" y="24" width="300" height="248" rx="14" fill="none" stroke="{TEXT2}" stroke-opacity=".5" stroke-dasharray="6 6"/>')
    o.append('<text x="458" y="48" class="cap">LangGraph router</text>')
    o.append(box(458, 62, 268, 92, "LLM", ["intent and task planning"], BLUE))
    o.append(box(458, 166, 268, 92, "Deterministic parsers", ["steps that drive decisions"], BLUE))
    o.append('<text x="792" y="48" class="cap">Modules by teammates</text>')
    for i, t in enumerate(tools):
        yy = 62 + i * 40
        o.append(f'<rect x="792" y="{yy}" width="192" height="32" rx="8" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.4"/>')
        o.append(f'<text x="806" y="{yy+21}" class="lbl">{esc(t)}</text>')
    top, bot = 62, 62 + 3 * 40 + 32
    midy = (top + bot) // 2
    o.append(f'<path d="M788,{top} L780,{top} L780,{bot} L788,{bot}" fill="none" stroke="{TEXT2}" stroke-width="1.6"/>')
    o.append(f'<path d="M988,{top} L996,{top} L996,{bot} L988,{bot}" fill="none" stroke="{TEXT2}" stroke-width="1.6"/>')
    o.append(arrow(744, midy, 778, midy))
    o.append(box(1016, 106, 152, 84, "Streamlit", ["decision workflow"], ORANGE))
    o.append(arrow(998, midy, 1014, 160))
    for i, t in enumerate(["Approve", "Modify", "Discard"]):
        yy = 204 + i * 30
        o.append(f'<rect x="1016" y="{yy}" width="152" height="24" rx="12" fill="none" stroke="{ORANGE}" stroke-width="1.4"/>')
        o.append(f'<text x="1092" y="{yy+17}" text-anchor="middle" class="lbl2">{t}</text>')
    o.append('<text x="1092" y="314" text-anchor="middle" class="cap">human review</text>')
    o.append(f'<rect x="792" y="238" width="192" height="32" rx="8" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.4"/>')
    o.append('<text x="806" y="259" class="lbl">Executive summary</text>')
    o.append('<text x="792" y="296" class="cap">with a teammate</text>')
    o.append(f'<path d="M1014,216 L1002,216 L1002,254 L990,254" fill="none" stroke="{TEXT2}" stroke-width="1.4" marker-end="url(#arr)"/>')
    o.append(f'<rect x="32" y="340" width="700" height="84" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.4"/>')
    o.append('<text x="52" y="370" class="cap">Execution traces</text>')
    o.append('<text x="52" y="402" class="lbl">agent choice · parameters · outputs · latency, kept in session history</text>')
    o.append(f'<rect x="752" y="340" width="416" height="84" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.4"/>')
    o.append('<text x="772" y="370" class="cap">Recurring queries, prebuilt SQL</text>')
    o.append(f'<text x="772" y="408" style="font-size:28px;font-weight:600;fill:{TEXT}">~120 s → under 1 s</text>')
    o.append("</svg>")
    write("procurement.svg", "\n".join(o))


if __name__ == "__main__":
    banner(); insiders(); harness(); experiment(); procurement()
