#!/usr/bin/env python3
"""Generate f1-gap-chart.svg and f2-timeline.svg — native-SVG schematics
with computed geometry (no guessed path strings), print-friendly palette,
named groups, prefixed ids, live text, fill="none" on open line work.

F1: production-vs-verification gap — AI output rate (steep rise) vs human
    checking capacity (flat); shaded drift gap where output exceeds capacity.
F2: timeline 1840s–2020s, five stops (case name, trigger event, fix keyword).
"""

import math
from xml.sax.saxutils import escape

INK = "#111827"
SLATE = "#374151"
MUTED = "#64748b"
AXIS = "#94a3b8"
BLUE = "#1e40af"
AMBER_DARK = "#92400e"
AMBER_FILL = "#b45309"
DARK = "#1f2937"

SVG_OPEN = (
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
    'width="100%" style="max-width:100%;height:auto" role="img" '
    'aria-label="{aria}"><title>{title}</title>'
)


def catmull_rom_path(pts):
    """Smooth cubic path through pts via Catmull-Rom -> Bezier conversion."""
    n = len(pts)
    d = [f"M {pts[0][0]:.2f} {pts[0][1]:.2f}"]
    for i in range(n - 1):
        p0 = pts[max(i - 1, 0)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(i + 2, n - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6.0, p1[1] + (p2[1] - p0[1]) / 6.0)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6.0, p2[1] - (p3[1] - p1[1]) / 6.0)
        d.append(
            f"C {c1[0]:.2f} {c1[1]:.2f} {c2[0]:.2f} {c2[1]:.2f} {p2[0]:.2f} {p2[1]:.2f}"
        )
    return " ".join(d)


# ---------------------------------------------------------------- F1
def gen_f1(path):
    W, H = 720, 460
    x0, x1 = 70.0, 690.0  # plot x-range
    y_top, y_bot = 40.0, 370.0  # plot y-range (y down)

    def cap(t):  # human checking capacity: flat, slight rise
        return 0.30 + 0.08 * t

    def ai(t):  # AI output rate: steep acceleration
        return 0.14 + 0.80 * t**2.3

    def px(t):
        return x0 + (x1 - x0) * t

    def py(v):
        return y_bot - (y_bot - y_top) * v

    # crossover where ai overtakes cap (bisection)
    lo, hi = 0.0, 1.0
    for _ in range(80):
        mid = (lo + hi) / 2
        if ai(mid) < cap(mid):
            lo = mid
        else:
            hi = mid
    tc = (lo + hi) / 2

    n = 14
    ai_pts = [(px(i / n), py(ai(i / n))) for i in range(n + 1)]
    cap_pts = [(px(i / n), py(cap(i / n))) for i in range(n + 1)]

    # shaded gap: smooth ai border from tc to 1, straight right edge down to
    # the cap border's end, smooth cap border back to tc, closed.
    m = 10
    ai_sub = [
        (px(tc + (1 - tc) * i / m), py(ai(tc + (1 - tc) * i / m))) for i in range(m + 1)
    ]
    cap_sub = [
        (px(tc + (1 - tc) * i / m), py(cap(tc + (1 - tc) * i / m)))
        for i in range(m + 1)
    ]
    rev = catmull_rom_path(list(reversed(cap_sub))).split(" ")
    # drop "M rx ry" — after the L the current point is already cap_sub[-1],
    # so the C commands continue the contour from there.
    gap_d = (
        catmull_rom_path(ai_sub)
        + f" L {cap_sub[-1][0]:.2f} {cap_sub[-1][1]:.2f} "
        + " ".join(rev[3:])
        + " Z"
    )

    # gap label anchor: midpoint of the wedge at t = 0.78
    tl = 0.78
    gx = px(tl)
    gy_mid = (py(ai(tl)) + py(cap(tl))) / 2

    out = [
        SVG_OPEN.format(
            w=W,
            h=H,
            aria="Production-versus-verification gap: AI output rate rises steeply while human checking capacity stays flat; the shaded gap is drift — unreviewed changes, architecture drift, undiscovered bugs.",
            title="The production-vs-verification gap",
        ),
        '<g id="f1-frame">',
        f'<line x1="{x0}" y1="{y_bot}" x2="{x1}" y2="{y_bot}" fill="none" stroke="{AXIS}" stroke-width="1.5"/>',
        f'<line x1="{x0}" y1="{y_top}" x2="{x0}" y2="{y_bot}" fill="none" stroke="{AXIS}" stroke-width="1.5"/>',
        f'<text x="{(x0 + x1) / 2}" y="394" text-anchor="middle" font-size="12.5" fill="{SLATE}" font-family="system-ui, sans-serif">Time</text>',
        f'<text x="24" y="{(y_top + y_bot) / 2}" text-anchor="middle" font-size="11.5" fill="{MUTED}" font-family="system-ui, sans-serif" transform="rotate(-90 24 {(y_top + y_bot) / 2})">Code changes per unit time</text>',
        "</g>",
        f'<g id="f1-gap"><path d="{gap_d}" fill="{AMBER_FILL}" fill-opacity="0.14" stroke="none"/></g>',
        '<g id="f1-curves" fill="none" stroke-linecap="round">',
        f'<path d="{catmull_rom_path(cap_pts)}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="7 5"/>',
        f'<path d="{catmull_rom_path(ai_pts)}" stroke="{INK}" stroke-width="2.5"/>',
        "</g>",
        '<g id="f1-annotations" font-family="system-ui, sans-serif">',
        f'<text x="688" y="{py(ai(1)) - 10:.2f}" text-anchor="end" font-size="12.5" font-weight="bold" fill="{INK}">AI output rate</text>',
        f'<text x="688" y="{py(cap(1)) + 18:.2f}" text-anchor="end" font-size="12.5" fill="{BLUE}">Human checking capacity</text>',
        f'<text x="{gx + 22:.2f}" y="{gy_mid - 20:.2f}" text-anchor="middle" font-size="12.5" font-weight="bold" fill="{AMBER_DARK}">drift:</text>',
        f'<text x="{gx + 22:.2f}" y="{gy_mid - 5:.2f}" text-anchor="middle" font-size="11.5" fill="{AMBER_DARK}">unreviewed changes ·</text>',
        f'<text x="{gx + 22:.2f}" y="{gy_mid + 9:.2f}" text-anchor="middle" font-size="11.5" fill="{AMBER_DARK}">architecture drift ·</text>',
        f'<text x="{gx + 22:.2f}" y="{gy_mid + 23:.2f}" text-anchor="middle" font-size="11.5" fill="{AMBER_DARK}">undiscovered bugs</text>',
        "</g>",
        "</svg>",
    ]
    open(path, "w", encoding="utf-8").write("\n".join(out) + "\n")
    print(
        f"f1: crossover at t={tc:.3f} (x={px(tc):.1f}), gap label at ({gx + 22:.1f}, {gy_mid:.1f})"
    )


# ---------------------------------------------------------------- F2
CARDS = [
    # (tick_year, above?, center_x, name_lines, trigger_lines, fix_lines)
    (
        1853,
        True,
        116,
        ["Railways (19th century)"],
        [
            "Valley Falls, 1853 —",
            "head-on collision; watches",
            "on different local times",
        ],
        ["Fix: GMT 1847/1883 ·", "telegraph time signals ·", "codified in law"],
    ),
    (
        1950,
        False,
        410,
        ["Numerical weather", "prediction (1950s–80s)"],
        ["ENIAC 1950 forecasts:", "~24 h machine time each;", "persistence beat them"],
        ["Fix: MOS 1972 ·", "ensembles · continuous", "verification scores"],
    ),
    (
        1960,
        True,
        430,
        ["Jet-age air traffic", "control (1950s–70s)"],
        ["Staten Island, 1960 —", "134 dead; controllers at", "capacity by 1961"],
        ["Fix: transponders ·", "ARTS displays · mechanical", "separation rules"],
    ),
    (
        2008,
        False,
        600,
        ["Quantitative risk", "models (pre-2008)"],
        [
            "2006–09 crisis — 83% of",
            "Moody's 2006 triple-A",
            "ratings later downgraded",
        ],
        ["Fix: SCAP / stressed VaR ·", "SR 11-7 inventory ·", "leverage backstop"],
    ),
    (
        2012,
        True,
        608,
        ["Deep-learning black", "boxes (2012–present)"],
        ["ImageNet era, 2012 —", "internal logic outgrew", "human tracing"],
        ["Fix: LIME / SHAP ·", "behavioral testing ·", "model cards"],
    ),
]


def gen_f2(path):
    W, H = 720, 470
    ax_y = 250.0
    ax_x0, ax_x1 = 30.0, 690.0
    y0, y1 = 1840.0, 2028.0

    def xof(year):
        return ax_x0 + (year - y0) / (y1 - y0) * (ax_x1 - ax_x0)

    CARD_W = 164
    above_edge = 198.0  # bottom edge of above-cards
    below_edge = 302.0  # top edge of below-cards
    lh_body, lh_name = 12.5, 14.0

    parts = [
        SVG_OPEN.format(
            w=W,
            h=H,
            aria="Timeline from the 1840s to the 2020s with five stops: railways, numerical weather prediction, jet-age air traffic control, quantitative risk models, and deep-learning black boxes; each stop lists its trigger event and its fix.",
            title="Five cases on a timeline, 1840s–2020s",
        ),
        '<g id="f2-axis">',
        f'<line x1="{ax_x0}" y1="{ax_y}" x2="682" y2="{ax_y}" fill="none" stroke="{DARK}" stroke-width="1.8"/>',
        f'<polygon points="682,245.5 691,250 682,254.5" fill="{DARK}" stroke="none"/>',
        f'<text x="{ax_x0 + 2}" y="272" font-size="12" fill="{MUTED}" font-family="system-ui, sans-serif">1840s</text>',
        f'<text x="688" y="272" text-anchor="end" font-size="12" fill="{MUTED}" font-family="system-ui, sans-serif">2020s</text>',
        "</g>",
        '<g id="f2-ticks">',
    ]
    tick_data = []
    for year, above, cx, name, trig, fix in CARDS:
        tx = xof(year)
        tick_data.append((tx, above, cx, name, trig, fix))
    for tx, above, cx, name, trig, fix in tick_data:
        parts.append(
            f'<line x1="{tx:.2f}" y1="243" x2="{tx:.2f}" y2="257" fill="none" stroke="{DARK}" stroke-width="1.5"/>'
        )
        parts.append(
            f'<circle cx="{tx:.2f}" cy="{ax_y}" r="3.5" fill="{DARK}" stroke="none"/>'
        )
    parts.append("</g>")
    parts.append('<g id="f2-leaders">')
    for tx, above, cx, name, trig, fix in tick_data:
        ey = above_edge if above else below_edge
        sy = 243.0 if above else 257.0
        parts.append(
            f'<line x1="{tx:.2f}" y1="{sy:.2f}" x2="{cx:.2f}" y2="{ey:.2f}" fill="none" stroke="{AXIS}" stroke-width="1"/>'
        )
    parts.append("</g>")
    parts.append('<g id="f2-cards" font-family="system-ui, sans-serif">')
    for tx, above, cx, name, trig, fix in tick_data:
        h = (
            8
            + len(name) * lh_name
            + 2
            + len(trig) * lh_body
            + 3
            + len(fix) * lh_body
            + 7
        )
        top = above_edge - h if above else below_edge
        left = cx - CARD_W / 2
        parts.append(
            f'<rect x="{left:.2f}" y="{top:.2f}" width="{CARD_W}" height="{h:.2f}" rx="8" fill="#ffffff" stroke="{SLATE}" stroke-width="1.2"/>'
        )
        ty = top + 8 + 11.5
        for i, ln in enumerate(name):
            parts.append(
                f'<text x="{left + 8:.2f}" y="{ty:.2f}" font-size="12" font-weight="bold" fill="{INK}">{escape(ln)}</text>'
            )
            ty += lh_name
        ty += 2
        for ln in trig:
            parts.append(
                f'<text x="{left + 8:.2f}" y="{ty:.2f}" font-size="10" fill="{SLATE}">{escape(ln)}</text>'
            )
            ty += lh_body
        ty += 3
        for ln in fix:
            parts.append(
                f'<text x="{left + 8:.2f}" y="{ty:.2f}" font-size="10" fill="{BLUE}">{escape(ln)}</text>'
            )
            ty += lh_body
    parts.append("</g>")
    parts.append(
        '<g id="f2-takeaway" font-family="system-ui, sans-serif" font-style="italic">'
    )
    parts.append(
        f'<text x="{W / 2}" y="444" text-anchor="middle" font-size="11.5" fill="{SLATE}">The fixes never made humans faster — they shrank output to human scale,</text>'
    )
    parts.append(
        f'<text x="{W / 2}" y="459" text-anchor="middle" font-size="11.5" fill="{SLATE}">moved verification into automated independent processes, and codified standards centrally.</text>'
    )
    parts.append("</g>")
    parts.append("</svg>")
    open(path, "w", encoding="utf-8").write("\n".join(parts) + "\n")
    print("f2: cards at", [(f"{tx:.0f}", above, cx) for tx, above, cx, *_ in tick_data])


if __name__ == "__main__":
    import os

    here = os.path.dirname(os.path.abspath(__file__))
    gen_f1(os.path.join(here, "f1-gap-chart.svg"))
    gen_f2(os.path.join(here, "f2-timeline.svg"))
