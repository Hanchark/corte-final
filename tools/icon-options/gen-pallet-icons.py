#!/usr/bin/env python3
"""Original glass-style Corte Final icons: paper stack on a pallet."""
from pathlib import Path

OUT = Path("/workspace/corte/tools/icon-options")

# Shared palette
BG = "#0F0E0C"
CREAM = "#F7F2E9"
GOLD = "#C4A574"
RED = "#D23B2A"
RED_SOFT = "#E85A4A"
GOLD_DEEP = "#8E7350"
GOLD_LIGHT = "#E8D4B0"
PAPER_HI = "#FFFcf8"
# Smoky amethyst for the glass pallet (inspired by, not copied from, the purple wood)
PLUM = "#6A5A96"
PLUM_DEEP = "#3E325C"
PLUM_LIGHT = "#B7A8D8"
PLUM_MID = "#8574B0"


def svg_wrap(title, defs, body):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108" width="512" height="512">
  <title>{title}</title>
  <rect width="108" height="108" fill="{BG}"/>
  <defs>
{defs}
  </defs>
{body}
</svg>
'''


SHARED_DEFS = f'''    <linearGradient id="gPaper" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{PAPER_HI}" stop-opacity="0.70"/>
      <stop offset="40%" stop-color="{CREAM}" stop-opacity="0.38"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0.32"/>
    </linearGradient>
    <linearGradient id="gPaperBold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{PAPER_HI}" stop-opacity="0.95"/>
      <stop offset="45%" stop-color="{CREAM}" stop-opacity="0.88"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0.78"/>
    </linearGradient>
    <linearGradient id="gPaperGold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{GOLD_LIGHT}" stop-opacity="0.58"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0.36"/>
    </linearGradient>
    <linearGradient id="gSheen" x1="0" y1="0" x2="0.35" y2="1">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.55"/>
      <stop offset="55%" stop-color="#FFFFFF" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="gPlum" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{PLUM_LIGHT}" stop-opacity="0.78"/>
      <stop offset="45%" stop-color="{PLUM}" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="{PLUM_DEEP}" stop-opacity="0.70"/>
    </linearGradient>
    <linearGradient id="gPlumSide" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{PLUM_MID}" stop-opacity="0.70"/>
      <stop offset="100%" stop-color="{PLUM_DEEP}" stop-opacity="0.80"/>
    </linearGradient>
    <linearGradient id="gGoldBar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{GOLD_LIGHT}" stop-opacity="0.90"/>
      <stop offset="40%" stop-color="{GOLD}" stop-opacity="0.82"/>
      <stop offset="100%" stop-color="{GOLD_DEEP}" stop-opacity="0.88"/>
    </linearGradient>
    <linearGradient id="gRedGlass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{RED_SOFT}" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="{RED}" stop-opacity="0.78"/>
    </linearGradient>
    <linearGradient id="gIsoTop" x1="0" y1="0" x2="0.2" y2="1">
      <stop offset="0%" stop-color="{PAPER_HI}" stop-opacity="0.72"/>
      <stop offset="55%" stop-color="{CREAM}" stop-opacity="0.40"/>
      <stop offset="100%" stop-color="{GOLD_LIGHT}" stop-opacity="0.28"/>
    </linearGradient>
    <linearGradient id="gIsoFront" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{CREAM}" stop-opacity="0.48"/>
      <stop offset="100%" stop-color="{GOLD}" stop-opacity="0.38"/>
    </linearGradient>
    <linearGradient id="gIsoSide" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{GOLD_LIGHT}" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="{GOLD_DEEP}" stop-opacity="0.58"/>
    </linearGradient>
    <filter id="blur8" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="3.6"/>
    </filter>
    <filter id="blur5" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="2.2"/>
    </filter>
    <filter id="blur2" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="1.15"/>
    </filter>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="1.2" stdDeviation="1.1" flood-color="#000000" flood-opacity="0.45"/>
    </filter>
'''


def sheet_front(x, y, w, h, rx, fill="url(#gPaper)", sheen=True, clip_id=None):
    """A single glass paper slab seen from the front."""
    cid = clip_id or f"c{abs(hash((x,y,w,h)))%10**8}"
    sheen_w = w * 0.42
    sheen_h = h * 0.85
    hi_h = max(1.4, h * 0.28)
    body = f'''    <g>
      <clipPath id="{cid}"><rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx:.2f}"/></clipPath>
      <rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" rx="{rx:.2f}"
            fill="{fill}" stroke="{CREAM}" stroke-opacity="0.38" stroke-width="0.85"/>
'''
    if sheen:
        body += f'''      <rect x="{x+0.6:.2f}" y="{y+0.4:.2f}" width="{w-1.2:.2f}" height="{hi_h:.2f}" rx="{max(0.6,rx-0.4):.2f}"
            fill="#FFFFFF" opacity="0.16" clip-path="url(#{cid})"/>
      <rect x="{x+1.0:.2f}" y="{y+0.5:.2f}" width="{sheen_w:.2f}" height="{sheen_h:.2f}" rx="{rx:.2f}"
            fill="url(#gSheen)" clip-path="url(#{cid})"/>
'''
    body += "    </g>\n"
    return body


def pallet_front(deck_x, deck_y, deck_w, deck_h, foot_h, foot_w, fill="url(#gPlum)", n_feet=3):
    """Front-view glass pallet: top deck, 3 feet, bottom rail."""
    # top deck
    parts = []
    # soft contact shadow under pallet
    parts.append(
        f'    <ellipse cx="{deck_x+deck_w/2:.2f}" cy="{deck_y+deck_h+foot_h+2.2:.2f}" '
        f'rx="{deck_w*0.46:.2f}" ry="3.2" fill="#000000" opacity="0.40" filter="url(#blur2)"/>'
    )
    bottom_y = deck_y + deck_h + foot_h - 3.2
    # feet first (behind top deck slightly visually we draw feet then bottom rail then top deck on top)
    gap = deck_w - 2 * 1.4 - n_feet * foot_w
    step = gap / (n_feet - 1) if n_feet > 1 else 0
    fx0 = deck_x + 1.4
    for i in range(n_feet):
        fx = fx0 + i * (foot_w + step)
        fy = deck_y + deck_h - 0.6
        parts.append(
            f'    <rect x="{fx:.2f}" y="{fy:.2f}" width="{foot_w:.2f}" height="{foot_h:.2f}" rx="1.1" '
            f'fill="{fill}" stroke="{PLUM_LIGHT}" stroke-opacity="0.35" stroke-width="0.7"/>'
        )
        # foot highlight
        parts.append(
            f'    <rect x="{fx+0.7:.2f}" y="{fy+0.5:.2f}" width="{max(1.2,foot_w*0.28):.2f}" height="{foot_h-1.0:.2f}" rx="0.5" '
            f'fill="#FFFFFF" opacity="0.16"/>'
        )
    # bottom rail
    rail_h = 3.0
    parts.append(
        f'    <rect x="{deck_x+0.6:.2f}" y="{bottom_y:.2f}" width="{deck_w-1.2:.2f}" height="{rail_h:.2f}" rx="1.0" '
        f'fill="{fill}" stroke="{PLUM_LIGHT}" stroke-opacity="0.30" stroke-width="0.6"/>'
    )
    # top deck
    parts.append(
        f'    <rect x="{deck_x:.2f}" y="{deck_y:.2f}" width="{deck_w:.2f}" height="{deck_h:.2f}" rx="1.5" '
        f'fill="{fill}" stroke="{PLUM_LIGHT}" stroke-opacity="0.45" stroke-width="0.85"/>'
    )
    parts.append(
        f'    <rect x="{deck_x+1.2:.2f}" y="{deck_y+0.55:.2f}" width="{deck_w-2.4:.2f}" height="{deck_h*0.42:.2f}" rx="0.8" '
        f'fill="#FFFFFF" opacity="0.22"/>'
    )
    return "\n".join(parts) + "\n"


def make_p1():
    # Front-facing glass ream on a purple glass pallet.
    # Comfortable safe zone ~22–86.
    # Stack: 6 thin glass sheets, alternating cream/gold tint, slight overlap.
    # Pallet wider than the stack.
    defs = SHARED_DEFS
    body = []
    # glows
    body.append('    <!-- ambient glow -->')
    body.append(f'    <ellipse cx="54" cy="46" rx="30" ry="26" fill="{GOLD}" opacity="0.22" filter="url(#blur8)"/>')
    body.append(f'    <ellipse cx="54" cy="74" rx="34" ry="14" fill="{PLUM}" opacity="0.32" filter="url(#blur8)"/>')

    # pallet
    body.append('    <!-- pallet -->')
    body.append(pallet_front(22.5, 66.5, 63, 6.2, 13.0, 10.5, fill="url(#gPlum)"))

    # sheets: sit on the deck. deck top is 66.5. sheets from y=26 to 66.5
    # 6 sheets, h≈6.4, slight overlap 0.4
    x, w = 29.5, 49.0
    # 6 frosted slabs with a hairline gap so the glow shows between sheets
    ys = [25.2, 31.8, 38.4, 45.0, 51.6, 58.2]
    h = 5.5
    fills = [
        "url(#gPaperGold)",
        "url(#gPaper)",
        "url(#gPaperGold)",
        "url(#gPaper)",
        "url(#gPaperGold)",
        "url(#gPaper)",
    ]
    # draw bottom to top so top sheet is last
    body.append('    <!-- glass sheets -->')
    for i, (y, fill) in enumerate(zip(ys, fills)):
        # tiny horizontal offset? keep flush like a ream, more "gráfica"
        body.append(sheet_front(x, y, w, h, rx=1.8, fill=fill, sheen=True, clip_id=f"p1s{i}"))
    # extra specular on the very top sheet
    body.append(
        f'    <ellipse cx="42" cy="26.6" rx="11" ry="1.3" fill="#FFFFFF" opacity="0.32"/>'
    )
    return svg_wrap(
        "Corte Final — P1: pilha de folhas translúcidas sobre palete",
        defs, "\n".join(body) + "\n"
    )


def make_p2():
    # Bolder, fewer layers, gold or purple pallet, red corte on the top sheet.
    defs = SHARED_DEFS
    body = []
    body.append(f'    <ellipse cx="54" cy="44" rx="28" ry="24" fill="{GOLD}" opacity="0.20" filter="url(#blur8)"/>')
    body.append(f'    <ellipse cx="54" cy="76" rx="32" ry="13" fill="{PLUM}" opacity="0.26" filter="url(#blur5)"/>')

    # chunkier pallet (still plum glass, slightly more opaque via gPlum + gold edge)
    body.append(pallet_front(21.5, 68.0, 65, 7.0, 13.2, 12.0, fill="url(#gPlum)"))
    # gold edge tick on the deck to tie the palette
    body.append(
        f'    <rect x="23.2" y="68.5" width="61.6" height="1.5" rx="0.6" fill="{GOLD}" opacity="0.35"/>'
    )

    # 4 thick sheets
    x, w = 28.0, 52.0
    ys = [24.5, 35.0, 45.5, 56.0]
    h = 11.6
    fills = ["url(#gPaperBold)", "url(#gPaperGold)", "url(#gPaperBold)", "url(#gPaperBold)"]
    body.append('    <!-- bold glass sheets -->')
    for i, (y, fill) in enumerate(zip(ys, fills)):
        body.append(sheet_front(x, y, w, h, rx=2.2, fill=fill, sheen=True, clip_id=f"p2s{i}"))

    # TOP SHEET accents: red corte + crop marks (hint of cutting)
    # top sheet is y=24.5, h=11.6, x=28, w=52  → 80, 36.1
    tx, ty, tw, th = 28.0, 24.5, 52.0, 11.6
    # inset cut rectangle (corte final), landscape, red glass
    cx, cy, cw, ch = 36.5, 27.3, 35.0, 6.2
    body.append('    <!-- corte final on the top sheet -->')
    body.append(
        f'    <rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="1.15" '
        f'fill="url(#gRedGlass)" stroke="#F3EEE4" stroke-opacity="0.35" stroke-width="0.6"/>'
    )
    body.append(
        f'    <rect x="{cx+1.2}" y="{cy+0.45}" width="{cw*0.42}" height="{ch*0.45}" rx="0.6" fill="#FFFFFF" opacity="0.22"/>'
    )
    # crop marks around the top sheet, gold, chunky, inside the sheet margins / just outside
    # Place on the dark around the top sheet corners, staying in 22–86
    body.append('    <g fill="none" stroke="#D23B2A" stroke-width="2.5" stroke-linecap="butt" opacity="0.95">')
    # TL / TR crop marks, close to the top sheet corners
    body.append(f'      <path d="M{tx-7.2:.1f},{ty:.1f} H{tx-1.6:.1f}"/>')
    body.append(f'      <path d="M{tx:.1f},{ty-5.2:.1f} V{ty-1.2:.1f}"/>')
    body.append(f'      <path d="M{tx+tw+7.2:.1f},{ty:.1f} H{tx+tw+1.6:.1f}"/>')
    body.append(f'      <path d="M{tx+tw:.1f},{ty-5.2:.1f} V{ty-1.2:.1f}"/>')
    # BL of TOP sheet only (not the whole stack) — might collide with next sheet.
    # Only top corners + maybe mid-side ticks. Skip bottom marks of top sheet; they would sit on the next sheet.
    body.append('    </g>')
    # extra specular on top
    body.append(f'    <ellipse cx="40" cy="26.4" rx="9" ry="1.35" fill="#FFFFFF" opacity="0.5"/>')
    return svg_wrap(
        "Corte Final — P2: pilha simplificada com marcas de corte",
        defs, "\n".join(body) + "\n"
    )


def iso(x, y, z, origin=(54, 70), sx=0.619, sy=0.36, vy=0.72):
    """Isometric: x right, y up, z toward camera (forward).
    Scale chosen so the stack+pallet sits inside the 22–86 safe zone."""
    px = origin[0] + (x - z) * sx
    py = origin[1] + (x + z) * sy - y * vy
    return px, py


def pts(*coords):
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in coords)


def iso_box(x0, x1, y0, y1, z0, z1, top, front, side, edge="#F7F2E9", eop=0.28, sw=0.65, clip=None):
    """A box in isometric view: y is vertical height."""
    # corners
    # top face: y=y1 (top), x x0-x1, z z0-z1
    t1 = iso(x0, y1, z1)
    t2 = iso(x1, y1, z1)
    t3 = iso(x1, y1, z0)
    t4 = iso(x0, y1, z0)
    # front face (z=z1, toward camera): y y0-y1, x x0-x1
    f1 = iso(x0, y0, z1)
    f2 = iso(x1, y0, z1)
    f3 = iso(x1, y1, z1)
    f4 = iso(x0, y1, z1)
    # right side (x=x1): y y0-y1, z z0-z1
    s1 = iso(x1, y0, z1)
    s2 = iso(x1, y0, z0)
    s3 = iso(x1, y1, z0)
    s4 = iso(x1, y1, z1)
    pieces = []
    # draw far side first? right side is often visible, then front, then top
    pieces.append(
        f'    <polygon points="{pts(s1,s2,s3,s4)}" fill="{side}" stroke="{edge}" stroke-opacity="{eop}" stroke-width="{sw}" stroke-linejoin="round"/>'
    )
    pieces.append(
        f'    <polygon points="{pts(f1,f2,f3,f4)}" fill="{front}" stroke="{edge}" stroke-opacity="{eop}" stroke-width="{sw}" stroke-linejoin="round"/>'
    )
    pieces.append(
        f'    <polygon points="{pts(t1,t2,t3,t4)}" fill="{top}" stroke="{edge}" stroke-opacity="{eop+0.1}" stroke-width="{sw}" stroke-linejoin="round"/>'
    )
    return "\n".join(pieces)


def make_p3():
    defs = SHARED_DEFS
    # Tune origin/scale so the composition sits in 22–86
    # We'll measure after a dry-run mentally:
    # Pallet: x=-28..28, z=-16..16, y=0..8 (deck+feet)
    # Sheets: x=-20..20, z=-12..12, y=8..42
    # iso sx=0.86 sy=0.5 origin (54, 82)
    # Check extremes later in a helper if needed.

    body = []
    body.append(f'    <ellipse cx="54" cy="56" rx="32" ry="26" fill="{GOLD}" opacity="0.20" filter="url(#blur8)"/>')
    body.append(f'    <ellipse cx="56" cy="78" rx="28" ry="12" fill="{PLUM}" opacity="0.30" filter="url(#blur5)"/>')

    # Pallet feet (3 blocks) — y 0 to 5.5, then bottom is implied
    # Place feet at left, mid, right along x, mid z
    # Pallet deck: y 5.5–9.5, larger than sheets
    # Draw feet first, then deck (as a shallow box), then sheets.

    body.append('    <!-- pallet feet: three blocks under the front edge, with gaps -->')
    # front-half depth so they read as distinct legs, not a solid plinth
    feet = [(-25, 2), (-5.25, 2), (14.5, 2)]
    for i, (fx, fz) in enumerate(feet):
        body.append(iso_box(
            fx, fx + 10.5, 0, 6.2, fz, fz + 13.5,
            top=f"url(#gPlum)",
            front=f"url(#gPlumSide)",
            side=f"url(#gPlumSide)",
            edge=PLUM_LIGHT, eop=0.40, sw=0.7,
        ))

    body.append('    <!-- pallet deck -->')
    body.append(iso_box(
        -28, 28, 6.2, 10.0, -16, 16,
        top="url(#gPlum)",
        front="url(#gPlumSide)",
        side="url(#gPlumSide)",
        edge=PLUM_LIGHT, eop=0.40, sw=0.7,
    ))
    # deck sheen (top face highlight as a smaller inset parallelogram)
    i1 = iso(-22, 10.05, 12)
    i2 = iso(18, 10.05, 12)
    i3 = iso(18, 10.05, -8)
    i4 = iso(-22, 10.05, -8)
    body.append(
        f'    <polygon points="{pts(i1,i2,i3,i4)}" fill="#FFFFFF" opacity="0.16"/>'
    )

    # Sheets: 4 slightly thicker layers, sitting on deck y=10
    body.append('    <!-- isometric glass sheets -->')
    n = 4
    th = 6.6
    y_base = 10.0
    # sheets slightly smaller than pallet
    sx0, sx1, sz0, sz1 = -20.5, 20.5, -12, 12
    for i in range(n):
        y0 = y_base + i * th
        y1 = y0 + th
        # very slight rearward stagger on lower sheets? keep aligned for a tight ream,
        # but offset top ones a hair toward camera for overlap translucency
        zoff = 0.0
        body.append(iso_box(
            sx0, sx1, y0, y1, sz0 + zoff, sz1 + zoff,
            top="url(#gIsoTop)",
            front="url(#gIsoFront)",
            side="url(#gIsoSide)",
            edge=CREAM, eop=0.32, sw=0.6,
        ))

    # specular streak on the top face
    t1 = iso(-14, y_base + n * th + 0.05, 9)
    t2 = iso(4, y_base + n * th + 0.05, 10)
    t3 = iso(6, y_base + n * th + 0.05, 4)
    t4 = iso(-12, y_base + n * th + 0.05, 3)
    body.append(
        f'    <polygon points="{pts(t1,t2,t3,t4)}" fill="#FFFFFF" opacity="0.40"/>'
    )

    # Check / document intended bounds. We'll verify after render.
    return svg_wrap(
        "Corte Final — P3: pilha isométrica translúcida sobre palete",
        defs, "\n".join(body) + "\n"
    )


def main():
    (OUT / "icon-P1.svg").write_text(make_p1())
    (OUT / "icon-P2.svg").write_text(make_p2())
    (OUT / "icon-P3.svg").write_text(make_p3())
    # bounds check for P3
    xs, ys = [], []
    for x in (-28, 28):
        for y in (0, 10 + 4 * 6.6):
            for z in (-16, 16):
                px, py = iso(x, y, z)
                xs.append(px); ys.append(py)
    print(f"P3 iso bbox x={min(xs):.1f}..{max(xs):.1f}  y={min(ys):.1f}..{max(ys):.1f}")
    for p in sorted(OUT.glob("icon-P*.svg")):
        print(p.name, p.stat().st_size)


if __name__ == "__main__":
    main()
