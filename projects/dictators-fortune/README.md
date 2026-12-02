# Where Every Dictator's Fortune Went

The video was built without character drawings. Each chapter uses the dictator's archive portrait as a feathered grayscale anchor at the left, plus a generated icon and flag set (`pipeline/icons.py`).

## Build steps
1. Build `data/script_words.json`. Recognise the voiceover per minute with PocketSphinx (`pspar.py`), then match the recognised words to the script (`align.py`). The chapter headings are spoken.
2. Write the storyboard with `pipeline/build_dict.py`, which is `head.py`, `wrap.py`, `scenes.py`, `beats.py`, `mid.py`, `fin.py` and `tail.py` joined together:
   - **`scenes.py`:** hand-written scenes, about 3–5 per chapter.
   - **`beats.py`:** the beat pass. Icons, amounts and years land on the words that name them, at least 1.3 s apart.
   - **`mid.py`:** the pacing split. A composition longer than 10 s splits at a beat near its middle; the portrait and header carry over.
   - **`tail.py`:** the framing layer:
     - the 20-portrait roster grid, which zooms to the tile for each chapter;
     - the bold chapter title, with the flag in the corner;
     - the date cards;
     - red circles on stills.
3. Render with the same engine and capture scripts as the buffet video (`editor/index.html`).

Photo credits are in `archive/CREDITS.md`.
