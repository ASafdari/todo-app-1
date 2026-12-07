# Status

Phase: ui-design (branch `docs/ui-design`)
State: awaiting approval (gate 2)
Updated: 2026-12-07

Spec approved 2026-12-07; amended at ui-design gate 1 (AC-009, AC-009a, AC-025,
AC-027, AC-037, AC-060, AC-073), each change answered by Ali.
Direction approved 2026-12-07: D. Pastel outline. Flows approved 2026-12-07.

Round 1 decisions (Ali, 2026-12-07): list rail from 1024 px; email pre-filled
after an expired session (AC-006); duplicate-email message kept as an accepted
pilot exception (AC-009).

Reviews: 3 rounds done (`docs/ui/rounds.md`); final verdicts approve (auth UX),
changes required (the other five). Every BLOCKING finding was fixed afterwards,
not re-reviewed, except the "Mark all done" undo, which needs Ali's decision. Audit 16/20, no P0/P1 (`docs/ui/audit.md`). Motion: one
round, fixes not re-judged.

## Open decisions (all Ali, gate 2)
- Undo after "Mark all done": the core UX critic rates its absence BLOCKING; it
  is new behaviour beyond AC-040 (spec change).
- Open-todo count / next due date on list cards and the rail: no AC provides it.
- Register "Name is required" message: AC-009 gives none.
- Secondary text at 14 px (`text-sm`) on phones: reviewers ask for 16 px (token change).
- Q8 repo licence: MIT or Apache-2.0 (non-blocking).

## Next step
Gate 2: Ali reviews `docs/ui/shots/gate2/` (local, git-ignored) and the open
decisions. On approval: `UI approved <date>` here and in the brief, then `/design`.
