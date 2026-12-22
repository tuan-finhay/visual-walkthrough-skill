# Lesson and scene API

Everything goes in `window.LESSON` inside `assets/template.html`. The template
ships with a complete working lesson; read it once as the worked example.

## Contents
1. LESSON fields
2. The grid
3. Props
4. Platforms and zones
5. Links
6. Step fields
7. Motion
8. Layout recipe
9. Troubleshooting
10. Adding a prop
11. Courses

## 1. LESSON fields

| field | meaning |
|-------|---------|
| `brand`, `brandSub` | name and one-line subtitle in the top bar |
| `title`, `summary` | lesson heading and one or two sentences under it |
| `crumbs` | optional breadcrumb, e.g. `['Onboarding', 'Payments']` |
| `lang` | `'en'` or `'vi'` for built-in UI strings; override any with `ui: { next: '...' }` |
| `accent` | hex colour for buttons, highlights, packets |
| `theme` | `'light'` or `'dark'` to force one; omit to follow the system |
| `minutes` | reading time shown in the bottom bar |
| `goals` | 3-5 strings shown under "You'll learn" |
| `next` | `{ label, href }` to chain lessons, or `null` |
| `course` | set by `scripts/sync_course.py` for lessons in a course; leave it out. See section 11 |
| `scene(s)` | function that places every object once |
| `steps` | array of step objects |

## 2. The grid

Positions and footprints are in **grid cells**, and are snapped to quarter
cells, so everything lines up with the floor grid and with each other. `x`
runs towards the lower right of the screen, `y` towards the lower left.
Larger `x + y` is nearer the viewer and drawn in front.

```
        (0,0)            back
       /     \
   y  /       \  x
     v         v
  left         right     front
```

`x, y` is the back corner of an object's footprint. The default footprint is
2 x 2 cells.

## 3. Props

Each call places one ready-made object standing on a labelled pad:
`s.<prop>(id, { x, y, label, ... })`. Use these; do not draw boxes by hand.

| prop | looks like | use it for | extra options |
|------|-----------|-----------|----------------|
| `server` | tower with drive bays and blinking LEDs | a service, backend, worker | `h` (cells, 1.5), `color` |
| `database` | stacked disks | any store: DB, cache, ledger | `disks` (3), `color` |
| `router` | low box with antennas and LEDs | gateway, load balancer, proxy, firewall | `color` |
| `laptop` | open laptop with a live screen | a person at a computer, a client | `screen` (short text) |
| `monitor` | screen on a stand | dashboard, back-office tool | `screen` |
| `browser` | upright browser window | a web app or site | |
| `phone` | phone lying flat showing an app | mobile app, customer | `color` |
| `chip` | IC with pins and a lid | a function, model, engine, small component | `text` (on the lid), `color` |
| `block` | rounded block with a lid | any named component or abstract thing | `text`, `color`, `h` |
| `cloud` | puffy cloud slab | internet, external or third-party service | `text` |
| `queue` | conveyor with parcels | message queue, stream, backlog | `items` (3), `color` |
| `building` | office block with lit windows | an institution: bank, exchange, partner, regulator | `h`, `color` |
| `person` | pawn figure | a human role | `color` |
| `doc` | stack of pages | document, report, contract, file | |
| `lock` | padlock | auth, secret, permission, vault | `color` |
| `gear` | cog | a job, process, rule engine | `color` |
| `coins` | two coin stacks | money, balance, fee | `color` |
| `stack` | floating labelled slabs | layers, tiers | `items: ['Bottom', ..., 'Top']` |

Options every prop takes:

| opt | default | |
|-----|---------|--|
| `x, y` | 0 | back corner, in cells |
| `w, d` | 2, 2 | footprint in cells |
| `label` | | name on the front wall of the pad; about 14 characters fit a 2-cell pad before it shrinks |
| `pad` | true | `false` removes the pad (the label is then painted on the floor) |
| `padColor` | sand | |
| `on` | | id of a platform: `x, y` become offsets from its corner, the object stands on it without a pad |
| `layer`, `order` | | manual draw-order overrides (section 8) |

Colours are a palette name or `#hex`: `paper white sand green teal blue
violet rose amber orange steel slate ink`. Colour by role: same role, same
colour.

`s.group(name, [ids])` makes a name usable wherever an id list is accepted.

## 4. Platforms and zones

`s.platform(id, { x, y, w, d, h, color, label })` is a large slab (a board, a
site, a data centre floor) that other things stand on with `on: id`. `label`
is painted along its front edge. Showing a platform does not show what stands
on it; put them in a group.

`s.zone(id, { x, y, w, d, label })` is a dashed, tinted outline on the floor
for marking an area ("inside the company"). It draws under everything.

```js
s.platform('board', { x: 0, y: 0, w: 9, d: 5, label: 'MAINBOARD' });
s.chip('cpu', { on: 'board', x: 1, y: 1, w: 1.5, d: 1.5, text: 'CPU' });
s.chip('net', { on: 'board', x: 5, y: 1, w: 1, d: 1, label: 'NET' });
s.link('bus', 'cpu', 'net');                // on a platform a link is a flat trace
s.group('pc', ['board', 'cpu', 'net', 'bus']);
```

## 5. Links

`s.link(id, fromId, toId, opts)` joins two objects. It leaves from the middle
of the edge that faces the other object, runs along the grid with rounded
corners, and ends in a small plug. Several links on the same edge are spread
out automatically.

| opt | default | |
|-----|---------|--|
| `a`, `b` | automatic | force the edge used at each end: `'x+'`, `'x-'`, `'y+'`, `'y-'` |
| `via` | | explicit corner points `[[x, y], ...]` in cells |
| `color`, `width` | dark grey, 3.6 | |
| `dashed` | false | optional or asynchronous connection |
| `style` | `'cable'` on the floor, `'trace'` on a platform | |

Both ends must stand on the same surface. To join something on the floor to
something on a platform, link to the platform itself.

## 6. Step fields

Card:

| field | |
|-------|--|
| `label` | 1-3 words, shown in the step rail |
| `kind` | tag in the card corner (Concept, How it works, Recap, ...) |
| `title` | required |
| `body` | required, HTML string of one or two `<p>`; `<b>` for terms, `<code>` for literals |
| `insight` | one sentence, shown in a tinted box |
| `table` | `{ head: ['A', 'B'], rows: [['..', '..']] }` |
| `compare` | two side-by-side cards: `[{ title, items: [..] }, { title, items: [..] }]` |
| `code` | plain text, shown in a code block |
| `checklist` | array of strings with ticks (recap) |
| `goal` | number or array: which goal(s) this step ticks, 1-based |

All card strings except `title`, `label`, `kind` and `code` are inserted as
HTML: write `&lt;` and `&amp;` for literal `<` and `&`.

Scene:

| field | |
|-------|--|
| `add` | ids to reveal; they stay for all later steps |
| `remove` | ids to take away from this step on |
| `show` | replaces the whole visible set (rarely needed) |
| `focus` | ids the camera frames; default is everything visible |
| `hot` | ids to highlight with a glow and a pulsing ring |
| `dim` | `true` fades everything that is not hot, flowing or called out |
| `flows` | things travelling along links; see below |
| `callouts` | `{ id: 'short note' }` pills above objects, for this step only |
| `act` | `{ id: 'name' }` or `{ id: ['a', 'b'] }`: what an object does during this step; see Motion |

Flows. Each entry is one looping packet:

| form | what it does |
|------|--------------|
| `'linkId'` | a dot running along one link, from its `from` to its `to` |
| `{ on: 'linkId', label: 'GET /cart' }` | a labelled pill instead of a dot |
| `{ path: ['a-b', 'b-c', 'c-d'], label }` | **one** packet travelling the whole chain; list the links in travel order |
| `reply: 'text'` | after arriving, the packet comes back along the same route carrying this text (ask, then answer) |
| `reverse: true` | flip the whole trip: `to` to `from` on one link, last link to first on a `path` |
| `tone: 'bad'` or `'good'` | red or green packet, for a rejection or a success |
| `shape: 'doc'`, `'coin'`, `'mail'` | the packet is a small document, coin or envelope instead of a dot (a `label` then rides above it) |
| `count: 3` | a stream of several packets on the same route (not with `reply`) |
| `{ from: 'a', to: 'b', shape, label }` | no link needed: the thing is tossed in an arc from one object to another (a payment, a hand-over) |
| `dur` | milliseconds per trip |

Whenever a packet reaches an object, that object reacts with a small bump
and a ring (red and a shake for `tone: 'bad'`), so arrivals are visible
without any extra work.

For a request passing through several systems use one `path` flow, not one
flow per link: separate flows loop independently and do not read as a single
journey. Use real example values as labels ("BUY 100 ABC"), about 20
characters at most.

Steps are cumulative, so jumping to any step (or opening `#/4` directly)
gives the right picture.

## 7. Motion

Three layers of movement come for free; the fourth is yours to direct.

1. **Page load.** Header, title, cards and step rail slide in in sequence,
   then the objects of step 1 drop onto the floor one after another and the
   camera eases in. Nothing to configure.
2. **Entrances.** Anything a step adds drops in with a small bounce and
   lands with a ring; cables draw themselves from one end to the other
   after their objects have landed.
3. **Idle life.** Every object moves a little on its own, so the scene is
   never frozen:

   | prop | idle motion |
   |------|-------------|
   | server, router | status lights blink; the router also radiates from its antennas |
   | database | the ring on the top disk turns |
   | laptop, monitor | lines are typed on the screen, the cursor blinks |
   | browser | the address bar loads, the hero block pulses |
   | phone | the button pulses |
   | chip | the lid glows softly |
   | cloud, person, stack | floats or breathes |
   | queue | the belt runs and parcels ride along it |
   | building | windows switch on and off |
   | doc | lines are written |
   | gear | turns |
   | coins | the top coin of the short stack hops |
   | zone | the dashed outline crawls |

4. **Acts.** A step's `act` says what an object is doing *in that step*.
   This is where the scene tells the story beyond "a packet moved":

   | act | what the reader sees | use it for |
   |-----|----------------------|-----------|
   | `busy` | spinner badge above; its idle motion speeds up (lights, gear, belt, disk) | working on something right now |
   | `ok` | green tick badge pops, green glow | accepted, saved, verified |
   | `fail` | red cross badge, one shake, red glow | rejected, error |
   | `alarm` | red "!" badge, repeated shaking, pulsing red glow | incident, limit hit, something needs attention |
   | `shake` | shakes every couple of seconds | unstable, contested, "no" without a badge |
   | `bounce` | hops | "look here", ready, next up |
   | `sleep` | "z z Z" drifts up, dimmed, idle motion stops | waiting, idle, standby |
   | `off` | greyed out, completely still | down, removed from service |
   | `emit` | rings spread across the floor | broadcasting, notifying everyone |
   | `ring` | buzzes and emits rings | a phone or person being notified |
   | `unlock` | (lock only) the shackle lifts, keyhole turns green | access granted |

   ```js
   act: { oms: 'busy', cash: 'ok' }            // ids or group names
   act: { app2: 'off', lb: ['busy', 'emit'] }  // several on one object
   ```

   Acts last for that step only. Links, zones and platforms cannot act.

Directing it well:

- Give most steps one act and one flow. A step with neither is a still
  picture; a step with five things moving has no subject.
- Pick the act that matches the sentence on the card: "checks the balance"
  is `busy`, "the order is refused" is `fail` plus a `tone: 'bad'` packet,
  "the app is told" is `ring`.
- Vary it across the lesson. If every step is a labelled packet on a cable,
  swap some for a `shape`, an arc (`from` / `to`), a `count` stream, or an
  act with no flow at all.
- Space pauses everything; `prefers-reduced-motion` turns it all off.

## 8. Layout recipe

1. Put the main flow in one row along `x`, pads 3.5 cells apart (a 2-cell
   pad plus a 1.5-cell gap, which leaves the cable and its packet visible).
2. Side characters (a store the main flow consults, a second server) go 3.5
   cells away along `y`, lined up with the object they belong to.
3. Keep rows and columns exact: objects in a row share the same `y`, objects
   in a column share the same `x`. Ragged positions are the most visible
   kind of sloppiness in an isometric scene.
4. Tall props (server, building) go behind or beside short ones, not in
   front of them (not at larger `x + y` within about 2 cells).
5. 5 to 9 props. If the scene needs more, it is two lessons.
6. Render, look, adjust. Two passes are normal.

## 9. Troubleshooting

- **Red banner**: read it; it names the step and the id. Common causes: a
  typo, `hot` / `flows` / `focus` on something no step has added yet, or an
  object that no step ever shows.
- **An object is drawn over one that should be in front**: objects are
  ordered by the surface they stand on, then by `x + y`. Give the one that
  should be on top a larger `order` (compare with the neighbour's
  `(x + y + (w + d) / 2) * 40`), or a higher `layer`.
- **A badge and a callout crowd each other**: the callout already moves up
  to make room; shorten its text or drop one of the two.
- **A cable runs under or through a pad**: force other edges with `a` / `b`,
  or route it with `via`.
- **Packet goes the wrong way**: check how the direction is chosen before
  reaching for `reverse`. A single link runs from its `from` to its `to`: if
  that is not the usual direction of traffic, swap them in `s.link`. A
  `path` ignores each link's `from` / `to`: it starts at the end of the
  first link that the second link does not touch, so list the links in
  travel order. `reverse: true` flips the whole trip; use it only for a
  one-off trip back along the same route, and never together with a
  reordered `path`, because the two cancel out.
- **Pad label too small**: shorten it, or widen the pad (`w: 3`).
- **Scene looks small**: pads are too far apart; pull them in to 3.5 cells.

## 10. Adding a prop

Only when nothing in the table fits. Props live in the `PROPS` object in the
engine; each is `draw(g, x, y, z, w, d, o)` drawing inside the given
footprint (pixels) and returning its height. Build from the kit, which is
what keeps the look consistent:

- `prism(g, outline, z, height, colour)`: an extruded shape with shaded
  walls, a top face and a light rim. Outlines come from
  `rr(x, y, w, d, radius)` (rounded rectangle) or `disc(cx, cy, r)`.
- `face(g, plane, outline, fill)` and `stroke(g, plane, points, colour,
  width)`: flat details on a plane. Planes: `Top(z)`, `Wy(y)` (the wall
  facing lower left; coordinates are x and height), `Wx(x)` (the wall facing
  lower right; coordinates are y and height).
- `txt(g, string, P(x, y, z), M_X | M_FRONT | M_SIDE, size, fill)`.

Draw back to front, lowest first. Give it rounded corners, one or two small
details on a visible wall (a slot, a light, a line of text), and no
outlines: edges come from the difference in shade between faces. Then look
at it rendered next to the existing props before using it.

Give it some idle life with the ready-made classes (pass `{ cls: '...' }`
to `face` / `stroke`, or wrap parts in `el('g', { class: '...' }, g)`):
`led` and `caret` blink, `pulse` and `glow` fade, `float` drifts up and
down, `hop` jumps now and then, `type` and `load` draw a stroke (add
`pl: 1`), `spin-dash` turns a ring.

## 11. Courses

A course is a folder of self-contained HTML pages plus one description file.
No web server is needed to build, check or read it.

```
my-course/
  course.json         the course, described once (you write this)
  index.html          generated by scripts/sync_course.py
  01-taints.html      a lesson: you write its LESSON block, the script does the rest
  02-affinity.html
```

**course.json**

```json
{
  "id": "k8s-scheduling",
  "brand": "Kubernetes, visually",
  "brandSub": "Scheduling",
  "title": "How pods find a node",
  "summary": "One or two sentences on what the course covers.",
  "lang": "en",
  "accent": "#326ce5",
  "crumbs": ["Kubernetes", "Scheduling"],
  "style": "A pod is a block, a node is a server, the scheduler is a gear. GPU things are violet. Refused traffic uses tone bad.",
  "chapters": [
    { "title": "Steering pods", "lessons": [
      { "file": "01-taints.html", "summary": "One line for the index card." },
      { "file": "02-affinity.html", "summary": "One line for the index card." }
    ] }
  ]
}
```

| Field | Meaning |
|---|---|
| `id` | short and unique; the reader's progress is stored under it |
| `brand`, `brandSub`, `accent`, `lang`, `crumbs`, `theme` | written into every lesson, replacing whatever the lesson sets |
| `title`, `summary` | shown on the index page |
| `style` | notes for whoever writes the next lesson: object and colour conventions. Not used by the script |
| `chapters` | ordered; or a flat `lessons` list. The order is the course order |
| lesson `file` | file name next to `course.json` |
| lesson `summary` | the line on the index card |
| lesson `title`, `steps`, `minutes` | optional overrides; normally read from the lesson itself |

**The sync script**

```
python3 scripts/sync_course.py my-course            # rewrite the pages
python3 scripts/sync_course.py my-course --check    # report drift, exit 1 if any, write nothing
```

For each lesson it keeps the block between `LESSON START` and `LESSON END`
and rebuilds the rest of the file from the current `assets/template.html`.
It fills the `COURSE LINK` block that follows the lesson with the course
values and the links (index, previous, next), and regenerates `index.html`
from `assets/course.html`. It needs `node` to read each lesson's title and
step count; without node, give `title`, `steps` and `minutes` per lesson in
`course.json`. It prints a note when a lesson's own brand, accent or lang
differs from the course's (the course wins) and lists HTML files in the
folder that are not in `course.json`.

Never edit the `COURSE LINK` block or `index.html` by hand; change
`course.json` and run the script.

**What a lesson gains inside a course**

- a course menu on the left lists every lesson, by chapter, with the
  reader's progress (done, "step 3 of 7", not started) and a link to the
  index, so the reader moves between lessons without going back to it.
  On a wide screen (1440px and up) it is pinned open. Below that it
  collapses to a strip of ticks, one per lesson, that opens the full menu
  on hover. On a phone it is a drawer. The button at the left of the top
  bar pins or unpins it (opens the drawer on a phone); the choice is
  remembered. The brand also goes back to the index;
- on step 1 the back arrow goes to the previous lesson;
- the last step offers the next lesson, or "Back to course" on the last one;
- progress is saved as the reader steps through: furthest step reached, and
  done once the last step is seen.

**Progress without a server.** Progress is kept in the browser's
`localStorage` under `vw:<id>`, keyed by lesson file name. Pages opened
straight from disk may not share storage with each other, so in that case
the pages also pass the progress along in the links between them (a `p=`
value after the `#`). It follows that from disk the index is up to date
when the reader arrives through the page's own buttons; the browser's Back
button may show the index as it was. On a published site storage is shared
and nothing is added to links. Renaming a lesson file forgets its progress.

**Editing one lesson later.** Read and change only the block between the
`LESSON START` and `LESSON END` lines (find them with grep; the block is
about 100 lines of a file that is mostly engine), then run the sync script.
