import asyncio, json, os, re, subprocess, base64, hashlib, time, random, threading
import edge_tts

VOICE = "ar-EG-ShakirNeural"
FORCE_GTTS = os.environ.get("TTS_GTTS") == "1"
NO_GTTS = os.environ.get("TTS_NO_GTTS") == "1"  # edge-tts is flaky/slow right now: force gtts for a consistent voice
CACHE = "/workspace/build/audio_cache.json"
_cache = {}
if os.path.exists(CACHE):
    try:
        _cache = json.load(open(CACHE))
    except Exception:
        _cache = {}
_LOCK = threading.Lock()
_RATE = threading.Lock()
_LAST = [0.0]

def _throttle(gap=0.45):
    with _RATE:
        now = time.time()
        wait = _LAST[0] + gap - now
        if wait > 0:
            time.sleep(wait)
        _LAST[0] = time.time()

def _save_cache():
    with _LOCK:
        tmp = CACHE + ".tmp"
        with open(tmp, "w") as f:
            json.dump(_cache, f)
        os.replace(tmp, CACHE)
EDGE_OK = {"v": True}


def _key(text):
    return hashlib.sha1((VOICE + "|" + text).encode()).hexdigest()


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
                          "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except Exception:
        return 0.0


def split_sentences(text):
    parts = re.split(r"(?<=[.!?؟])\s+|\n+", text.strip())
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if len(p) > 260:  # split very long sentences on commas
            bits = re.split(r"(?<=[،؛:])\s+", p)
            cur = ""
            for b in bits:
                if len(cur) + len(b) > 200 and cur:
                    out.append(cur.strip())
                    cur = b
                else:
                    cur += (" " if cur else "") + b
            if cur.strip():
                out.append(cur.strip())
        else:
            out.append(p)
    return out


async def _edge(text, path):
    c = edge_tts.Communicate(text, VOICE, rate="+8%")
    n = 0
    with open(path, "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio":
                f.write(ch["data"])
                n += len(ch["data"])
    if n == 0:
        raise RuntimeError("no audio")
    return n


def _gtts(text, path):
    from gtts import gTTS
    last = None
    for i in range(6):
        _throttle()
        try:
            gTTS(text, lang="ar").save(path)
            return os.path.getsize(path)
        except Exception as e:  # 429 rate limit -> back off and retry
            last = e
            time.sleep(2.0 * (i + 1))
    raise last


def synth_sentence(text):
    """Return path to mp3 for one sentence, using edge with gtts fallback."""
    k = _key(text)
    p = f"/tmp/seg_{k}.mp3"
    if os.path.exists(p) and os.path.getsize(p) > 1000:
        return p
    if EDGE_OK["v"]:
        for attempt in range(2):
            try:
                asyncio.run(_edge(text, p + ".tmp"))
                os.replace(p + ".tmp", p)
                return p
            except Exception as e:
                print("edge fail", type(e).__name__, flush=True)
                time.sleep(1 + attempt * 2)
        print("edge blocked -> gtts", flush=True)
    _gtts(text, p)
    return p


def _synth_all(sents):
    """Synthesize all sentences concurrently: edge first, gtts fallback."""
    import concurrent.futures as cf
    paths = {}
    todo = []
    for s in sents:
        k = _key(s)
        p = f"/tmp/seg_{k}.mp3"
        if os.path.exists(p) and os.path.getsize(p) > 1000:
            paths[s] = p
        else:
            todo.append(s)

    async def run_edge(items, sem):
        results = {}
        async def one(s):
            async with sem:
                p = f"/tmp/seg_{_key(s)}.mp3.tmp"
                try:
                    await _edge(s, p)
                    os.replace(p, p[:-4])
                    results[s] = True
                except Exception:
                    results[s] = False
        await asyncio.gather(*[one(s) for s in items])
        return results

    left = list(todo)
    if todo and not FORCE_GTTS:
        try:
            res = asyncio.run(run_edge(todo, asyncio.Semaphore(4)))
        except Exception:
            res = {s: False for s in todo}
        left = [s for s in todo if not res.get(s)]
    if left and NO_GTTS:
        raise RuntimeError("edge failed for: " + left[0][:40])
    if left:
            # keep one voice per card: if any sentence fell back, do the whole card with gtts
            print("gtts for whole card:", len(sents), "sentences", flush=True)
            def g(s):
                p = f"/tmp/seg_{_key(s)}.mp3"
                try:
                    _gtts(s, p)
                except Exception as e:
                    print("gtts fail", e, flush=True)
            with cf.ThreadPoolExecutor(max_workers=6) as ex:
                list(ex.map(g, sents))
    for s in sents:
        p = f"/tmp/seg_{_key(s)}.mp3"
        if not (os.path.exists(p) and os.path.getsize(p) > 500):
            raise RuntimeError("missing audio for: " + s[:40])
        paths[s] = p
    return [paths[s] for s in sents]


def get(text):
    k = _key(text)
    if k in _cache:
        return _cache[k]["b64"], _cache[k]["t"]
    sents = split_sentences(text)
    files = _synth_all(sents)
    durs = [dur(p) for p in files]
    listfile = f"/tmp/list_{k}.txt"
    with open(listfile, "w") as f:
        for p in files:
            f.write(f"file '{p}'\n")
    out = f"/tmp/full_{k}.mp3"
    subprocess.run(["ffmpeg", "-y", "-v", "quiet", "-f", "concat", "-safe", "0", "-i", listfile,
                    "-ac", "1", "-ar", "24000", "-b:a", "32k", out], check=True)
    times = []
    off = 0.0
    for s, d in zip(sents, durs):
        toks = [t for t in re.split(r"\s+", s.strip()) if t]
        weights = [max(1, len(t)) + 1 for t in toks]
        tot = sum(weights) or 1
        acc = 0.0
        for w in weights:
            times.append(round(off + acc * d / tot, 2))
            acc += w
        off += d
    b64 = base64.b64encode(open(out, "rb").read()).decode()
    _cache[k] = {"b64": b64, "t": times, "dur": round(off, 2), "head": text[:60], "n": len(sents)}
    _save_cache()
    return b64, times


def get_many(items):
    out = {}
    for i, (k, text) in enumerate(items):
        t0 = time.time()
        out[k] = get(text)
        print(f"[{i+1}/{len(items)}] {k} {len(text)}ch {round(time.time()-t0,1)}s", flush=True)
    return out
