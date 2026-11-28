"""Draw the charts used in docs/ as plain SVG (no plotting library needed).

Usage, from the repo root:  python3 docs/img/make_charts.py
Writes docs/img/eur_per_round.svg, docs/img/scorer_rounds.svg and docs/img/prompt_size.svg.

Numbers for eur_per_round come from CHANGELOG.md (mean EUR per round over the 20 public buyers, computed by
coach/score.py, "strict"). The ones after the 13:45 market update use the new catalog and are not comparable with
the ones before it. Colors: validated with the dataviz skill's validate_palette.js (blue/orange, light surface).
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
BLUE, ORANGE, INK, INK2, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
FONT = "font-family='-apple-system,Segoe UI,Helvetica,Arial,sans-serif'"

# version, EUR per round (strict), deployed?, short note
RUNS = [
    ("v1", 5006, True, "starter"),
    ("v2", 3206, False, "facts"),
    ("v3", 6415, True, "ask for the yes"),
    ("v4", 5575, False, "facts"),
    ("v5", 4712, False, "facts + way out"),
    ("v6", 7309, False, "questions"),
    ("v7", 8163, True, "offer table"),
    ("v8", 8225, False, "opening"),
    ("v9", 5950, False, "unknowns"),
    ("v10", 7106, False, "extra lines"),
    ("v11", 6905, False, "buyer decides"),
    ("v14", 3196, False, "after 13:45"),
]


def rounded_top_bar(x, y, w, h, r=4):
    """Bar anchored to the baseline with 4px rounded data end (top corners only)."""
    r = min(r, h, w / 2)
    return (f"M{x:.1f},{y + h:.1f} V{y + r:.1f} Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} "
            f"H{x + w - r:.1f} Q{x + w:.1f},{y:.1f} {x + w:.1f},{y + r:.1f} V{y + h:.1f} Z")


def eur_chart() -> str:
    W, H, left, right, top, bottom = 880, 420, 64, 24, 70, 70
    pw, ph = W - left - right, H - top - bottom
    vmax = 9000
    n = len(RUNS)
    slot = pw / n
    bw = slot - 14
    y = lambda v: top + ph - v / vmax * ph
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' {FONT} role='img' "
         f"aria-label='Mean EUR per round on the 20 public buyers, by prompt version'>",
         f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
         f"<text x='{left}' y='28' font-size='17' font-weight='600' fill='{INK}'>Mean EUR per round, 20 public buyers</text>",
         f"<text x='{left}' y='48' font-size='12' fill='{INK2}'>coach/score.py, strict · bars after the dashed line use the 13:45 catalog and are not comparable</text>"]
    for v in range(0, vmax + 1, 2000):
        s.append(f"<line x1='{left}' x2='{W - right}' y1='{y(v):.1f}' y2='{y(v):.1f}' stroke='{GRID}' stroke-width='1'/>")
        s.append(f"<text x='{left - 8}' y='{y(v) + 4:.1f}' font-size='11' fill='{INK2}' text-anchor='end'>{v:,}</text>")
    for i, (ver, val, dep, note) in enumerate(RUNS):
        x = left + i * slot + 7
        color = BLUE if dep else ORANGE
        s.append(f"<path d='{rounded_top_bar(x, y(val), bw, top + ph - y(val))}' fill='{color}'>"
                 f"<title>{ver} · {note}: {val:,} EUR per round ({'deployed' if dep else 'not deployed'})</title></path>")
        s.append(f"<text x='{x + bw / 2:.1f}' y='{y(val) - 6:.1f}' font-size='11' fill='{INK}' text-anchor='middle'>{val:,}</text>")
        s.append(f"<text x='{x + bw / 2:.1f}' y='{top + ph + 18:.1f}' font-size='12' fill='{INK}' text-anchor='middle'>{ver}</text>")
        s.append(f"<text x='{x + bw / 2:.1f}' y='{top + ph + 33:.1f}' font-size='9.5' fill='{INK2}' text-anchor='middle'>{note}</text>")
    sep = left + (n - 1) * slot
    s.append(f"<line x1='{sep:.1f}' x2='{sep:.1f}' y1='{top - 6}' y2='{top + ph}' stroke='{INK2}' stroke-width='1.5' stroke-dasharray='5 4'/>")
    s.append(f"<text x='{sep - 6:.1f}' y='{top + 4}' font-size='10.5' fill='{INK2}' text-anchor='end'>13:45 market update</text>")
    s.append(f"<line x1='{left}' x2='{W - right}' y1='{top + ph}' y2='{top + ph}' stroke='{INK2}' stroke-width='1'/>")
    ly = H - 14
    s.append(f"<rect x='{left}' y='{ly - 10}' width='12' height='12' rx='2' fill='{BLUE}'/>"
             f"<text x='{left + 18}' y='{ly}' font-size='12' fill='{INK}'>Deployed</text>")
    s.append(f"<rect x='{left + 100}' y='{ly - 10}' width='12' height='12' rx='2' fill='{ORANGE}'/>"
             f"<text x='{left + 118}' y='{ly}' font-size='12' fill='{INK}'>Rolled back or not merged</text>")
    s.append("</svg>")
    return "\n".join(s)


# Scorer rounds after the 13:45 update: the 20 BlueWave buyers S-001..S-020, 1 run each, valued by coach/score.py.
SCORER = [("v13 (hand)", 5356, 8, "14:45"), ("v10-tools", 7261, 12, "15:00"), ("v15 (live)", 8321, 13, "15:30")]


def scorer_chart() -> str:
    W, H, left, right, top, bottom = 640, 330, 64, 24, 70, 60
    pw, ph = W - left - right, H - top - bottom
    vmax = 10000
    slot = pw / len(SCORER)
    bw = slot - 60
    y = lambda v: top + ph - v / vmax * ph
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' {FONT} role='img' "
         f"aria-label='EUR sold in the scorer rounds on the 20 BlueWave buyers, by deployed version'>",
         f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
         f"<text x='{left}' y='28' font-size='17' font-weight='600' fill='{INK}'>EUR sold per scorer round, 20 buyers</text>",
         f"<text x='{left}' y='48' font-size='12' fill='{INK2}'>1 run per buyer, coach/score.py · noise about +-1,300 EUR, so one round is not proof</text>"]
    for v in range(0, vmax + 1, 2500):
        s.append(f"<line x1='{left}' x2='{W - right}' y1='{y(v):.1f}' y2='{y(v):.1f}' stroke='{GRID}' stroke-width='1'/>")
        s.append(f"<text x='{left - 8}' y='{y(v) + 4:.1f}' font-size='11' fill='{INK2}' text-anchor='end'>{v:,}</text>")
    for i, (ver, val, sales, t) in enumerate(SCORER):
        x = left + i * slot + 30
        s.append(f"<path d='{rounded_top_bar(x, y(val), bw, top + ph - y(val))}' fill='{BLUE}'>"
                 f"<title>{ver} at {t} Madrid: {val:,} EUR, {sales} sales of 20</title></path>")
        s.append(f"<text x='{x + bw / 2:.1f}' y='{y(val) - 6:.1f}' font-size='12' font-weight='600' fill='{INK}' text-anchor='middle'>{val:,} EUR</text>")
        s.append(f"<text x='{x + bw / 2:.1f}' y='{top + ph + 18:.1f}' font-size='12' fill='{INK}' text-anchor='middle'>{ver}</text>")
        s.append(f"<text x='{x + bw / 2:.1f}' y='{top + ph + 33:.1f}' font-size='10.5' fill='{INK2}' text-anchor='middle'>{sales} of 20 sales · {t}</text>")
    s.append(f"<line x1='{left}' x2='{W - right}' y1='{top + ph}' y2='{top + ph}' stroke='{INK2}' stroke-width='1'/>")
    s.append("</svg>")
    return "\n".join(s)


def words(path: Path) -> int:
    return len(re.sub(r"<!--.*?-->", "", path.read_text(), flags=re.S).split())


def prompt_chart() -> str:
    rows = [("v1 starter", ROOT / "state/prompts/baseline_v1.md"),
            ("v3 ask for the yes", ROOT / "state/prompts/dev_e2_merged.md"),
            ("v13 competitor price", ROOT / "happyrobot/prompts/v13_competitor_price.md"),
            ("v10-tools", ROOT / "happyrobot/prompts/v10_tools.md"),
            ("v15 (live)", ROOT / "happyrobot/workflow/prompt.md")]
    data = [(label, words(p)) for label, p in rows]
    W, left, right, top, rowh = 760, 170, 70, 64, 40
    H = top + rowh * len(data) + 30
    vmax = 1800
    pw = W - left - right
    s = [f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}' {FONT} role='img' "
         f"aria-label='Prompt length in words by deployed version'>",
         f"<rect width='{W}' height='{H}' fill='#ffffff'/>",
         f"<text x='20' y='28' font-size='17' font-weight='600' fill='{INK}'>Prompt length, words</text>",
         f"<text x='20' y='47' font-size='12' fill='{INK2}'>Deployed versions of the Nimbus sales agent prompt</text>"]
    for v in range(0, vmax + 1, 600):
        x = left + v / vmax * pw
        s.append(f"<line x1='{x:.1f}' x2='{x:.1f}' y1='{top - 6}' y2='{H - 24}' stroke='{GRID}'/>")
        s.append(f"<text x='{x:.1f}' y='{H - 10}' font-size='11' fill='{INK2}' text-anchor='middle'>{v}</text>")
    for i, (label, n) in enumerate(data):
        y0 = top + i * rowh
        w = n / vmax * pw
        s.append(f"<text x='{left - 10}' y='{y0 + 17}' font-size='12' fill='{INK}' text-anchor='end'>{label}</text>")
        s.append(f"<path d='M{left},{y0 + 4} H{left + w - 4:.1f} Q{left + w:.1f},{y0 + 4} {left + w:.1f},{y0 + 8} "
                 f"V{y0 + 20} Q{left + w:.1f},{y0 + 24} {left + w - 4:.1f},{y0 + 24} H{left} Z' fill='{BLUE}'>"
                 f"<title>{label}: {n} words</title></path>")
        s.append(f"<text x='{left + w + 8:.1f}' y='{y0 + 18}' font-size='12' fill='{INK}'>{n}</text>")
    s.append("</svg>")
    return "\n".join(s)


if __name__ == "__main__":
    (OUT / "eur_per_round.svg").write_text(eur_chart())
    (OUT / "scorer_rounds.svg").write_text(scorer_chart())
    (OUT / "prompt_size.svg").write_text(prompt_chart())
    print("wrote", OUT / "eur_per_round.svg", OUT / "prompt_size.svg")
