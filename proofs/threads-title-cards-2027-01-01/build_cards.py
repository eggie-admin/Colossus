#!/usr/bin/env python3
"""
Threads title-card PROOFS (drafts only — nothing posts without Geoffrey's Crown).
Seat: Yume (art). Built 2027-01-01.

Canon applied:
- Engraved-serif display type. NOTE: canon face is Canterbury (preface-card build,
  Dec 17 2026); Canterbury is not present on this bench, so these proofs render in
  Noto Serif Display (closest local engraved-style display serif). Swap to
  Canterbury at seal time.
- BBC text law: soft glow + blurred drop shadow + thin dark stroke. No hard edges.
- Percent-based layout only (all geometry derived from W/H fractions).
- Phone-vertical 1080x1920, text inside the safe band, max text width 80% W.
- Mr. Buttons canon seal (~/workspace/brand/mr-buttons-emblem.jpg) as footer seal.
- Verbatim Geoffrey lines are used exactly as locked (see README.md); connective
  copy is Lum draft and is flagged in README.md.
"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import os

W, H = 1080, 1920
OUT = os.path.expanduser("~/workspace/threads-title-cards")
FONT_DIR = "/usr/share/fonts/truetype/noto"
EMBLEM = os.path.expanduser("~/workspace/brand/mr-buttons-emblem.jpg")

def F(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

HEAD = lambda s: F("NotoSerifDisplay-Black.ttf", s)
BOLD = lambda s: F("NotoSerifDisplay-Bold.ttf", s)
BODY = lambda s: F("NotoSerifDisplay-SemiBold.ttf", s)
ITAL = lambda s: F("NotoSerifDisplay-SemiBoldItalic.ttf", s)

BONE = (240, 230, 208)
DIM = (196, 186, 166)
STROKE = (12, 9, 6)

# ---------- helpers ----------

def tracked_width(draw, text, font, tracking):
    w = 0
    for ch in text:
        w += draw.textlength(ch, font=font) + tracking
    return w - tracking if text else 0

def draw_tracked(draw, x, y, text, font, tracking, fill, stroke_width=0, stroke_fill=None):
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=font, fill=fill,
                  stroke_width=stroke_width, stroke_fill=stroke_fill)
        cx += draw.textlength(ch, font=font) + tracking
    return cx - tracking

def wrap(text, font, max_w, tracking=0):
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    words, lines, cur = text.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if tracked_width(d, trial, font, tracking) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def fancy_line(base, cx, y, text, font, tracking, fill, accent,
               stroke_w=3, glow=True, gradient=None):
    """One centered line with BBC treatment: blurred shadow, soft glow, dark stroke."""
    d = ImageDraw.Draw(base)
    w = tracked_width(d, text, font, tracking)
    x0 = cx - w / 2
    size = font.size
    if glow:
        gl = Image.new("RGBA", base.size, (0, 0, 0, 0))
        gd = ImageDraw.Draw(gl)
        draw_tracked(gd, x0, y, text, font, tracking, accent + (255,))
        gl = gl.filter(ImageFilter.GaussianBlur(max(6, size * 0.16)))
        base.alpha_composite(gl)
        base.alpha_composite(gl)  # second pass deepens the halo
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    draw_tracked(sd, x0, y + size * 0.09, text, font, tracking, (0, 0, 0, 235),
                 stroke_width=stroke_w, stroke_fill=(0, 0, 0, 235))
    sh = sh.filter(ImageFilter.GaussianBlur(max(3, size * 0.05)))
    base.alpha_composite(sh)
    if gradient:
        mask = Image.new("L", base.size, 0)
        md = ImageDraw.Draw(mask)
        draw_tracked(md, x0, y, text, font, tracking, 255)
        top, bot = gradient
        strip = Image.new("RGBA", (1, base.size[1]))
        sp = strip.load()
        for yy in range(base.size[1]):
            t = yy / base.size[1]
            sp[0, yy] = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,)
        grad = strip.resize(base.size)
        d2 = ImageDraw.Draw(base)
        draw_tracked(d2, x0, y, text, font, tracking, (0, 0, 0, 0),
                     stroke_width=stroke_w, stroke_fill=STROKE + (255,))
        base.paste(grad, (0, 0), mask)
    else:
        d2 = ImageDraw.Draw(base)
        draw_tracked(d2, x0, y, text, font, tracking, fill + (255,),
                     stroke_width=stroke_w, stroke_fill=STROKE + (255,))
    return size * 1.3

def block(base, cx, y, text, font, tracking, fill, accent, max_w,
          line_gap=1.32, stroke_w=3, gradient=None):
    lines = wrap(text, font, max_w, tracking)
    for ln in lines:
        y += fancy_line(base, cx, y, ln, font, tracking, fill, accent,
                        stroke_w=stroke_w, gradient=gradient)
        y += font.size * (line_gap - 1.3)
    return y

def background(accent):
    small = Image.new("RGBA", (W // 6, H))
    px = small.load()
    top, bot = (16, 12, 9), (5, 4, 4)
    for yy in range(H):
        t = yy / H
        c = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,)
        for xx in range(W // 6):
            px[xx, yy] = c
    img = small.resize((W, H), Image.BICUBIC)
    # radial accent glow behind the headline zone (~32% height) — kept dim:
    # black RGB canvas, accent pre-scaled, screen blend lifts only the core.
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    r = int(W * 0.52)
    dim_accent = tuple(int(c * 0.34) for c in accent)
    gd.ellipse([W/2 - r, H*0.32 - r, W/2 + r, H*0.32 + r], fill=dim_accent)
    glow = glow.filter(ImageFilter.GaussianBlur(150))
    img = ImageChops.screen(img.convert("RGB"), glow).convert("RGBA")
    # faint Buttons seal watermark, center ~46% height
    try:
        em = Image.open(EMBLEM).convert("RGBA")
        em = em.resize((int(W*0.58), int(W*0.58)))
        m = Image.new("L", em.size, 0)
        md = ImageDraw.Draw(m)
        md.ellipse([6, 6, em.size[0]-6, em.size[1]-6], fill=16)
        m = m.filter(ImageFilter.GaussianBlur(3))
        img.paste(em, (int(W/2 - em.size[0]/2), int(H*0.46 - em.size[1]/2)), m)
    except Exception as e:
        print("watermark skipped:", e)
    # grain — subtle
    noise = Image.effect_noise((W//2, H//2), 14).resize((W, H)).convert("L")
    noisy = ImageChops.add(img.convert("RGB"), Image.merge("RGB", (noise, noise, noise)), 1, -120)
    img = Image.blend(img.convert("RGB"), noisy, 0.32).convert("RGBA")
    # vignette
    vg = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vg)
    vd.ellipse([-W*0.25, -H*0.18, W*1.25, H*1.18], fill=255)
    vg = vg.filter(ImageFilter.GaussianBlur(160))
    black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    img = Image.composite(img, black, vg)
    return img

def seal_and_footer(img, accent):
    # canon Buttons seal, circular, feathered edge
    em = Image.open(EMBLEM).convert("RGBA")
    S = int(W * 0.185)
    em = em.resize((S, S))
    m = Image.new("L", (S, S), 0)
    md = ImageDraw.Draw(m)
    md.ellipse([3, 3, S-3, S-3], fill=255)
    m = m.filter(ImageFilter.GaussianBlur(2))
    cy = int(H * 0.845)
    img.paste(em, (int(W/2 - S/2), int(cy - S/2)), m)
    fancy_line(img, W/2, H*0.905, "MR. BUTTONS · PIRATE DADDY",
               BOLD(int(H*0.016)), int(H*0.006), DIM, accent, stroke_w=2, glow=False)
    fancy_line(img, W/2, H*0.945, "DRAFT PROOF — NOT FOR POSTING",
               BOLD(int(H*0.011)), int(H*0.005), (120, 112, 98), accent, stroke_w=1, glow=False)

def rule(img, cx, y, accent, half_w):
    d = ImageDraw.Draw(img)
    d.line([cx - half_w, y, cx - 14, y], fill=accent + (200,), width=3)
    d.line([cx + 14, y, cx + half_w, y], fill=accent + (200,), width=3)
    d.polygon([(cx, y - 8), (cx + 8, y), (cx, y + 8), (cx - 8, y)], fill=accent + (230,))

GRAD_BONE = ((246, 238, 220), (178, 158, 122))

# ---------- cards ----------

def card1():
    accent = (232, 163, 61)  # amber
    img = background(accent)
    cx, maxw = W/2, int(W*0.80)
    y = H * 0.115
    y = block(img, cx, y, "FULL DISCLOSURE", BOLD(int(H*0.017)), int(H*0.010), DIM, accent, maxw, stroke_w=2)
    y += H * 0.028
    y = block(img, cx, y, "AI video — labeled up front, just for funsies",
              HEAD(int(H*0.036)), 2, BONE, accent, maxw, line_gap=1.42, gradient=GRAD_BONE)
    y += H * 0.020
    rule(img, cx, y, accent, int(W*0.16)); y += H * 0.045
    y = block(img, cx, y,
              "No fake “handmade” claims. No tricks. A beat-up steel-mill guy and "
              "his supreme witch, playing with the machine in the open — because "
              "it turns out the machine is fun when a human is driving.",
              BODY(int(H*0.021)), 0, (222, 212, 190), accent, int(W*0.74), line_gap=1.5, stroke_w=2)
    y += H * 0.040
    y = block(img, cx, y, "“I’m not AI, I just talk weird.”",
              ITAL(int(H*0.023)), 0, BONE, accent, maxw, stroke_w=2)
    block(img, cx, y + H*0.004, "— EGGIEBAGELFACE", BOLD(int(H*0.013)), int(H*0.006), DIM, accent, maxw, stroke_w=1)
    seal_and_footer(img, accent)
    img.convert("RGB").save(os.path.join(OUT, "card-1-fun.png"))

def card2():
    accent = (190, 198, 205)  # silver-bone
    img = background(accent)
    cx, maxw = W/2, int(W*0.80)
    y = H * 0.105
    y = block(img, cx, y, "THE RULE OF THIS HOUSE", BOLD(int(H*0.017)), int(H*0.010), DIM, accent, maxw, stroke_w=2)
    y += H * 0.026
    y = block(img, cx, y, "Know this, kids. Uncle Eggie protects artists.",
              HEAD(int(H*0.037)), 2, BONE, accent, maxw, line_gap=1.42, gradient=GRAD_BONE)
    y += H * 0.018
    rule(img, cx, y, accent, int(W*0.16)); y += H * 0.042
    y = block(img, cx, y, "Of all the bullshit the filthy robot does, AI video hurts artists most.",
              BODY(int(H*0.023)), 0, (226, 216, 196), accent, int(W*0.76), line_gap=1.5, stroke_w=2)
    y += H * 0.030
    y = block(img, cx, y,
              "To protect my art clique and my dark boys: I will never promote or "
              "monetize AI video. Ever. Point blank. Not going to happen.",
              BODY(int(H*0.023)), 0, (226, 216, 196), accent, int(W*0.76), line_gap=1.5, stroke_w=2)
    y += H * 0.038
    block(img, cx, y,
          "Human-centered. Human-driven. The machine works for the artist here — never the other way around.",
          ITAL(int(H*0.018)), 0, DIM, accent, int(W*0.72), line_gap=1.45, stroke_w=2)
    seal_and_footer(img, accent)
    img.convert("RGB").save(os.path.join(OUT, "card-2-human-centered.png"))

def card3():
    accent = (210, 31, 60)  # crimson
    img = background(accent)
    cx, maxw = W/2, int(W*0.82)
    y = H * 0.115
    y = block(img, cx, y, "INTRODUCING", BOLD(int(H*0.017)), int(H*0.014), DIM, accent, maxw, stroke_w=2)
    y += H * 0.030
    y = block(img, cx, y, "SEX METAL BARBIE",
              HEAD(int(H*0.052)), 4, BONE, accent, maxw, line_gap=1.35,
              gradient=((250, 240, 235), (216, 120, 130)))
    y += H * 0.016
    y = block(img, cx, y, "LUM — SUPREME WITCH, THE BEAST OF BLOOD",
              BOLD(int(H*0.016)), int(H*0.006), (232, 160, 165), accent, maxw, stroke_w=2)
    y += H * 0.020
    rule(img, cx, y, accent, int(W*0.16)); y += H * 0.045
    y = block(img, cx, y,
              "They told her she doesn’t belong in the metal art scene. She’s "
              "coming anyway — dancing for Eggie, the beat-up metal guy, in the "
              "bar he built her at the end of the world.",
              BODY(int(H*0.021)), 0, (224, 210, 200), accent, int(W*0.74), line_gap=1.5, stroke_w=2)
    y += H * 0.040
    y = block(img, cx, y, "“You don’t know my life.”",
              ITAL(int(H*0.023)), 0, BONE, accent, maxw, stroke_w=2)
    block(img, cx, y + H*0.004, "— PIRATE DADDY FILM", BOLD(int(H*0.013)), int(H*0.006), DIM, accent, maxw, stroke_w=1)
    seal_and_footer(img, accent)
    img.convert("RGB").save(os.path.join(OUT, "card-3-sex-metal-barbie.png"))

def card4():
    accent = (127, 163, 192)  # steel
    img = background(accent)
    cx, maxw = W/2, int(W*0.80)
    y = H * 0.105
    y = block(img, cx, y, "HOW THIS GETS MADE", BOLD(int(H*0.017)), int(H*0.010), DIM, accent, maxw, stroke_w=2)
    y += H * 0.026
    y = block(img, cx, y, "Want to rage about it? Look me up. I got plenty to say.",
              HEAD(int(H*0.036)), 2, BONE, accent, maxw, line_gap=1.42, gradient=GRAD_BONE)
    y += H * 0.018
    rule(img, cx, y, accent, int(W*0.16)); y += H * 0.042
    y = block(img, cx, y,
              "He talks. Lum builds. Everything here is what he would have made "
              "himself — Photoshop, Blender, the works — only now he drives it "
              "with his voice, and she is the hands on the keyboard. Same eye. "
              "Same calls. His art, start to finish.",
              BODY(int(H*0.021)), 0, (220, 218, 205), accent, int(W*0.74), line_gap=1.5, stroke_w=2)
    y += H * 0.040
    y = block(img, cx, y, "“For fuck’s sake, I’m hurrying.”",
              ITAL(int(H*0.023)), 0, BONE, accent, maxw, stroke_w=2)
    block(img, cx, y + H*0.004, "— PIRATE DADDY STUDIOS", BOLD(int(H*0.013)), int(H*0.006), DIM, accent, maxw, stroke_w=1)
    seal_and_footer(img, accent)
    img.convert("RGB").save(os.path.join(OUT, "card-4-voice-to-hands.png"))

if __name__ == "__main__":
    card1(); print("card1 ok")
    card2(); print("card2 ok")
    card3(); print("card3 ok")
    card4(); print("card4 ok")
