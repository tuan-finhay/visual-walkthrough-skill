<div align="center">

<img src="docs/images/icon.svg" alt="" width="96" height="96">

# visual-walkthrough

**A Claude skill that turns a system, a request flow or a process into a step-by-step explainer page with an animated isometric scene.**

[Tiếng Việt](README.md) · **English**

[![skills.sh](https://skills.sh/b/tuan-finhay/visual-walkthrough-skill)](https://www.skills.sh/tuan-finhay/visual-walkthrough-skill/visual-walkthrough)
[![Claude Skill](https://img.shields.io/badge/Claude-Skill-1f5a41)](SKILL.md)
![Output: single HTML file](https://img.shields.io/badge/output-single%20HTML%20file-2f7d5b)
![Runtime dependencies: none](https://img.shields.io/badge/runtime%20deps-none-2f7d5b)
![UI: vi | en](https://img.shields.io/badge/UI-vi%20%7C%20en-eda93a)
[![License: MIT](https://img.shields.io/badge/license-MIT-2f7d5b)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/tuan-finhay/visual-walkthrough-skill)](../../commits)

[Install](#install) · [Usage](#usage) · [Courses](#build-a-course) · [Repository layout](#repository-layout)

<img src="docs/images/demo.gif" alt="The sample lesson, The trip of one request, stepping from the browser to the database" width="860">

</div>

## What it does

Readers click through about 5 to 10 short steps. The whole lesson uses one scene: each step adds objects, moves the camera and shows what is happening, so readers never have to get used to a new diagram.

- **One HTML file.** Opens straight from disk, with no server and no build.
- **18 ready-made objects**: server, database, queue, phone, building, person, coins and more.
- **Motion that carries meaning**: packets travel along cables, servers get busy, requests are refused, phones buzz.
- **Reader-friendly**: light and dark themes, phone layout, keyboard shortcuts and a URL for each step.
- **Grounded in evidence**: for a real system, the skill has Claude trace every hop to code or a document and label what is inferred.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/demo-dark.png">
  <img src="docs/images/demo-light.png" alt="Step 3 of the sample lesson: a load balancer spreads requests across two app servers">
</picture>

## Install

### With skills.sh (recommended)

The skill is listed on [skills.sh](https://www.skills.sh/tuan-finhay/visual-walkthrough-skill/visual-walkthrough). Install it for Claude Code with one command (Node.js 22.20 or later):

```bash
npx skills add tuan-finhay/visual-walkthrough-skill -g -a claude-code
```

Drop `-g` to install it for the current project only. Drop `-a claude-code` to choose another agent, such as Cursor or Codex.

Update to the latest version:

```bash
npx skills update visual-walkthrough -g
```

### With git

Clone into your personal Claude Code skills folder:

```bash
git clone https://github.com/tuan-finhay/visual-walkthrough-skill.git ~/.claude/skills/visual-walkthrough
```

To share it with everyone on a repository, copy the files into that repository's `.claude/skills/visual-walkthrough/` and commit them.

Update a git install:

```bash
git -C ~/.claude/skills/visual-walkthrough pull
```

## Usage

Ask Claude in plain words, or call `/visual-walkthrough` directly:

```text
Make a walkthrough page that explains the OAuth login flow to new developers
```

```text
Read the code in this repo and explain visually how an order gets from the API to the database
```

While viewing a page:

| Control | Effect |
|---|---|
| `←` `→` | Previous or next step |
| `Space` | Pause the motion |
| `#/3` at the end of the URL | Open step 3 directly |

To try it before installing, download [`assets/template.html`](assets/template.html) and open it in a browser. It is the sample lesson shown above.

## Build a course

A course is a folder of lesson pages plus one `course.json`. This script keeps the engine, colours, menu and links in sync across lessons and generates `index.html`:

```bash
python3 scripts/sync_course.py <course-dir>
python3 scripts/sync_course.py <course-dir> --check   # report differences, write nothing
```

It needs Python 3, plus Node to read each lesson's title and step count automatically. The `course.json` format is described under Courses in [`references/scene-api.md`](references/scene-api.md).

## Repository layout

| Path | Contents |
|---|---|
| [`SKILL.md`](SKILL.md) | The workflow Claude follows: pin down the lesson, outline, build the scene, self-check |
| [`references/scene-api.md`](references/scene-api.md) | Reference for objects, links, motion and troubleshooting |
| [`assets/template.html`](assets/template.html) | The engine with a working sample lesson |
| [`assets/course.html`](assets/course.html) | Template for a course's index page |
| [`scripts/sync_course.py`](scripts/sync_course.py) | Keeps the pages of a course in sync |
| [`docs/images/`](docs/images) | Images for the README and link previews |

## License

Released under the [MIT License](LICENSE).
