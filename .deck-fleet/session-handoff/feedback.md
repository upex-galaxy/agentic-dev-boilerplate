# Feedback: session-handoff

## LESSON
- LESSON: `docs:check` flags `~500k tokens` in a Detail topic as CURRENT-STATE when the production `<!-- volatile-ok: ... -->` comment is dropped during conversion. Detect: `bun run docs:check` fails on the new deck only. Fix: keep the comment on the same line as the figure (a converter that strips comments must re-insert it).
- LESSON: the kit pilots changed under the worker mid-run (commit d774116 applied lessons 18 to 25). A build script that patches the pilot with exact-string replacements breaks on `git -C /tmp/kit pull`. Detect: the script asserts on a missing snippet. Fix: pull the kit before building, not after, and re-check the replaced snippets.
- LESSON: a generator that emits both languages from one data file (tuples of es/en per string, `json.dumps` for the JS) removes the quoting bug of lesson 12 and the ES/EN parity work. Detect: n/a. Fix: build from one source.

## CONFLICT
- CONFLICT: production `invocar` said OpenCode and Codex "load the skill" in the sentence ("Sin barra: nombras la skill en la frase", "Mismo patrón que OpenCode"). Standard 2.1 and the host repo say OpenCode uses `/session-handoff` and Codex uses `$session-handoff`. Both cards rewritten in ES and EN; Claude Code and Pi cards unchanged.
- CONFLICT: production `sucesor` showed the first prompt as "Read <path> top to bottom and continue that session exactly where it stopped" and said the predecessor does not close its terminal because ending it is the owner's call. The current `references/successor-launch.md` says the prompt is "Read <path> top to bottom, verify your own terminal handle and register the handoff, close predecessor <handle> per session-handoff-close, and continue that session exactly where it stopped", and that the successor closes the predecessor tab after registering. The code block and the closing callout were updated accordingly (ES and EN); the rest of the topic is as is.

## STANDARD
- STANDARD: the standard says nothing about a skill with no arguments. The cover shows `/session-handoff` alone and highlights the skill name token (`session-handoff`) in Explicit and the phrase `haz un handoff` / `write a handoff` in Implicit.
- STANDARD: no skill calls `session-handoff`, so the Implicit note says only a person or a coordinator brief trigger it, instead of naming a caller. Verified with a repo search (only docs, README and the onboard skill mention it).
- STANDARD: the folder tree has six nodes (the pilot has five). Added a trunk rule for the fourth child (`.tree div:nth-child(4):after`) so `templates/` connects to `evals/`.
- STANDARD: the Detail topics are spread 5 / 2 / 1 / 2 across the four phases, because the production deck has no phase structure. Hard rules sit in phase 2 (Capturar) since they govern writing the file.

## DOUBT
- DOUBT: production text (copied as is) still uses voseo in one chip, "Escribilo cuando". The standard says tuteo for new text and as-is for copied text; Ely may want that single word changed to "Escríbelo".
- DOUBT: the Pi card keeps the production note "En una carpeta nueva, /trust una vez". Nothing in the skill sources confirms it.
- DOUBT: the narrative uses `orca terminal close` and `handoff-registry.jsonl` from `successor-launch.md`. These are the current skill text, but the Orca-specific flow assumes the runtime the project ships; if a project uses another runtime, the slide shows the runtime path only.
