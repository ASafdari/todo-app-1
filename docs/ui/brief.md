# UI brief: Todo (pilot app)

Status: Direction approved 2026-12-07: D. Pastel outline. UI approved 2026-12-07.
Spec: docs/spec.md · Track: product

## Product
- What it is, in one sentence of the user's own words: "a small but complete app
  that exercises the whole factory stack end to end" (`docs/notes/spec-notes.md`).
  For its users: personal todo lists that only they see.
- Primary job of this UI: add a todo to a list and tick it off.
- Audience: Ali and a few pilot testers. Mostly on a phone (quick capture and
  checking off on the go), sometimes on a desktop browser. Technically literate,
  but the UI must not rely on that.
- Subject-matter vocabulary: lists, todos, due dates, done, overdue, "clear
  completed", "mark all done". Physical analogues: a paper list, a checkbox
  ticked by hand, crossing out.

## Feel
- Words it must feel like: bright, pastel (Ali, 2026-12-07; replaces "warm, friendly, light" after choosing direction D).
- Three it must not feel like: cold, technical, dense.
- Products whose UI the audience already knows and trusts: TBD (Ali). The
  references step proposes candidates.
- Existing brand assets: none; design freely. The wordmark "Todo" is set in the
  chosen typeface. No logo.

## Platforms and constraints
- Platforms: web (Next.js), phone-first. Every form works without JavaScript
  (AC-060): JS adds drag reorder, dialogs and inline editing on top of pages that
  already work.
- Dark mode: no (light only).
- Flutter colour: n/a.
- Languages and scripts: UI copy in English only. User text (list names, todo
  titles) can be any script: test long Latin, CJK, RTL and emoji (the 200- and
  100-character limits count visible characters).
- Accessibility beyond WCAG 2.2 AA: keyboard-only and screen reader completion of
  every action, including reordering (QS-005).
- Fonts: the licence must allow commercial self-hosting (OFL or similar).
- Sign-in: a custom Keycloak login theme in the chosen direction (sign-in with
  "Remember me", registration). Keycloak renders it with its own templates, so
  `/design` plans it as a separate theme package.

## Scope (from the spec)
Every screen: phone 390, tablet 768, desktop 1440; 200% text; loading (slow
network) and offline (request failed) where a request happens.
- 200% text is shown by doubling every text-size token with the layout
  unchanged (WCAG 1.4.4), so the page has to reflow at every width.
- Sign-in and register are plain form posts to Keycloak. Their loading state is
  the pending button; offline is the browser's own error page, which a theme
  can't style. Keycloak's own error page is out of scope for the pilot.
- A list is renamed, moved and deleted from its list header's "…" menu (flows
  J8 allows the overview or the header; the header was chosen). Overview cards
  are links only, and reorder there is by drag.

| Screen / page | States | AC / QS ids |
|---|---|---|
| Lists overview | first run (empty), default (each card: open count, next due date, overdue badge; "No todos", "All done"), many lists (100), long and mixed-script names, create invalid ("List name must be 1–100 characters"), list limit ("You can have at most 100 lists"), reorder (drag + Move up/down), reorder (drag; keyboard and no-JS moves are in the list's menu) | AC-002, AC-008, AC-020–023, AC-025, AC-060 |
| Rename list (no-JS page) | default, invalid name, stale ("This list changed since you opened it") | AC-023, AC-026, AC-060 |
| List detail (todos) | empty list, default (open + done mixed, with and without due dates), overdue badges, all done ("Mark all done" hidden), none done ("Clear completed" hidden), 500 todos, long and mixed-script titles, create invalid title ("Title must be 1–200 characters"), invalid date ("Enter a date between 2000 and 2100"), todo limit ("A list can hold at most 500 todos"), "Mark all done" failed (error, nothing changed), "Mark all done" done with Undo, undo failed, reorder; rail open counts | AC-028, AC-030–037, AC-040–043, AC-050–054, AC-060 |
| Edit todo (inline with JS; page without) | default, invalid title, invalid date, stale ("This todo changed since you opened it"), remove due date | AC-034, AC-038, AC-060 |
| Confirm delete list (dialog with JS; page without) | with N todos, with 0 todos | AC-024, AC-060 |
| Confirm clear completed (dialog with JS; page without) | with N done todos | AC-041, AC-060 |
| Not found (404) | default | AC-010 |
| Error page | "Something went wrong on our side" with "Back to your lists" | AC-073 |
| Keycloak: sign in | default, "Remember me" ticked, wrong credentials, session expired return | AC-001, AC-006, AC-007 |
| Keycloak: register | default, field errors (each AC-009 message), account already exists | AC-002, AC-009 |

Resolved in the spec at gate 1 (2026-12-07): registration fields (AC-009), no
password reset (AC-009a), the error page (AC-073), "Move to top/bottom"
(AC-025, AC-037), list colour (AC-027).

## References
See `references/sources.md`. Per reference: file, URL, what it's for. At least
2 come from real products doing the same job.

## Budget
- Review rounds per screen (ui-judge and ux-critic together): 3
- Motion: one round (checking a todo off, reordering, dialog open/close)
- Stop rule: both reviewers approve, or the budget runs out; the rest goes to gate 2

## Direction (after gate 1)
- Chosen: D. Pastel outline (from Ali's Dribbble reference, `references/dribble-*.webp`)
- Palette, type, layout idea and principle: see `directions/notes.md`
- Palette roles (tokens): lime = selection and the primary action; lilac, mint,
  sky, peach = list colours (each list keeps its own on its card, its rail dot and
  its list header); sky also = information banners; rose (`warn`) = the Overdue
  badge and error banners, with ink text and an outline; red (`danger`) = error
  text, error borders and destructive actions; black at 40% = dialog scrim.
  Hover on secondary controls, menu rows and chips is a neutral grey
  (`hover`). Confirmation toasts ("Saved") are white with an outline. Error
  text on a pastel card is ink with a red icon and a red field border, because
  red on a pastel fails AA. The server error page's card is rose.
- Delete is outlined everywhere. Filled red is only for a dialog's confirming
  button. Dialog buttons read Cancel, then the action, in every layout.
- From 1024 px a left rail of lists replaces the chip row (Ali, 2026-12-07).
- Text sizes (Ali, gate 2): sentences (hints, error lines, dialog, banner and
  empty-state copy) are `text-base` (16 px) at every width; short labels (meta
  dates, field labels, small buttons, badges, counts) are `text-sm` (14 px).
  Nothing is smaller than 14 px.
- What I changed in it: lime left out of the list colours (4 pastels: lilac, mint, sky, peach), so an unselected list never looks selected.

## Motion spec (after the screens pass)
Motion answers the user's action and shows what changed. Nothing moves on its own
except the pending spinner. Demo and frames: `components.html` → Motion;
`shots/motion/`.

| Element | Trigger | Property | Duration token | Easing token | Reduced motion |
|---|---|---|---|---|---|
| Todo checkbox | tick or untick (click, Space) | background-color, border-color | `duration-fast` | `ease-out` | same (colour only) |
| Tick mark | tick | stroke-dashoffset (the tick draws) | `duration-fast` | `ease-out` | shown at once |
| Todo title | tick or untick | color, text-decoration-color (strikethrough fades in) | `duration-base` | `ease-out` | changes at once |
| Lifted row | drag starts on the handle | box-shadow | `duration-fast` | `ease-out` | same (no movement involved) |
| Other rows | a drop, or Move up / down / top / bottom | transform: translateY, from the old place to the new (FLIP) | `duration-base` | `ease-in-out` | rows jump; the moved row's list-colour highlight shows where it went |
| Dialog scrim | open | opacity 0 → 1 | `duration-base` | `ease-out` | opacity, `duration-fast` |
| Dialog | open | opacity, transform: translateY(`spacing-2`) → 0 | `duration-base` | `ease-out` | opacity only, `duration-fast` |
| Dialog and scrim | close (Cancel, Esc, confirm) | opacity, transform | `duration-fast` | `ease-in-out` | opacity only |
| Spinner | pending (Saving…, Signing in…) | rotate, one turn | `duration-spin` | `ease-linear` | still ring; the button label says what is pending |

In the app:
- **Dialog:** Base UI Dialog / Alert Dialog drives open and close through
  `data-starting-style` / `data-ending-style`. The mockup uses `@starting-style`
  on a native `<dialog>`.
- **Reorder slide:** a FLIP over the drag library's drop. The drag library is
  chosen in `/design`.
- **Not animated:**
  - the Overdue badge hides at once on tick;
  - toasts appear at once;
  - the moved or saved row's highlight appears at once and stays until the
    next action (no AC says when it clears, so it gets no fade);
  - pages and lists change with no transition.
