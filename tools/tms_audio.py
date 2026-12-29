"""Voiceover (Kokoro, am_michael) + synthesized music bed for ./video-tms.
Needs: pip install kokoro-onnx soundfile numpy.   python3 tools/tms_audio.py voice [scene] | words | music <seconds>
Writes assets/voice/sNN-K.wav (scene NN, sentence K) and tools/tms_timing.json (sentence lengths)."""
import json, os, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
A = os.path.join(HERE, "..", "video-tms", "assets")
VO = [
    ["Every day, a warehouse has to pick, dispatch and deliver a large number of orders.", "The TMS connects it all in one single flow."],
    ["Orders are created in the warehouse system, the WMS, and sent to the TMS automatically.", "No retyping needed."],
    ["Each delivery order starts as New, with the customer, address and delivery date.", "Delivery staff can preview them right on their phones."],
    ["The WMS checks stock for each group, then reserves it.", "If stock is short, the short order waits for another group.", "The rest of the group goes ahead."],
    ["The warehouse picks goods group by group.", "Once picking is done, the status updates in the TMS right away."],
    ["Goods are counted and confirmed as ready.", "Dispatchers know exactly which orders can go out."],
    ["Motorbike orders skip trip planning. Delivery staff accept them once they are ready to ship.",
     "For truck orders, the TMS groups nearby stops into trips, using latitude and longitude.",
     "It checks available trucks, capacity, delivery windows and truck bans, then recommends the lowest-cost plan.",
     "Accept the plan automatically, or adjust it by hand.",
     "One driver can carry several trips, and one click sends them all."],
    ["Drivers accept trips right in the app, and know exactly how many orders and how much cargo they will carry."],
    ["Delivery staff check and confirm the goods at the warehouse.", "They hand the truck goods over to the driver.", "The warehouse system records the shipment at the same moment."],
    ["Trucks can go to a drop-off point, where the driver hands the goods back to delivery staff.", "Both sides confirm in the app.", "Or the truck goes straight to the customer, and the driver makes the delivery."],
    ["On arrival, delivery staff check in, hand over the goods, take photos as proof of delivery and confirm the cash collected.", "The order is complete."],
    ["Partial delivery, a return or a new delivery date: every case is recorded on the spot, with a reason."],
    ["Delivery results are sent back to the warehouse system.", "Returned goods go back into stock, so inventory matches reality.", "Cash on delivery is handed in at the warehouse, and reconciled with accounting."],
    ["From the warehouse to the customer's hands, every step is clear in one system.", "TMS: connecting warehouse, dispatch and delivery."],
    # entry 15 plays third, between entries 2 and 3 (see SCENES in build_tms.py)
    ["The WMS groups the orders by delivery staff.", "The TMS creates the delivery orders, and inherits each group as a master delivery order, or MDO."],
]


def trim(x, sr):
    on = np.where(np.abs(x) > 0.008)[0]
    return x[max(0, on[0] - int(.03 * sr)):on[-1] + int(.08 * sr)]


def voice(only=None):
    from kokoro_onnx import Kokoro
    root = os.path.expanduser("~/.cache/hyperframes/tts")
    find = lambda ext: next(os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs if f.endswith(ext))
    k = Kokoro(find(".onnx"), find(".bin"))
    tj = os.path.join(HERE, "tms_timing.json")
    old = json.load(open(tj)) if only else []
    timing = []
    for i, sents in enumerate(VO):
        if only and i + 1 not in only:
            timing.append(old[i]); continue
        marks = []
        for s in sents:
            x, sr = k.create(s, voice="am_michael", speed=1.0, lang="en-us")
            x = trim(x, sr)
            sf.write(os.path.join(A, "voice", f"s{i+1:02d}-{len(marks)+1}.wav"), x, sr, subtype="PCM_16")
            marks.append(round(len(x) / sr, 3))
        timing.append(marks); print(i + 1, marks, flush=True)
    json.dump(timing, open(tj, "w"))


def words():
    """Word times heard in each recorded sentence (needs faster-whisper) -> tools/tms_words.json, used by the subtitles."""
    from faster_whisper import WhisperModel
    m = WhisperModel("small.en", device="cpu", compute_type="int8")
    out = {}
    for i, sents in enumerate(VO):
        for k in range(len(sents)):
            key = f"s{i+1:02d}-{k+1}"
            x, sr = sf.read(os.path.join(A, "voice", key + ".wav"), dtype="float32")
            x = np.interp(np.arange(0, len(x) / sr, 1 / 16000), np.arange(len(x)) / sr, x).astype("float32")
            segs, _ = m.transcribe(x, word_timestamps=True, beam_size=3)
            out[key] = [[w.word.strip(), round(w.start, 2), round(w.end, 2)] for g in segs for w in g.words]
            print(key, " ".join(w[0] for w in out[key]), flush=True)
    json.dump(out, open(os.path.join(HERE, "tms_words.json"), "w"))


def music(total):
    sr, bpm = 44100, 92
    b = 60 / bpm; n = int(total * sr); L, R = np.zeros(n), np.zeros(n)

    def add(t, f, d, amp, kind, pan=0.0):
        i = int(t * sr)
        if i >= n: return
        m = min(int(d * sr), n - i); x = np.arange(m) / sr; w = 2 * np.pi * f * x
        if kind == "pad":
            env = np.minimum(x / .7, 1) * np.minimum((d - x) / .9, 1).clip(0)
            y = (np.sin(w) + .35 * np.sin(2 * w + .4) + .5 * np.sin(w * 1.004)) * env
        elif kind == "mar":
            y = np.sin(w) * np.exp(-x * 5.5) + .28 * np.sin(3.98 * w) * np.exp(-x * 20)
        else:
            y = (np.sin(w) + .3 * np.sin(2 * w)) * np.exp(-x * 2.2) * np.minimum(x / .01, 1)
        L[i:i+m] += amp * (1 - pan) * y; R[i:i+m] += amp * (1 + pan) * y
    hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    prog = [(48, [60, 64, 67, 71]), (45, [57, 60, 64, 67]), (41, [57, 60, 65, 69]), (43, [59, 62, 67, 69])]
    pat = [0, 2, 1, 3, 2, 1, 3, 2]
    bar = 4 * b
    for k in range(int(total / bar) + 1):
        root, ch = prog[k % 4]
        t = k * bar
        for j, m in enumerate(ch): add(t, hz(m), bar + .8, .045, "pad", (-1) ** j * .3)
        add(t, hz(root), 1.6, .16, "bass"); add(t + 2.5 * b, hz(root), 1.0, .10, "bass")
        if k >= 1:
            for s in range(8):
                if (k * 5 + s * 3) % 7 == 0: continue
                add(t + s * b / 2, hz(ch[pat[s]] + 12), .8, .085 if s % 4 == 0 else .06, "mar", .35 if s % 2 else -.35)
    y = np.stack([L, R], 1); f = int(3 * sr)
    y[:int(.8*sr)] *= np.linspace(0, 1, int(.8*sr))[:, None]; y[-f:] *= np.linspace(1, 0, f)[:, None] ** 1.5
    y *= .5 / np.abs(y).max()
    sf.write(os.path.join(A, "music", "bed.wav"), y, sr, subtype="PCM_16")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "voice": voice([int(a) for a in sys.argv[2:]] or None)
    elif cmd == "words": words()
    else: music(float(sys.argv[2]))
