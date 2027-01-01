# Roadmap

Short work sprints. Each sprint has a goal, a short task list, and a done
condition. Curate together; cut anything that doesn't earn its place.

## Sprint 0 — Scaffold ✅ done

- [x] Landing page with configurators, tool shelf, and roadmap
- [x] Two box configurators (ReplicAD Studio embeds) hosted as static pages
- [x] GitHub Pages hosting

## Sprint 1 — Curation pass

Goal: a shelf we actually trust, not a pile of bookmarks.

Tasks:

- [ ] Revisit every link on the shelf; drop anything stale or redundant
- [ ] Research candidates and decide keep/cut:
  - [ ] Gridfinity ecosystem: gridfinity.xyz, openGrid, other bin generators
  - [ ] Slicer/profile references (Orca/Prusa slicer docs, profile databases)
  - [ ] Calibration test generators (flow, temperature towers, vibration)
  - [ ] Filament data references (strength, heat deflection, food safety)
  - [ ] Laser cutting: generator tools beyond MakerCase, kerf and material
        settings references, cut-list workflows
  - [ ] Snap-fit calculators beyond snapfit.nl (e.g. BASF Snapfit app)
  - [ ] Print-farm / maintenance checklists worth adopting
- [ ] Keep the taxonomy small: add a directory category only when a sprint has
      two or more tools for it
- [ ] Write one-line "why keep this" notes for each promoted tool

Done: Bench picks and directory updated, keepers documented, rejects removed
or listed as rejected.

## Sprint 2 — First homegrown configurator

Goal: one tool we built ourselves, in the same static style as the boxes.

Tasks:

- [ ] Pick the first build (candidates: cable organizer, snap-fit enclosure
      using snapfit.nl notches, labeled bin set, wall-mount plate)
- [ ] Model it in ReplicAD Studio with named parameters
- [ ] Share as an embeddable page; wrap it like `tools/*.html`
- [ ] Add a card to `index.html`

Done: tool live on the site with a working export.

## Sprint 3 — Printer care toolkit

Goal: keep the printer cruising with small, useful artifacts.

Tasks:

- [ ] Maintenance checklist page (weekly/monthly, per printer)
- [ ] Calibration print pack: one STL set covering flow, temp, retraction
- [ ] Optional: filament inventory tracker as a simple static page or CSV

Done: checklist and print pack published; fleet knows what to run first.

## Ongoing — Hosting experiments

- [ ] Try self-hosting Layerling on a home server (it's AGPL and meant for it)
- [ ] Watch SolidCraft's web build and MCP story for agent-driven part generation
- [ ] Decide whether a custom domain is worth it