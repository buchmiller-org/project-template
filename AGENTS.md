# Project Agent Instructions

## Architecture & Hosting

This repository is a standalone static web project hosted on GitHub Pages under `buchmiller.org/<repo-name>/`.

---

## Core Rules

1. **Static-Only by Default**
   - Prefer pure HTML, CSS, and JavaScript with zero build step. External libraries may be loaded via CDN (`<script>` / `<link>`).
   - If a project genuinely grows to need a bundler (e.g., Vite), update `.github/workflows/deploy.yml` accordingly and keep build artifacts (`dist/`) out of Git.
2. **Subpath Safety — Relative Intra-Repo Paths**
   - Served at `/<repo-name>/`, **not** at `/`.
   - Always use relative paths (`./style.css`, `./main.js`, `./assets/...`) for every file inside this repo so it works identically on `localhost` and GitHub Pages.
   - **Cross-repo hub link exception:** Links back to the main `buchmiller.org` hub intentionally use `href="/"` (or `/#workshop`, `/#lab`).
3. **Origin-Shared `localStorage` Namespacing**
   - Every repository under `buchmiller.org/<repo>/` shares the same browser origin and `localStorage` quota.
   - Always prefix keys with `<repo-name>.<key>` and wrap every read/write in `try...catch`.
4. **Ignore `archive/` During Active Development**
   - Older playable milestone builds may live in `archive/` so visitors can explore how the project evolved.
   - **Do NOT read, copy, or reference code from `archive/`** unless the user explicitly asks to inspect an archived milestone.
5. **Co-Located Design Docs (`docs/`)**
   - Keep GDDs, design notes, and session handoffs in `docs/`.
   - The deploy workflow strips `docs/` and all `*.md` files so internal notes are not published to GitHub Pages.
6. **Font Loading & Cache-Busting**
   - If loading Google Fonts, use HTML `<link>` + `preconnect` — never CSS `@import`.
   - After initial launch, bump `?v=<N>` on modified local `.css` / `.js` references so returning visitors do not mix fresh HTML with cached assets.

---

## Validation

Run before committing changes:

```sh
python3 scripts/check.py
```
