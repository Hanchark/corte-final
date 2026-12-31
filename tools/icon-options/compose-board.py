#!/usr/bin/env python3
"""Compose /workspace/corte-shots/icon-options.png from the 512px icon renders."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SHOTS = Path("/workspace/corte-shots")
OUTFIT = "/usr/share/fonts/truetype/sand-box/google/Outfit/Outfit-VariableFont_wght.ttf"
INTER = "/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf"

BG = (15, 14, 12, 255)          # #0F0E0C
SURFACE = (26, 24, 20, 255)     # #1A1814
BORDER = (58, 52, 44, 255)      # #3A342C
CREAM = (243, 238, 228, 255)    # #F3EEE4
MUTED = (168, 159, 146, 255)    # #A89F92
GOLD = (196, 165, 116, 255)     # #C4A574
RED = (210, 59, 42, 255)        # #D23B2A
PAPER = (247, 242, 233, 255)

OPTIONS = [
    {
        "letter": "A",
        "name": "Folha com marcas de corte",
        "caption": "Uma folha com as marcas de refile nos cantos e o corte final (o retângulo vermelho) no meio.",
        "file": "icon-A.png",
    },
    {
        "letter": "B",
        "name": "Guilhotina na pilha de folhas",
        "caption": "A guilhotina da gráfica: lâmina e cabo sobre uma pilha de papel pronta para o corte.",
        "file": "icon-B.png",
    },
    {
        "letter": "C",
        "name": "Registro e setas de medida",
        "caption": "Alvo de registro da impressão, com setas de largura e altura — o cálculo do corte.",
        "file": "icon-C.png",
    },
]


def font_outfit(size, weight=400):
    f = ImageFont.truetype(OUTFIT, size)
    f.set_variation_by_axes([weight])
    return f


def font_inter(size, weight=400, opsz=None):
    f = ImageFont.truetype(INTER, size)
    f.set_variation_by_axes([opsz if opsz is not None else min(32, max(14, size)), weight])
    return f


def squircle_mask(size, n=4.0, scale=4):
    S = size * scale
    m = Image.new("L", (S, S), 0)
    px = m.load()
    a = (S - 1) / 2.0
    cx = cy = a
    for y in range(S):
        for x in range(S):
            xv = abs((x - cx) / a)
            yv = abs((y - cy) / a)
            if xv ** n + yv ** n <= 1.0:
                px[x, y] = 255
    return m.resize((size, size), Image.Resampling.LANCZOS)


def circle_mask(size, scale=4):
    S = size * scale
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    d.ellipse((0, 0, S - 1, S - 1), fill=255)
    return m.resize((size, size), Image.Resampling.LANCZOS)


def masked(icon, size, kind):
    small = icon.resize((size, size), Image.Resampling.LANCZOS)
    mask = circle_mask(size) if kind == "round" else squircle_mask(size)
    out = small.convert("RGBA")
    out.putalpha(mask)
    return out


def paste_centered(dst, src, box, with_shadow=False):
    """Paste src centered in box=(x,y,w,h)."""
    x, y, w, h = box
    px = x + (w - src.width) // 2
    py = y + (h - src.height) // 2
    if with_shadow and src.mode == "RGBA":
        sh = Image.new("RGBA", (src.width + 16, src.height + 16), (0, 0, 0, 0))
        alpha = src.split()[-1].filter(ImageFilter.GaussianBlur(5))
        layer = Image.new("RGBA", src.size, (0, 0, 0, 0))
        layer.putalpha(alpha.point(lambda a: int(a * 0.45)))
        sh.paste(layer, (10, 10), layer)
        dst.alpha_composite(sh, (px - 8, py - 6))
    dst.alpha_composite(src if src.mode == "RGBA" else src.convert("RGBA"), (px, py))
    return px, py


def rounded_rect(draw, box, r, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)


def text_center(draw, xy, text, font, fill):
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((x - tw / 2 - bbox[0], y - th / 2 - bbox[1]), text, font=font, fill=fill)


def main():
    W, H = 2400, 1480
    canvas = Image.new("RGBA", (W, H), BG)
    d = ImageDraw.Draw(canvas)

    # Header
    title_f = font_outfit(64, 650)
    sub_f = font_inter(24, 450)
    small_f = font_inter(18, 500)
    label_f = font_inter(17, 600)
    name_f = font_outfit(30, 600)
    cap_f = font_inter(20, 430)
    letter_f = font_outfit(36, 700)
    footer_f = font_inter(20, 450)

    d.text((80, 56), "Corte Final  —  opções de ícone", font=title_f, fill=CREAM)
    d.text(
        (80, 136),
        "Tema de gráfica, sem tesoura.  Fundo escuro  ·  creme  ·  ouro  #C4A574  ·  vermelho  #D23B2A",
        font=sub_f,
        fill=GOLD,
    )
    d.text(
        (80, 172),
        "Como aparece no Android: máscara redonda e squircle, em 192, 96 e 48 px (tamanho real).  A arte fica na zona segura de 66%.",
        font=sub_f,
        fill=MUTED,
    )

    # three columns
    margin_x = 64
    gap = 28
    col_w = (W - margin_x * 2 - gap * 2) // 3
    col_top = 230
    col_h = 1120
    hero = 280
    sizes = (192, 96, 48)

    for i, opt in enumerate(OPTIONS):
        x0 = margin_x + i * (col_w + gap)
        y0 = col_top
        rounded_rect(
            d,
            (x0, y0, x0 + col_w, y0 + col_h),
            28,
            fill=SURFACE,
            outline=BORDER,
            width=2,
        )

        # letter badge + name
        bx, by = x0 + 28, y0 + 24
        d.ellipse((bx, by, bx + 52, by + 52), fill=RED)
        text_center(d, (bx + 26, by + 26), opt["letter"], letter_f, PAPER)
        d.text((bx + 66, by + 8), opt["name"], font=name_f, fill=CREAM)

        icon = Image.open(SHOTS / opt["file"]).convert("RGBA")

        # hero squircle with soft shadow
        hero_img = masked(icon, hero, "squircle")
        # also a faint safe-zone ring drawn on a square of same size, under? Skip — hero is the launcher look.
        paste_centered(canvas, hero_img, (x0, by + 62, col_w, hero + 24), with_shadow=True)

        # size table
        table_top = by + 62 + hero + 36
        # column headers
        # layout: label column 110px, then three size cells
        label_w = 118
        inner_pad = 28
        usable = col_w - inner_pad * 2 - label_w
        # place 192, 96, 48 left-aligned in remaining space with fixed slots
        # slot for each size = 192 (the largest), but 96/48 sit at the top of their slot? 
        # Better: one row for round, one for squircle, icons left-aligned with consistent left edges
        # 192 + gap + 96 + gap + 48
        g = 20
        row_x = x0 + inner_pad + label_w
        # Make sure 192+20+96+20+48 = 376 fits: col_w ~ 738, inner 28*2+118+376=550, yes.

        # header sizes
        xs = []
        cx = row_x
        for sz in sizes:
            xs.append(cx)
            # size label centered over the icon
            text_center(d, (cx + sz / 2, table_top + 8), f"{sz} px", label_f, GOLD)
            cx += sz + g

        row_round_y = table_top + 24
        row_sq_y = row_round_y + 192 + 16

        d.text((x0 + inner_pad, row_round_y + 192 / 2 - 10), "Redonda", font=label_f, fill=MUTED)
        d.text((x0 + inner_pad, row_sq_y + 192 / 2 - 10), "Squircle", font=label_f, fill=MUTED)

        for sz, cx in zip(sizes, xs):
            r = masked(icon, sz, "round")
            s = masked(icon, sz, "squircle")
            # vertically align to top of the 192-tall row (larger icons set the row, smaller sit top? 
            # Better optical: bottom-align or center in the 192 row. Center is nicer.)
            canvas.alpha_composite(r, (cx, row_round_y + (192 - sz) // 2))
            canvas.alpha_composite(s, (cx, row_sq_y + (192 - sz) // 2))

        # caption
        cap_y = row_sq_y + 192 + 24
        # simple wrap
        cap = opt["caption"]
        words = cap.split()
        lines, cur = [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if cap_f.getlength(trial) <= col_w - 56:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        ty = cap_y
        for line in lines:
            d.text((x0 + 28, ty), line, font=cap_f, fill=MUTED)
            ty += 28

    d.text(
        (80, H - 56),
        "Escolha A, B ou C. O ícone do aplicativo só será trocado depois da sua escolha  ·  Corte Final 1.3",
        font=footer_f,
        fill=MUTED,
    )

    dest = SHOTS / "icon-options.png"
    canvas.convert("RGB").save(dest, "PNG", optimize=True)
    print(f"wrote {dest} {dest.stat().st_size} bytes  {canvas.size}")


if __name__ == "__main__":
    main()
