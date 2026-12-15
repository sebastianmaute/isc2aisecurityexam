"""Render every script in scripts/ that has no MP3 yet, in sub-domain order, one at a time.
Keeps watching for new scripts and stops after IDLE_MINUTES with nothing left to render.
The MP3 name comes from the script's title line: "# Study guide, sub-domain 1.4: data ..." gives
"Study guide 1.4 Data ....mp3".
Usage: python -I tools/queue.py WORKROOT [WAIT_FOR_FILE]
  WORKROOT       folder for the per-episode clip caches (WORKROOT/render1.4, ...)
  WAIT_FOR_FILE  optional: a file to wait for before starting (an MP3 still being rendered)"""
import os, re, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
IDLE_MINUTES = 30
workroot = sys.argv[1]
wait_for = sys.argv[2] if len(sys.argv) > 2 else None


def target(script):
    first = open(script, encoding="utf-8").readline()
    m = re.match(r"# Study guide, sub-domain (\d+\.\d+): (.+)", first.strip())
    num, title = m.group(1), m.group(2)
    return num, os.path.join(ROOT, f"Study guide {num} {title[0].upper() + title[1:]}.mp3")


def pending():
    out = []
    for name in os.listdir(os.path.join(ROOT, "scripts")):
        if name.endswith(".md"):
            num, mp3 = target(os.path.join(ROOT, "scripts", name))
            if not os.path.exists(mp3):
                out.append((tuple(map(int, num.split("."))), name, num, mp3))
    return sorted(out)


while wait_for and not os.path.exists(wait_for):
    time.sleep(30)

idle_since = time.time()
while time.time() - idle_since < IDLE_MINUTES * 60:
    todo = pending()
    if not todo:
        time.sleep(60)
        continue
    _, name, num, mp3 = todo[0]
    print(f"[{time.strftime('%H:%M')}] rendering {num}", flush=True)
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "render.py"),
                        os.path.join(ROOT, "scripts", name), mp3,
                        os.path.join(workroot, f"render{num}")])
    print(f"[{time.strftime('%H:%M')}] {num} exit {r.returncode}", flush=True)
    if r.returncode != 0:
        sys.exit(r.returncode)
    idle_since = time.time()
print("queue empty, stopping", flush=True)
