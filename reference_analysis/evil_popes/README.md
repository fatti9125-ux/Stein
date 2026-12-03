# "Evil Popes" scene-build clips: analysis

## Source
- **Material:** `Evil_Popes_Scene_Build_Clips_Under_30_MB.zip`, 141 clips at 1280×720 and 30 fps, with voiceover. Together they run about 23 min and cover 20 pope chapters plus an end card. `Scene_Index.csv` lists every clip.
- **Frames:** every distinct frame was extracted with `mpdecimate`, 2,915 frames in all, and laid out as one timestamped contact sheet per clip (`sheets/cNNN.jpg`). `sheets/overview0-2.jpg` show the last frame of every clip.
- **Motion:** raw 30 fps strips were pulled around entrances to measure them frame by frame.
- **Sync:** the narration of 5 clips was recognised with PocketSphinx (`asr/*.json`) and compared with the frame timestamps.

The scripts are in `.claude/skills/hand-drawn-vox-explainer/scripts/reference_analysis/`: `ext_popes.sh`, `psheet.py`, `pstats.py` and `ps_clip.py`.

## Numbers

| Measure | Evil Popes | Earlier clip packs (v6/v7 rules) |
|---|---|---|
| Visual events per second (median per clip) | **0.92** | ~0.7 |
| Gap between events: median (p25–p75) | **0.97 s** (0.63–1.51) | 1.35 s |
| Element lead before its spoken word | **0.10–0.20 s** | 0.15 s |
| Frame used below the header (median) | 0.25 | 0.22–0.45 |
| Left third used (the anchor) | 0.41 | about the same |
| Items on screen besides the anchor | **1–4, spaced apart** | a tight touching cluster |

An "event" is a change, after merging the frames of one animation (anything within 0.35 s).

**Sync examples** (picture appears → word spoken):

| Clip | Picture | Appears | Word | Spoken |
|---|---|---|---|---|
| 019 | "5 months" | 0.43 s | "five" | 0.64 s |
| 019 | French flag | 1.47 s | "French" | 1.59 s |
| 019 | "26" | 9.77 s | "twenty-six" | 9.97 s |
| 019 | crossed swords | 12.73 s | "war" | 12.84 s |
| 102 | "PEASANTS" | 2.83 s | "peasants" | 3.06 s |
| 102 | "KNIGHTS" | 3.60 s | "knights" | 3.70 s |
| 102 | "CHILDREN" | 4.13 s | "children" | 4.27 s |
| 102 | "3 years" | 12.23 s | "three years" | 12.41 s |
| 129 | dice | 8.30 s | "dice" | 8.49 s |
| 129 | wine | 9.60 s | "toast" | 9.64 s |
| 129 | devil | 10.27 s | "devil" | 10.38 s |

Every noun or number that gets a picture lands just before it is spoken.

## How a scene is built

### Stage
- The background is flat pale cyan, about `#C4EFF8`.
- The header is small and sits at the top centre:
  - the chapter subject's name, about 34 px at 1080p in the comic font;
  - one line under it for a date or time jump ("1503", "August 18 / 1503", "A few days later", "10 months later"), updated in place;
  - a tiny bust of the current chapter's subject in the top-right corner.
- There is **no big bold title row and no chapter grid**.

### Chapter opening: the bust carousel
1. Big head-and-shoulders busts with the name underneath in bold comic lettering (clips 008/009 end, 016 end and others).
2. The old bust slides out left while the new one slides in from the right, eased out over 10 frames (0.33 s). The pair holds about 1.5 s.
3. Hard cut to the chapter:
   - a **framed archival painting** of the subject (rectangular, thin grey border, soft shadow) at the left;
   - the small cartoon character **rises from the bottom edge** beside it;
   - then a cut to the big anchor, while the painting **shrinks into a small inset** near the top right, about 0.5 s (clips 002, 009).

### Anchor
- The subject is drawn big and waist-up at the left, about 85–100 % of frame height, cropped by the bottom edge.
- They stay through the chapter and are changed by **pose swaps**:
  - angry (red face), sick (green face plus thermometer), shocked (hands on face), pointing, arms out, toast, crossed arms;
  - costume changes (cardinal robes → papal robes, a tiara flying onto the head, armour).

### Supporting characters
- They **rise from the bottom edge** at the right, or slide in from the right edge, and face the anchor (clips 006, 061).
- There are about 0–2 at a time, at 50–70 % of the anchor's height.
- **Recurring cast:**
  - a **narrator/historian** (glasses, brown coat, book) for "according to…", often with a **quote card** (parchment with handwritten text);
  - a **plain white figure** for "some say" and competing accounts;
  - soldiers, clergy rows and crowds of small figures.

### Content
- There are 1–4 items **spaced apart in the free right two-thirds**, not touching, with plenty of blue between them.
- Items are mid-sized, about 15–25 % of frame height, at natural spots: beside the anchor's hand, the top right, the centre.
- **Kinds of item:**
  - flat icons (keys, money bag, bell, dice, wine, crown, lungs, gavel, coffin, bed);
  - framed or feathered archive images (paintings are framed rectangles, buildings and places are soft ovals);
  - maps: unframed cream silhouettes with a red dot and a red place name;
  - flags.

### Words
- Words stand alone in bold black comic lettering, about 50–64 px: "5 months", "~70 years", "aged 45", "3 POPES", "10,000s".
- **Emphasis words are dark crimson** (`#B5123E`): "DEBT", "CHILDREN", "massacred", "GUILTY", "Rome".
- Small labels in caps name groups ("PEASANTS", "KNIGHTS").
- **Pointer labels:** a short bold name above a figure with a crimson line and small arrowhead running into its head ("Cesare", "Lucrezia", "papal master of ceremonies", "Lorenzo the Magnificent", "German king").

### Counts
- Counts are shown by **repeating the icon**: 4 donkeys in a 2×2 grid; 26 red hats appearing one by one in rows (about 0.13 s apart, across the spoken phrase); rows of skulls, knights or clergy.
- The number sits large next to them.

### Accents
- A red brush X crosses out what is false or cancelled (a coffin, a money bag, a crowd, "the Holy Land").
- A curved red arrow shows a transfer (money → keys, king → knights).
- Censorship pixelation hides cardinals and blurred photos.
- Dizzy stars, sweat drops and shake lines mark reactions.

### Death beats repeat across chapters
- A bed with the sick figure, a date in the header, "aged NN" fading in, competing accounts (poison bottle with the white figure pointing), then a tomb or grave.
- Each chapter ends on the carousel to the next subject.

### Mid-video
- Like, subscribe and YouTube icons with "SUBSCRIBE", while the anchor gives a thumbs-up (clip 016).

## Motion (third pass: every frame of all 141 clips, measured)
The second and third passes corrected the first. Per-clip notes are in `watch/g1–g5.md` (clips 001–028, 029–056, 057–084, 085–112, 113–141).

| Motion | What happens | Timing |
|---|---|---|
| **Rise from bottom** (characters) | Slides up from below the edge, starting tilted 10–20° and straightening. The curve is identical every time: 588 → 461 → 354 → 266 → 198 → 149 → 120 → 110 px at 720p, a quadratic ease-out. **No overshoot.** Most characters simply cut in instead. | 8 frames on ones |
| **Headline word or number** | Shrinks from about 1.7× to 1× around its centre while fading in. Opaque after 3 frames, settled by frame 7. **No sideways slide.** About half of the big words; small labels and dates cut in. | 7 frames on ones |
| **Bust carousel** | A row of busts pans left one slot at a **constant** 70 px per frame, then stops dead. | 9–10 frames, linear |
| **Prop onto a character** | Cuts in full size beside the hand (≈7 % of frame width), then travels with a sine ease, onto the head (1.2×) or at the camera (4.3×). The next frame is a hard cut to the costume drawing. | 7–9 frames on ones |
| **Make room, inset shrink, push-in, anchor reframing** | Slide, scale or grow to the new spot, eased in and out. | 6–10 frames **on twos** |
| **Character slides** (thieves, a captive, a money bag) | Slide in from an edge; one long linear drift (105 rider). | on ones |
| **Quote card** | Sometimes flies up from below while rotating; otherwise cuts in. | 6–9 frames |
| **Count icons** | One new icon every 4 frames. | 0.133 s each |
| **Icons, X marks, arrows, pointer labels, effect marks** | Cut in whole. The red X is two straight flat crimson bars, not brush strokes drawn on. | 1 frame |
| **Pose, expression or costume change** | A different drawing cuts in, sometimes at a new scale. | 1 frame |
| **Scene reset** | Items cut out; often 1–7 fully blank frames (header and inset kept) before the new layout. | 1 frame plus a gap |
| **Looping effects** (rare) | A bell's vibration arcs pulse on a 10-frame cycle; a lightning bolt pulses on threes. | — |

## Expressions (third pass)
- Every mood change is a one-frame cut to a separately drawn face and pose, about 120 in all. None is a recolour, tween or shake.
- **Angry:**
  - a steep V brow (sometimes with crease ticks), dot eyes or bulging eyes with tiny pupils;
  - a wide shouting mouth with a dark-red inside, teeth and tongue;
  - a pointing arm or fists.
  - About 3 in 4 angry drawings keep a white face.
- **Red skin** is a separate peak-rage drawing, held static for the whole beat. Colours seen: `#F95B5A`, `#F65A5A`, `#E08982`, `#F38E8C`, `#F27457`, and one soft pink gradient.
- **Sick:** green skin (`#B4D8B8`, `#AFD4A4`, `#CAD8A3`, `#CDE3BA`), brows tilted up at the inner ends, drooping lids, sweat drops, a thermometer.
- **Shocked:** raised brows, round eyes, "O" mouth, hands on the cheeks.
- **Scared:** brows up in the middle, a wavy mouth, light-blue sweat drops.
- **Smug:** slanted brows and a smirk.
- **Refusal:** crossed arms, a zig-zag mouth and head-shake arcs.
- **Dizzy or stroke:** spiral or X eyes, an orbit ring with stars.
- **Dead:** X eyes.
- **Effect marks** are drawn into the pose and never move. Sweat drops are by far the most common; the dizzy ring, head-shake arcs, stink lines, steam (once) and an anger vein (once) also appear. Shake lines, tears, blush and "!" marks never appear.
- **Graphics corrections:**
  - pointer-label lines are crimson with a small arrowhead running into the head, not thin black lines;
  - maps are unframed cream silhouettes with a red dot and a red place name.
- Crops: `.claude/skills/hand-drawn-vox-explainer/references/popes/expressions/`.

## Character changes (second pass, every frame)

**Method**
- `frame_events.py` diffed every frame of all 141 clips at 30 fps (320×180) and merged consecutive changed frames into 1,311 events (`frame_events.json`).
- 1,046 events are single frames, which are hard cuts. Most multi-frame events last 8–9 frames: rises, slides and grows.
- Every colour or pose change on a character was then viewed frame by frame with `fstrip.py` and measured with `bbox_track.py`.
- The strips are in `.claude/skills/hand-drawn-vox-explainer/references/popes/changes/`.

| Change | Clip / frames | What actually happens |
|---|---|---|
| Face turns red (peak rage) | 014 f193→f194; 018; 065; 127 | One-frame swap to a separate, angrier drawing. The **expression** (V brows, shouting mouth, fists or pointing) carries the anger; the flat red skin only marks the peak. |
| Face turns green (sick) | 006 f208→f209 | One-frame swap of both sick characters at once. Skin is flat sage `#B4DCB4`–`#CCDCA4`, with sweat drops and a thermometer in the mouth. A thermometer prop cuts in on the same frame; the header already reads "A few days later". |
| Recovers (green → normal) | 006 f237→f238 | One-frame swap back, while a portrait cuts in. |
| Push-in | 006 f231–f239 | After a cut to a closer drawing, height goes 472→492→540→588→609 px: about ×1.29 in 0.27 s, eased in and out, stepping every 2 frames. |
| Sitting up in bed → lying | 057 f105→f108; 045 f135→f137; 072 f121→f125 | The old bed cuts out, then the stage is **empty for 1–3 frames** (portrait inset stays, header date cleared). Then a **different bed drawing** cuts in (side view, red or brown bed, eyes closed), a little lower and bigger. |
| Empty bed → in bed | 132 f324→f325 | The empty bed has been on screen. It is replaced on one frame by the bed with the character in it (stroke lines drawn in), and "a stroke?" cuts in on the same frame. |
| Robed → stripped corpse | 099 f337→f338 | One-frame swap in exactly the same place. |
| Prop → costume | 026 f259→f269; full video f167→f177, f2386→f2394 | See the measurements below. |
| Make room | 045 f61–f67; 099 f384–f392 | The medallion and bed, or the portrait, slide and shrink to new spots over 0.2–0.27 s, on twos. |
| Figure in a doorway | 132 f360–f367 | The door and figure rise from the bottom together in 8 frames, with an ease-out and **no overshoot** (top edge 623 → 528 → 447 → 380 → 329 → 292 → 270 → 262 px). |

**Conclusions**
- Nothing in the clips fades, wipes or "drops" a colour onto a character. Moods, health and bed states are **separate drawings swapped on one frame**, and the bed swap has a 1–3 frame blank between the two.
- A recolour is not an expression. `scripts/make_mood_variants.py` is only for making the red peak-rage version of an **angry** drawing; a neutral face turned red still looks calm.
- Only make-room moves step on twos. Entrances and thrown props move on ones (30 fps).

## What changed against the earlier rules
1. Composition is **sparse and spaced**, not one tight touching cluster.
2. **Some entrances animate:** characters sometimes rise (8 frames, no overshoot), headline words shrink and fade in, and thrown props fly and grow onto the character. Everything else cuts.
3. **Big bold words and coloured emphasis words are used.** The earlier rule "no giant numbers or red words" doesn't hold for this style.
4. Chapters open with a **bust carousel**, not an index grid, and the header is small with no bold title row.
5. Pacing is faster: about 1 event per second.
6. Portraits are **framed paintings** that shrink to an inset and stay as a reminder.


## Papal hat moment (full video, frame by frame)

Measured on the uploaded full video (1280×720, 30 fps) by differencing each frame against the frame before the prop appears. Board coordinates are ×1.5.

**Alexander VI, cardinal → pope (tiara flung at the camera)**

| Frame | t (s) | Tiara width (px, 720p) | Centre |
|---|---|---|---|
| f166 | 5.533 | – (cardinal only) | |
| f167 | 5.567 | 88 (cuts in full size) | (536, 333) |
| f168 | | 97 | (530, 338) |
| f169 | | 120 | (512, 351) |
| f170 | | 153 | (486, 370) |
| f171 | | 192 | (456, 394) |
| f172 | | 237 | (422, 420) |
| f173 | | 281 | (388, 446) |
| f174 | | 321 | (356, 470) |
| f175 | | 355 | (330, 478) |
| f176 | 5.867 | 378 | (313, 476) |
| f177 | 5.900 | hard cut | full-figure pope, arms out, white mitre; static afterwards |

- Growth per frame is 9, 23, 33, 39, 45, 44, 40, 34, 23 px, which is a sine ease in-out over 9 frames.
- The cardinal does not move.
- The voice is in a gap at the cut.

**Leo X, cardinal → pope (tiara lifted to the head)**

| Frame | t (s) | Width | Centre |
|---|---|---|---|
| f2386 | 79.533 | 92 (cuts in full size, same spot) | (536, 332) |
| f2387 | | 93 | (524, 328) |
| f2388 | | 94 | (495, 320) |
| f2389 | | 99 | (452, 309) |
| f2390 | | 102 | (405, 295) |
| f2391 | | 105 | (356, 281) |
| f2392 | | 109 | (314, 270) |
| f2393 | 79.767 | 111 (over the ear and cheek) | (284, 261) |
| f2394 | 79.800 | hard cut | full-figure pope, white mitre, goblet |

- After the cut, at 80.167 s, the new pope pushes in from 469 to 544 px wide (1.16×), bottom-anchored, on twos over 10 frames.
- At 81.0 s comes a one-frame pose swap (goblet raised).
- At 85.90 s the white mitre becomes the gold tiara as a plain one-frame cut with no prop.

**Other moves in the video**
- **Urban VI, 145.83–146.07 s:** the stone relief and the angry pope swap places on twos. The relief slides across in front of the pope while he moves left and grows 1.34×. At the same time the pointing cardinal on the right is replaced by a dizzy one with stars.
- **Leo, 87.07 s:** the portrait inset cuts out and the pope reflows a little left and bigger (1.08×), on twos.
- **Sound:** none of these moves has a sound effect. Cuts land in voice gaps.
