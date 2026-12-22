---
name: visual-walkthrough
description: "Build a stepped, visual explainer page - one isometric scene that grows and animates as the reader clicks through about 5-10 short steps, with a step card, a \"you'll learn\" checklist and a step rail - as a single self-contained HTML file. Use this whenever the user wants to demo, guide, teach or onboard someone on how something works - \"làm trang demo / guide / tài liệu học\", \"giải thích trực quan\", \"visualize how X works\", \"interactive tutorial\", \"learning material\", \"walkthrough\", \"explainer như os-visualized\" - for a system, architecture, request flow, business process or concept, even if they only say \"explain this visually\" or \"make something I can present step by step\". Not for static diagrams, slide decks, dashboards or long written docs."
---

# Visual walkthrough

Produces one HTML file: on the left a single isometric scene, on the right a
short step card. Each click reveals a little more of the scene, moves the
camera, and animates what the step is about. The reader never loses their
place because the picture is the same picture the whole way through; it only
grows.

Everything mechanical (layout, themes, camera, animation, keyboard, mobile,
validation) lives in `assets/template.html`. A second file, `assets/course.html`,
is the index page for a course of several lessons, and
`scripts/sync_course.py` keeps a course's pages consistent (see Courses). Your work is the lesson: what to
show, in what order, in how few words.

## Why this format teaches well

Keep these in mind; they decide every design question that follows.

- **One world, revealed in layers.** A new diagram per step makes the reader
  re-orient each time. One scene that accumulates lets them attach each new
  idea to something they already placed.
- **One idea per step, and the picture changes with it.** If a step's text
  changes but the scene does not, the step is either two steps merged or text
  that belongs elsewhere.
- **Show the motion, then name it.** A packet travelling along a wire explains
  "the browser asks DNS" before the sentence is read.
- **Promise, then tick.** The goals list tells the reader what they will get
  and shows it being delivered, which is what keeps people clicking.
- **Short.** A card is read in ten seconds. Depth comes from more steps or a
  follow-up lesson, never from longer cards.

## Workflow

### 1. Pin down the lesson

From the request and any material given (code, docs, a system you can
inspect), settle: who is the reader, what should they be able to say after
the last step, and what is the one scene. If the material is a real system,
read it first; a walkthrough that is confidently wrong is worse than none.
Ask the user only if the audience or scope is truly unclear.

When the lesson describes a real system, hold every hop to evidence:

- **Trace each hop to a source.** Code you read (file:line) or a document
  you read. For the parts outside the repo (a partner's system, the
  exchange, a vendor core) find and read the partner's or the business's
  documents first (ask the user where they are, check connected drives);
  do not fill the gap from general knowledge. What is still inferred is
  said to be inferred on the card ("chưa xác minh", "suy luận").
- **Do not draw what you have not confirmed.** A consumer, topic or
  callback that exists in code is not proof that it still carries this
  flow. Leave it out, or draw it `dashed` with a one-line note on the card
  saying what is unverified. Never describe a mechanism (who holds money,
  who checks what) you have not read.
- **Asynchronous events start at their origin.** A fill comes from the
  exchange, a webhook from the partner, a status change from whoever owns
  the state. The packet starts there and passes through every relay; it
  does not appear out of the middle system.
- **Use the names the reader uses.** Code carries legacy and internal
  names (an old company name, a codename, a package prefix). Keep them out
  of titles, cards, labels and summaries; ask the user for the current
  name when unsure. Write such rules into the course `style` once learned.

Write the lesson in the language the user is writing in (set `lang`
accordingly; `vi` and `en` UI strings are built in).

### 2. Outline before building

Draft this table and check it against the rules below before writing code.

| # | label | kind | the one idea | what changes in the scene | goal ticked |
|---|-------|------|--------------|---------------------------|-------------|

- About 5 to 10 steps, counting the opening overview and the recap. If
  the user asks for "about N steps", N is the total; when their N hops do
  not fit, merge two hops rather than dropping the overview or the recap,
  but never merge two hops that happen one after the other into one step
  (see the next rule): add a step instead. Past about 10 steps the topic
  becomes several lessons linked with `next`.
- **Order in the picture = order in reality.** The engine has no delays:
  every flow in a step starts at once and loops on its own, so two flows
  in one step read as "these happen at the same time". For work that is
  sequential in the code (fetch A, then split, then send lot 1, then lot
  2) either give each part its own step, or use one `path` flow that
  travels the chain in order. Put several flows in one step only when the
  things really run concurrently. Add a column to the outline, `seq/par`,
  and check each row against the code.
- 3 to 5 goals, phrased as things the reader will know ("Why traffic enters
  through one front door"), each ticked by exactly one step. A step may tick none (the recap never does).
- Step 1 sets the stage: the main objects, nothing moving yet.
- Middle steps each add or light up something and usually run a flow.
- The last step is a `Recap`: whole scene in view, a `checklist` of the 3-4
  takeaways, no new idea.
- `kind` is a short tag that tells the reader what sort of step this is:
  Concept, How it works, Example, Pitfall, Try it, Recap. In Vietnamese:
  Khái niệm, Cách hoạt động, Ví dụ, Lưu ý, Thử ngay, Tóm tắt.

### 3. Design the scene

Think of a table top seen from above at an angle, with a few recognisable
objects standing on labelled pads and cables between them. The engine has a
library of detailed objects (server, database, phone, laptop, router,
building, person, coins, lock, queue and more); every object in the scene
is one of them. Pick the object the reader would recognise for each role
rather than a generic block, and never draw plain boxes by hand: flat
unlabelled boxes are exactly what makes a diagram look machine-made.

- 5 to 9 objects. More than that and nothing stands out.
- Main flow in one straight row, back-left to front-right, evenly spaced.
  Side characters line up exactly with the object they belong to.
- Each object's name goes on its pad `label`. Nothing floats above objects
  except a step's `callouts` and moving packets.
- **Zones** (one per owner: company, partner, exchange) are centred on the
  props they contain: the same margin, at least 0.75 cell, on all four
  sides of the outermost pads. Compute the zone from the pads' `x, y, w,
  d` rather than eyeballing it. Leave at least 1 cell of floor between two
  zones, and keep the zone label (painted along its front edge) clear of
  any pad and cable.
- **Cables stay apart.** Two cables never run side by side closer than
  1 cell, and a prop with several cables takes each on a different edge
  (`a` / `b`) so a reader can tell which cable goes where. A cable never
  passes through another pad or through a zone label; route it with
  `via` around the outside.
- Colour by role, not decoration.
- Abstract topics work too. A process becomes stations with a token moving
  between them; an approval chain becomes people and documents; a
  permission model becomes zones with things inside.

Then direct the motion. Objects already move a little on their own and
arrive with a drop and a bounce; what each step adds is the *event*: a
packet or document travelling, a coin tossed from one object to another, a
server turning busy, a request refused with a shake and a red cross, a
phone buzzing. For each row of the outline, write down what moves and what
reacts, and vary it from step to step. A lesson where every step is "a
labelled dot runs along a cable" reads as a slideshow.

Read `references/scene-api.md` now: it lists every object, the grid, links,
the step fields, the motion vocabulary (`flows`, `act`) and a layout recipe.

### 4. Build

Copy `assets/template.html` to the output file. Replace only the block
from the `LESSON START` comment line to the `LESSON END` comment line with
your `window.LESSON`. Leave the styles and the engine alone. If no
object in the library fits a role, first reconsider (a `block` or `chip`
with a short `text` covers most abstract components); add a new one only
as described in "Adding a prop" in the API reference.

Card writing rules:

- `title`: a statement, not a topic ("One front door, many servers", not
  "Load balancing").
- `body`: one or two `<p>`, four to five lines on the card (about 45 English
  words or 280 characters in any language). Bold each new term once, where
  it is introduced.
- At most one supporting block per step: `insight` (one sentence that reframes
  or gives the why), `table` (2-5 rows, two or three columns), `code` (a few
  lines), or `checklist` (recap only).
- Use the reader's words. No term appears on a card before the step that
  introduces it.
- The lesson `summary` (and `title`) are inserted as plain text: no HTML,
  no Markdown, no `<code>`. Write file names and endpoints as plain words.
- A `table` must fit the card width at 1280 x 800. Every column wraps, but
  a tall first column is hard to scan: keep it to about 20 characters, use
  two columns where possible, and move long text to the body instead.
- Flow semantics, so packets go the right way: a single-link flow runs
  from the link's `from` to its `to`; a `path` runs from the free end of
  the first listed link to the free end of the last; `reverse: true`
  flips the whole thing. Prefer listing links in travel order over
  `reverse`, and choose each link's `from`/`to` as the usual direction of
  traffic.

### 5. Look at it, critically

Open the file in a browser and walk every step. This is not optional:
alignment and overlap problems in an isometric scene only show when
rendered, and they are what separates a page people trust from one that
looks generated. Take a screenshot of each step and zoom in on the scene.

Errors first: a red banner at the top lists lesson errors (unknown ids,
something used before it is shown, objects never shown). Fix until it is
gone. `window.__lesson.errors` gives the same list from the console.

Then judge each step against this bar, and fix what fails before moving on:

- **Alignment**: rows are straight and evenly spaced; cables leave from the
  middle of an edge and do not run under a pad or through an object.
- **Nothing collides**: no object hides another's label; callouts do not
  sit on packets or on each other; nothing important is cut by the edge of
  the stage.
- **Legible**: every pad label can be read at normal zoom. If one shrank to
  fit, shorten the wording.
- **The picture matches the words**: the highlighted object is the one the
  card is about, and packets travel in the direction the text says. Do not
  judge direction from a still screenshot: for each step, read each
  `.pkt` element's `transform` twice about 300 ms apart (Playwright or
  the console) and confirm it moves from the source prop's anchor
  (`window.__lesson.ents.get(id).anchor`) towards the target's. Do this
  for every flow with `reverse` or `reply`.
- **Order and origin**: steps with more than one flow show things that
  really happen at the same time; every asynchronous event starts at the
  system that originates it.
- **Zones and cables**: zones are centred on their props and separated by
  floor; no two cables run close and parallel; each label reads on its
  own.
- **Evidence**: every hop on a card is backed by code or a document you
  read, inferences are labelled as such, unverified links are dashed, and
  no legacy or internal names appear in the text.
- **Something happens**: every step has motion that carries its point (a
  flow, an `act`, or both), and the lesson does not repeat the same
  labelled-packet-on-a-cable in every step. Reload once and watch the page
  build itself; step through and watch each arrival.
- **Size**: on step 1 and the recap the scene fills most of the stage. If it
  looks small, the pads are too far apart.
- **Card**: fits without scrolling at 1280 x 800; title wraps to at most two
  lines.
- Toggle the theme once and narrow the window to phone width once.

If no browser tool is available, say plainly in the reply that the page was
not rendered or visually checked.

### 6. Deliver

Give the user the file. If the session can publish artifacts and the page is
meant to be shared, publish it. Mention the controls in one line: arrow keys
step, Space pauses, each step has its own URL (`#/3`).

## Courses

A course is a folder of self-contained pages: `index.html` (the list of
lessons with the reader's progress) and one HTML file per lesson, each
with a course menu on the left for moving between lessons. Every
page works when opened straight from disk, so no web server is involved,
at build time or for the reader.

What keeps the pages looking like one product is that the course is
described once, in `course.json`, and `scripts/sync_course.py` writes that
into every page. Do not hand-copy brand, colours or links between lessons.

1. Plan the whole course first: 3-8 lessons, each one a single scene, with
   a title and a one-line summary.
2. Write `course.json` (format in "Courses" in `references/scene-api.md`):
   id, brand, accent, lang, and the ordered list of lesson files. Put the
   course's visual conventions in its `style` field in a sentence or two:
   which object stands for which kind of thing and which colour means what
   ("a pod is a block; GPU things are violet; refused traffic is red").
   Read `style` before writing each lesson and follow it, so that the same
   thing looks the same in lesson 1 and lesson 6.
3. Build and check each lesson as a normal single lesson. In its LESSON
   block leave out `brand`, `accent`, `lang`, `next` and `course`: the sync
   script supplies them.
4. Run `python3 scripts/sync_course.py <course-dir>`. It rebuilds every
   lesson around its LESSON block from the current template (same engine
   and styles everywhere), stamps the course values and the previous / next
   / index links, and generates `index.html` with each lesson's real title,
   step count and minutes.
5. Open `index.html`, start a lesson, step to the end, and confirm the
   lesson is marked done in the course menu on the left of the lesson and
   on the index. Check the menu once at each size: pinned on a wide
   window, ticks that open on hover at about 1280px, a drawer on a phone.

Later changes:

- **Editing one lesson**: the lesson is the ~100 lines between the
  `LESSON START` and `LESSON END` comment lines; the rest of the file is the
  engine. Find the markers (grep), read and edit only that block, then run
  the sync script. Never load or rewrite the whole file.
- **Adding or reordering lessons**: add the file, list it in `course.json`,
  run the sync script; the links and the index follow.
- **After the skill's template changes**: run the sync script on existing
  courses to bring them up to date. `--check` reports drift without writing.

## Variations

- **Course of several lessons**: see "Courses" below.
- **Brand colours**: set `accent` to the brand's primary colour. If a brand
  skill exists for the organisation, follow it for the accent and wording.
- **Live demo of a product flow**: same format; the scene is the systems the
  flow touches and each step is one hop, with real example values in the
  packet labels.