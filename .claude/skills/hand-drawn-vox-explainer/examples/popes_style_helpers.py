"""Profile B helpers ("Evil Popes" clips): spaced slots, animated entrances, bust carousel.

Analysis: reference_analysis/evil_popes/README.md in the repo; sheets in references/popes/.
These functions return engine items (dicts) for engine/index.html. `t` values are absolute
seconds that are already aligned, i.e. about 0.15 s before the spoken word (TA() in the v7 builder).

Typical chapter:
    items  = carousel_items(prev_bust, prev_name, bust, name, t_slide)   # scene 1: the carousel
    items  = chapter_open(painting, small_char, big_char, t0, t_big)      # scene 2 opens the chapter
    items += [fade_text('~70 years', t1, slot=S.take()), icon('H-P03-03', t2, slot=S.take())]
    items += count_grid('I-hat', 26, t3, t4, x0=900, y0=230)
    scene['ch'] = dict(t=name, icon=bust, small=1); scene['h'] = {'a': '1503'}
"""

INK_RED = '#B5123E'          # crimson for emphasis words ("DEBT", "GUILTY", "massacred")
ANCHOR = dict(x=300, y=1370, h=1000)   # big waist-up anchor, feet below the frame


class Slots:
    """Spaced placement in the free right two-thirds (not a touching cluster).
    Reading order: next to the anchor's hand, top middle, top right, centre, right, low centre.
    With a second character standing at the right, call Slots(narrow=True)."""
    ALL = [(830, 600), (1080, 330), (1560, 330), (1180, 640), (1600, 660), (1180, 900)]
    NARROW = [(830, 600), (1000, 330), (1180, 600), (1000, 880)]

    def __init__(self, narrow=False):
        self.free = list(self.NARROW if narrow else self.ALL)

    def take(self):
        return self.free.pop(0) if self.free else (1180, 640)


def rise(a, t, x, h, y=1040, lab=None, ptr=0, out=None):
    """A supporting character rises from below the bottom edge (0.2 s, small overshoot)."""
    d = dict(k='img', a=a, x=x, y=y, h=h, at=t, **{'in': 'rise'})
    if lab: d.update(lab=lab, ptr=ptr or 0, ls=38)
    if out is not None: d['out'] = out
    return d


def anchor(a, t, tint=None, out=None, first=False):
    """The anchor. Swap poses by ending one drawing (out=t) and starting the next one at the same spot with noPop.
    tint='red' or 'green' is only a fallback when the pack has no angry or sick pose."""
    d = dict(k='img', a=a, at=t, noPop=0 if first else 1, **ANCHOR)
    if tint: d['tint'] = tint
    if out is not None: d['out'] = out
    return d


def icon(a, t, slot, h=240, lab=None, ptr=0, grow=False):
    """A flat icon or prop. It cuts in on its word; grow=True makes it fly and scale in, for props thrown at a character."""
    x, y = slot
    d = dict(k='img', a=a, x=x, y=y + h / 2, h=h, at=t, center=1)
    if grow: d['in'] = 'grow'
    if lab: d.update(lab=lab, ptr=ptr, ls=38)
    return d


def fade_text(txt, t, slot, size=60, red=False):
    """A standalone bold word or number: fades in while sliding about 40 px left (0.1 s)."""
    x, y = slot
    d = dict(k='text', t=txt, x=x, y=y, size=size, cls='comic', at=t, **{'in': 'fade'})
    if red: d['color'] = INK_RED
    return d


def painting(a, t, x=230, y=360, w=300, inset_at=None):
    """A framed archival painting (grey frame and shadow, not feathered).
    inset_at: time at which it shrinks into the top-right inset and stays there as a reminder."""
    d = dict(k='photo', a=a, x=x, y=y, w=w, frame=1, at=t)
    if inset_at is not None: d['mv'] = f'{inset_at},{1640 - x},{250 - y},0.5'
    return d


def place_photo(a, t, slot, w=360):
    """A building or place: a soft oval vignette."""
    x, y = slot
    return dict(k='photo', a=a, x=x, y=y, w=w, oval=1, at=t)


def count_grid(a, n, t0, t1, x0=900, y0=230, cols=8, size=70, gap=26):
    """Repeat an icon n times, one by one between t0 and t1, in rows. Put the big number next to it."""
    st = (t1 - t0) / max(1, n - 1)
    out = []
    for i in range(n):
        out.append(dict(k='img', a=a, x=x0 + (i % cols) * (size + gap), y=y0 + (i // cols) * (size + gap) + size, h=size,
                        at=round(t0 + i * st, 2), still=1))
    return out


def carousel_items(prev_bust, prev_name, bust, name, t_slide, y=600, h=540):
    """A chapter change. The old bust and name slide out left while the new ones slide in from the right (0.3 s).
    Put these in a scene that starts about 1.2 s before t_slide and ends about 1.5 s after it."""
    mv = f'{t_slide},-1300,0,1'
    return [dict(k='img', a=prev_bust, x=960, y=y, h=h, center=1, still=1, noPop=1, at=0, mv=mv),
            dict(k='text', t=prev_name, x=960, y=y + h / 2 + 90, size=56, cls='comic', at=0, mv=mv),
            dict(k='img', a=bust, x=960, y=y, h=h, center=1, still=1, at=t_slide, **{'in': 'right'}),
            dict(k='text', t=name, x=960, y=y + h / 2 + 90, size=56, cls='comic', at=t_slide, **{'in': 'right'})]


def chapter_open(paint, small_char, big_char, t0, t_big):
    """The framed painting at the left, then the small character rises beside it.
    At t_big, cut to the big anchor while the painting shrinks to the top-right inset."""
    return [painting(paint, t0, inset_at=t_big),
            dict(k='img', a=small_char, x=520, y=760, h=430, at=round(t0 + 0.3, 2), out=t_big, **{'in': 'rise'}),
            anchor(big_char, t_big, first=True)]


def red_x(slot, t, size=130):
    """A red brush X over whatever is in this slot (false or cancelled). size is half the X's width."""
    x, y = slot
    return dict(k='xmark', x=x, y=y, s=size, at=t)


def curved_arrow(x1, y1, x2, y2, t, bend=40):
    """A curved red arrow for a transfer (money → keys, king → knights)."""
    return dict(k='arrow', x=x1, y=y1, x2=x2, y2=y2, bend=bend, color='#C8102E', at=t)
