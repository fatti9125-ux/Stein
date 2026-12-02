"""US National Archives catalog (public-domain US government photos): search + download, with credit metadata."""
import json, sys, time, urllib.request, urllib.parse, io
from PIL import Image
UA = {'User-Agent': 'StoryboardArchiveFetcher/1.0 (educational explainer video; low-volume)'}
def get(u, raw=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=90)
    return r.read() if raw else json.load(r)
q, tag, n = sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 5
u = 'https://catalog.archives.gov/proxy/records/search?' + urllib.parse.urlencode(dict(q=q, availableOnline='true', typeOfMaterials='Photographs and other Graphic Materials', rows=12))
hits = get(u).get('body', {}).get('hits', {}).get('hits', [])
meta = []
for h in hits:
    r = h['_source']['record']
    objs = [o for o in (r.get('digitalObjects') or []) if str(o.get('objectUrl', '')).lower().endswith(('.jpg', '.jpeg', '.gif', '.png', '.tif', '.tiff'))]
    if not objs: continue
    o = objs[0]
    try:
        b = get(o['objectUrl'], raw=True); im = Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((1800, 1800))
    except Exception as e:
        print('skip', r.get('naId'), e); continue
    p = f'nara/{tag}_{len(meta):02d}.jpg'; im.save(p, quality=90)
    meta.append(dict(file=p, title=r.get('title', ''), naId=r.get('naId'), page=f"https://catalog.archives.gov/id/{r.get('naId')}", license='Public domain (US National Archives)', size=im.size))
    time.sleep(4)
    if len(meta) >= n: break
json.dump(meta, open(f'nara/{tag}.json', 'w'), indent=1)
print(tag, len(hits), 'hits ->', len(meta), 'saved')
