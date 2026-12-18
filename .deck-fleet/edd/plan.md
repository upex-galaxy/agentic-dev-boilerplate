# Plan: edd deck (new deck, second wave)

Source: `.agents/skills/edd/` (SKILL.md, 7 references, `scripts/pr-watch.sh` and its preset, evals). No production deck exists, so the Detalle/Details topics are written from the skill sources. Base player: the approved `vercel-cli` deck of this repository (same repo, `Dev · Chat` naming), itself built from the QA pilots.

## Phases (4)

| # | Phase | Tools touched | Carried objects |
| --- | --- | --- | --- |
| 0 | Plan: contract and policy | terminal, chat | `feat/profile`, `edd plan` |
| 1 | Gate: commit and push | terminal | `feat/profile`, `1a2b3c4` |
| 2 | Evidence: CI, review, signature | GitHub PR page, chat, terminal | `PR #42`, `diff`, `attest` |
| 3 | Merge: verify, watch, close | terminal, GitHub PR page, chat | `PR #42`, `1a2b3c4`, `7d4e5f6`, `gates` |

## Cover

- Explicit: `/edd <task>` in Claude Code and OpenCode, `$edd <task>` in Codex, `/skill:edd <task>` in Pi. Fictional argument: the change on `feat/profile`.
- Implicit: "Deliver the change on feat/profile and wait until the PR merges", matching the skill description. Verified caller named in the note: `/git-flow-master` (loads the skill before the first push, PR or merge).
- `disable-model-invocation` is not set in the SKILL.md frontmatter, so Implicit stays enabled.

## Entry routes and next skills

- Entry: a person asks directly; `/git-flow-master` loads the skill; `/autonomous-delivery` and `/sprint-development` deliver under the doctrine.
- Next: the repository's git skill runs the operations; `/pr-review-lead` is not a caller.

## Slides (23)

3 opening, then per phase a map, the tool scenes and a checkpoint of three questions: P0 map, terminal (plan), chat (policy), quiz; P1 map, terminal (push), terminal (fix forward), quiz; P2 map, PR page, chat (review), terminal (signed commit), quiz; P3 map, terminal (verify merge), terminal (watcher), PR page, terminal (close-out), chat (human gates), quiz.

## Coverage table (no production deck: every topic is new, from the sources)

| Source | Phase | Detail topic |
| --- | --- | --- |
| SKILL.md intro, vocabulary, presets | 0 | Overview |
| SKILL.md compact rules, "With nobody at the keyboard" | 0 | Compact rules |
| contract.md shapes, extras, keys, skill fragments | 0 | The contract |
| contract.md depth, gate keys, doctor | 0 | Depth and gate keys |
| flows.md policy values | 0 | Push and merge policy |
| flows.md Flow 1 | 1 | Flow 1: direct push |
| record-and-signature.md "The record" | 1 | The record |
| gotchas.md | 1 | Gotchas |
| record-and-signature.md CI run evidence | 2 | CI evidence |
| review-recipe.md, waiting.md (author never reviews) | 2 | Review recipe |
| review-recipe.md signed commit, record-and-signature.md evidence commit | 2 | Signed evidence commit |
| record-and-signature.md guarantees | 2 | What the evidence proves |
| flows.md Flow 2 | 3 | Flow 2: branch and PR |
| flows.md auto-merge trap, `merge_mode` | 3 | Verify and merge |
| waiting.md watcher, tab label | 3 | The PR watcher |
| waiting.md waiting on a person, messages | 3 | Waiting on people |
| human-gates.md | 3 | What still asks a person |
| flows.md Flow 3 and Flow 4 | 3 | Chains and promotion |
| flows.md "When a PR changes under you" | 3 | When a PR changes |
| evals.json | 0 | Files slide caption |
