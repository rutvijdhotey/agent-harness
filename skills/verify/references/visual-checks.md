# Visual & Diagram Verification Reference

Use this reference whenever a change touches Mermaid diagrams, HTML/CSS, or interactive UI.

## 1. Mermaid Diagram Verification (Light & Dark Mode)

Never assume a Mermaid block renders cleanly from source text alone.

1. **Render locally in both themes:**
   - If the repo has a render script (e.g., `scripts/render_diagrams.py` or `npm run render-diagrams`), run it.
   - Otherwise, render via Mermaid CLI (`mmdc -i diagram.mmd -o out-light.png -t default` and `-t dark`) or a minimal local HTML page loaded in headless Chrome/Chromium (`--headless --screenshot`).
2. **Inspect the actual PNGs** (using an image-reading tool or browser view):
   - No syntax error banners or fallback raw text.
   - No clipped node labels, overlapping arrows, or unreadable edge labels.
   - Text and arrows have clear contrast in **both** light and dark modes (watch for hardcoded dark fills or dark text without theme-safe styling).
   - Diagram fits cleanly without extreme horizontal stretching.
3. **Clean up temporary render outputs** (or keep them in a scratch/artifact directory) so untracked PNGs are not committed accidentally.

## 2. Web / UI Visual Verification

1. **Start or point to the live view:** run the local dev server (or open the static HTML build) and navigate to every affected route/component using a browser tool or subagent.
2. **Check key states:**
   - Default populated state
   - Empty / loading / error states (when touched)
   - Desktop and narrow/mobile viewport widths (check for horizontal overflow or clipped controls)
   - Light and dark theme (if the app supports both)
3. **Inspect runtime health:**
   - Zero unexpected browser console errors or uncaught exceptions.
   - No failed (`4xx`/`5xx`) network requests caused by the change.
4. **Inspect screenshots:** verify alignment, spacing, typography, focus rings, and interactive feedback (hover/click/modal/toast) before calling UI work done.

## 3. Promoting Manual Checks to Reusable Scripts

If you run a multi-step visual or smoke check twice in a repo:
- Add a small script under `scripts/` (e.g., `scripts/verify_diagrams.py` or `scripts/smoke_check.sh`) or a `Makefile` / `package.json` target.
- Make it exit non-zero on failure with a clear message pointing to the offending file or URL.
- Reference it in the repo's verification docs so every future agent runs the exact same check.
