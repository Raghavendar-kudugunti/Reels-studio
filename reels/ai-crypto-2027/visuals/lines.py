"""Find text-line boxes in each screenshot (dark-pixel row projection) -> lines.json, so highlights sit on real lines.
usage: python lines.py   (run in visuals/)"""
import glob, json
import numpy as np
from PIL import Image
out = {}
for f in sorted(glob.glob("V*.png")):
    im = np.asarray(Image.open(f).convert("L"), np.float32)
    h, w = im.shape
    bg = np.median(im)
    ink = np.abs(im - bg) > 60                       # text pixels differ strongly from the page colour
    rows = ink.sum(1) > max(3, w * 0.004)
    lines, y = [], 0
    while y < h:
        if rows[y]:
            y0 = y
            while y < h and rows[y]: y += 1
            if y - y0 >= 8:
                cols = np.where(ink[y0:y].any(0))[0]
                lines.append([int(cols[0]), y0, int(cols[-1]), y])
        y += 1
    # merge lines closer than 6 px (accents, descenders)
    m = []
    for l in lines:
        if m and l[1] - m[-1][3] < 6: m[-1] = [min(m[-1][0], l[0]), m[-1][1], max(m[-1][2], l[2]), l[3]]
        else: m.append(l)
    out[f[:-4]] = {"w": w, "h": h, "lines": m}
    print(f, w, h, len(m), [l[1] for l in m][:14])
json.dump(out, open("lines.json", "w"), indent=0)
