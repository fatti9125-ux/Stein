---
name: hand-drawn-vox-explainer
description: Turn a voiceover, a script and a hand-drawn asset pack into a long-form (10–20 min) cartoon-history explainer in one of the user's two reference styles, on a flat pale-blue background with one big waist-up main character (a real person from the story, never a mascot) on the left. Profile B ("Evil Popes", the newest) has spaced items, entrances that animate (characters rise from the bottom, words fade and slide in), bold and crimson emphasis words, a bust carousel between chapters and about one beat per second. Profile A (the earlier clip packs) builds content as one tight touching cluster with small hand-lettered labels, red arrows and Xs, and feathered archive photos. Builds a live, editable browser storyboard (save, version history, autosave) and renders it to 540p preview / 1080p / 4K MP4. Use whenever the user sends a script + voiceover + asset zip and asks for a video, preview or sample, says "same style as the clips", "same style as Perseus" or "vox style", or asks for a re-render after edits.
---

# Hand-drawn explainer (reference-clip style)

The user writes the script, records the voiceover and supplies a hand-drawn asset pack (characters, props, effects, backgrounds, often ready-made number cards). You turn it into a finished video in the style of their five reference clips and give them a live editor to tweak it.

`SKILL_DIR` is this folder. `engine/index.html` is both the editor and the renderer, so the preview is exactly what gets rendered.

## Pick the style profile first
| Profile | Source | Look at |
|---|---|---|
| **B: character comedy ("Evil Popes")** | 141 clips, Dec 2026; `reference_analysis/evil_popes/README.md` | `references/popes/` |
| **A: tight cluster (vox/history)** | the earlier clip packs; `reference_analysis/clips_deep/`, `clips14/` | `references/sheet1–5.jpg`, `references/scene_build/` |

- Use the profile the user points at.
- If they don't say, use **B**, the newest reference they sent.
- Profile A's rules follow in the sections after profile B. Where they conflict, the profile in use wins.
- Both profiles share:
  - the pipeline (transcribe → align → storyboard → check → editor → render);
  - the pale-blue stage;
  - a real person from the story as the anchor, never a mascot;
  - sync about 0.15 s before the word.

## Profile B: how a scene is built (Evil Popes clips)
Look at:
- `references/popes/overview0-2.jpg`: the last frame of every clip;
- `c002.jpg`, `c019.jpg`, `c102.jpg` and `c110.jpg`: full builds;
- the `strip_*.jpg` files: 30 fps entrances.

Helpers for every rule below are in `examples/popes_style_helpers.py`.

**Stage**
- The background is flat pale cyan.
- The header is **small**: the chapter subject's name (about 34 px, comic font) at the top centre, with one date or time-jump line under it ("August 18 / 1503", "A few days later"), updated in place.
- A tiny bust of the current subject sits in the top-right corner: scene `ch:{t, icon, small:1}`.
- There is no bold title row and no chapter grid.

**Chapter opening**
1. **Bust carousel** (`carousel_items`).
   - Big head-and-shoulders busts with the name underneath stand in a row about 945 px apart, so the next bust already peeks in at the right edge.
   - The whole row pans left one slot: **linear, 0.3 s (70 px per frame at 720p), stopping dead** (measured in 5 cases). Then it holds about 1.5 s.
   - Clip 001 instead zooms in from a grid of busts.
2. Cut to a **framed archival painting** of the subject on the left (`photo` with `frame:1`).
3. The small full-figure character **cuts in** beside it. It rises from the bottom in only a few chapters.
4. The stage clears for 6–8 frames, then the big anchor cuts in while the painting **shrinks into a top-right inset**, on twos (`chapter_open`). Many chapters skip the inset and just keep the portrait.

**Anchor**
- Big and waist-up at the left, about 85–100 % of frame height, staying through the chapter. It is sometimes absent, or replaced mid-chapter by another character.
- After a scene clears, the anchor can drift 10–25 px into its new spot over 8 frames.
- **Every mood, pose or costume change is a one-frame cut to a different drawing.** About 120 changes across all 141 clips; none fades, tweens, wobbles or shakes. About a third also change scale (a closer bust, a full figure).
- Swaps land on sentence boundaries or on the key word.

**Expressions: what is drawn** (crops in `references/popes/expressions/`)

The **face drawing** carries the mood. Colour is secondary.

- **Angry** (the most common mood):
  - **brows:** a steep V meeting at the nose, sometimes with two crease ticks between them;
  - **eyes:** small dots under angled lids, or bulging round eyes with tiny pupils;
  - **mouth:** wide open and shouting, a dark-red inside with top teeth and a red tongue;
  - **body:** a pointing arm, a raised fist, clenched fists, or a gavel, sword or cane; often leaning forward.
  - **About 3 in 4 angry drawings keep a normal white or skin face.**
- **Peak rage:** the same angry face drawn with **flat red skin**. It is a separate, even angrier drawing (widest mouth, fists, lean), used for the most heated beats and held completely static for the whole beat (3–25 s).
  - The red varies: `#F95B5A` and `#F65A5A` coral (most), salmon-pink `#E08982`/`#F38E8C`, orange `#F27457`. Clip 056 has a soft pink gradient.
  - Extra marks are rare: steam puffs at the ears (065), an anger vein (037).
- **Sick:**
  - flat green skin, sage `#B4D8B8`/`#AFD4A4` or yellow-green `#CAD8A3`/`#CDE3BA`;
  - brows tilted up at the inner ends, drooping lids, a frown or wavy mouth;
  - 3–5 sweat drops and a thermometer in the mouth.
  - Every sick character swaps on the same frame. One version keeps a white face with closed eyes and sweat, plus a separate "fever" icon (three orange wavy strokes).
- **Shocked:** brows raised high, wide round eyes with tiny pupils (or plain dots), a small "O" mouth or an open one with tongue, both palms on the cheeks or hands up and recoiling, often many small sweat drops.
- **Scared, panicked or caught:**
  - brows tilted up in the middle;
  - 1–6 light-blue sweat drops;
  - a wavy zig-zag grimace, a scream, or a tiny "o" mouth;
  - palms out.
- **Smug or scheming:** brows slanting down to the nose, a smirk or wavy smile, sideways eyes. Variants: a palms-up shrug, whistling, crossed arms.
- **Refusal:** crossed arms, a zig-zag clenched mouth, and two pairs of curved head-shake arcs beside the head.
- **Dizzy, hit, or a stroke:** spiral or X eyes, a zig-zag mouth or tongue out, and a blue orbit ring with 3 yellow stars above the head (a blue zigzag for a stroke).
- **Dead:** X eyes, open mouth or tongue out. A long-dead body has a skull face with green stink lines.

**Effect marks are part of the pose drawing and never animate.** They appear and disappear with the pose. Marks seen:
- sweat drops (by far the most common);
- the dizzy ring with stars;
- head-shake arcs;
- steam puffs (once);
- an anger vein (once);
- stink lines;
- a blood splat;
- devil horns.

Never seen: shake or vibration lines on a body, tears, blush, "!" marks. The only moving effects are a bell's vibration arcs (10-frame pulse) and a lightning bolt pulsing on threes.

**What this means for a pack.** Ask for expression drawings for each main character (see the asset request below). A recolour of a neutral drawing is **not** an angry face: the brows, eyes and mouth stay calm. Use what the pack has, in this order:
1. **A real expression drawing**, swapped on one frame: `mood_swap(a, t0, t_mood, t_back, mood_a='H-...-angry')`.
2. **Peak rage from an angry drawing:**
   - run `scripts/make_mood_variants.py` on the **angry** drawing to get its flat-red version;
   - swap neutral → angry → red-angry on the strongest beat.
   - The script recolours only the skin and keeps clothes, hair and props. Check every result: lower `--tol` if hair turns red, raise it if the face is patchy.
3. **No expression drawing at all:**
   - do **not** recolour the neutral face;
   - put the anger or fear into the beat instead: a crimson key word (`fade_text(..., red=True)`), a different existing pose, a second character reacting, `fx_mark('sweat'|'shake'|'stars', …)` where the mark fits a calm face (sweat on worry, stars on a blow, head-shake on refusal);
   - and tell the user which expression drawings are missing.

**Other character changes** (strips in `references/popes/changes/`)
1. **Push-in on the anchor** (`strip_006_zoom.jpg`).
   - After a cut to a closer drawing, the anchor scales **1.0 → 1.29 over 0.27 s**, eased in and out, on twos. The measured heights were 472 → 492 → 540 → 588 → 609 px.
   - Engine: `push_in(item, t, 1.28)`. Use it at most once a chapter.
2. **Bed poses**, sitting up sick ↔ lying (`strip_057_35.jpg`, `strip_045_45.jpg`, `strip_072_4.jpg`).
   - **Different drawings**, often a different bed and angle.
   - The old bed cuts out, the stage stays **empty for 1–3 frames** (the portrait inset stays), then the new bed cuts in, a little lower and bigger.
   - The header date changes on the same cut.
   - Engine: `bed_swap(old_item, new_asset, t, gap=0.07)`.
3. **Empty bed, then filled** (`strip_132_108.jpg`). The empty bed first; on the key word, a one-frame swap to the bed with the character lying in it (stroke marks drawn in), with the text cutting in on the same frame. Engine: `empty_bed_then_fill`.
4. **Same body, new state** (`strip_099_112.jpg`): robed corpse → stripped corpse, one frame, same spot.
5. **Prop to costume: the papal tiara** (`strip_026_87.jpg`, clips 076, 126, 134; measured frame by frame in the full video at Alexander VI 5.57–5.90 s and Leo X 79.53–79.80 s, see `references/popes/hat/`).
   - **Before:** the old drawing (the cardinal) is on screen and **does not move at all** during the throw.
   - **Frame 1:** the prop (gold three-tier tiara) **cuts in at full size**, with no pop, grow or fade. Both times it is at the same spot: just right of the character's raised hand, at hand/chest height (centre ≈ (804, 500) on the 1080p board, about 1 head-width right of the hand). It is about **7 % of the frame wide** (≈135 px). It is drawn **in front** of the character.
   - **Frames 1–8 or 1–10:** from its first frame it travels **on ones** (every frame at 30 fps) with a smooth **sine ease in-out** (slow start, fast middle, slow end), reaching its end on its last frame, with no hold and no overshoot. Two variants:
     - **onto the head** (Leo): 7 frames, up-left about 380 px, ending over the head and ear, growing only **1.2×**;
     - **at the camera** (Alexander): 9 frames, down-left about 400 px across chest and belly, growing **4.3×** (to about 30 % of the frame width), as if flung at the viewer.
   - **Next frame: hard cut.** The prop **and** the old drawing vanish together and the costume drawing is there at once, with no blank frame. The new drawing is a different picture: usually a **full figure**, smaller and in a new pose (arms out, goblet raised). Its hat need not be the thrown one: Leo is thrown the gold tiara but lands in a white mitre.
   - **The cut lands in a breath** between words of the voiceover, never mid-word. There is no whoosh: no sound effect at all.
   - **After:** either the new drawing is still (Alexander), or 0.37 s later it pushes in gently, **1.16×**, bottom-anchored, on twos over 10 frames (Leo: `push_in(new, t+0.37, 1.16)`).
   - A **later upgrade** (Leo's white mitre → gold tiara at 85.90 s) is a plain one-frame `pose_swap` with no prop; a speech bubble on screen is cut out 4 frames before it.
   - **Needs in the pack:** the prop as its own PNG, and the costume drawing (the character already wearing it). Never fake the costume by sticking the prop on the old drawing.
   - Engine: `prop_to_pose(prop, old_item, costume, t, start_xy, end_xy, size, end_scale, frames, x=…, y=…, h=…)`, or the presets `tiara_to_head(…, head_xy=…)` and `tiara_at_camera(…)`. These use the item fields `mvOnes:1` (moves on every frame, sine-eased) and `mvDur` (seconds). `size` is the prop **height**: choose it so the prop is about 135 px **wide** (190 for a tall tiara, 110 for a wide crown).
6. **Make room** (`strip_045_2.jpg`, `strip_099_127.jpg`). Items on screen slide, shrink or grow to new spots over 6–10 frames **on twos**, eased in and out. Engine: `reflow(items, t, {i: (dx, dy, scale)})`.

**Exits are hard cuts.** Set `cutOut:1` on everything that leaves; the helpers do. Scene resets often show 1–7 fully blank frames, with the header and inset kept, before the new layout.

**Supporting characters**
- 0–2 at a time, at 50–70 % of the anchor's height, facing the anchor.
- **Most cut in.** The special entrance is `in:'rise'`:
  - 8 frames on ones, quadratic ease-out, **no overshoot**;
  - it starts tilted about 12° and straightens (`rtilt`);
  - the curve is identical every time: 588 → 461 → 354 → 266 → 198 → 149 → 120 → 110 px at 720p.
  - A figure in a doorway rises together with the door.
- Some slide in on ones (thieves, a captive, a money bag). Quote cards sometimes fly up from below while rotating (6–9 frames).
- **Recurring cast:**
  - the **narrator/historian** with glasses and a book for "according to…", with a **quote card** (torn parchment, handwriting);
  - the **plain white figure** for "some say";
  - clergy rows, soldiers, crowds.
- **Pointer labels:**
  - a bold black comic name;
  - a **crimson line with a small arrowhead** that runs into the figure's head, often slanted;
  - `lab`, `ptr:70`, `ptx` (label offset) and `phx`/`phy` (arrow tip).

**Content**
- **1–4 items, spaced apart** in the free right two-thirds, not touching (`Slots`), at 15–25 % of frame height.
- **Item types:**
  - flat icons;
  - framed paintings;
  - soft oval photos for buildings and places;
  - flags;
  - **maps:** unframed cream silhouettes with a red dot and a red place name;
  - speech bubbles: white ovals with a long thin tail, cutting in with the speaker's pose;
  - thought bubbles.

**Words**
- **Headline numbers, ages and crimson key words:**
  - they **shrink from about 1.7× to 1× around their centre while fading in**: opaque after 3 frames, settled by frame 7, on ones (`fade_text`);
  - this is about half of all big words, plus the odd icon (a red hat, a skull).
- **Small labels, place names and dates just cut in** (`cut_text`).
- Bold comic lettering, 50–64 px for headline words. **Emphasis words are crimson** (`#B5123E`): "DEBT", "GUILTY", "massacred".
- Group names are small caps labels ("PEASANTS · KNIGHTS").

**Counts**
- Repeat the icon **one every 4 frames (0.133 s)** (`count_grid`): 12 hats, 4 donkeys in a 2×2 grid, rows of skulls. Put the number beside them.

**Accents**
- A crimson X for false or cancelled things: **two straight flat bars, whole on one frame** (`red_x`, `snap:1`).
- A curved red arrow for transfers, also whole on one frame.
- Censoring: a cut to a pixelated copy with about 25 px blocks.

**Recurring beats**
- **Death:**
  1. Sick in bed: the sitting-up drawing, green face.
  2. `bed_swap` to the lying drawing, with the date in the header.
  3. "aged NN" shrinks and fades in.
  4. Competing accounts: white figure plus poison bottle.
  5. A tomb.
- **Mid-video:** like and subscribe icons while the anchor gives a thumbs-up.
- **Ending:** the carousel to the next subject.

**Motion (measured frame by frame in all 141 clips)**

| Motion | Engine | Timing |
|---|---|---|
| Character rises from the bottom | `in:'rise'` | 8 frames on ones, quadratic ease-out, starts tilted 12°, no overshoot |
| Headline word or number appears | `in:'fade'` | shrinks 1.7× → 1× while fading in, 7 frames on ones |
| Small label or date | cut | 1 frame |
| Carousel pan | `carousel_items` (`mvLin`) | linear, 0.3 s, 945 px at 1080p, stops dead |
| Thrown prop → costume | `prop_to_pose` (`mvOnes`, `mvDur`) | cuts in full size, travels 7–9 frames on ones (sine ease), grows 1.2× (to head) or 4.3× (at camera); next frame a hard cut to the costume drawing |
| Make room, inset shrink, push-in | `mv`, `reflow`, `push_in` | 6–10 frames **on twos**, ease in and out |
| Count icons | `count_grid` | one every 4 frames |
| Mood, pose or costume change | `mood_swap`, `pose_swap` | 1 frame, a different drawing |
| Bed pose change | `bed_swap` | out, 1–3 blank frames, in |
| Icons, X marks, arrows, effect marks, exits | `cutOut`, `snap` | 1 frame |

**Frame rate.** Entrances move on ones and make-room moves on twos, so **profile B renders at 30 fps**:
- set `fps:30` at the top of `storyboard.json`;
- capture with `30` instead of `15`.

The engine keeps `mv` moves stepping on twos by itself.

**Pacing**
- **About 1 event per second.** The median gap is 0.97 s (p25–p75: 0.63–1.51 s).
- Every pictured noun or number lands 0.12–0.22 s before its word.
- The anchor carries through cuts; items leave on the cut.


## Profile A: how a scene is built (v6, from a deep re-read of clips 01–05)
Look at `references/scene_build/clip01_cluster.jpg` and `clip05_cluster.jpg`. The measurements are in `reference_analysis/clips_deep/README.md` in the repo.

**What went wrong in v5.** v5 scattered about 6 separate islands per scene with roughly 90 px of blue between them. The references build **one or two touching clusters**: they need about 2 groups and 18–36 px to merge them.

**Rules:**
1. **The anchor is a person from the story.** Draw them big and waist-up at the left, cropped by the bottom of the frame.
   - Never use a mascot or animal narrator. The user had the mouse "Inspector Crumb" removed.
   - In scenes that only explain, use the most relevant human: the manager, chef, director, cashier or a diner.
2. **Elements form one cluster that touches the anchor.**
   - The first element goes right beside the head and shoulder, near the top.
   - Each next element takes the first free spot reading left to right, then the next row down, touching its neighbours (14 px gap).
   - Feathered photos may be overlapped at their edges.
3. **Sizes at 1080p:**
   - icons and props: 230–470 px tall;
   - photos and maps: about 0.35–0.4 of the frame width;
   - second characters: the same scale as the anchor, standing near and facing them.
4. **Text:**
   - Labels sit directly above their picture: one or two lines (`lab` with a `|` line break), about 38–40 px, black hand lettering.
   - Numbers are labels too, about 58 px with a 38 px caption. A number that belongs to a picture sits above it.
   - **Never use giant typographic numbers or red words.**
5. **Earlier elements hold still.** Only when a newcomer doesn't fit does the whole group shrink and re-pack (`mv`, 0.27 s). When something leaves, the rest close up.
6. **Accent colour.** Red is only for X marks, circles and arrows. Arrows run edge to edge between neighbours, and a 95 px slot is reserved for the arrow.
7. **Reset.** A hard cut clears the scene down to the anchor.

`examples/buffet_build_board_v6_cluster.py` implements this in its v6 layout block (`try_pack`/`pack`: top-left adjacency packing with a shrink-to-fit loop). The v5 template builder is kept only for history.

## Profile A: chapter framing (v7; clips 01–07 of `Claude_Animation_Reference_Clips.zip`, see `reference_analysis/clips14/README.md`)
1. **Chapter grid.** Tiles are isolated illustrated objects from the pack with a bold label underneath, no photo frames (index scene `tiles:[{icon,t}]`). Hold the grid 6 frames, push in over 14 frames, then hard-cut to the chapter.
2. **Chapter title.** Every scene carries `ch:{t,icon}`: a bold all-caps title (font class `comic`, about 72 px) at the top centre, with the chapter icon in the top-right corner. The scene's own header drops below it as a small sub-header. Don't repeat the chapter title as a sub-header.
3. **Date cards.** Before a dated story, show a big centred date alone for about 1.3 s ("September 2018"), then build the scene.
4. **Elements still come one by one into one tight cluster** beside the anchor (v6 rules above). If the next item doesn't fit, the earlier group shrinks toward the top-left.

## Profile A: measured reference rules (read `references/Explainer_Motion_and_Style_Guide.md` first)
These rules come from a frame-by-frame analysis of two full reference videos: 82,317 frames, 2,606 events (`reference_analysis/` in the repo). **For profile A they override anything below that conflicts with them.** Profile B's measured motion table above replaces the appearance and pacing rules here.

**Appearance**
- **Things appear whole in a single frame.** 79 % of all reference events are one-frame placements or swaps. In the engine, `img` and plain counters render at full size from their first frame.
- **No fades, pops, slides or counting-up for ordinary elements.** The only smooth motions are:
  - character entrances (3–5 frames, eased out);
  - make-room compaction (3–8 frames);
  - camera zooms (index 14 frames, map zooms).

**Characters**
- **Characters change by pose swaps:** replacement drawings at the same anchor, 89 + 66 in the references.
- To fill a quiet stretch, swap the anchor's pose (`FAM` in `examples/buffet_build_board_v4_reference_style.py`). If the character has no alternate drawing, use a gentle camera punch-in of 1.07× toward the newest element.

**Pacing**
- New beats arrive with a median gap of about 1.35 s.
- Compositions reset every 5–9 s (median), keeping one carry-over: the anchor, the header, or a key symbol.
- **Nothing holds still for more than ~3–4 s.**

**Chapter structure**
- **Every chapter opens with the index grid:**
  1. Hard cut to a grid of the chapter tiles; it holds 6 frames.
  2. It zooms into the selected tile in 14 frames (exponential, eased out).
  3. The title card holds about 1.4 s.
  4. Hard cut to the canvas.
- In the engine this is a scene with `index:{tiles:[{bg,t}],sel,cols}`.

**Stepped motion**
- Moves happen as discrete hops every 3–9 frames: map markers, bars sliding, climbing, the sun zig-zag.
- Spins and twinkles are 2 drawings alternating every 4–6 frames.

**Accents**
- A red brush X lands about 0.3 s after the item it rules out.
- Red ellipses mark places on maps.
- Green checks and up-arrows mean success.
- Dates fill in or update in place in the header.

**Sound**
- **No picture-synced sound effects.** In both references, voice-pause transients line up with visual events at chance level (13.4 % vs 12.8 %, and 15.5 % vs 15.5 %).
- Use narration plus a quiet music bed about 26 dB down, with at most one signature hit per chapter.

**Violence**
- Show it symbolically: skull icons, X-eyes, a figure lying down, small red marks. Never graphic.

To analyse a new reference video, use `scripts/reference_analysis/`:
1. `scan_full.py` for a per-frame md5 and diff scan.
2. `segment.py` to group changes into events.
3. `compact.py` / `strip.py` / `tightdiff.py` to build review sheets.
4. `measure_zoom.py` to measure camera transforms with ORB.
5. `audio_feat.py` + `sfx_cand.py` for audio, with the chance-level test.
6. `build_csv.py` to write `frames.csv` and `events.csv`.

## Profile A: the look (read straight off the reference clips)

**Background**
- Flat pale sky blue `#BFE6F5`, nothing else.
- No paper texture, no grid paper, no torn cards, no yellow paint blocks, no dark backgrounds.

**Main character (the anchor)**
- One **big, waist-up** character stands bottom-left, cropped by the bottom edge and sometimes by the left edge.
- Use full-body art about 1000 px tall with the feet below the frame, so only the head down to the hips shows.
- They stay on screen through the whole beat. To change their reaction, swap to another pose of the same character in the same spot rather than moving them.
- Wide sprites (a character holding a door, a counter or a big prop) are scaled down so they don't spill into the content area.

**Second character**
- Comes in bottom-right at the same size, facing the anchor, for a conversation, an exchange (handshake, tip, order) or a reaction.
- **Characters always face each other.** The engine flips sprites using the facing tags in `library.json`.

**Header**
- A small stack at top-centre in the hand-lettered font: subject, then date or place, then context.
- Update it in place as the story moves ("1944" → "April 27, 1945").

**Content (the sentence)**
- Builds **left to right next to the anchor like a sentence**: element, red or black arrow, element, element.
- Each element gets a **small plain black hand-lettered label above it**.
- Two rows at most. Spacing is automatic, so nothing ever overlaps.

**Supporting visuals**
- **Archive photos and places** are soft **feathered vignettes**, with black and white for real archive photos.
- **Maps:** a pale map with a red X and a place label, red arrows for movement.
- **Numbers** are plain hand-lettered text that counts up, with a small caption above.
- Red means bad (losses, debt, "banned") and green means good. That is the only colour coding.
- **Callouts:** a red X crosses out what's wrong, and a red ink circle rings what matters. White speech bubbles and cloud thought bubbles (sometimes with an icon inside) carry quotes and thoughts.

**Motion (keep it simple, like the clips; see the measured rules above)**
- Things **appear on their word** with a tiny settle. No big pops, no slides.
- **Hard cuts** between beats, usually every 5–12 s.
- Use an occasional **zoom punch** (`z`) to reframe on a face or detail.
- A second character can slide in from the right.
- Counters count up, and bars grow.
- The line boil and drawing on twos (15 fps, encoded at 30 fps) keep it hand-made.

**Vox touches (keep them light)**
- Red ink arrows and circles, a counting number, an occasional bar chart for a comparison, the pack's own number cards.
- No yellow stickers, no paper notes, no paint wipes. The user moved away from those after seeing them.

## Pacing rules (from the user's feedback)
1. **Sync:** time every element to its word with forced alignment (step 3), and have it land **0.15 s before** the word.
2. **No empty frames:** every beat opens with the anchor (and usually the first element) already on screen.
3. **Busy, not crowded:** something new every 1–2 s (profile B: about every 1 s), with no more than about 3.5 s without a change. Each element has its own space, and the auto-layout guarantees it.
4. **Sound effects only on key hits:** stamp, ching (money), crash, ding, clang. About 2–3 per minute at most.
5. **Archive images where real places, things or people appear:** Wikimedia Commons public-domain or CC images, credited in the caption, with `meta.json` kept. If downloads fail, use the closest illustrated plate and swap in the photo later.
6. **Reenactments:** add the pack's "illustrated reenactment" tag bottom-right on scenes depicting real people.

## Workflow

### 1. Unpack and look
- Unzip into its own folder and read `Asset_Index.csv`, any scene guide and the notes.
- Run `scripts/contact_sheets.py` and **look at every sheet**.
- Tag each character's facing (`FACE` in `scripts/build_library.py`: L, R or F).
- Run the library build. It produces `editor/assets/*.webp` and `editor/library.json` with `k: char | prop | fx | bg | gfx | archive`.

### 2. Transcribe
- Hugging Face, OpenAI and Vosk model downloads are blocked here. Use PocketSphinx: its English model ships inside the pip package.
- Make a 16 kHz mono WAV and run `scripts/transcribe_chunk.py` as 4 parallel workers.

### 3. Align to the script (this is what fixes "voice not in sync")
1. Run `scripts/rough_align.py`. It tokenises the narration, skipping `[cues]` and chapter headings because they aren't spoken, and marks sentence ends.
2. Run `scripts/force_align.py`. It does PocketSphinx forced alignment one sentence at a time with a sliding window, and writes `script_words_fa.json`.
   - First fill in the **spoken form of every number** (`SP`), taken from how the narrator actually read it. For example, "$7.40" was read "seven dollars and forty cents".
   - Add phones for unknown names (`PH`).
   - Target: 0 failed sentences.

### 4. Storyboard
Write it in the DSL of `examples/buffet_build_board_v3_clip_style.py`:

```python
scene('script phrase that starts the beat', ('Subject', 'date / place', 'context'),
      [A('C02-01', lab='Gary'), B('C03-01', 'cue phrase')],                 # anchor (+ optional second character)
      [[E('F03-05', 'cue', 'label above', h=300), ARW(), Nm(100, 'cue', pre='~', cap='plates')],   # row 1
       [P('B05-02', 'cue', cap='feathered plate'), X('cue'), Tx('plain words', 'cue')]],            # row 2
      [BUB('"quote"', 'cue', x, y, w, tx, ty), THK('thought', 'cue', ...), SFX('stamp', 'cue')])
```

**Elements and markers**

| Helper | What it places |
|---|---|
| `E` | a prop, food, effect or number card |
| `Nm` | a plain counting number with a caption |
| `P` | a feathered photo or plate |
| `Tx` | hand-lettered words |
| `ARW()` | an arrow joining the neighbouring elements |
| `X` / `O` | a red X or a red circle on the previous element |
| `RAW` | any explicit element, such as bars, an icon grid or receipts |
| `REEN()` | the reenactment tag |

**Rules**
- Cue phrases are exact script words, and the beat's start phrase is resolved first.
- **Anchors:**
  - Pick the anchor for each beat: the person the narration is about, the mascot for explanations, a diner for customer-side points.
  - Use `noPop=True` when the same anchor carries on into the next beat (continuity across a cut).
- **Header:** set it for each beat and keep it consistent within a story arc.
- **Rows:**
  - Up to 3 elements per row, or 5 for a montage.
  - With a second character present, the free area is the centre column, so use 1–2 elements.
- **Zoom punch:** `z=[('cue', 1.25, x, y)]`.

### 5. Check before rendering
- Render the last frame of every scene with `scripts/capture.js <dir> t1,t2,…`, tile them with `scripts/check_sheet.py`, and **look at every tile**.
- Check for:
  - overlaps;
  - text off the frame;
  - circles or Xs that miss;
  - wide sprites intruding into the content area;
  - wrong facing.
- Expect 2 passes. Also render a few mid-animation frames (counters, entrances) to check the motion.

### 6. Live editor
- Copy `engine/index.html` to `editor/index.html`, then update the title, the placeholder text and the SFX list.
- Publish as an Artifact with `capabilities: {db: {}, downloads: true}`. Use two publishes if there are more than 255 files.
- Editor features:
  - preview with audio, a scene timeline and a transcript strip;
  - drag elements and edit any field;
  - add any element type;
  - **Save**: every save is a version, with an optional note;
  - **History**: open, download, CSV edit log, all versions;
  - 2-minute **autosave**;
  - **Download JSON**.
- Before republishing a new storyboard, check `ArtifactData list versions`. If the user has saved edits, build from **their** version (`board/meta` → `versions/{v}/chunks/c*`), not from the builder.

### 7. Render
1. Run `scripts/mix.py` to get the voiceover plus the sound-effect cues as `mix_full.wav`.
2. Capture frames:
   - **Preview:** `deviceScaleFactor 0.5` gives 960×540.
   - **Final:** scale 1 gives 1080p, and scale 2 gives 4K.
   - Use 4 parallel workers on time ranges, at about 4–5 fps per worker at 540p.
3. Encode: `ffmpeg -framerate 15 -i frames/%06d.jpg -i mix_full.wav -vf "fps=30,format=yuv420p" -c:v libx264 -crf 18 -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4`
   - Make the 1080p by downscaling the 4K with lanczos.
4. Render gotchas:
   - The capture server must send `text/html; charset=utf-8`, or characters such as ≈, €, · and … come out garbled.
   - In render mode the stage must have no body margin, or the frame comes out 1904 wide instead of 1920.
   - Before restarting a render, stop the old wait-then-encode job, or it encodes a half-finished frame set.
   - Uploads to the user are capped at about 400 MB, so split a long 4K with `-c copy` into parts.

### 8. Deliver and save
- Send the low-quality preview first. Do the final 4K + 1080p only after the user approves.
- Commit the project to the repo: editor, sources, pipeline and a process log. Never commit MP4s or frames.
- Tell the user the editor link, what changed, and anything still pending.

## Good judgment calls
- **Asset request for profile B.** Ask the pack for:
  - an **expression set per main character**, each a full drawing in the same pose family (the face carries the mood):
    - neutral;
    - **angry** (V-brows, dot eyes, open shouting mouth with teeth and tongue, fist or pointing);
    - **peak rage** (the same, with flat red skin);
    - **shocked** (raised brows, round eyes, "O" mouth, hands on cheeks);
    - **scared** (brows up in the middle, wavy mouth, sweat drops);
    - **smug** (slanted brows, smirk);
    - **sick** (green skin, droopy lids, sweat, thermometer);
    - **dead** (X eyes);
    - pointing, arms out, crossed arms, and each costume stage;
  - **bed drawings per character who falls ill or dies**: sitting up sick in bed, and lying in bed (asleep or dead), plus an empty bed;
  - a **head-and-shoulders bust** per chapter subject for the carousel;
  - the **narrator/historian**, the **plain white figure**, small crowd, clergy and soldier rows;
  - a bed, a tomb and a quote-card parchment.
- The pack is the cast. Never restyle or invent characters. If a figure is missing, use the mascot or a prop.
- Real copy only. Every number on screen is in the script, and labels may simplify but never add a statistic.
- Don't put a real person's words in a generic character's speech bubble. A CEO quote goes in as on-screen text, not from a stand-in.
- Brands and real people: storefronts stay blank and the pack's name cards label them. Real people are illustrated reenactments.
- When the user says "elements take too long" or "not in sync", check alignment, empty openers and long gaps, in that order.
- When the user points at the reference clips, re-read `references/` and match the staging (anchor + sentence row + header) before adding any new effects.

## Files
- **`engine/index.html`: element kinds**
  - figures and images: img (`lab` puts a label above), photo (feathered), archive, card;
  - words and labels: text, sticker, stamp, bubble, think;
  - ink marks: arrow, loop, hl, xmark;
  - numbers and charts: counter (`plain`, `nosep`), bars, icons;
  - structure and sound: chapter, sfx.

  Every kind also takes `in`, `mv` and `out`. Scenes take `tr` (cut/slide/up/wipe), `z` (zoom punches) and `cam` (push).
  - **`in` values:** `pop`, `left`, `right`, `up`, `down`. Profile B adds:
    - `rise`: from below the frame; `rh` sets the travel;
    - `fade`: text fade and slide;
    - `grow`: scale-in.
  - **`img` options:** `ptr` for a pointer label line, and `tint` (`red` or `green`) as a fallback for a missing reaction pose.
  - **`photo` options:** `frame:1` for a framed painting, `oval:1` for a soft oval.
  - **Scenes:** `ch.small:1` for profile B's small header with the corner bust.
  - **`index` scenes:** `tw`, `th`, `gx`, `gy`, `fs` and `zmax` for wide portrait grids.
- **`scripts/`:** library build, transcription, rough and forced alignment, capture, check sheet, mix, SFX synthesis, and `make_mood_variants.py` (angry and sick recolours of a drawing).
- **`examples/`**
  - `buffet_build_board_v3_clip_style.py`: **the current reference**;
  - the older Perseus and Buffet v2 (Vox-heavy) builders;
  - the original vox skill.
- **`references/`**
  - two-frames-per-second contact sheets of the user's five profile A clips;
  - **`references/popes/`**: profile B contact sheets, overviews and 30 fps motion strips;
  - **`references/popes/changes/`**: every-frame strips of the character changes (red and green faces, bed swaps, push-in, prop to costume, make-room moves).
- **`examples/popes_style_helpers.py`:** profile B builders (slots, rise, fade text, grow, count grid, carousel, chapter opening, framed painting inset), plus the character changes: `mood_swap`, `pose_swap`, `bed_swap`, `empty_bed_then_fill`, `push_in`, `reflow` and `prop_to_pose` (+ `tiara_to_head`, `tiara_at_camera`).
- **`scripts/reference_analysis/`:** also holds `ext_popes.sh`, `psheet.py`, `pstats.py` and `ps_clip.py`, the quick pipeline for a folder of short clips (frames → sheets → pacing stats → narration sync), and for frame-by-frame work:
  - `frame_events.py`: every frame of every clip diffed, with change events, frame counts and colour shifts;
  - `fstrip.py`: every frame between two times as a labelled grid;
  - `bbox_track.py`: a character's box per frame, to tell a swap from a scale or slide.
- **`sfx/`:** stamp, ching, crash, ding, pop, swish, whoosh, clang, crack, splash, rewind.
