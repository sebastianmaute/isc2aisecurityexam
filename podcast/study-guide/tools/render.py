"""Render a study guide script to an MP3 with two VoiceStudio voices, one per section:
the intro and task one use the first voice, then the voices alternate per section.
Usage: python render.py SCRIPT.md OUT.mp3 WORKDIR   (WORKDIR caches clips by voice and text)"""
import hashlib, os, re, subprocess, sys

CLI = os.path.expandvars(r"%LOCALAPPDATA%\Programs\VoiceStudio\resources\cli\voicestudio.exe")
VOICES = ["00afaeef", "6bc6126a"]  # male British v2, female British v2
GAP, SECTION_GAP = 0.6, 1.3

src, out, work = sys.argv[1:4]
os.makedirs(work, exist_ok=True)
text = open(src, encoding="utf-8").read().split("\n---\n")[0]

# Build (text, pause_before, voice) segments, one per paragraph. Task headings are spoken
# by the voice of the paragraph that follows them.
segs, heading, first_after_heading, section = [], None, False, 0
for block in re.split(r"\n\s*\n", text):
    block = block.strip()
    if not block:
        continue
    if block.startswith("# "):
        continue  # episode title: the intro paragraph already says it
    if block.startswith("## "):
        h = block[3:].strip()
        heading = None if h.lower() == "recap" else h.rstrip(".") + "."
        first_after_heading = True
        section += 1
        continue
    para = (heading + " " + block) if heading else block
    # One voice per section: intro and task one male, then alternate per section.
    voice = VOICES[max(section - 1, 0) % 2]
    segs.append((para, SECTION_GAP if first_after_heading else GAP, voice))
    heading, first_after_heading = None, False

parts = []
for i, (para, pause, voice) in enumerate(segs):
    key = hashlib.sha1((voice + "\n" + para).encode("utf-8")).hexdigest()[:12]
    wav = os.path.join(work, f"{key}.wav")
    if not os.path.exists(wav):
        txt = os.path.join(work, f"{key}.txt")
        open(txt, "w", encoding="utf-8").write(para)
        r = subprocess.run([CLI, "speak", "--voice", voice, "--language", "en",
                            "--text-file", txt, "-o", wav, "--overwrite"],
                           capture_output=True, text=True, timeout=1800)
        if r.returncode or not os.path.exists(wav):
            sys.exit(f"segment {i} failed: {r.stdout}\n{r.stderr}")
    print(f"{i+1}/{len(segs)} done ({'male' if voice == VOICES[0] else 'female'})", flush=True)
    parts.append((wav, pause if i else 0))

# Concatenate with silences, then loudness-normalise to a 44.1 kHz mono 128k MP3.
inputs, filt = [], []
for n, (wav, pause) in enumerate(parts):
    inputs += ["-i", wav]
    d = int(pause * 1000)
    filt.append(f"[{n}:a]aresample=24000,adelay={d}:all=1[a{n}]" if d else f"[{n}:a]aresample=24000[a{n}]")
filt.append("".join(f"[a{n}]" for n in range(len(parts))) +
            f"concat=n={len(parts)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[out]")
fscript = os.path.join(work, "filter.txt")
open(fscript, "w").write(";\n".join(filt))
subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-/filter_complex", fscript,
                "-map", "[out]", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "128k", out], check=True)
print("wrote", out)
