
# ---------- v8 pacing: collect scenes first, then split any composition longer than ~9 s at a beat near its middle
# (references: composition reset every 5-9 s, carry-over = anchor portrait + header) ----------
_scene = scene
SPECS = []
def scene(cue, head=('', '', ''), anchors=(), rows=(), extra=(), **kw):
    s = T(cue) if isinstance(cue, str) else cue
    SPECS.append((s, head, anchors, rows, extra, kw))
