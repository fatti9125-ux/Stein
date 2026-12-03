"""Profile B helpers ("Evil Popes" clips): spaced slots, measured entrances, bust carousel, character changes, effect marks.
Render profile B at 30 fps (storyboard fps:30): entrances move on ones, make-room moves on twos.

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
    """A supporting character rises from below the bottom edge: 8 frames at 30 fps, quadratic ease-out,
    starting tilted ~12 deg and straightening, NO overshoot (measured in 091/100/112/132).
    Rising is the special entrance; most characters simply cut in (use icon()/a plain img for that)."""
    d = dict(k='img', a=a, x=x, y=y, h=h, at=t, **{'in': 'rise'})
    if lab: d.update(lab=lab, ptr=ptr or 0, ls=38)
    if out is not None: d['out'] = out
    return d


def anchor(a, t, tint=None, out=None, first=False, mood=None):
    """The anchor. Swap poses by ending one drawing (out=t) and starting the next one at the same spot with noPop;
    exits are hard cuts (cutOut), as in the clips.
    mood='angry'|'sick' uses '<a>@angry' / '<a>@sick' from scripts/make_mood_variants.py - a skin recolour only,
    so pass an ANGRY drawing as `a` to get its peak-rage red version; a recoloured neutral face is not angry.
    tint is deprecated (a soft overlay; the clips never do it)."""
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
    """A headline number, age or crimson key word: shrinks from 1.7x to 1x about its centre while fading in
    (opaque after 3 frames, settled by frame 7). Small labels and dates use cut_text instead."""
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


def cut_text(txt, t, slot, size=46, red=False):
    """Small labels, place names and dates: they just cut in (one frame)."""
    x, y = slot
    d = dict(k='text', t=txt, x=x, y=y, size=size, cls='comic', at=t, noPop=1, cutOut=1)
    if red: d['color'] = INK_RED
    return d


def count_grid(a, n, t0, t1=None, x0=900, y0=230, cols=8, size=70, gap=26, step=0.133):
    """Repeat an icon n times in rows, one new icon every 4 frames (0.133 s, measured in every group).
    Pass t1 only to squeeze a long count into a phrase. Put the big number next to it."""
    st = (t1 - t0) / max(1, n - 1) if t1 is not None else step
    out = []
    for i in range(n):
        out.append(dict(k='img', a=a, x=x0 + (i % cols) * (size + gap), y=y0 + (i // cols) * (size + gap) + size, h=size,
                        at=round(t0 + i * st, 2), still=1))
    return out


def carousel_items(prev_bust, prev_name, bust, name, t_slide, y=600, h=540, t0=0, gap=945):
    """A chapter change. The busts stand in a row 945 px apart (the next one already peeks in at the right edge);
    at t_slide the whole row pans left one slot, LINEAR, 0.3 s (70 px/frame at 720p, measured in 5 cases), and
    stops dead. The old bust ends half off the left edge. Scene: starts ~1.2 s before t_slide, ends ~1.5 s after."""
    mv = f'{t_slide},{-gap},0,1'
    row = []
    for bx, a, nm in ((960, prev_bust, prev_name), (960 + gap, bust, name)):
        row += [dict(k='img', a=a, x=bx, y=y, h=h, center=1, still=1, noPop=1, at=t0, mv=mv, mvLin=1),
                dict(k='text', t=nm, x=bx, y=y + h / 2 + 90, size=56, cls='comic', noPop=1, at=t0, mv=mv, mvLin=1)]
    return row


def chapter_open(paint, small_char, big_char, t0, t_big, rise_small=False):
    """The framed painting at the left, the small full-figure character cuts in beside it (rises only sometimes),
    then at t_big the small figure cuts out, the stage holds ~0.2 s with just the painting, and the big anchor cuts in
    while the painting shrinks to the top-right inset (on twos)."""
    small = dict(k='img', a=small_char, x=520, y=760, h=430, at=round(t0 + 0.3, 2), out=t_big, cutOut=1, noPop=1)
    if rise_small: small['in'] = 'rise'
    return [painting(paint, t0, inset_at=t_big), small, anchor(big_char, round(t_big + 0.2, 2), first=True)]


def red_x(slot, t, size=130):
    """A crimson X over whatever is in this slot (false or cancelled): two straight flat bars, whole on one frame.
    size is half the X's width."""
    x, y = slot
    return dict(k='xmark', x=x, y=y, s=size, at=t, snap=1, noPop=1)


def fx_mark(kind, head_xy, head_w, t, out=None):
    """Static effect marks drawn on/around a head (they never move in the clips; they come and go with the pose):
    'sweat' (worry, fear, sickness), 'stars' (dizzy ring + stars), 'steam' (rage puffs at the ears),
    'shake' (head-shake arcs: refusal), 'stink' (green lines: long dead), 'vein' (anger mark), 'zigzag' (stroke).
    head_xy = centre of the head in frame px, head_w = head width in px. Give it the same out as the pose."""
    x, y = head_xy
    d = dict(k='fx', kind=kind, x=x, y=y, s=head_w, at=t, noPop=1, cutOut=1)
    if out is not None: d['out'] = out
    return d


def curved_arrow(x1, y1, x2, y2, t, bend=40):
    """A curved red arrow for a transfer (money → keys, king → knights)."""
    return dict(k='arrow', x=x1, y=y1, x2=x2, y2=y2, bend=bend, color='#C8102E', at=t)


# ---------------------------------------------------------------------------------------------
# Character changes, from the frame-by-frame pass over all 141 clips (reference_analysis/evil_popes,
# "Character changes"). Every one of these is a swap of separate drawings, never a fade or a wipe.
# ---------------------------------------------------------------------------------------------

def mood_swap(a, t0, t_mood, t_back=None, mood_a=None, mood='angry', end=None, **pos):
    """One-frame swap to a DIFFERENT DRAWING for the mood, and back on one frame at t_back.
    mood_a = the pack's expression drawing (angry: V-brows, dot eyes, open shouting mouth with teeth/tongue,
    fist or pointing arm; sick: tilted-up brows, droopy lids, sweat, thermometer). Recolouring the neutral
    drawing is NOT an angry face. Without mood_a it falls back to '<a>@<mood>' from make_mood_variants.py,
    which only changes skin colour - only acceptable on an already-angry drawing (peak-rage red)."""
    P = dict(ANCHOR, **pos)
    it = [dict(k='img', a=a, at=t0, out=t_mood, noPop=1, cutOut=1, **P),
          dict(k='img', a=mood_a or f'{a}@{mood}', at=t_mood, noPop=1, cutOut=1, **P)]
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
    (ease in-out, stepped on twos, like every make-room move) to stress the moment."""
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


def prop_to_pose(prop_a, old_anchor, costume_a, t, start_xy=(804, 500), end_xy=None, size=190,
                 end_scale=1.2, frames=7, **costume_pos):
    """Costume change by a thrown prop (cardinal -> pope), measured frame by frame in the full Evil Popes
    clip (Alexander VI 5.57-5.90 s, Leo X 79.53-79.80 s) at 30 fps. Coordinates are the 1920x1080 board.

      1. The old anchor (the cardinal) stays completely still the whole time.
      2. The prop (the gold tiara) CUTS IN on one frame at full size - no pop, no grow, no fade - at the
         same spot both times: just right of the character's hand, at chest height, centre ~(804,500),
         about 7 % of the frame wide (~135 px wide, ~190 px tall with the cross). It is drawn IN FRONT.
      3. From that very frame it travels ON ONES (every frame) with a sine ease in-out:
         - to the head (Leo):        7 frames, ~380 px up-left onto the head, ending over the ear/cheek,
                                     growing only 1.2x.  end_xy = head centre, end_scale=1.2, frames=7
         - at the camera (Alexander): 9 frames, ~400 px down-left across chest and belly, growing 4.3x,
                                     as if flung at the viewer, ending partly off the bottom.
                                     end_xy = start + (-335, +215), end_scale=4.3, frames=9
         It reaches the end on its last frame (no hold, no overshoot).
      4. On the NEXT frame: hard cut. Prop and cardinal vanish together and the costume drawing is there
         at once (no blank frame). The new drawing is its own picture: usually a FULL FIGURE, smaller,
         in another pose, and its hat need not be the thrown hat (Leo is thrown the gold tiara and lands in
         a white mitre). Pass x/y/h for it in costume_pos.
      5. The cut lands on a gap in the voice (a breath between words), never mid-word.
      6. After: either still (Alexander), or 0.37 s later a gentle push_in(new, t, 1.16) on twos (Leo).
    Returns [prop, new_costume_item]; old_anchor is modified in place (out/cutOut)."""
    sx, sy = start_xy
    ex, ey = end_xy if end_xy else (sx - 335, sy + 215)
    dur = round(frames / 30, 4)
    t_cut = round(t + (frames + 1) / 30, 3)
    prop = dict(k='img', a=prop_a, x=sx, y=sy, h=size, center=1, still=1, noPop=1, at=t, out=t_cut, cutOut=1,
                mvOnes=1, mvDur=dur, mv=f'{t},{ex - sx},{ey - sy},{end_scale}')
    return [prop, pose_swap(old_anchor, costume_a, t_cut, **costume_pos)]


def tiara_to_head(prop_a, old_anchor, costume_a, t, head_xy, **costume_pos):
    """Leo X variant of prop_to_pose: the tiara lifts from beside the hand onto the head (7 frames, 1.2x)."""
    return prop_to_pose(prop_a, old_anchor, costume_a, t, end_xy=head_xy, end_scale=1.2, frames=7, **costume_pos)


def tiara_at_camera(prop_a, old_anchor, costume_a, t, **costume_pos):
    """Alexander VI variant: the tiara is flung down-left at the viewer (9 frames, 4.3x)."""
    return prop_to_pose(prop_a, old_anchor, costume_a, t, end_scale=4.3, frames=9, **costume_pos)
