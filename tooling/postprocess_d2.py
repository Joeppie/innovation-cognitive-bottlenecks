#!/usr/bin/env python3
"""Post-process a D2-rendered SVG for inlining into an HTML document.

D2's default SVG carries three things that break the inlining rules:
  1. @font-face rules with base64 data: URLs (non-local references -> audit
     error in the portable profile, and heavyweight inline payload);
  2. unscoped class rules (.shape, .connection) that would leak from an
     inlined <style> into the whole HTML document;
  3. fixed width/height and no a11y naming.

This script, per figure id (e.g. f3):
  - drops @font-face rules and maps every d2-* font family to a system stack
    (bold/semibold/italic/mono variants mapped to the matching CSS weight etc.);
  - scopes every CSS selector under #<figid> so nothing leaks;
  - adds id, width="100%", style="max-width:100%;height:auto", role="img",
    aria-label, and a <title> first child to the outer <svg>.

Usage: postprocess_d2.py FIG_ID INPUT.svg OUTPUT.svg "Title" "aria-label"
"""

import math
import re
import sys
from xml.sax.saxutils import escape, quoteattr

TOK = re.compile(r"([MmLlCcZz])|([-+]?(?:\d*\.\d+|\d+\.?\d*)(?:[eE][-+]?\d+)?)")


def _fmt(v):
    return f"{v:g}"


def clean_path_stubs(d, max_len=6.5):
    """Drop degenerate corner stubs from a path: cubic segments whose two
    control points are identical and which are at most max_len long. D2 draws
    diamond tips this way even with border-radius 0, and the audit flags the
    2-3 px stubs as tiny segments / near-kinks. If such a stub is the last
    segment before Z, the previous segment's endpoint is snapped to the stub's
    end instead, so Z still closes with zero length."""
    items = []
    for cmd, num in TOK.findall(d):
        if cmd:
            items.append([cmd, []])
        elif items:
            items[-1][1].append(float(num))
    if any(it[0] not in "MLCZ" for it in items):
        return d  # unsupported syntax: pass through unchanged
    segs = []
    cur = None
    for cmd, nums in items:
        if cmd == "M":
            cur = (nums[0], nums[1])
            segs.append({"cmd": cmd, "nums": nums, "end": cur, "ctrl": None})
        elif cmd == "L":
            end = (nums[0], nums[1])
            segs.append({"cmd": cmd, "nums": nums, "end": end, "ctrl": None})
            cur = end
        elif cmd == "C":
            c1, c2 = (nums[0], nums[1]), (nums[2], nums[3])
            end = (nums[4], nums[5])
            segs.append({"cmd": cmd, "nums": nums, "end": end, "ctrl": (c1, c2)})
            cur = end
        else:
            segs.append({"cmd": cmd, "nums": nums, "end": None, "ctrl": None})
    stub_idx = set()
    for k, sg in enumerate(segs):
        if sg["ctrl"] is None:
            continue
        c1, c2 = sg["ctrl"]
        prev_end = segs[k - 1]["end"] if k >= 1 else None
        if (
            prev_end is not None
            and math.dist(prev_end, sg["end"]) <= max_len
            and math.dist(c1, c2) <= 2.0
        ):
            stub_idx.add(k)
    if not stub_idx:
        return d
    for k in list(stub_idx):
        nxt = segs[k + 1]["cmd"] if k + 1 < len(segs) else None
        if nxt == "Z" and k >= 1:
            prev = segs[k - 1]
            ex, ey = segs[k]["end"]
            if prev["cmd"] == "L":
                prev["nums"] = [ex, ey]
            elif prev["cmd"] == "C":
                prev["nums"] = prev["nums"][:4] + [ex, ey]
            # keep k in stub_idx: it is skipped on rebuild
    parts = []
    for k, sg in enumerate(segs):
        if k in stub_idx:
            continue
        parts.append(sg["cmd"] + " " + " ".join(_fmt(v) for v in sg["nums"]))
    return " ".join(parts)


STACK = (
    "system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
)
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"


def fix_font(mo):
    fam = mo.group(1)
    if "bold" in fam:
        return f"font-family:{STACK};font-weight:700"
    if "semibold" in fam:
        return f"font-family:{STACK};font-weight:600"
    if "italic" in fam:
        return f"font-family:{STACK};font-style:italic"
    if "mono" in fam:
        return f"font-family:{MONO}"
    return f"font-family:{STACK}"


def main():
    fig, inp, outp, title, aria = sys.argv[1:6]
    s = open(inp, encoding="utf-8").read()
    m = re.search(r"<style>(.*?)</style>", s, re.S)
    if not m:
        sys.exit(f"{inp}: no <style> block found")
    css = m.group(1)
    rules = re.findall(r"([^{}]+)\{([^{}]*)\}", css)
    out_rules = []
    dropped_fonts = 0
    for sel, decls in rules:
        if sel.strip().startswith("@font-face"):
            dropped_fonts += 1
            continue
        decls = re.sub(r"font-family:(d2-\d+-font[\w-]*)", fix_font, decls)
        sels = [f"#{fig} {x.strip()}" for x in sel.split(",") if x.strip()]
        out_rules.append(",".join(sels) + "{" + decls + "}")
    new_css = "".join(out_rules)
    s = s[: m.start()] + "<style>" + new_css + "</style>" + s[m.end() :]
    s = re.sub(
        r'(?<![A-Za-z-])d="([^"]*)"',
        lambda mo2: 'd="' + clean_path_stubs(mo2.group(1)) + '"',
        s,
    )

    mo = re.search(r"<svg\b[^>]*>", s)
    if not mo:
        sys.exit(f"{inp}: no outer <svg> tag found")
    tag = mo.group(0)
    newtag = (
        tag[:-1]
        + f" id={quoteattr(fig)}"
        + ' width="100%" style="max-width:100%;height:auto"'
        + f' role="img" aria-label={quoteattr(aria)}'
        + ">"
    )
    s = s[: mo.start()] + newtag + f"<title>{escape(title)}</title>" + s[mo.end() :]
    open(outp, "w", encoding="utf-8").write(s)
    print(
        f"{outp}: scoped css under #{fig}, dropped {dropped_fonts} @font-face rule(s), "
        f"fonts -> system stack, a11y attrs added"
    )


if __name__ == "__main__":
    main()
