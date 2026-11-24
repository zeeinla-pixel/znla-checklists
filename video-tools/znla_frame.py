"""ZNLA sticker frame: a cut-out of you with a torn cream paper edge, on orange brand stripes,
with pixel text beside you. 1080x1920.

  python znla_frame.py cutout.png out.png "what is|an f1 visa?" [--side right] [--font pixel.ttf]
"""
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

W, H = 1080, 1920
ORANGE, AMBER, DEEP = (253, 136, 66), (252, 158, 65), (251, 127, 36)
CREAM, ESPRESSO = (255, 251, 246), (59, 16, 6)


def stripes(width=90):
    a = np.zeros((H, W, 3), np.uint8)
    for x in range(W):
        a[:, x] = ORANGE if (x // width) % 2 == 0 else AMBER
    rng = np.random.default_rng(7)
    grain = rng.normal(0, 7, (H, W, 1))
    a = np.clip(a.astype(float) + grain, 0, 255).astype(np.uint8)
    return Image.fromarray(a).convert('RGBA')


def torn_sticker(cut, pad=30):
    cut = cut.convert('RGBA')
    cut = cut.crop(cut.getbbox())
    big = Image.new('RGBA', (cut.width + pad * 4, cut.height + pad * 4), (0, 0, 0, 0))
    big.paste(cut, (pad * 2, pad * 2), cut)
    alpha = np.asarray(big)[:, :, 3] > 40
    dist = ndimage.distance_transform_edt(~alpha)
    rng = np.random.default_rng(3)
    wobble = ndimage.gaussian_filter(rng.normal(0, 1, alpha.shape), 6) * 60 + \
        ndimage.gaussian_filter(rng.normal(0, 1, alpha.shape), 1.2) * 8
    paper = dist < (pad + wobble)
    paper = ndimage.binary_fill_holes(paper)
    pa = Image.fromarray((paper * 255).astype(np.uint8))
    out = Image.new('RGBA', big.size, (0, 0, 0, 0))
    shadow = Image.new('RGBA', big.size, (*ESPRESSO, 0))
    shadow.putalpha(pa.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.35))
    out.alpha_composite(shadow, (8, 14))
    out.alpha_composite(Image.composite(Image.new('RGBA', big.size, (*CREAM, 255)),
                                        Image.new('RGBA', big.size, (0, 0, 0, 0)), pa))
    out.alpha_composite(big)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cutout'); ap.add_argument('out'); ap.add_argument('text')
    ap.add_argument('--side', choices=['left', 'right'], default='right', help='which side you stand on')
    ap.add_argument('--font', default='pixel.ttf')
    ap.add_argument('--size', type=int, default=120)
    a = ap.parse_args()

    bg = stripes()
    st = torn_sticker(Image.open(a.cutout))
    scale = min(620 / st.width, 1450 / st.height)
    st = st.resize((int(st.width * scale), int(st.height * scale)), Image.LANCZOS)
    x = W - st.width - 30 if a.side == 'right' else 30
    bg.alpha_composite(st, (x, H - st.height - 230))

    d = ImageDraw.Draw(bg)
    f = ImageFont.truetype(a.font, a.size)
    lines = a.text.split('|')
    tx = 70 if a.side == 'right' else W - 70 - max(d.textlength(l, font=f) for l in lines)
    ty = 330
    for line in lines:
        d.text((tx + 7, ty + 7), line, font=f, fill=ESPRESSO)
        d.text((tx, ty), line, font=f, fill=CREAM)
        ty += int(a.size * 1.05)
    bg.convert('RGB').save(a.out)
    print(a.out)


if __name__ == '__main__':
    main()
