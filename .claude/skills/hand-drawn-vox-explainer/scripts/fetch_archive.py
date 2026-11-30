"""Find + download archive photos from sources reachable here, with license/credit metadata.
Openverse (CC-BY / BY-SA / CC0 / PDM only: commercial use + modification allowed) and Library of Congress (no known restrictions)."""
import json, sys, time, urllib.request, urllib.parse, os
UA = {'User-Agent': 'StoryboardArchiveFetcher/1.0 (educational explainer video; low-volume)'}
def get(u, raw=False):
    r = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40)
    return r.read() if raw else json.load(r)
def openverse(q, n=6):
    u = 'https://api.openverse.org/v1/images/?' + urllib.parse.urlencode(dict(q=q, page_size=20, license_type='commercial,modification'))
    out = []
    for r in get(u).get('results', []):
        out.append(dict(src='openverse:' + r['source'], title=r['title'], creator=r.get('creator'), license=f"{r['license'].upper()} {r.get('license_version') or ''}".strip(),
                        page=r['foreign_landing_url'], url=r['url'], thumb=r.get('thumbnail'), w=r.get('width'), h=r.get('height')))
    return out[:n]
def loc(q, n=6):
    u = 'https://www.loc.gov/photos/?' + urllib.parse.urlencode(dict(q=q, fo='json', c=25))
    out = []
    for r in get(u).get('results', []):
        rights = ' '.join(r.get('rights') or []) if isinstance(r.get('rights'), list) else str(r.get('rights') or '')
        imgs = r.get('image_url') or []
        if not imgs: continue
        out.append(dict(src='loc', title=r.get('title', ''), creator=', '.join(r.get('contributor') or [])[:80], license='LoC: ' + (rights[:90] or 'see page'),
                        page=r.get('url') or r.get('id'), url=imgs[-1].split('#')[0], thumb=imgs[0].split('#')[0]))
    return out[:n]
def dl(c, path):
    for key in ('url', 'thumb'):
        u = c.get(key)
        if not u: continue
        if 'upload.wikimedia.org' in u: continue           # Wikimedia image servers rate-limit this network
        try:
            b = get(u, raw=True)
            if len(b) > 8000: open(path, 'wb').write(b); return key
        except Exception as e:
            pass
        time.sleep(1)
    return None
if __name__ == '__main__':
    q = sys.argv[1]; tag = sys.argv[2]
    cands = []
    for f in (openverse, loc):
        try: cands += f(q)
        except Exception as e: print('ERR', f.__name__, e)
        time.sleep(1)
    meta = []
    for i, c in enumerate(cands):
        p = f'arch/{tag}_{i:02d}.jpg'
        got = dl(c, p)
        if got: c['file'] = p; c['got'] = got; meta.append(c)
        time.sleep(1)
    json.dump(meta, open(f'arch/{tag}.json', 'w'), indent=1)
    print(tag, 'candidates', len(cands), 'downloaded', len(meta), [m['src'] for m in meta])
