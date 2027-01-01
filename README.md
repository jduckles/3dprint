# 3dprint

A small static home for 3D printing tools: two in-browser box configurators by
Billiam ([Printables](https://www.printables.com/@Billiam)), embedded as static
[ReplicAD Studio](https://studio.replicad.xyz/) pages, a curated directory of
links, and sprint notes for growing all of it. No build step, no dependencies.

The models in `tools/` are Billiam's published customizers, hosted here
unchanged; credit and download links stay on the page and in each card.

## Run locally

Open `index.html`, or serve the folder:

```sh
python3 -m http.server 8000
```

## Layout

```
index.html                  landing page: bench picks, configurators, directory
tools/
  simple-sliding-box.html   "Parametric Box with Lid" customizer (Billiam, Printables)
  sliding-lid-box.html      "Parametric Sliding Lid Box" customizer (Billiam, Printables)
previews/
  render.py                 STL -> wireframe PNG renderer (numpy, matplotlib)
  box-with-lid.png
  sliding-lid-box.png
ROADMAP.md                  work sprints
```

Each configurator is a standalone page: a full-viewport iframe around a shared
ReplicAD Studio model. It needs internet for the Studio embed itself.

## Curation scheme

The page has two zones, and sprints move tools between them:

- **Bench picks** — short list at the top (keep it ≤ 5), each with a one-line
  "why". This is the output of a curation sprint: the tools that earn the spot.
- **Directory** — everything else, dense one-line rows grouped by category:
  *Storage & organization*, *CAD & modeling*, *Laser cutting*. Add a category
  only when a sprint has two or more tools for it.

Tool statuses: **candidate** (research list in ROADMAP.md) → **listed**
(directory row) → **pick** (Bench picks). Rejects get removed or noted in the
roadmap so they don't get re-researched.

## Adding a tool

1. For a hosted tool: drop the static HTML in `tools/` (self-contained, or an
   iframe embed like the existing ones) and add a card under "Configurators".
   Keep attribution for anything not ours.
2. For a link: add one row to the right category in the directory.
3. Preview: render a wireframe PNG from an STL of the tool's output and put it
   on the card:

   ```sh
   python3 previews/render.py input.stl previews/<slug>.png   # needs numpy, matplotlib
   ```

   Previews are committed static images — no viewer JS on the site. STLs
   themselves aren't committed; they come from the configurator's export or
   the model's own code.
4. Commit. GitHub Pages picks it up on the default branch.

## Roadmap

See [ROADMAP.md](ROADMAP.md). Sprints are curated in the open: candidates are
listed there as open questions, not promises.