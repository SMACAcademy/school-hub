"""python tests/tile.py <id> <out.png> <cols> <width> <name-pattern> [skip n] [take n]  → tiles screenshots of tests/shots/<id> into one picture"""
import sys, pathlib, re
from PIL import Image, ImageDraw
i, out, cols, w, pat = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
fs = sorted(f for f in (pathlib.Path(__file__).parent / 'shots' / i).glob('*.png') if re.search(pat, f.name)); fs = fs[int(sys.argv[6]) if len(sys.argv) > 6 else 0:][:int(sys.argv[7]) if len(sys.argv) > 7 else 99]
ims = []
for f in fs:
    m = Image.open(f).convert('RGB'); m = m.resize((w, int(m.height * w / m.width))).crop((0, 0, w, min(int(m.height * w / m.width), w * 3))); ImageDraw.Draw(m).text((3, 2), f.stem, fill='red'); ims.append(m)
hs = [0] * cols; pos = []
for m in ims: c = hs.index(min(hs)); pos.append((c * (w + 6), hs[c])); hs[c] += m.height + 6
o = Image.new('RGB', ((w + 6) * cols, max(hs)), '#777'); [o.paste(m, p) for m, p in zip(ims, pos)]; o.save(out); print(len(ims), o.size)
