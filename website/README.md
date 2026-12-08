# website

Static site for this study (Vite and TypeScript). It shows the paper's question and result, then our RWR and RL results, and one application: choose an algorithm, pick a random seed set, compare it with the true seeds and download a JSON record.

- Install and build: `npm ci && npm run build` (runs build/project_data.py to write public/data.json from validated results, then vite build into dist/).
- Check: `npm run check` (build/check_projection.py compares dist/data.json with claims.json and results/).
- Export check: `python3 tools/check_export.py <downloaded.json>`.
- Preview: `npm run preview` (binds 127.0.0.1).
- Base path: set `SITE_BASE` before building (default `./`).

UI-SPEC.md holds the design; UNSLOP_REVIEW.md the design review.
