"""Extract one sub-domain's lessons from the study guide HTML as plain Markdown notes,
the source material for writing an episode script.
Usage: python -I extract.py GUIDE.html SUBDOMAIN_ID OUT.md   (for example 1.1)
Included: summary, sections (text and bullet lists), the CISSP
bridge, key points, example and pitfalls. Left out: the quiz questions, and the guide's
"exam angle" notes, which make claims about the exam that nobody outside ISC2 can know."""
import json, re, sys

guide, sub_id, out = sys.argv[1:4]
html = open(guide, encoding="utf-8").read()
js = re.search(r"(?is)<script[^>]*>(.*?)</script>", html).group(1)
data, _ = json.JSONDecoder().raw_decode(js[js.index("const D=") + len("const D="):])

sub = next(s for d in data for s in d["subs"] if s["id"] == sub_id)
lines = [f"# {sub['id']} {sub['name']}"]
for task in sub["tasks"]:
    les = task["L"]
    lines += ["", f"## {task['id']} {task['text']}", "", "SUMMARY: " + les["summary"]]
    for sec in les["sections"]:
        lines += ["", f"### {sec['h']}", sec.get("p", "")]
        lines += [f"- {item}" for item in sec.get("list", [])]
    lines += ["", "CISSP: " + les.get("cissp", "")]
    lines += ["KEY POINTS:"] + [f"- {k}" for k in les.get("keyPoints", [])]
    lines += ["EXAMPLE: " + les.get("example", "")]
    lines += ["PITFALLS:"] + [f"- {k}" for k in les.get("pitfalls", [])]
    known = {"summary", "sections", "cissp", "keyPoints", "example", "pitfalls", "examAngle"}
    for extra in sorted(set(les) - known):  # never drop a field silently
        lines += [f"{extra.upper()}: " + json.dumps(les[extra], ensure_ascii=False)]
open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(f"{len(sub['tasks'])} tasks, {len(' '.join(lines).split())} words -> {out}")
