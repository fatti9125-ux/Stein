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


def anchor(a, t, tint=None, out=None, first=False, mood=None):
    """The anchor. Swap poses by ending one drawing (out=t) and starting the next one at the same spot with noPop;
    exits are hard cuts (cutOut), as in the clips.
    mood='angry'|'sick' uses the recoloured drawing '<a>@angry' / '<a>@sick' made by scripts/make_mood_variants.py.
    tint='red'|'green' (a soft overlay on the head) is the last-resort fallback only."""
    d = dict(k='img', a=f'{a}@{mood}' if mood else a, at=t, noPop=0 if first else 1, cutOut=1, **ANCHOR)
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


# ---------------------------------------------------------------------------------------------
# Character changes, from the frame-by-frame pass over all 141 clips (reference_analysis/evil_popes,
# "Character changes"). Every one of these is a swap of separate drawings, never a fade or a wipe.
# ---------------------------------------------------------------------------------------------

def mood_swap(a, t0, t_mood, t_back=None, mood='angry', end=None, **pos):
    """Face goes angry-red / sick-green on ONE frame at t_mood (and back on one frame at t_back).
    Returns the base pose up to t_mood, the mood drawing from t_mood, and the base again from t_back.
    Clips 014/018 (angry, flat #F65A5A skin) and 006 (sick, flat #B4DCB4 skin, plus sweat and a thermometer)."""
    P = dict(ANCHOR, **pos)
    it = [dict(k='img', a=a, at=t0, out=t_mood, noPop=1, cutOut=1, **P),
          dict(k='img', a=f'{a}@{mood}', at=t_mood, noPop=1, cutOut=1, **P)]
    if t_back is not None:
        it[1]['out'] = t_back
        it.append(dict(k='img', a=a, at=t_back, noPop=1, cutOut=1, **P))
    if end is not None: it[-1]['out'] = end
    return it


def pose_swap(old, new_a, t, gap=0.0, **new_pos):
    """End `old` (an item dict) on a hard cut at t and start drawing new_a at t+gap.
    gap=0 for an awake pose change (toast -> pointing, sitting -> standing): same spot, one frame.
    new_pos overrides x/y/h when the new pose sits somewhere else (the clips re-place it freely)."""
    old['out'] = t; old['cutOut'] = 1
    d = {k: v for k, v in old.items() if k in ('k', 'x', 'y', 'h', 'center', 'still', 'flip')}
    d.update(a=new_a, at=round(t + gap, 2), noPop=1, cutOut=1, **new_pos)
    return d


def bed_swap(old, new_a, t, gap=0.07, **new_pos):
    """Bed pose change (sitting up sick <-> lying down / dead / asleep), clips 045, 057, 072, 132.
    The two bed drawings are different pictures (often even a different bed and angle). The old one cuts out,
    the stage stays EMPTY for 1-3 frames (0.03-0.1 s; the portrait inset stays), then the new bed cuts in,
    usually a little lower/left and a little bigger. Change the header date line at the same t."""
    return pose_swap(old, new_a, t, gap=gap, **new_pos)


def empty_bed_then_fill(bed_a, filled_a, t_bed, t_fill, x, y, h):
    """Clip 132: the empty bed is placed first (on 'his bed'), then on the key word the same bed is replaced
    by the drawing of the character lying in it (one frame) - optional dizzy/stroke lines are part of that drawing."""
    return [dict(k='img', a=bed_a, x=x, y=y, h=h, at=t_bed, out=t_fill, cutOut=1, center=1),
            dict(k='img', a=filled_a, x=x, y=y, h=h, at=t_fill, noPop=1, cutOut=1, center=1)]


def push_in(item, t, scale=1.28, dx=0, dy=0):
    """Clip 006: right after a cut to the sick anchor, the drawing scales up ~1.0 -> 1.29 over 0.27 s
    (ease in-out, stepped on twos = 15 fps) to stress the moment. Adds a move to the item's mv list."""
    mv = f'{round(t, 2)},{dx},{dy},{scale}'
    item['mv'] = f"{item['mv']};{mv}" if item.get('mv') else mv
    return item


def reflow(items, t, moves):
    """Clips 045 / 099: when a new thing needs room, items already on screen slide (and shrink) to new spots
    over 0.2-0.27 s instead of cutting. moves = {index: (dx, dy, scale)}."""
    for i, (dx, dy, sc) in moves.items():
        mv = f'{round(t, 2)},{dx},{dy},{sc}'
        items[i]['mv'] = f"{items[i]['mv']};{mv}" if items[i].get('mv') else mv
    return items


def prop_to_pose(prop_a, old_anchor, costume_a, t, hand_xy, head_xy, size=90):
    """Clip 026 (tiara): the prop appears small at the hand, grows and flies to the head over ~0.33 s
    (10 frames), and on the frame it arrives the prop disappears and the anchor swaps to the costume pose."""
    (hx, hy), (tx, ty) = hand_xy, head_xy
    prop = dict(k='img', a=prop_a, x=hx, y=hy, h=size, center=1, at=t, out=round(t + 0.33, 2), cutOut=1,
                mv=f'{round(t + 0.05, 2)},{tx - hx},{ty - hy},2.2', **{'in': 'grow'})
    return [prop, pose_swap(old_anchor, costume_a, round(t + 0.33, 2))]
