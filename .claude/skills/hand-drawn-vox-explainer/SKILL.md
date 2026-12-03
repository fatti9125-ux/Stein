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
1. **Bust carousel:** big head-and-shoulders busts with the name underneath. The old one slides out left and the new one slides in from the right over 0.3 s, then holds about 1.5 s (`carousel_items`).
2. Cut to a **framed archival painting** of the subject on the left (`photo` with `frame:1`).
3. The small cartoon character **rises from the bottom edge** beside it.
4. Cut to the big anchor while the painting **shrinks into a top-right inset** and stays there (`chapter_open`).

**Anchor**
- Big and waist-up at the left, about 85–100 % of frame height, staying through the chapter.
- Their mood changes by **pose swaps** in the same spot: angry (red face), sick (green, thermometer), shocked, pointing, arms out, crossed arms, costume changes.
- Ask the pack for these poses. If angry or sick is missing, make it with `scripts/make_mood_variants.py` (below). `tint:'red'`/`'green'` is the last resort.

**Character changes (frame by frame, all 141 clips; strips in `references/popes/changes/`)**

Every change to a character is a **swap to a separately drawn picture on one frame**. Nothing fades, wipes, morphs or "drops" colour onto the face. Each strip below is every frame at 30 fps.

1. **Face goes red (angry).**
   - What happens: a one-frame swap to an angry drawing (`strip_014_6.jpg` f193→f194, `strip_018_0.jpg`).
   - The skin (face, neck, ears, bare hands) is a **flat coral red `#F65A5A`**. Line art, hair, clothes and eyes stay as drawn.
   - The angry pose usually differs too: brows angled, mouth open shouting, often a pointing arm. It can sit a little off the old spot.
   - The face stays red for the whole beat, then swaps back on one frame.
   - Engine: `mood_swap(a, t0, t_angry, t_back, 'angry')`.
2. **Face goes green (sick).**
   - What happens: a one-frame swap of **every sick character at once** (`strip_006_697.jpg` f208→f209: the pope and Cesare together). It lands on the word ("sick", "fever"), with the header already reading "A few days later".
   - Skin is a **flat pale sage `#B4DCB4`** (up to `#CCDCA4`). Sweat drops, a thermometer in the mouth and droopy eyes are part of the drawing. A big thermometer prop cuts in on the same frame.
   - **Recovery** is another one-frame swap back to the normal drawing (Cesare at f237→f238), on "survived".
   - Engine: `mood_swap(..., mood='sick')`.
3. **Push-in on the anchor** (`strip_006_zoom.jpg`).
   - What happens: after a cut to a closer drawing, the anchor **scales up by about 1.0 → 1.29 over 0.27 s**, eased in and out.
   - It moves on twos (15 fps steps). The measured heights were 472 → 492 → 540 → 588 → 609 px.
   - Engine: `push_in(item, t, 1.28)`. Use it at most once a chapter, on the worst moment.
4. **Bed poses** (sitting up sick ↔ lying down, asleep or dead): `strip_057_35.jpg`, `strip_045_45.jpg`, `strip_072_4.jpg`.
   - The two bed pictures are **different drawings**, often a different bed and angle. The sitting one is 3/4 view with a yellow blanket and a cane; the lying one is a side view or a red bed.
   - The swap: the old bed cuts out, the stage stays **empty for 1–3 frames (0.03–0.1 s)** while the portrait inset stays, then the new bed cuts in. The new bed usually sits a little lower or left and is a little bigger.
   - The header date line changes on the same cut ("Early 1513" → "February 21 1513").
   - Engine: `bed_swap(old_item, new_asset, t, gap=0.07)`. The reverse (lying → sitting up) is the same move.
5. **Empty bed, then filled** (`strip_132_108.jpg`).
   - The empty bed is placed first, on "in bed". On the key word it is replaced, on one frame, by the drawing of the character lying in it, with stroke or dizzy lines drawn in. The text ("a stroke?") cuts in on the same frame.
   - Engine: `empty_bed_then_fill`.
6. **Same body, new state** (`strip_099_112.jpg`). Robed corpses become stripped corpses on one frame, in exactly the same place.
7. **Prop to costume** (`strip_026_87.jpg`).
   - The tiara appears small at the pointing hand, then grows and flies toward the head over 10 frames (0.33 s).
   - On the frame it arrives, the prop vanishes and the anchor swaps to the next pose already wearing it (arms out, smiling).
   - Engine: `prop_to_pose`.
8. **Make room** (`strip_045_2.jpg`, `strip_099_127.jpg`). Items already on screen slide and shrink to new spots over 0.2–0.27 s, on twos, rather than cutting.
   - Engine: `reflow(items, t, {i: (dx, dy, scale)})` adds to `mv`.
9. **Second character with a door** (`strip_132_12.jpg`). The figure and its doorway rise together from the bottom edge, with overshoot, over about 5 frames (`in:'rise'`).

**Making mood drawings when the pack has none.** Run this for each anchor that needs a mood:

```bash
python3 scripts/make_mood_variants.py editor/assets/<id>.webp editor/assets --lib=editor/library.json
```

- It writes `<id>@angry.webp` and `<id>@sick.webp` and registers them in the library.
- It samples the drawing's own skin colour in the head area and recolours only the pixels close to it, keeping light shading. Clothes, wood and gold of a similar hue stay as drawn.
- Look at every result:
  - lower `--tol` if hair or clothes turned colour (warm grey hair can);
  - raise `--tol` if the face is patchy.
- Then use `anchor(a, t, mood='angry')` or `mood_swap(...)`. Test sheet: `references/popes/changes/mood_variants_test.jpg`.
- Pose drawings (shouting, sweating, thermometer) from the user are still better than a recolour. Ask for them in the asset request.

**Exits are hard cuts.** In profile B, set `cutOut:1` on everything that leaves; the engine otherwise fades and shrinks over 0.22 s, which the clips never do. The helpers set it.

**Supporting characters**
- 0–2 at a time, at 50–70 % of the anchor's height. They **rise from the bottom edge** (`in:'rise'`) or slide in from the right, facing the anchor.
- **Recurring cast:**
  - a **narrator/historian** with glasses and a book, for "according to…", with a **quote card** (parchment, handwritten);
  - a **plain white figure** for "some say" and competing accounts;
  - clergy rows, soldiers and crowds.
- Name them with **pointer labels**: `lab` plus `ptr:60` draws a short name with a thin line down to the figure.

**Content**
- **1–4 items, spaced apart** in the free right two-thirds, not touching (`Slots`), at 15–25 % of frame height.
- **Item types:**
  - flat icons;
  - framed paintings;
  - oval soft photos for buildings and places;
  - framed maps with the region in red;
  - flags.
- A thrown or handed prop **flies and grows** into place (`in:'grow'`), like the tiara landing in the hands, and is then swapped for the costume pose.

**Words**
- Words and numbers stand alone in bold comic lettering, 50–64 px, and fade and slide in (`in:'fade'`): "5 months", "aged 45", "3 POPES", "10,000s".
- **Emphasis words are crimson** (`#B5123E`): "DEBT", "GUILTY", "massacred", "CHILDREN".
- Group names are small caps labels ("PEASANTS · KNIGHTS").

**Counts**
- Repeat the icon one by one across the spoken phrase (`count_grid`: 26 hats about 0.13 s apart, 4 donkeys in a 2×2 grid, rows of skulls), with the number beside them.

**Accents**
- A red brush X for false or cancelled things.
- A curved red arrow for transfers.
- Pixelation for censored images.
- Dizzy stars and sweat drops on reactions.

**Recurring beats**
- **Death:**
  1. Sick in bed: the sitting-up drawing, green face.
  2. `bed_swap` to the lying drawing, with the date in the header.
  3. "aged NN" fades in.
  4. Competing accounts: white figure plus poison bottle.
  5. A tomb.
- **Mid-video:** like and subscribe icons while the anchor gives a thumbs-up.
- **Ending:** the carousel to the next subject.

**Motion (measured at 30 fps)**

| Motion | Engine | Timing |
|---|---|---|
| Rise from the bottom edge | `in:'rise'` | 0.2 s, small overshoot |
| Slide in from the right | `in:'right'` | 0.3 s, eased out |
| Text fade and slide | `in:'fade'` | 0.1 s, 40 px |
| Prop flies and grows | `in:'grow'` | 0.27 s |
| Shrink a map or painting into a corner inset | `mv:'t,dx,dy,0.5'` | 0.27 s; keep it there |
| Make room: items slide and shrink aside | `reflow` → `mv` | 0.2–0.27 s, on twos |
| Push-in on the anchor | `push_in` → `mv` (scale 1.28) | 0.27 s, eased in and out, on twos |
| Prop flies from hand to head, then costume swap | `prop_to_pose` | 0.33 s, then one frame |
| Mood swap (red or green face) | `mood_swap` | one frame, in and back |
| Bed pose change | `bed_swap` | out, 1–3 blank frames, in |
| Icons, pose swaps and exits | `cutOut:1` | one frame, hard cut |

All motion in the clips steps **on twos (15 fps)**, so the 15 fps render matches.

**Pacing**
- **About 1 event per second.** The median gap is 0.97 s (p25–p75: 0.63–1.51 s).
- Every pictured noun or number lands 0.1–0.2 s before its word.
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
  - a **pose set per main character**: neutral, angry (red face, shouting), shocked, sick (green face, sweat, thermometer), pointing, arms out, and each costume stage;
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
- **`examples/popes_style_helpers.py`:** profile B builders (slots, rise, fade text, grow, count grid, carousel, chapter opening, framed painting inset), plus the character changes: `mood_swap`, `pose_swap`, `bed_swap`, `empty_bed_then_fill`, `push_in`, `reflow` and `prop_to_pose`.
- **`scripts/reference_analysis/`:** also holds `ext_popes.sh`, `psheet.py`, `pstats.py` and `ps_clip.py`, the quick pipeline for a folder of short clips (frames → sheets → pacing stats → narration sync), and for frame-by-frame work:
  - `frame_events.py`: every frame of every clip diffed, with change events, frame counts and colour shifts;
  - `fstrip.py`: every frame between two times as a labelled grid;
  - `bbox_track.py`: a character's box per frame, to tell a swap from a scale or slide.
- **`sfx/`:** stamp, ching, crash, ding, pop, swish, whoosh, clang, crack, splash, rewind.
