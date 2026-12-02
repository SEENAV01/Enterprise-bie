"""The sound of a BIE film besides its voice (Navin's card of 2 December 2026, "Awaazein + halka music"): what the learner
hears when water flows, a turbine turns, molecules meet, a wrong idea shatters, a hall murmurs or claps, and a soft
music bed whose mood the shot sets. Every sound is made here by code (numpy), so no library and no licence is needed; the
voice clips are laid at the times the film played them and the music steps back under the voice.

``track(lines, events, moods, seconds)`` returns one mono float array at RATE: ``lines`` are [{start, audio (path to a
clip), dur}], ``events`` the player's events in film seconds ({kind, t, ms?, what?, soft?}), ``moods`` [(start, end,
mood)] for the music. ``write_wav`` saves it as 16-bit PCM.
"""
from __future__ import annotations

import math
import wave
from pathlib import Path

import numpy as np

RATE = 44100
MUSIC_DB = -27.0         # the music bed under the voice (dBFS of its loudest chord)
DUCK_DB = -7.0           # the music steps back this much while the voice speaks
SFX_DB = -15.0           # sounds besides the voice
SOUND_KINDS = ("water", "applause", "murmur", "match", "glass", "whoosh", "pop", "tick", "chime", "hum", "page", "pump",
               "roll")
# the player's own events that have a sound (a meeting of molecules pops, a shattering sketch tinkles, big words whoosh)
EVENT_SOUND = {"pop": "pop", "glass": "glass", "whoosh": "whoosh", "chime": "chime", "hum": "hum", "water": "water",
               "page": "page", "roll": "roll"}
CHORDS = {   # each mood's chords, as semitones above A2 (110 Hz); one chord every CHORD_S seconds
    "calm": [[3, 7, 10, 14], [0, 3, 7, 10], [-4, 0, 3, 7], [-2, 2, 5, 9]],
    "mystery": [[0, 3, 7, 14], [-4, 0, 3, 10], [-7, -4, 0, 5], [-5, -1, 2, 7]],
    "warm": [[-4, 0, 3, 8], [-9, -5, 0, 3], [-7, -4, 0, 5], [-11, -7, -4, 1]],
    "bright": [[3, 7, 10, 15], [-2, 2, 5, 10], [0, 3, 7, 12], [-4, 0, 3, 8]],
    "tense": [[0, 1, 7, 12], [0, 1, 6, 12], [-1, 0, 7, 11], [0, 1, 7, 13]],
}
CHORD_S = 4.0


def _db(db: float) -> float:
    return 10 ** (db / 20)


def _t(seconds: float) -> np.ndarray:
    return np.arange(max(1, int(seconds * RATE))) / RATE


def _env(n: int, attack: float, release: float) -> np.ndarray:
    """A soft rise and fall over n samples (attack and release in seconds)."""
    e = np.ones(n)
    a, r = min(n, int(attack * RATE)), min(n, int(release * RATE))
    if a:
        e[:a] = np.linspace(0, 1, a) ** 1.5
    if r:
        e[n - r:] *= np.linspace(1, 0, r) ** 1.5
    return e


def _noise(seconds: float, rng) -> np.ndarray:
    return rng.standard_normal(max(1, int(seconds * RATE)))


def _lowpass(x: np.ndarray, hz: float) -> np.ndarray:
    """A one-pole low-pass filter."""
    a = math.exp(-2 * math.pi * hz / RATE)
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):            # the clips are short; a plain loop keeps numpy-only code
        acc = (1 - a) * v + a * acc
        y[i] = acc
    return y


def _band(x: np.ndarray, lo: float, hi: float) -> np.ndarray:
    """Noise between lo and hi Hz, by FFT."""
    spec = np.fft.rfft(x)
    freqs = np.fft.rfftfreq(len(x), 1 / RATE)
    spec[(freqs < lo) | (freqs > hi)] = 0
    return np.fft.irfft(spec, len(x))


def _norm(x: np.ndarray) -> np.ndarray:
    peak = float(np.max(np.abs(x))) if len(x) else 0.0
    return x / peak if peak > 0 else x


def sound(kind: str, seconds: float = 0.0, *, seed: int = 7) -> np.ndarray:
    """One sound, its loudest point at 1.0. ``seconds`` sets the length of the lasting ones (water, hum, murmur, tick,
    pump, roll); the short ones have their own length."""
    rng = np.random.default_rng(seed)
    if kind == "pop":
        t = _t(0.12)
        f = 520 + 520 * t / t[-1]
        return np.sin(2 * math.pi * np.cumsum(f) / RATE) * np.exp(-t * 32)
    if kind == "whoosh":
        x = _band(_noise(0.55, rng), 300, 2400)
        return _norm(x * np.sin(np.linspace(0, math.pi, len(x))) ** 2)
    if kind == "glass":
        t = _t(0.9)
        tone = sum(np.sin(2 * math.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * d)
                   for f, d in ((2350, 9), (3170, 11), (4420, 14), (5630, 16), (2890, 7)))
        burst = _band(_noise(0.9, rng), 3000, 9000) * np.exp(-t * 28)
        return _norm(tone * 0.6 + burst)
    if kind == "chime":
        t = _t(1.6)
        return _norm(sum(a * np.sin(2 * math.pi * f * t) * np.exp(-t * d) for f, a, d in ((880, 1, 2.6), (1320, .5, 3.4),
                                                                                          (1760, .25, 4.5))))
    if kind == "page":
        x = _band(_noise(0.14, rng), 1500, 7000)
        return _norm(x * np.exp(-np.linspace(0, 6, len(x))))
    if kind == "match":
        scratch = _band(_noise(0.25, rng), 2000, 8000) * np.linspace(1, .3, int(0.25 * RATE))
        flare = _band(_noise(0.8, rng), 400, 3000) * _env(int(0.8 * RATE), .05, .6) * .5
        return _norm(np.concatenate([scratch, flare]))
    seconds = max(0.6, seconds or 2.5)
    n = int(seconds * RATE)
    if kind == "water":
        x = _band(_noise(seconds, rng), 200, 3500)
        bubbles = _band(_noise(seconds, rng), 700, 1600) * (rng.random(n) < 0.002).cumsum() % 2 * 0.3
        return _norm((x + bubbles) * _env(n, .6, .8))
    if kind == "hum":
        t = _t(seconds)
        x = (np.sin(2 * math.pi * 98 * t) + .5 * np.sin(2 * math.pi * 196 * t) + .2 * np.sin(2 * math.pi * 294 * t))
        return _norm(x * (1 + .25 * np.sin(2 * math.pi * 6 * t)) * _env(n, .5, .6))
    if kind == "roll":
        x = _band(_noise(seconds, rng), 60, 420)
        return _norm(x * _env(n, .15, .3))
    if kind == "murmur":
        x = _band(_noise(seconds, rng), 250, 1100)
        t = _t(seconds)
        swell = .55 + .45 * np.sin(2 * math.pi * .7 * t + 1) * np.sin(2 * math.pi * 1.9 * t)
        return _norm(x * swell * _env(n, .4, .6))
    if kind == "applause":
        # a room of people clapping (Navin, 2 December 2026: "taali ki aawaj taali ki aawaj nhi lag rahi"): each person
        # claps at their own steady pace with their own hands (a cupped, low clap or a flat, bright one), each clap a
        # sharp crack that dies in a few hundredths of a second, all of it in a small room
        x = np.zeros(n + RATE)
        for person in range(14):
            lo = rng.uniform(500, 1400)
            hands = [_band(_noise(0.06, rng), lo, lo * rng.uniform(2.2, 4.0)) * np.exp(-_t(0.06) * rng.uniform(55, 110))
                     for _ in range(3)]
            hands = [h / (np.max(np.abs(h)) or 1) for h in hands]
            pace, loud = rng.uniform(3.6, 5.6), rng.uniform(.35, 1.0)
            at = rng.uniform(0, 0.5)
            while at < seconds:
                i = int(at * RATE)
                h = hands[int(rng.integers(0, 3))]
                x[i:i + len(h)] += h * loud * rng.uniform(.75, 1.0)
                at += (1 / pace) * rng.uniform(.9, 1.1)
        room = rng.standard_normal(int(0.32 * RATE)) * np.exp(-_t(0.32) * 14) * 0.012
        x = x + np.convolve(x, room)[:len(x)]
        return _norm(x[:n] * _env(n, .35, 1.2))
    if kind in ("tick", "pump"):
        x = np.zeros(n)
        every, hit = (0.5, _band(_noise(0.02, rng), 2000, 6000)) if kind == "tick" else \
            (0.55, np.sin(2 * math.pi * 70 * _t(0.12)) * np.exp(-_t(0.12) * 30))
        for k in range(int(seconds / every)):
            i = int(k * every * RATE)
            x[i:i + len(hit)] += hit[:len(x[i:i + len(hit)])]
        return _norm(x)
    return np.zeros(1)


def music(moods: list, seconds: float) -> np.ndarray:
    """The soft music bed: each stretch [start, end, mood] plays its mood's chords as slow sine pads, joined by
    cross-fades; a stretch without a mood is quiet."""
    out = np.zeros(int(seconds * RATE) + RATE)
    for start, end, mood in moods:
        chords = CHORDS.get(mood)
        if not chords or end <= start:
            continue
        span = end - start
        k = 0
        while k * CHORD_S < span:
            length = min(CHORD_S + 1.5, span - k * CHORD_S + 1.0)
            t = _t(length)
            pad = sum(np.sin(2 * math.pi * 110 * 2 ** (st / 12) * t) * (0.9 if j == 0 else 0.55)
                      for j, st in enumerate(chords[k % len(chords)]))
            pad += 0.25 * np.sin(2 * math.pi * 55 * 2 ** (chords[k % len(chords)][0] / 12) * t)
            pad *= _env(len(t), 1.2, 1.4) * (1 + .04 * np.sin(2 * math.pi * .3 * t))
            i = max(0, int((start + k * CHORD_S) * RATE))
            j = min(len(out), i + len(pad))
            if j > i:
                out[i:j] += pad[:j - i]
            k += 1
    return _norm(out) * _db(MUSIC_DB) if np.any(out) else out


def read_clip(path) -> np.ndarray:
    """A mono float clip at RATE from a WAV file (16-bit PCM)."""
    with wave.open(str(path), "rb") as w:
        frames, rate, ch = w.readframes(w.getnframes()), w.getframerate(), w.getnchannels()
    x = np.frombuffer(frames, dtype=np.int16).astype(np.float64) / 32768
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    if rate != RATE and len(x):
        x = np.interp(np.arange(int(len(x) * RATE / rate)) * rate / RATE, np.arange(len(x)), x)
    return x


def track(lines: list, events: list, moods: list, seconds: float) -> np.ndarray:
    """The film's whole sound: the voice at its times, the sounds of its events, the music under both, ducked under the
    voice."""
    n = int(seconds * RATE) + RATE
    voice, sfx = np.zeros(n), np.zeros(n)
    for line in lines:
        if not line.get("audio"):
            continue
        clip = read_clip(line["audio"])
        i = int(max(0.0, line["start"]) * RATE)
        j = min(n, i + len(clip))
        if j > i:
            voice[i:j] += clip[:j - i]
    last = {}
    for k, e in enumerate(events):
        kind = e.get("what") if e.get("kind") == "sound" else EVENT_SOUND.get(e.get("kind"))
        if kind not in SOUND_KINDS:
            continue
        if last.get(kind, -9) > e["t"] - 0.35:      # one sound for a burst of the same event
            continue
        last[kind] = e["t"]
        lasting = (e.get("ms") or 0) / 1000 or {"applause": 3.0, "murmur": 3.4, "water": 4.0, "hum": 4.0, "tick": 3.0,
                                                "pump": 3.0, "roll": 1.5}.get(kind, 0)
        s = sound(kind, lasting, seed=k + 3) * _db(SFX_DB - (6 if e.get("soft") else 0))
        i = int(max(0.0, e["t"]) * RATE)
        j = min(n, i + len(s))
        if j > i:
            sfx[i:j] += s[:j - i]
    bed = music(moods, seconds)
    bed = np.pad(bed, (0, max(0, n - len(bed))))[:n]
    speaking = _lowpass(np.abs(voice[::441]), 3.0) > 0.01     # where the voice speaks, at 100 per second
    gain = np.where(speaking, _db(DUCK_DB), 1.0)
    gain = np.convolve(gain, np.ones(30) / 30, mode="same")     # the bed steps back and returns smoothly
    bed *= np.repeat(gain, 441)[:n] if len(gain) * 441 >= n else np.pad(np.repeat(gain, 441), (0, n))[:n]
    mix = voice + sfx + bed
    peak = float(np.max(np.abs(mix))) or 1.0
    return mix / max(peak, 1.0) * 0.95


def write_wav(x: np.ndarray, path) -> Path:
    path = Path(path)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())
    return path


def player_sounds(*, kbps: int = 48) -> dict:
    """The sounds and the music bed as small AAC data URIs for the film player, so the HTML film sounds like its MP4
    (Navin, 2 December 2026: "html wale sound effects aur music kyu nahi"): {"clips": {kind: uri}, "music": {mood: uri}}.
    The lasting sounds are made 4 s long and loop in the player; each mood's music is 16 s (its four chords) and loops."""
    import base64
    import subprocess
    import tempfile
    out = {"clips": {}, "music": {}}
    with tempfile.TemporaryDirectory() as tmp:
        def uri(x, name):
            wav, m4a = Path(tmp) / f"{name}.wav", Path(tmp) / f"{name}.m4a"
            write_wav(x, wav)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-c:a", "aac", "-b:a", f"{kbps}k", str(m4a)], check=True)
            return "data:audio/mp4;base64," + base64.b64encode(m4a.read_bytes()).decode("ascii")
        for kind in SOUND_KINDS:
            out["clips"][kind] = uri(sound(kind, 4.0) * 0.9, kind)
        for mood in CHORDS:
            bed = music([(0.0, 4 * CHORD_S, mood)], 4 * CHORD_S)[:int(4 * CHORD_S * RATE)]
            out["music"][mood] = uri(bed / max(1e-9, float(abs(bed).max())) * 0.6, mood)
    return out

