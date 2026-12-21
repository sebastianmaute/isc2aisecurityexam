"""Record guide narrations with VoiceStudio: one Ogg file per lesson, voices alternating by lesson.

Usage: python render.py OUTDIR WORKDIR all | LESSON [LESSON ...]

"all" records every lesson that is missing in OUTDIR or whose script, voice or pronunciation
rules changed since (see OUTDIR/manifest.json), so an interrupted run can be resumed.
Each paragraph is transcribed and compared with its script. A paragraph with real differences
is recorded again with another seed, and the take with the fewest differing words is kept.
Paragraphs that still differ are kept in the manifest and listed at the end (exit code 1).
Takes are cached in WORKDIR. Import pronunciation.json into VoiceStudio first."""
import difflib, glob, hashlib, io, json, os, re, subprocess, sys, time, urllib.error, urllib.request, uuid

BASE = "http://127.0.0.1:3900"
VOICES = ["00afaeef", "6bc6126a"]  # male British v2, female British v2
SEEDS = [7, 11, 23, 42, 58]
GAP, TITLE_GAP = 0.55, 0.8
HERE = os.path.dirname(os.path.abspath(__file__))
RULES = {e["term"].lower(): e["replacement"] for e in json.load(open(os.path.join(HERE, "pronunciation.json"), encoding="utf-8"))}
RULE_RE = re.compile("|".join(r"\b" + re.escape(k) + r"\b" for k in sorted(RULES, key=len, reverse=True)), re.I)
UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen "
                                    "fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("twenty thirty forty fifty sixty seventy eighty ninety".split(), 2)}
ORD = dict(first="1st", second="2nd", third="3rd", fourth="4th", fifth="5th", sixth="6th", seventh="7th", eighth="8th",
           ninth="9th", tenth="10th")
SAME = {"plug ins": "plugins", "super intelligence": "superintelligence", "data set": "dataset", "data sets": "datasets",
        "per cent": "percent", "health care": "healthcare", "life cycle": "lifecycle", "check points": "checkpoints"}

SPELL = {"sceptic": "skeptic", "defence": "defense", "offence": "offense", "licence": "license", "practis": "practic",
         "centre": "center", "catalogue": "catalog", "programme$": "program", "programmes$": "programs", "analys(?=e|ing)": "analyz",
         "judgement": "judgment", "artefact": "artifact", "grey": "gray", "fulfil$": "fulfill", "llama": "lama"}


def post(path, data, ctype):
    for _ in range(600):
        try:
            return urllib.request.urlopen(urllib.request.Request(BASE + path, data, {"Content-Type": ctype}), timeout=300).read()
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(1)
        except (urllib.error.URLError, ConnectionError, TimeoutError):  # restarting, or a dropped connection
            time.sleep(2)
    sys.exit("VoiceStudio stayed busy or unreachable")


def speak(text, voice, seed):
    return post("/v1/audio/speech", json.dumps(dict(model="omnivoice", input=text, voice=voice, response_format="wav",
                                                    language="en", seed=seed)).encode(), "application/json")


def transcribe(wav):
    b = uuid.uuid4().hex
    body = "".join(f'--{b}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'
                   for k, v in dict(model="whisper-1", language="en", response_format="json").items()).encode()
    body += (f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\n'
             "Content-Type: audio/wav\r\n\r\n").encode() + wav + f"\r\n--{b}--\r\n".encode()
    return json.loads(post("/v1/audio/transcriptions", body, f"multipart/form-data; boundary={b}"))["text"].strip()


def number(run):
    """Tokens for a run of number words: 'twenty twenty-five' -> 2025, 'two hundred and fifty' -> 250,
    'two point one' -> 2p1. Separate single digits stay separate: 'one, two' -> 1 2."""
    if "point" in run:
        i = run.index("point")
        return number(run[:i])[:-1] + [number(run[:i])[-1] + "p" + "".join(number(run[i + 1:]))]
    out, cur = [""], None
    for w in run:
        if w in ("hundred", "thousand"):
            cur = (cur or 1) * (100 if w == "hundred" else 1000)
            continue
        v = TENS.get(w, UNITS.get(w))
        if cur is not None and (cur >= 100 and cur % 100 == 0 or 20 <= cur % 100 and cur % 10 == 0 and 0 < v < 10):
            cur += v
        else:
            if cur is not None:
                out[-1] += str(cur)
                if cur < 10 or v < 10:
                    out.append("")
            cur = v
    out[-1] += str(cur)
    return out


def words(s):
    """Comparable tokens: lower case, US spelling, numbers as digits, compounds joined."""
    s = s.lower().replace("\u2019", "").replace("'", "").replace("%", " percent ").replace("&", "")
    s = RULE_RE.sub(lambda m: re.sub(r"[ /-]", "", m[0]), s)
    s = re.sub(r"([\u20ac$])\s?([\d.,]*\d)( million| billion)?",
               lambda m: f"{m[2]}{m[3] or ''} {'euros' if m[1] != '$' else 'dollars'}", s)
    s = re.sub(r"(?<=\d),(?=\d{3})", "", s)
    s = re.sub(r"\b(\d+)000000\b", r"\1 million", s)
    s = re.sub(r"(?<=\d)\.(?=\d)", "p", s)
    s = re.sub(r"\bannex iii\b", "annex 3", s)
    s = re.sub(r"\bannex iv\b", "annex 4", s)
    s = " ".join(re.findall(r"[^\W_]+", s))
    for k, v in SAME.items():
        s = re.sub(rf"\b{k}\b", v, s)
    toks, run, out = s.split(), [], []
    isnum = lambda w: w in UNITS or w in TENS or w in ("hundred", "thousand")
    for i, w in enumerate(toks + ["\0"]):
        nxt = toks[i + 1] if i + 1 < len(toks) else ""
        if isnum(w) and (run or w not in ("hundred", "thousand")):
            run.append(w)
            continue
        if run and w == "and" and run[-1] in ("hundred", "thousand") and isnum(nxt):
            continue
        if run and w == "point" and nxt in UNITS and "point" not in run:
            run.append(w)
            continue
        if run:
            out += number(run)
            run = []
        if w != "\0":
            w = ORD.get(w, w)
            if len(w) > 6:
                w = re.sub(r"is(e[drs]?|es|ing|ations?|ational|ers?)$", r"iz\1", w)
            w = re.sub(r"(label|model|travel)l(ed|ing|er|ers)$", r"\1\2", w)
            for k, v in SPELL.items():
                w = re.sub("^" + k, v, w)
            out.append(re.sub(r"(?<=[a-z]{2})our(?=(s|ed|ing|al|able|ite|ites)?$)", "or", w))
    return out


def compare(text, heard):
    """Number of differing words, share of matching words, and the differences. Word breaks such as
    'leftover locals' do not count, but separate numbers do."""
    a, b = words(text), words(heard)
    m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    size, diffs = 0, []
    for op, i1, i2, j1, j2 in m.get_opcodes():
        x, y = a[i1:i2], b[j1:j2]
        if op == "equal" or "".join(x) == "".join(y) and not all(w.isdigit() for w in x + y):
            continue
        size += max(len(x), len(y))
        diffs.append(f"{' '.join(x)!r}->{' '.join(y)!r}")
    return size, m.ratio(), diffs


def best_take(text, voice, work):
    spoken = RULE_RE.sub(lambda m: RULES[m[0].lower()], text)  # only for the cache key; VoiceStudio applies the rules
    best = None
    for seed in SEEDS:
        stem = os.path.join(work, hashlib.sha1(f"{voice}\n{seed}\n{spoken}".encode()).hexdigest()[:14])
        if not os.path.exists(stem + ".txt"):
            wav = speak(text, voice, seed)
            open(stem + ".wav", "wb").write(wav)
            heard = transcribe(wav)
            open(stem + ".txt", "w", encoding="utf-8").write(heard)
        size, ratio, diffs = compare(text, open(stem + ".txt", encoding="utf-8").read())
        if best is None or (size, -ratio) < (best[4], -best[0]):
            best = (ratio, diffs, stem + ".wav", seed, size)
        if not diffs:
            break
    return best[:4]


def check_rules(scripts):
    """Stop unless VoiceStudio applies exactly the rules in pronunciation.json to these scripts."""
    try:
        got = json.loads(urllib.request.urlopen(BASE + "/pronunciation", timeout=60).read())
    except OSError as e:
        sys.exit(f"VoiceStudio is not reachable at {BASE}: {e}")
    active = {e["term"].lower(): e["replacement"] for e in got if e["enabled"] and e["language"] in ("*", "en")}
    wrong = [t for t, v in RULES.items() if active.get(t) != v]
    wrong += [t for t in active if t not in RULES and re.search(r"\b" + re.escape(t) + r"\b", scripts, re.I)]
    if wrong:
        sys.exit("Import pronunciation.json into VoiceStudio first. Rules that differ: " + ", ".join(sorted(wrong)))


def main():
    if len(sys.argv) < 4:
        sys.exit(__doc__)
    out, work, wanted = sys.argv[1], sys.argv[2], sys.argv[3:]
    os.makedirs(out, exist_ok=True), os.makedirs(work, exist_ok=True)
    lessons = []
    for f in sorted(glob.glob(os.path.join(HERE, "domain-*.md"))):
        for m in re.finditer(r"^## (\S+) (.+?)\n(.*?)(?=^## |\Z)", open(f, encoding="utf-8").read(), re.S | re.M):
            lessons.append((m[1], m[2], [p.strip() for p in m[3].split("\n\n") if p.strip()]))
    unknown = [w for w in wanted if w != "all" and w not in [x[0] for x in lessons]]
    if unknown:
        sys.exit("Unknown lesson: " + ", ".join(unknown))
    check_rules("\n".join("\n".join([t] + p) for _, t, p in lessons))
    mpath = os.path.join(out, "manifest.json")
    manifest = json.load(open(mpath, encoding="utf-8")) if os.path.exists(mpath) else {}
    for n, (lid, title, paras) in enumerate(lessons):
        target = os.path.join(out, lid + ".ogg")
        voice, texts = VOICES[n % 2], [title.rstrip(".") + "."] + paras
        spoken = [RULE_RE.sub(lambda m: RULES[m[0].lower()], t) for t in texts]
        key = hashlib.sha1(json.dumps([voice, spoken, SEEDS, GAP, TITLE_GAP]).encode()).hexdigest()[:14]
        current = os.path.exists(target) and manifest.get(lid, {}).get("key") == key
        if lid not in wanted and ("all" not in wanted or current):
            continue
        parts, listen, t0 = [], [], time.time()
        for k, text in enumerate(texts):
            ratio, diffs, wav, seed = best_take(text, voice, work)
            parts.append((wav, 0 if k == 0 else TITLE_GAP if k == 1 else GAP))
            if diffs:
                listen.append(f"paragraph {k}: {'; '.join(diffs)}")
            print(f"{lid} p{k} {ratio:.2f} seed {seed} {'CHECK ' if diffs else ''}{'; '.join(diffs)}", flush=True)
        args, filt = [], []
        for i, (wav, gap) in enumerate(parts):
            args += ["-i", wav]
            filt.append(f"[{i}:a]aresample=24000,adelay={int(gap * 1000)}:all=1[a{i}]")
        filt.append("".join(f"[a{i}]" for i in range(len(parts))) +
                    f"concat=n={len(parts)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000[o]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", *args, "-filter_complex", ";".join(filt), "-map", "[o]", "-ac", "1",
                        "-c:a", "libopus", "-b:a", "40k", "-f", "ogg", target + ".part"], check=True)
        os.replace(target + ".part", target)
        manifest[lid] = dict(key=key, listen=listen)
        with open(mpath + ".part", "w", encoding="utf-8", newline="\n") as f:
            json.dump({x[0]: manifest[x[0]] for x in lessons if x[0] in manifest}, f, ensure_ascii=False, indent=1)
        os.replace(mpath + ".part", mpath)
        print(f"{lid} done, voice {'male' if voice == VOICES[0] else 'female'}, {time.time() - t0:.0f} s", flush=True)
    todo = [(lid, x) for lid, e in manifest.items() for x in e["listen"]]
    if todo:
        print(f"\nListen to these {len(todo)} paragraphs, the transcript differs from the script:")
        print("\n".join(f"{lid} {x}" for lid, x in todo))
        sys.exit(1)


if __name__ == "__main__":
    main()
