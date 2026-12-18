# Feedback

## LESSON
- LESSON: a `String.replace` with a replacement string containing `$1`/`$2` silently inserts literal `$1` when the replacement is built from a template; pass a function. Detect: the cover shows `$1...$2` instead of the h1. Fix: use `(m, a, b) => a + text + b`.
- LESSON: the production "Invocar" section on other skills may also say OpenCode and Codex take "no slash". Search for "Sin barra" / "No slash" and "mismo patrón" / "same pattern" in the production deck.
- LESSON: when converting production pages to Detail topics by script, strip the old section numbers from the kickers ("05 · fase 1"); they no longer match the new order.

## CONFLICT
- CONFLICT: production section 12 said OpenCode and Codex name the skill in prose with no slash. Standard 2.1 says OpenCode `/project-foundation`, Codex `$project-foundation`. Rewrote both cards (and added one sentence that the skill can also be requested without naming it, recognized from its description). 
- CONFLICT: production kickers carried page numbers (01 to 13). Removed the numbers; wording unchanged.

## STANDARD
- STANDARD: the "existing app" side route lives in phase 0 (where the plan records `discovery-only`) with its own Detail topic, so the Detail button opens it directly there.
- STANDARD: the skill has one-line `/project-foundation <text>` arguments and no modes, so the cover uses a fictional product argument (`PRD de Demo Market` / `PRD for Demo Market`) and highlights it by `indexOf`.

## DOUBT
- DOUBT: the terminal outputs in the frames (`bun run context:map ...` printing "sections: ...") are illustrative; the skill only says it prints sections or a placeholder notice. Confirm the wording is acceptable.
- DOUBT: the `screenFor` branches for Jira, GitHub and others stay in the script unused (pilot code), including a few `DEMO-42` literals. Remove them in a shared cleanup if wanted.

## Audit round

- Rebuilt both decks from the updated pilot instead of patching: lessons 20 and 35 now come from the pilot (name and counter in separate spans, only the name truncates, `margin-right: .9rem` under 720 px). Gap between counter and Detalle at 390 is 15 px ES and 16 px EN.
- Shortened cargo tokens so they do not ellipsize at 390 (lesson 36): `Contratos`, `Mapa listo`, `adopted`, `Mapa datos`.
