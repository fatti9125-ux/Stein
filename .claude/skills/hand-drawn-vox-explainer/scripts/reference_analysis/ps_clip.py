import sys, json, subprocess
from pocketsphinx import Decoder
f, out = sys.argv[1], sys.argv[2]
raw = subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
d = Decoder(samprate=16000); d.start_utt(); d.process_raw(raw, full_utt=True); d.end_utt()
w = [(s.word, round(s.start_frame/100,2)) for s in d.seg() if s.word not in ('<s>','</s>','<sil>','[NOISE]')]
json.dump(w, open(out,'w'))
