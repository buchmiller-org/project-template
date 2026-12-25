# Project Template (`buchmiller-org`)

Lightweight static web starter template for standalone games, prototypes, and tools hosted at `https://buchmiller.org/<repo-name>/`.

## Starting a New Project From This Template

1. On GitHub, click **Use this template → Create a new repository** under `buchmiller-org`.
2. In the new repo’s **Settings → Pages**, set **Source** to **GitHub Actions** (leave Custom Domain blank so it serves at `buchmiller.org/<repo-name>/`).
3. Update:
   - `index.html`: `<title>`, `<meta name="description">`, heading, and summary.
   - `main.js`: set `STORAGE_PREFIX` to `'<repo-name>.'`.
   - `README.md`: replace this template guide with your project description.
4. *(Optional)* Put design docs in `docs/` (excluded from GitHub Pages) and older playable milestone builds in `archive/` (excluded from AI agent context via `.aiignore` + `AGENTS.md`).
5. When ready to list it on the main hub, add an entry to `buchmiller-org.github.io/projects.json`.

## Local Preview & Validation

```sh
python3 -m http.server 3000
python3 scripts/check.py
```
