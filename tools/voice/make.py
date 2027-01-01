"""Speak lines with Piper and save small mp3s. usage: make.py <voice.onnx> <lines.json> <outdir> [pitch, 1.2 is higher] [pace, 1.06 is normal] [pauses.json]
pauses.json is {"id": {"a sentence, just as it's written.": seconds to wait after it}}, for the endings, where he has to stop and look at something. when.py prints when each sentence starts.
lines.json is {"id": "text"}; existing files are kept unless the text changed."""
import sys, json, os, hashlib, wave, io, re
import numpy as np, lameenc
from piper import PiperVoice
from piper.config import SynthesisConfig
voice, src, out = sys.argv[1:4]; pitch, pace = [float(v) for v in (sys.argv[4:6] + ['1', '1.06'][len(sys.argv[4:6]):])]; PAUSE = json.load(open(sys.argv[6])) if len(sys.argv) > 6 else {}; os.makedirs(out, exist_ok=True); idx = os.path.join(out, 'index.json')
def say(v, t, rest):
    """One line, with the waits in it. Gives back the sound before it's raised or lowered."""
    out, bits = [], [t]
    for s in rest: bits = [q.strip() for b in bits for q in (lambda i: (b[:i + len(s)], b[i + len(s):]) if i >= 0 else (b,))(b.find(s)) if q.strip()]; assert any(b.endswith(s) for b in bits), s
    for b in bits:
        f = io.BytesIO(); w = wave.open(f, 'wb'); v.synthesize_wav(b, w, syn_config=SynthesisConfig(length_scale=pace * pitch, noise_scale=.6, noise_w_scale=.75)); w.close(); f.seek(0); r = wave.open(f); sr = r.getframerate(); out.append(np.frombuffer(r.readframes(r.getnframes()), np.int16).astype(np.float32)); out.append(np.zeros(int(sr * pitch * next((n for s, n in rest.items() if b.endswith(s)), 0)), np.float32))
    return np.concatenate(out), sr
old = json.load(open(idx)) if os.path.exists(idx) else {}; new = {}; v = None
for k, t in json.load(open(src)).items():
    h = hashlib.sha1(t.encode()).hexdigest()[:10]; new[k] = h; f = os.path.join(out, k + '.mp3')
    if old.get(k) == h and os.path.exists(f): continue
    v = v or PiperVoice.load(voice); a, sr = say(v, t, PAUSE.get(k, {})); a = a if pitch == 1 else np.interp(np.arange(0, len(a) - 1, pitch), np.arange(len(a)), a).astype(np.float32); a *= 26000 / max(1, np.abs(a).max()); a = np.concatenate([np.zeros(int(sr * .05)), a, np.zeros(int(sr * .15))])
    e = lameenc.Encoder(); e.set_bit_rate(64); e.set_in_sample_rate(sr); e.set_channels(1); e.set_quality(2); d = e.encode(a.astype(np.int16).tobytes()) + e.flush(); open(f, 'wb').write(d); print(k, round(len(a) / sr, 1), 's', len(d) // 1024, 'KB')
for f in os.listdir(out):  # nothing left over from another list
    if f.endswith('.mp3') and f[:-4] not in new: os.remove(os.path.join(out, f)); print('took out', f)
json.dump(new, open(idx, 'w'))
