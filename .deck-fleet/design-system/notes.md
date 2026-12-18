# design-system deck: notes

Files changed
- packages/decks/design-system/how-it-works.es.html and how-it-works.en.html (new, 29 slides, 4 phases, 20 Detail topics, fictional product "Orbit", story ORB-12)
- packages/pages-home/index.html (new deck card with English link, after the flujo-mockups card)
- packages/decks/ROADMAP.md (new row, flujo-mockups untouched)
- .deck-fleet/design-system/ (plan, log, grids, notes, feedback, delivery)

Coverage: modes tokens/extract/screen, paths A-E (B default), catalog + matcher, lint and contrast, hand-offs (session archive, no frontend-setup after extract), opt-in screen phase with BRIEF.md and master-design-plan.md, callers (project-foundation, sprint-development gate; autonomous-delivery never starts screens), rules D1-D9 in Detail.

Verified: review.cjs/sum.py (parity, no errors, no hscroll, min font 16.7/12.0/12.0), hop.cjs (every tool change shows From/cargo/To), Detail dialog width at 390 and 1440, screenshots at 1440, 768 and 390 in dark theme for both languages.

Not tested: light theme only sampled by review.cjs (not eyeballed slide by slide), real mobile devices (Safari iOS), screen readers, print.
