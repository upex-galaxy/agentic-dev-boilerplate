# Feedback: edd deck

## LESSON

LESSON: The `#topic` select in the Detalle panel still widened the dialog at 390 (scrollWidth 484 against 389) even with `min-width: 0` and `max-width: 100%`, because a native select takes its longest option's width. Detect: open the panel at 390 and compare `#reader.scrollWidth` with `clientWidth` for every phase; hiding `.refSelect` makes the extra width vanish. Fix: `#topic { width: 0; flex: 1 1 0; max-width: 100%; }`.
LESSON: A status chip beside a long title wraps letter by letter on phones ("OPE N", "MERG ED") when the row is a flex container. Detect: look at any frame with a `.rowline` chip at 390. Fix: `.rowline .chip { white-space: nowrap; flex: none }`.
LESSON: A table-heavy frame (PR page with four check rows) plus a three-line caption pushes the caption into the footer at 390. Detect: the last step of that slide at 390. Fix: shorten the detail cells to one or two words, drop secondary rows on phones (`@media (max-width: 720px) { .app-gh .entry.base { display: none } }`) and keep captions to two sentences.
LESSON: The folder tree gives the last row a deeper indent as a child of the row above it. With `scripts/` as row 4, the last row must be a real child (`pr-watch.sh`), not a sibling folder such as `evals/`.
LESSON: Starting from the approved deck of the same repository (`vercel-cli`) instead of a QA pilot saved the `Dev · Chat` renaming, the phone fixes of lessons 1 to 39 and the toggle logic. Generating both languages from one Python data file with `(es, en)` tuples gave parity by construction.

## CONFLICT

None: no production deck existed for this skill. The Detalle topics are written from `SKILL.md` and the references, copying their tables and rules; the Spanish text is a translation of that English source.

## STANDARD

STANDARD: The standard has no `gh`-style frame list in the dev repository's deck base (only `chat`, `term` and `dash`). A `gh` frame was added (PR title and state, merge state line, four check rows with source, status, check and detail) by replacing the `dash` frame, which this deck does not use. Statuses reuse the pilot chip regex extended with `SUCCESS`, `MERGED` and `FAILURE`.
STANDARD: A skill with a `bun run` gate and no app UI has no browser. The tools shown are the terminal, the chat and the GitHub PR page, all synthetic and labelled `EJEMPLO` / `EXAMPLE`.
STANDARD: The cover token highlighted in the typed prompt is `feat/profile`, which both explicit prompts and the implicit sentence contain; the split is guarded by `cut >= 0`.

## DOUBT

DOUBT: The deck shows the example policy `direct_push_to_protected: evidence` in the push slides because it is the policy the skill describes in most detail, while this repository itself declares `allowed`. The deck states the policy comes from `.agents/project.yaml` and never names this repository's value. Ely may prefer an example that matches the repository.
DOUBT: `/pr-review-lead` and `/autonomous-delivery` are named only as skills that deliver under the doctrine, not as direct callers. The only verified caller that loads `edd` explicitly is `/git-flow-master`.
