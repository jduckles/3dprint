# 3dprint

A small static home for 3D printing tools: two box configurators we built
(with [ReplicAD Studio](https://studio.replicad.xyz/)), a shelf of links worth
bookmarking, a laser cutting section, and sprint notes for growing all of it.
No build step, no dependencies.

## Run locally

Open `index.html`, or serve the folder:

```sh
python3 -m http.server 8000
```

## Layout

```
index.html                  landing page: configurators, shelf, laser cutting
tools/
  simple-sliding-box.html   sliding box configurator (ReplicAD Studio embed)
  sliding-lid-box.html      sliding lid box configurator (ReplicAD Studio embed)
ROADMAP.md                  work sprints
```

The configurators are standalone pages: each embeds a shared ReplicAD Studio
model in a full-viewport iframe, so they work as-is offline-from-this-repo
(they do need internet for the Studio embed itself).

## Adding a tool

1. Drop the static HTML file in `tools/` (self-contained, or an iframe embed
   like the existing ones).
2. Add a card for it in the "Our tools" grid in `index.html`.
3. Commit. GitHub Pages picks it up on the default branch.

For an external link, just add a card to the shelf grid.

## Roadmap

See [ROADMAP.md](ROADMAP.md). Sprints are curated in the open: candidates are
listed there as open questions, not promises.