"""Paint out one glaring pale stone in Poly Haven's castle_wall_slates, so it doesn't look like a patch of stray light."""
import os
from PIL import Image, ImageDraw, ImageFilter
T = os.environ['ASSETS'] + '/tex/'
for f in [f for f in os.listdir(T) if f.startswith('castle_wall_slates_')]:
    im = Image.open(T + f); k = im.width / 400; box = [int(v * k) for v in (38, 164, 108, 232)]; src = [int(v * k) for v in (38 + 160, 164 + 84, 108 + 160, 232 + 84)]
    m = Image.new('L', (box[2] - box[0], box[3] - box[1]), 0); p = int(9 * k); ImageDraw.Draw(m).rounded_rectangle((p, p, m.width - p, m.height - p), int(10 * k), fill=255); m = m.filter(ImageFilter.GaussianBlur(3.2 * k)); c = im.crop(src).resize(m.size); im.paste(c, box[:2], m); im.save(T + f.replace('castle_wall_slates_', 'castle_slatesb_'), quality=94)
