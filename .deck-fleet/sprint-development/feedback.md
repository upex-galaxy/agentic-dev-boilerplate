# feedback for the kit

- CONFLICT: the production invocar topic said OpenCode and Codex "load the skill" by naming it in the prompt. Standard 2.1 says OpenCode `/name` and Codex `$name`. Corrected in the Detail topic (ES and EN), plus an implicit-invocation note.
- STANDARD: the phase map is hard-coded for 4 stations. With 5 phases it needs `repeat(5, 1fr)` in the route grid and an accent for the 5th tile.
- STANDARD: the folder tree CSS in the pilot assumes 5 nodes (connectors by nth-child, a last-child margin). It had to be adapted to the node count.
- STANDARD: a long skill name overflows the cover at 768 and 390 with `min(6.4rem, 12vw)`. `min(6.4rem, 9vw)` fits `/sprint-development` and keeps 1440 unchanged.
- STANDARD: the phone titlebar wraps the app name and "Example" letter by letter when the route string is long. Needs nowrap on `strong` and `small` and ellipsis on the route span.
- STANDARD: `.line > span` in the diff frame shrinks in flex at 390 and collides with the code. Needs `flex: none`.
- STANDARD: a new frame kind `deploy` was built from `.document` and `.entry` for the Vercel scenes (status chip changes per step).
- LESSON: `sum.py` in the kit tools crashes with IndexError when a problem string is a single word. I used a local summarizer.
- LESSON: `review.cjs` takes the two deck paths as arguments and prints JSON to stdout; it does not write /tmp/review.json.
- DOUBT: the production ES topics keep English eyebrows ("Stage 2 · implementation"). Copied as is per lesson 5; the section numbers (`.num`) were dropped as decorative.
- LESSON: the audit found the diff window route `demo / tests / profile` still showing (my grep was case-sensitive on `DEMO`). Fixed to `demo / pull / 184`, branch to `main`, the dead db route `staging / public` to `demo / data`.
- STANDARD: after the kit pilot changed (lessons 18 to 25 folded in), the deck was rebuilt from the new pilot (lesson 38). Header counter gap measured 12.6 px at 390 and 360, no truncation.
