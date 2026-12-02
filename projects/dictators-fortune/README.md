# Where Every Dictator's Fortune Went

**v2 (current)** uses the user's hand-drawn pack, `Dictators_Fortunes_Hand_Drawn_Assets.zip`. Its index, scene guide and preview are in `hand_drawn_pack/`.
- **Anchor:** each chapter's anchor at the left is the dictator's drawn character, cropped waist-up by the frame.
- **Portrait photo:** the archive portrait joins the cluster in the chapter's first scene.
- **Props:** generic icons were swapped for the matching drawn props, chapter by chapter (152 swaps). About 30 generic icons remain, mostly flags, people, soldiers, question marks and non-Swiss banks.
- **Second characters:** these stand at the right when they are named: Imelda Marcos, Giscard, Elena Ceaușescu, the investigator, Fujimori, Qusay Hussein, Leila Trabelsi, Ahmed Ezz and Marcos Jr.

v1 had no drawings. It used archive portraits as anchors and a generated icon set (`pipeline/icons.py`).

## Build steps
1. Build `data/script_words.json`:
   - recognise the voiceover per minute with PocketSphinx (`pspar.py`);
   - match the recognised words to the script (`align.py`);
   - the chapter headings are spoken, so they match too.
2. Import the hand-drawn pack with `pipeline/hand_import.py`. It does the following:
   - crops each PNG to its content;
   - upscales characters 4× and props 3× (lanczos plus a light unsharp mask), so they hold up at 4K;
   - writes `editor/assets/H-<id>.webp` and the library entries.
3. Write the storyboard with `pipeline/build_dict.py`. It is these files joined together, in this order:
   1. **`head.py`:** the layout engine.
   2. **`wrap.py`:** collects the scene specs.
   3. **`hand.py`:** turns the photo anchors into drawn characters (`PA()`).
   4. **`scenes.py`:** the hand-written scenes, about 3–5 per chapter.
   5. **`beats.py`:** the beat pass. Icons, amounts and years land on the words that name them, at least 1.3 s apart. It skips an amount that is already on screen.
   6. **`sub.py`:** the v2 substitution:
      - swaps icons for drawn props, matching on the exact label first, then the chapter, then a global map;
      - adds the chapter portraits;
      - adds the second characters.
   7. **`mid.py`:** the pacing split. A composition longer than 10 s splits at a beat near its middle. A second character appears only in the part where it is named.
   8. **`fin.py`**
   9. **`tail.py`:** the framing layer:
      - the 20-portrait roster grid, which zooms to the tile for each chapter;
      - the bold chapter title, with the flag in the corner;
      - the date cards;
      - red circles on stills.
4. Render with the same engine and capture scripts as the buffet video (`editor/index.html`).

The pack's backgrounds, chapter-title PNGs, number cards and route diagrams aren't used:
- the reference style is a plain pale-blue stage with hand-lettered labels;
- the engine already draws the titles and amounts.

The `S00` "how much comes back" chart is used.

Photo credits are in `archive/CREDITS.md`.
