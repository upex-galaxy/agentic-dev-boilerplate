LESSON: Phone title bars wrap the app name letter by letter ("VS Code", "Terminal", "Navegador", "EJEMPLO") when the route text is long. Detect: screenshot any tool frame at 390. Fix: `.titlebar strong, .titlebar small, .chip {white-space: nowrap; flex: none}` and ellipsis on `.titlebar span`.
LESSON: The cover origin slide has CSS only for reveal steps 0 and 1 (`[data-step]`). A third reveal makes both routes vanish. Add `[data-step='2'] .fork path {stroke-dashoffset: 0}` when the slide has three captions.
LESSON: A long skill name (18 characters) overflows the cover h1 at 390 with `min(6.4rem, 12vw)`. Use `min(6.4rem, 8.6vw)`.
LESSON: The `gh` frame needs a per-frame PR title when the deck shows two branches. Pass an optional sixth element and render `f ?? m[0]`.
LESSON: Diff frame lines already get a +/- sign from the player. Do not start the line with one or it shows `- -`.
CONFLICT: Production invocation notes said OpenCode and Codex "name the skill in the sentence" (`carga la skill ...`). Replaced with `/testability-guide ...` for OpenCode and `$testability-guide ...` for Codex, per standard §2.1. The Spanish intro also gains one sentence about implicit recognition.
STANDARD: Production section classes (planes, hosts, wf, lanes) are unstyled in the reader. The generator maps them to `ref-card`, `ref-notes`, `ref-chip`, `ref-mono` and strips in-page `#anchors` so nothing navigates.
DOUBT: Production says the credentials artifact "guarda los valores reales"; `security-rules.md` says the body goes out with `<see secrets store>` and the QA lead fills real values inside the gated destination. The narrative follows the second; the Detail text is kept as is. Ely may want to reword the production line.
DOUBT: `bun run docs:check` warns "unknown script build" for the example `bun run build` (the host app's script, not this repo's). Left as is, it is the skill's own example.
DOUBT: Chat window is named `Dev · Chat` (LESSONS 17), not `QA · Chat`.
