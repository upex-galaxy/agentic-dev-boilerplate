# feedback: jira-administration

## LESSON
- LESSON: production decks can carry the invocation note in two places (OpenCode and Codex cards) and, in the EN deck, even a Spanish phrase "carga la skill ... (load the ...)" inside the English text. Detect: `grep -n "carga la skill\|Sin barra\|No slash\|Mismo patrón\|Same pattern"` on both production files. Fix: replace the two host cards by `/name args` (OpenCode) and `$name args` (Codex).
- LESSON: when converting a production section with an `a.wf` step list or a `trio` block, a naive class-to-`ref-card` mapping drops the cards if the new class is assigned as a string (BeautifulSoup `class` must be a list). Detect: the converted HTML shows bare `b`/`span` siblings instead of `div.ref-card`. Fix: assign `['ref-card']`.
- LESSON: the term frame prints one output line per frame (no newline); a multi-row list output needs one frame per row, with the row text as the command and the outcome as the output.

## CONFLICT
- CONFLICT: production invocation topic (ES and EN) said OpenCode and Codex name the skill in prose ("carga la skill jira-administration, modo ..."), and `SKILL.md` Mode routing says the same. The standard (section 2.1) fixes OpenCode as `/jira-administration ...` and Codex as `$jira-administration ...`. Detail topic "Invocación" now follows the standard: OpenCode uses the same slash as Claude Code, Codex uses `$`. `SKILL.md` itself still says "in prose on OpenCode and Codex"; the conductor may want to align it.
- CONFLICT: the production "Mapa" topic was kept as is. No other production text contradicted the current skill.

## STANDARD
- STANDARD: the skill has two modes that never combine, so each phase alternates lanes (components, then instance-migration) with the lane named in every caption, and the cover and checkpoints stay mode-neutral. Slides of one lane keep the same tool when the next slide belongs to the other lane (terminal to terminal), so no fake hop is drawn.
- STANDARD: the second entry route in slide 2 is a routine or worker brief (source "Routine"), not another skill, because no other skill calls `/jira-administration`. The verified implicit router named on the cover is the repo context map (`agent-context-map.md`).
- STANDARD: the first-person ES convention of the pilots was followed (accents, only the closing question mark), so question captions read "Qué hace el script por defecto?".

## DOUBT
- DOUBT: the Detail panel keeps the production line that names the acli session location (`~/.config/acli`). It is a documented tool location, not a path on a machine, but LESSON 16 asks to replace home paths; Ely decides.
- DOUBT: the narrative terminal frames show invented but plausible output lines (for example `setup:doctor --json` rows, the `customfield_10040` to `customfield_10112` example and the mismatch row). They are labeled EJEMPLO by the title bar; the script output formats for `sync-jira-components.ts` are the real ones.
