"""When each sentence of an ending starts, so that what you see can keep time with it. usage: when.py <voice.onnx> <lines.json> <pitch> <pace> [pauses.json]"""
import sys, json, io, wave, re
from piper import PiperVoice
from piper.config import SynthesisConfig
voice, lines, pitch, pace = sys.argv[1], json.load(open(sys.argv[2])), float(sys.argv[3]), float(sys.argv[4]); rest = json.load(open(sys.argv[5])).get('ending', {}) if len(sys.argv) > 5 else {}; v = PiperVoice.load(voice); n = .05
for s in re.split(r'(?<=[.!?]) ', lines['ending']):
    b = io.BytesIO(); w = wave.open(b, 'wb'); v.synthesize_wav(s, w, syn_config=SynthesisConfig(length_scale=pace * pitch, noise_scale=.6, noise_w_scale=.75)); w.close(); b.seek(0); r = wave.open(b); print(f'{n:6.1f}  {s}'); n += r.getnframes() / r.getframerate() / pitch + next((t for q, t in rest.items() if s.endswith(q)), 0)
print('end', round(n, 1))
