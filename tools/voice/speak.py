"""Speak a room's lines with Kokoro (Apache 2.0) in the voice cast.json gives its guide, listen back to every one, and keep the best take.
usage: speak.py <models dir> <room> <lines.json> <outdir> [only,these,ids]      needs: kokoro-onnx misaki[en] faster-whisper librosa lameenc
lines.json comes from test/lines.mjs. beats.json has the waits in an ending, and the start of each of its sentences is printed so that what you see can keep time with it. The models dir holds kokoro-v1.0.onnx and voices-v1.0.bin. A line is only said again if its words, its voice or the way of saying it have changed.
Why it's done like this: one sentence on its own comes out flat or clipped, so short sentences are said together in one breath with their neighbours; and a gap between sentences is never longer than a person would leave."""
import sys, os, re, json, hashlib, difflib; import numpy as np, librosa, lameenc
from kokoro_onnx import Kokoro; from misaki import en, espeak; from faster_whisper import WhisperModel
HOW = 1; SR = 24000; HERE = os.path.dirname(os.path.abspath(__file__)); models, room, src, out = sys.argv[1:5]; only = sys.argv[5].split(',') if len(sys.argv) > 5 else None; C = json.load(open(HERE + '/cast.json'))[room]; N = int(os.environ.get('THREADS', 4))
import onnxruntime as ort; o = ort.SessionOptions(); o.intra_op_num_threads = N; o.inter_op_num_threads = 1
K = Kokoro.from_session(ort.InferenceSession(models + '/kokoro-v1.0.onnx', o, providers=['CPUExecutionProvider']), models + '/voices-v1.0.bin'); uk = not C.get('american'); G = en.G2P(trf=False, british=uk, fallback=espeak.EspeakFallback(british=uk)); STYLE = sum(K.get_voice_style(v) * w for v, w in C['mix'].items()).astype(np.float32)
EAR = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=N, download_root=models + '/wh')
SLOW = {'theatre': ['Ready?', 'Three.', 'Two.', 'And one.']}.get(room, [])  # said in a breath of their own, and not hurried
BEATS = json.load(open(HERE + '/beats.json')).get(room, {})  # for an ending: seconds to wait after a sentence, where there's something to look at
SAY = json.load(open(HERE + '/say.json')) if os.path.exists(HERE + '/say.json') else {}  # how to say a name it gets wrong, or a word with two sounds (take a bow, read the card). Whisper can't hear those mistakes: look at the sounds themselves
def phon(t):
    for a, b in SAY.items(): t = re.sub(rf'\b{re.escape(a)}\b', b, t)
    return G(t)[0].strip()
def breaths(t, big=170):
    """Sentences, put together until there's enough for one breath."""
    L = []; S = re.split(r'(?<=[.!?]) +', t.strip()); hot = [s in SLOW for s in S]
    if any(hot): i = hot.index(True); j = i + sum(hot); return breaths(' '.join(S[:i]), big) + [(' '.join(phon(s) for s in S[i:j]), .78)] + breaths(' '.join(S[j:]), big)
    P = [phon(s) for s in S]
    for p in P:
        if L and (len(L[-1]) + len(p) < big or len(L[-1]) < 45): L[-1] += ' ' + p
        else: L.append(p)
    if len(L) > 1 and len(L[-1]) < 45: q = L.pop(); L[-1] += ' ' + q
    return L
def level(x, h=240): n = len(x) // h; return np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1))
def trim(x, longest):
    """Nothing before the first sound or after the last, and no silence inside longer than `longest` seconds."""
    e = level(x); q = e > max(e.max() * .012, 2e-4); w = np.where(q)[0]; a, b = max(0, w[0] - 3), min(len(e), w[-1] + 9); keep = []; i = a
    while i < b:
        j = i
        while j < b and q[j] == q[i]: j += 1
        if not q[i] and (j - i) > longest * 100: m = int(longest * 50); keep += [(i, i + m), (j - m, j)]
        else: keep.append((i, j))
        i = j
    f = 48; parts = [x[p * 240:r * 240].copy() for p, r in keep]
    for k, p in enumerate(parts):
        if len(p) > 2 * f: p[:f] *= np.linspace(0, 1, f) if k == 0 else 1; p[-f:] *= np.linspace(1, 0, f) if k == len(parts) - 1 else 1
    return np.concatenate(parts)
def squeeze(x, longest=.54):
    """Some voices trail off in a breath that isn't quite silence, and then the gap after it comes on top. To anyone listening it's one long pause, so bring it down to what a person would leave."""
    e = level(x); q = np.append(e < e.max() * .022, False); cut = []; i = 0
    while i < len(e):
        j = i
        while q[j] == q[i] and j < len(e): j += 1
        if q[i] and i and j < len(e) and (j - i) > longest * 100: m = (i + j) // 2; h = (j - i - int(longest * 100 * .92)) // 2; cut.append((m - h, m + h))
        i = j
    f = int(SR * .012)
    for a, b in reversed(cut): A, Z = x[:a * 240].copy(), x[b * 240:].copy(); A[-f:] *= np.linspace(1, 0, f); Z[:f] *= np.linspace(0, 1, f); x = np.concatenate([A, Z])
    return x
def take(t, speed, big, gap):
    bits = []
    for p in breaths(t, big):
        p, slow = p if isinstance(p, tuple) else (p, 1); x, _ = K.create(p, voice=STYLE, speed=speed * slow / C['pitch'], lang='en-gb' if uk else 'en-us', is_phonemes=True, trim=False); bits += [trim(x, .48), np.zeros(int(SR * gap * C['pitch']), np.float32)]
    x = squeeze(np.concatenate(bits[:-1])); return x if C['pitch'] == 1 else librosa.resample(x, orig_sr=int(SR * C['pitch']), target_sr=SR, res_type='soxr_hq')
ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(); TENS = 'x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(m):
    n = int(m.group().replace(',', '')); 
    def w(n): return ONES[n] if n < 20 else TENS[n // 10] + (' ' + ONES[n % 10] if n % 10 else '') if n < 100 else ONES[n // 100] + ' hundred' + (' and ' + w(n % 100) if n % 100 else '') if n < 1000 else (w(n // 100) + ' hundred' + (' ' + w(n % 100) if n % 100 else '')) if 1100 <= n < 2000 else w(n // 1000) + ' thousand' + (' ' + w(n % 1000) if n % 1000 else '')
    return w(n)
SAME = {'colour': 'color', 'favourite': 'favorite', 'grey': 'gray', 'mister': 'mr', 'mum': 'mom', 'ok': 'okay', 'theatre': 'theater', 'centre': 'center', 'colours': 'colors', 'neighbours': 'neighbors', 'neighbour': 'neighbor', 'harbour': 'harbor'}
def words(t): return [SAME.get(w, w) for w in re.sub(r"[^a-z' ]", ' ', re.sub(r'\d[\d,]*', num, t.lower().replace('’', "'").replace('o\'clock', 'oclock'))).replace("'", '').split()]
def listen(x, t):
    """(how much of it was heard right, longest gap between words, how sure the listener was)"""
    s, _ = EAR.transcribe(librosa.resample(x, orig_sr=SR, target_sr=16000), language='en', beam_size=2, word_timestamps=False, condition_on_previous_text=False); s = list(s); h = ' '.join(q.text for q in s); a, b = ''.join(words(t)), ''.join(words(h)); return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio(), float(np.mean([q.avg_logprob for q in s])) if s else -9, h.strip()
def sentences(t): return re.split(r'(?<=[.!?]) +', t.strip())
def starts(x, t):
    """When each sentence starts and ends, by listening for its words."""
    s, _ = EAR.transcribe(librosa.resample(x, orig_sr=SR, target_sr=16000), language='en', beam_size=2, word_timestamps=True, condition_on_previous_text=False); H = [(w, q.start, q.end) for z in s for q in z.words for w in words(q.word)]; R = [(w, i) for i, q in enumerate(sentences(t)) for w in words(q)]; at = {}
    for m in difflib.SequenceMatcher(None, [r[0] for r in R], [h[0] for h in H], autojunk=False).get_matching_blocks():
        for k in range(m.size): i = R[m.a + k][1]; _, a, b = H[m.b + k]; o = at.get(i, (a, b)); at[i] = (min(o[0], a), max(o[1], b))
    return at
def quiet(x):
    e = level(x); q = e <= max(e.max() * .012, 2e-4); out = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        if q[i] and j - i >= 8: out.append((i * .01, j * .01))
        i = j
    return out
def wait(x, t, B):
    """Holds on for a moment after some of the sentences. The words were said together, so they still sound like one person talking; only the silence grows."""
    S = sentences(t); at = starts(x, t); Q = quiet(x); cuts = []; used = []
    for s, n in B.items():
        assert s in S, s; i = S.index(s); a = at.get(i, (0, None))[1]; b = at.get(i + 1, (None, 0))[0]
        if a is None or b is None: print('   no place found for the wait after', s); continue
        m = (a + b) / 2; g = min((q for q in Q if at[i][0] + .12 < sum(q) / 2 < at[i + 1][1] - .05 and abs(sum(q) / 2 - m) < .7 and q not in used), key=lambda q: abs(sum(q) / 2 - m) - (q[1] - q[0]), default=None)
        if g is None:  # said in one go: part them at the quietest moment between the two
            e = level(x); lo, hi = max(0, int(a * 100) - 22), min(len(e), int(b * 100) + 23); q = lo + int(np.argmin(np.convolve(e[lo:hi], np.ones(3) / 3, 'same'))); g = (q * .01, q * .01 + .01); print('   parted after', s, round(g[0], 2))
        used.append(g); cuts.append((sum(g) / 2, max(0, n - (g[1] - g[0]))))
    f = int(SR * .015)
    for c, n in sorted(cuts, reverse=True): k = int(c * SR); A, Z = x[:k].copy(), x[k:].copy(); A[-f:] *= np.linspace(1, 0, f); Z[:f] *= np.linspace(0, 1, f); x = np.concatenate([A, np.zeros(int(n * SR), np.float32), Z])
    return x
def mp3(x, f): x = np.concatenate([np.zeros(int(SR * .05)), x * .80 / np.abs(x).max(), np.zeros(int(SR * .15))]); e = lameenc.Encoder(); e.set_bit_rate(64); e.set_in_sample_rate(SR); e.set_channels(1); e.set_quality(2); d = e.encode((x * 32767).astype(np.int16).tobytes()) + e.flush(); open(f, 'wb').write(d); return len(x) / SR
if __name__ == '__main__':
    os.makedirs(out, exist_ok=True); idx = out + '/index.json'; old = json.load(open(idx)) if os.path.exists(idx) else {}; new = {}; L = json.load(open(src)); sign = json.dumps([HOW, C['mix'], C['pitch'], C['speed']]); low = []
    for k, t in L.items():
        said = ' '.join(f'{a}={b}' for a, b in SAY.items() if re.search(rf'\b{re.escape(a)}\b', t)); h = hashlib.sha1((t + sign + said + (json.dumps(BEATS) if k == 'ending' and BEATS else '')).encode()).hexdigest()[:10]; f = f'{out}/{k}.mp3'
        if (only and k not in only) or (old.get(k) == h and os.path.exists(f)): new[k] = old.get(k, ''); continue
        best = None
        for sp, big in ((1, 170), (.97, 230), (1.02, 120), (.94, 170)):
            x = take(t, C['speed'] * sp, big, .36); r, c, heard = listen(x, t)
            if best is None or r + c * .25 > best[0]: best = (r + c * .25, x, r, c, heard)
            if r > .985: break
        _, x, r, c, heard = best; pace = len(t.split()) / (len(x) / SR) * 60
        if pace > 218 and k != 'ending':  # short words, said at a gallop
            y = take(t, C['speed'] * max(.86, 212 / pace), 170, .40); q = listen(y, t)
            if q[0] >= r - .01: x, r, c, heard = y, *q
        if k == 'ending':
            if BEATS: x = wait(x, t, BEATS)
            at = starts(x, t); print('\n'.join(f'      {at[i][0] + .05:5.1f}  {s}' if i in at else f'        ?    {s}' for i, s in enumerate(sentences(t))))
        n = mp3(x, f); new[k] = h; json.dump({**old, **new}, open(idx, 'w')); print(f'{room} {k} {n:.1f}s heard {r * 100:.0f}% sure {c:.2f}' + ('' if r > .97 else f'\n   LOW  said: {t}\n        heard: {heard}'), flush=True)
    if not only:
        for f in os.listdir(out):
            if f.endswith('.mp3') and f[:-4] not in L: os.remove(f'{out}/{f}'); print('took out', f)
        json.dump(new, open(idx, 'w'))
