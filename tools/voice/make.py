"""Speak lines with Piper and save small mp3s. usage: make.py <voice.onnx> <lines.json> <outdir> [pitch, 1.2 is higher] [pace, 1.06 is normal]
lines.json is {"id": "text"}; existing files are kept unless the text changed."""
import sys, json, os, hashlib, wave, io
import numpy as np, lameenc
from piper import PiperVoice
from piper.config import SynthesisConfig
voice, src, out = sys.argv[1:4]; pitch, pace = [float(v) for v in (sys.argv[4:6] + ['1', '1.06'][len(sys.argv[4:6]):])]; os.makedirs(out, exist_ok=True); idx = os.path.join(out, 'index.json')
old = json.load(open(idx)) if os.path.exists(idx) else {}; new = {}; v = None
for k, t in json.load(open(src)).items():
    h = hashlib.sha1(t.encode()).hexdigest()[:10]; new[k] = h; f = os.path.join(out, k + '.mp3')
    if old.get(k) == h and os.path.exists(f): continue
    v = v or PiperVoice.load(voice); b = io.BytesIO(); w = wave.open(b, 'wb'); v.synthesize_wav(t, w, syn_config=SynthesisConfig(length_scale=pace * pitch, noise_scale=.6, noise_w_scale=.75)); w.close(); b.seek(0)
    r = wave.open(b); sr = r.getframerate(); a = np.frombuffer(r.readframes(r.getnframes()), np.int16).astype(np.float32); a = a if pitch == 1 else np.interp(np.arange(0, len(a) - 1, pitch), np.arange(len(a)), a).astype(np.float32); a *= 26000 / max(1, np.abs(a).max()); a = np.concatenate([np.zeros(int(sr * .05)), a, np.zeros(int(sr * .15))])
    e = lameenc.Encoder(); e.set_bit_rate(64); e.set_in_sample_rate(sr); e.set_channels(1); e.set_quality(2); d = e.encode(a.astype(np.int16).tobytes()) + e.flush(); open(f, 'wb').write(d); print(k, round(len(a) / sr, 1), 's', len(d) // 1024, 'KB')
for f in os.listdir(out):  # nothing left over from another list
    if f.endswith('.mp3') and f[:-4] not in new: os.remove(os.path.join(out, f)); print('took out', f)
json.dump(new, open(idx, 'w'))
