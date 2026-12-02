import json, glob, os, re
from PIL import Image, ImageFilter
L = json.load(open('editor/library.json'))
n = 0
for f in sorted(glob.glob('handpack/Characters/*.png') + glob.glob('handpack/Props/*/*.png') + glob.glob('handpack/Graphics/*/*.png')):
    b = os.path.basename(f)[:-4]
    aid = 'H-' + b.split('_')[0]
    im = Image.open(f).convert('RGBA')
    bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    if bb: im = im.crop(bb)
    k = 4 if aid.startswith('H-C') else (2 if aid[2] in 'GRST' else 3)
    im = im.resize((im.width * k, im.height * k), Image.LANCZOS)
    rgb = im.convert('RGB').filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2)); rgb.putalpha(im.getchannel('A'))
    rgb.save(f'editor/assets/{aid}.webp', quality=92, method=4)
    L[aid] = dict(d=b.split('_', 1)[1].replace('_', ' ').lower(), w=rgb.width, h=rgb.height, k='char' if aid.startswith('H-C') else 'prop')
    n += 1
json.dump(L, open('editor/library.json', 'w'))
print(n, 'imported; library', len(L))
