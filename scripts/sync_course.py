#!/usr/bin/env python3
"""Keep every page of a visual-walkthrough course on one engine and one look.

    python3 scripts/sync_course.py <course-dir>           # rewrite the pages
    python3 scripts/sync_course.py <course-dir> --check   # report drift, write nothing

<course-dir>/course.json is the single place where the course is described:

    {
      "id": "k8s-scheduling",            short and unique; progress is stored under it
      "brand": "Kubernetes, visually",
      "brandSub": "Scheduling",          optional
      "title": "How pods find a node",
      "summary": "One or two sentences.",
      "lang": "en",                      "en" or "vi"
      "accent": "#326ce5",
      "crumbs": ["Kubernetes", "Scheduling"],   optional, stamped on every lesson
      "style": "Free-form notes on the course's visual conventions.",   optional, for the author
      "chapters": [                      or a flat "lessons": [...]
        { "title": "Steering pods", "lessons": [
          { "file": "01-taints.html", "summary": "One line for the index card." }
        ] }
      ]
    }

For each lesson file the script keeps the block between the LESSON START and
LESSON END comment lines and rebuilds everything around it from the skill's
current assets/template.html, so all lessons run the same engine and styles.
It then writes the course-wide values (brand, accent, lang, crumbs) and the
links (index, previous lesson, next lesson) into the COURSE LINK block, and
rebuilds index.html from assets/course.html with each lesson's title, step
count and minutes read from the lesson itself.

Reading a lesson's title and step count needs `node`. Without it, give
"title", "steps" and "minutes" for each lesson in course.json.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

LESSON_RE = re.compile(r"/\* ===== LESSON START =====.*?/\* ===== LESSON END ===== \*/", re.S)
LINK_RE = re.compile(r"/\* ===== COURSE LINK START =====.*?/\* ===== COURSE LINK END ===== \*/", re.S)
COURSE_RE = re.compile(r"/\* ===== COURSE START =====.*?/\* ===== COURSE END ===== \*/", re.S)
TITLE_RE = re.compile(r"<title>.*?</title>", re.S)

# The lesson block is the author's own page script, the same code the browser runs
# when the page is opened; it is evaluated here only to read its title and step count.
NODE_PROBE = """
let src = ''; process.stdin.on('data', d => src += d).on('end', () => {
  const window = {}; eval(src); const L = window.LESSON || {}, n = (L.steps || []).length;
  process.stdout.write(JSON.stringify({ title: L.title || '', steps: n, minutes: L.minutes || Math.max(1, Math.round(n * .5)),
    brand: L.brand, accent: L.accent, lang: L.lang }));
});
"""


def js(value):
    """JSON is valid JavaScript; keep it from closing the script element."""
    return json.dumps(value, ensure_ascii=False, indent=2).replace("</", "<\\/")


def die(msg):
    sys.exit("sync_course: " + msg)


def one_block(regex, text, what, where):
    found = regex.findall(text)
    if len(found) != 1:
        die(f"{where}: expected exactly one {what} block, found {len(found)}")
    return found[0]


def probe(block, entry, name):
    """Title, step count and minutes of a lesson: from node, else from course.json."""
    if shutil.which("node"):
        run = subprocess.run(["node", "-e", NODE_PROBE], input=block, capture_output=True, text=True)
        if run.returncode != 0:
            die(f"{name}: the lesson block does not run:\n{run.stderr.strip()[-600:]}")
        meta = json.loads(run.stdout)
        if not meta["steps"]:
            die(f"{name}: the lesson has no steps")
    else:
        missing = [k for k in ("title", "steps", "minutes") if k not in entry]
        if missing:
            die(f"{name}: node is not installed, so course.json must give {', '.join(missing)} for this lesson")
        meta = {}
    for key in ("title", "steps", "minutes"):
        if key in entry:
            meta[key] = entry[key]
    return meta


def main():
    ap = argparse.ArgumentParser(description="Sync a visual-walkthrough course with the skill's templates.")
    ap.add_argument("course_dir")
    ap.add_argument("--check", action="store_true", help="report what would change and exit 1 if anything would")
    ap.add_argument("--assets", default=str(Path(__file__).resolve().parent.parent / "assets"),
                    help="folder holding template.html and course.html (default: the skill's assets)")
    args = ap.parse_args()

    root, assets = Path(args.course_dir), Path(args.assets)
    spec_path = root / "course.json"
    if not spec_path.is_file():
        die(f"{spec_path} not found")
    try:
        spec = json.loads(spec_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        die(f"course.json is not valid JSON: {e}")
    for key in ("id", "title", "lang", "accent"):
        if not spec.get(key):
            die(f'course.json needs "{key}"')

    template = (assets / "template.html").read_text(encoding="utf-8")
    index_tpl = (assets / "course.html").read_text(encoding="utf-8")
    for regex, what, where in ((LESSON_RE, "LESSON", "template.html"), (LINK_RE, "COURSE LINK", "template.html"),
                               (COURSE_RE, "COURSE", "course.html")):
        one_block(regex, template if where == "template.html" else index_tpl, what, where)

    chapters = spec.get("chapters") or [{"title": "", "lessons": spec.get("lessons") or []}]
    entries = [l for c in chapters for l in c.get("lessons", [])]
    if not entries:
        die("course.json lists no lessons")
    names = [e.get("file", "") for e in entries]
    for name in names:
        if not name or "/" in name or name == "index.html":
            die(f'lesson "file" must be a file name next to course.json, not "{name}"')
    if len(set(names)) != len(names):
        die("two lessons use the same file")

    shared = {k: spec[k] for k in ("brand", "brandSub", "accent", "lang", "crumbs", "theme") if spec.get(k)}
    blocks, metas, notes = [], [], []
    for entry, name in zip(entries, names):
        path = root / name
        if not path.is_file():
            die(f"{name} is listed in course.json but does not exist")
        block = one_block(LESSON_RE, path.read_text(encoding="utf-8"), "LESSON", name)
        meta = probe(block, entry, name)
        for key in ("accent", "lang", "brand"):
            if meta.get(key) and spec.get(key) and meta[key] != spec[key]:
                notes.append(f"{name}: its own {key} ({meta[key]}) is replaced by the course's ({spec[key]})")
        blocks.append(block)
        metas.append(meta)

    # the same list of lessons goes into every lesson page, for its course menu
    it = iter(zip(names, metas))
    menu = []
    for c in chapters:
        rows = []
        for _ in c.get("lessons", []):
            name, meta = next(it)
            rows.append({"title": meta["title"], "href": name, "steps": meta["steps"], "minutes": meta["minutes"]})
        menu.append({"title": c.get("title", ""), "lessons": rows})

    out = {}
    for i, (name, block, meta) in enumerate(zip(names, blocks, metas)):
        link = dict(shared)
        link["next"] = {"label": metas[i + 1]["title"], "href": names[i + 1]} if i + 1 < len(names) else None
        link["course"] = {"id": spec["id"], "title": spec["title"], "home": "index.html", "chapters": menu}
        if i:
            link["course"]["prev"] = {"label": metas[i - 1]["title"], "href": names[i - 1]}
        stamp = ("/* ===== COURSE LINK START ===== written by scripts/sync_course.py from course.json; do not edit by hand */\n"
                 f"Object.assign(window.LESSON, {js(link)});\n"
                 "/* ===== COURSE LINK END ===== */")
        page = LESSON_RE.sub(lambda _: block, template)
        page = LINK_RE.sub(lambda _: stamp, page)
        out[name] = TITLE_RE.sub(lambda _: "<title>" + meta["title"].replace("<", "&lt;") + "</title>", page, count=1)

    course = {k: spec[k] for k in ("id", "brand", "brandSub", "title", "summary", "lang", "accent", "theme") if spec.get(k)}
    it = iter(zip(entries, names, metas))
    course["chapters"] = []
    for c in chapters:
        lessons = []
        for _ in c.get("lessons", []):
            entry, name, meta = next(it)
            lessons.append({"title": meta["title"], "summary": entry.get("summary", ""), "href": name,
                            "steps": meta["steps"], "minutes": meta["minutes"]})
        course["chapters"].append({"title": c.get("title", ""), "lessons": lessons})
    course_block = ("/* ===== COURSE START ===== written by scripts/sync_course.py from course.json; do not edit by hand */\n"
                    f"window.COURSE = {js(course)};\n"
                    "/* ===== COURSE END ===== */")
    index = COURSE_RE.sub(lambda _: course_block, index_tpl)
    out["index.html"] = TITLE_RE.sub(lambda _: "<title>" + spec["title"].replace("<", "&lt;") + "</title>", index, count=1)

    changed = []
    for name, text in out.items():
        path = root / name
        if not path.is_file() or path.read_text(encoding="utf-8") != text:
            changed.append(name)
            if not args.check:
                path.write_text(text, encoding="utf-8")

    stray = sorted(p.name for p in root.glob("*.html") if p.name not in out)
    for name, meta in zip(names, metas):
        print(f"  {name:<28} {meta['steps']} steps, {meta['minutes']} min  {meta['title']}")
    for note in notes:
        print("  note: " + note)
    if stray:
        print("  note: not part of the course (not in course.json): " + ", ".join(stray))
    verb = "would change" if args.check else "updated"
    print(f"{len(names)} lessons + index; {verb}: {', '.join(changed) if changed else 'nothing'}")
    if args.check and changed:
        sys.exit(1)


if __name__ == "__main__":
    main()
