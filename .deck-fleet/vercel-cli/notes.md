# Notes: vercel-cli toggle update

Files changed: `packages/decks/vercel-cli/how-it-works.{es,en}.html` (cover only).

- Added the Explicit / Implicit toggle (`#m-exp`, `#m-imp`, `aria-pressed`, default Explicit) with CSS copied from the sprint-testing pilot, a disabled style included.
- Explicit prompts keyed by host name: Claude Code `/vercel-cli`, Codex `$vercel-cli`, OpenCode `/vercel-cli`, Pi `/skill:vercel-cli`. The old array was indexed and put "Usa vercel-cli ..." prose on Codex and OpenCode.
- Implicit sentence matches the skill description (verify a deploy is READY by commit SHA); the note names `/sprint-development` as verified caller (Stages 4 and 5).
- `SKILL.md` has no `disable-model-invocation`, so Implicit stays enabled.
- Switching the toggle keeps the selected logo. No slide or reveal added (28 slides in both languages).
- Detail topics: no invocation note names a host in prose; nothing to correct.

Verification: review.cjs parity true, no errors, 1440 pane area 0.55 and min font 16.7 px, 768 and 390 at least 12 px, no hscroll, only the known `clip station` finding. Click-through in ES and EN: every logo in Explicit, then Codex to Implicit to Explicit, then Pi, read the typed text each time. Grids are cover captures (Explicit and Implicit, two themes) at each width.

Untested: Safari and Firefox; motion-enabled typing sampled only through reduced motion captures; hop.cjs not re-run (no change outside the cover).
