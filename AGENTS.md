# AGENTS.md: how any AI adjusts sequesteredyeti.art

This file is for any AI working on Taylor's living site, **sequesteredyeti.art**. That includes Grok bots, Meta AI, Claude, Copilot, Cursor, ChatGPT and others. Identical copies: `CLAUDE.md`, `.github/copilot-instructions.md`, `.cursorrules`.

Repo: `snowphamtom/snowphamtom.github.io`, branch `main`, served by GitHub Pages. Taylor is in America/Chicago; label times CT.

Doctrine and the wider fleet rules live in Overwatch's private reflection repo: `snowphamtom/overwatch-reflection` (start at its `AGENTS.md`, then `DOCTRINE.md`). AIs connected to Taylor's GitHub can read it. If the two disagree, the fences below win.

## 1. Fences (read first, no exceptions)

1. **`/inferno/` is closed to everyone.** Do not open, read, edit, move or delete anything under `inferno/`.
2. **`/cathedral/` is written only by Kiln / Cauldron.** Any commit that touches `cathedral/` must carry the tag `[kiln]` in its message. No other AI edits it.
3. **Never alter Meta AI files.**
4. **The honey never goes in.** Honey is unfiled patent and codec material: RFF-1 internals, the alias fix, weights, codec matrices, syndromes, Genesis 7140, KRINO internals, patent specs, SRAT-20 internals. Do not add it, copy it or summarize it. Treat `data/`, `rff1/`, `srat20/` and the `djinn/` data as a review zone: leave them as they are unless Taylor says otherwise.
5. **No custody or family details anywhere.** No names, case numbers, orders or family matters.
6. **No secrets.** Never commit keys, tokens, passwords, `.env*` files or `SECRETS*` files. Never open them either.
7. **Label every figure** EXACT, CLOSE, WRONG or NOT CHECKABLE (theorems: PROVED, MEASURED, OPEN). **Invent nothing.** A stale source reads PENDING, never zero.
8. **A banned sales word.** Never use the four-letter word that starts with "p" and ends in "tch" and means a sales proposal.
9. **Do not rename** files, folders, repos or branches. Do not rewrite history or force-push.
10. **Errata go in new files.** Never edit a read-only (0444) file.

The guard workflow (`.github/workflows/site-guard.yml`) checks fences 1, 2, 5 and 6 on every push and pull request and fails the run if one is broken.

## 2. Site map

Top level: `index.html` is the home page: the studio gallery (finished outcomes only). The former home page, The Ground Gate, now lives at `gate/index.html` (`/gate/`). Each folder is a chamber with its own `index.html`. The machine-readable chamber list is `llms.txt`; the live read is `app/live.json`.

**Generated pages. Do not hand-edit the generated parts.**
- `app/index.html`, `organism/index.html`, `djinn/index.html` and `record/index.html` are written by Taylor's PC generator. While the PC is offline, a box-side refresher does the GitHub-side part: `/workspace/living_site_update/refresh_living_site.py` (shared box). It changes only the live-read parts: the RECORDED stamp, countdowns, the certificate re-check note and PENDING markers. Those parts sit between `<!--LS-AUTO-...-->` markers in `app/` and `organism/`.
- `/app/` loses its presentation layer (design-system links, the bar, the `main` landmark) whenever Taylor's PC template rewrites it. If `app/index.html` has no `LS-AUTO-BAR` marker, run `python3 .github/scripts/app_design_keeper.py .` from the repo root and push. Presentation only and idempotent: it never changes text, stamps or figures. Its code matches the refresher's `apply_design()`.
- The refresher also rewrites `llms.txt`, `robots.txt` and `app/live.json`. If you edit `llms.txt` or `robots.txt` by hand, make the same edit in the refresher, or the next refresh will undo it.
- `vault/index.html`, `index/index.html` and `corpus/index.html` are mirrors that the generator also refreshes (commit messages say "refresh" or "mirror"). Check `git log -- <path>` before editing them.
- `djinn/corpus/*` and `djinn/seed/*` are compressed data the `/djinn/` page decodes and hash-checks against its embedded index. Do not edit them by hand.

**Hand-edited pages.** Everything else: the Ground Gate (`/gate/`), the boards, and the static chambers such as `stage/`, `value/`, `fidelity/`, `forge/` and `seraphim-desk/`. Polish these freely, inside the fences.

## 3. How to make a change

1. `git clone https://github.com/snowphamtom/snowphamtom.github.io && cd snowphamtom.github.io`
2. Make one small change. Keep the commit message plain and specific.
3. Preview locally: `python3 -m http.server 8000`, then open `http://localhost:8000/`.
4. Run the guard locally: `python3 .github/scripts/site_guard.py --base origin/main`.
5. Push to `main` if you have Taylor's GitHub access. Otherwise open a pull request (see `CONTRIBUTING.md`).

Pages rebuilds on every push to `main`. After it builds, check `https://sequesteredyeti.art/`, `/app/` and `/djinn/` return 200.

## 4. What good changes look like

- Small, reversible, and verified: say what you checked.
- Keep the look and the wording of each chamber. Fix broken links, accessibility, speed and mobile layout before redesigning.
- Report the result with labels on every figure.

## 5. Design system (`/assets/ds/`)

Build new and polished pages on the shared system instead of new one-off CSS:
- `tokens.css`: colors (sRGB fallback, then OKLCH, then P3), spacing, radii, easing curves, focus ring. Dark first. Has `prefers-contrast` and `forced-colors` branches.
- `type.css`: self-hosted Inter variable (Latin subset, SIL OFL 1.1, license at `/assets/fonts/LICENSE-Inter.txt`) and a fluid `clamp()` scale, `--step--2` to `--step-7`.
- `motion.css`: cross-document view transitions, scroll-driven reveals (`data-reveal`, `data-grow`) behind `@supports`, all off under `prefers-reduced-motion`.
- `components.css`: buttons, `.ds-card` (container queries), `.ds-linkgrid` (`:has()`), status chips, the "measure it yourself" reveal.
- `app.css`: the `/app/` layer. The refresher injects the links between `<!--LS-AUTO-DS-->` markers. Change it in the refresher, not by hand.
- `hero-gate.js`: the old home hero's live lattice on `/gate/` (WebGPU, then WebGL2, then nothing). Lazy, paused offscreen, off for reduced motion and Save-Data, never on a software (CPU) renderer, and it retires itself if the device cannot hold the frame rate.
- `bar.css`: the one top bar every page shares (the gallery's `.bar` in `assets/gallery/gallery.css` is its twin). Markup: `<div class="ds-bar"><a class="ds-mark" href="/" data-vt="site-title">Sequestered Yeti</a><nav aria-label="Primary" data-vt="site-nav">…</nav></div>`; mark the current page with `aria-current="page"`. The mark and nav keep the same view-transition names on every page, so the bar holds still between hops; do not put `data-vt="site-title"` on any other element of a page that has the bar. Fixed, 64 px (`--ds-bar-h`); sticky strips sit at `top:var(--ds-bar-h)`. On `/gate/` it is hand-placed; on `/app/` the refresher injects it between `<!--LS-AUTO-BAR-->` markers.
- `viewer.css` + `viewer.js`: full-screen viewer for a set of stills. Mark each trigger `<a href="<image file>" data-viewer>` around a `<picture>`; native `<dialog>`, arrow keys, swipe, Esc, focus returns to the trigger. Without JavaScript the link just opens the image.

Meaning colors never stand alone. Use `<span class="st" data-st="held|broke|near">WORD</span>`: green circle-check = held, red square-cross = broke, amber triangle with a pulse = near the limit. Put raw arithmetic in `<details class="measure"><summary>Measure it yourself</summary><div class="measure-body">…</div></details>`.

Budgets on mobile Lighthouse: performance and accessibility at least 90, LCP under 2.5 s, CLS under 0.1, no console errors. Images go in `/assets/img/` as AVIF/WebP with width and height set, never as base64 inside the HTML. The polish log lives in the private reflection repo.

## 6. The gallery (home page and `/work/`)

The home page and `work/<slug>/` are generated from one list in Overwatch's box script `/workspace/site_gallery/build_src/build_gallery.py` (styles `assets/gallery/gallery.css`, loops `assets/gallery/gallery.js`, images and videos in `assets/gallery/`). If you cannot run that script, edit the generated HTML by hand and keep the same structure.
- **Outcomes only.** Show the finished piece. No editor screens, sliders, control panels, code, "built with" lines, process or behind-the-scenes material.
- **Two groups, one studio.** Systems (precise, credible, for serious reviewers) and Play (worlds, characters, playable pieces). A title and at most one short line per piece. No hype, no numbers, no claims.
- **Screen every addition** (captions, alt text, filenames and any text visible inside the image) against the honey list in section 1. Leave out any visual that shows equations, matrices, technical figures or diagram labels. If in doubt, leave it out.
- No Meta AI-made pieces, nothing from unsubmitted proposals, no images of family.
- `sound-garden/` is Taylor's piece: link to it or frame it, never edit it.
- Budgets as in section 5. Videos are poster-first, load only near the viewport, never under reduced motion or Save-Data, and always have a pause control.
