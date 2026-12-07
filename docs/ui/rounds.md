# Review rounds

Budget: 3 rounds per screen plus one motion round (brief). Each round reviews
three screen groups. That is a deviation from "one reviewer pair per screen",
chosen to keep 10 files × 3 widths reviewable:
- core: lists, list
- secondary: edit-todo, rename-list, confirm, not-found, error, components
- auth: sign-in, register

## Round 1 (2026-12-07)

Shots: `docs/ui/shots/r1/` at 390, 768 and 1440 (light only, per the brief).

| Check | Result |
|---|---|
| `checks --tokens-css` | ok on all 10 files |
| `impeccable detect` | `[]` |
| add-todos (J1) | 6 / 6 |
| tick-off (J2) | 4 / 4, **expectation failed** (see below) |
| switch-list (J3) | 1 / 1 |
| first-lists (J7) | 6 / 6 |
| sign-in (J10) | 4 / 4 |

**Process miss:** the tick-off story failed its `tick-overdue` expectation (the
Overdue badge stayed after ticking). I read only the input counts, so the
reviewers saw a round that failed a check, which the skill forbids. Cause:
`.badge { display: inline-flex }` beat the `hidden` attribute. Since round 2 I
read every story's `failed` list before staging.

### Verdicts

| Group | ui-judge | ux-critic |
|---|---|---|
| core | changes required (5 MUST PASS failed; quality 2–4) | changes required (MUST PASS 3–6 failed; heuristics 28/40) |
| secondary | changes required (MUST PASS 1, 2, 3, 5, 6 failed) | changes required (MUST PASS 4, 5 failed; heuristics 29/40) |
| auth | changes required (MUST PASS 2, 3, 6 failed) | changes required (MUST PASS 5, 6 failed; heuristics 32/40) |

### Decisions taken to Ali (answered 2026-12-07)
- Wide screens get a 240 px rail of lists from 1024 px; chips stay below that.
  This changes direction D's organisation, so it was asked first.
  Recorded in `flows.md` J3, `directions/notes.md` and the brief.
- After an expired session, sign-in pre-fills the email (`login_hint`) with
  focus in Password. Recorded as a spec amendment to AC-006; J10 re-entry
  takes 2 inputs.
- Duplicate-email registration keeps "An account with this email already
  exists", recorded in AC-009 as an accepted pilot exception to the
  no-enumeration rule.

### Changes, and why
Colour and tokens:
- The palette roles are now written into the brief, because the judges could not
  tell whether rose and red were tokens:
  - rose `warn` for the Overdue badge and error banners;
  - red `danger` for error text and destructive actions;
  - new token `info` = sky for information banners (no longer lime);
  - scrim = black at 40%.
- `tokens.py --check` passes (20 pairs).
- Each list's colour now carries into its own list header, the rail dots, the
  auth panels and the not-found and error cards. The screens read pastel, not
  only white and lime.

Destructive actions:
- Delete is outlined on the edit pages and sits in its own "Delete" section.
  Filled red is kept only for a dialog's confirming button.
- "Clear completed" is a red-text button with a trash icon, set apart from
  "Mark all done". Both are now 44 px buttons in the list header, no longer
  20 px links.

Dialogs:
- Dialogs are drawn over the real list behind them.
- Their buttons stack on screens narrower than 480 px.
- Labels state the action ("Remove 2 todos"), and the clear prompt names the
  list.

States added:
- Every screen: 200% text.
- Saving or creating (slow network) and an offline or failed state on each
  screen that sends a request.
- List detail:
  - 30 todos in a phone-height viewport with the add bar pinned;
  - drag reorder (row handle, lifted row, drop line);
  - the list's actions menu;
  - the clear-completed dialog;
  - a row-level "Not saved … Retry" with the checkbox back in its saved state.
- Edit todo: "Saved" back on the list; a 200-character title; a Hebrew title.
- Overview: drag reorder (dragging card, drop slot); creating; create failed.
- Edit list: inline rename and the page at the 100-character limit.
- Confirmations:
  - deleting (slow network);
  - delete failed;
  - one-todo singular;
  - a 100-character name.
- Sign-in: signing in; a long email.
- Register:
  - creating account;
  - duplicate email, with copy and a "Sign in instead" link;
  - a long email and a Hebrew name.

Layout:
- From 1024 px a rail of lists. One container width (1080) for the overview and
  list detail.
- Edit pages: form and a "Position / Delete" side column from 1024 px. Move
  buttons in an equal-width grid (2×2 on a phone).
- Auth from 768 px: two columns, a tilted peach (sign-in) or sky (register)
  card holding the title, and the form on a pastel panel.
- The "Todo" wordmark in every header.

List detail:
- The add bar renders during loading; only the list shows a skeleton.
- The limit message sits under the add field.
- A failed "Mark all done" is a toast above the add bar, with Retry.
- The actions menu is anchored to its row, and the row is outlined.

Fields:
- Rejected dates are kept in the field.
- "Remove date" is hidden when there is no date ("No due date").
- Titles are auto-growing textareas.
- Inline rename has Cancel, a label, and the display-size type.
- Field focus has the same black ring as buttons.
- Errors carry an icon.

Copy:
- "Are you sure?" is replaced by the action ("Delete list" / "Clear
  completed").
- Every no-JS page has a "‹ Back to Home" link (with the list's colour dot).
- The no-JS list page is "Edit list" (it also holds position and delete).
- Stale banners give the next step. The stale todo form also shows "Your
  change: …" with "Use my change", which only refills the form; Save is still
  needed (AC-038 holds).
- "That email and password don't match. Check them and try again."
- A hint under Remember me: "Stay signed in on this device for 30 days."
  (AC-007). The label stays "Remember me", as the spec names it.
- Password fields: a Show toggle; "At least 8 characters" as helper text under
  the field; `required` / `minlength` / `type=email` for native checks.
- The Remember me state is kept after a failed sign-in.

Text:
- `hyphens: auto` with `lang` on German text; `dir="auto"` on all user text.
- Cards: the whole card is the link (no arrow), and the full name is in
  `title`.
- Chips fade at the right edge.

Storyboards: each now runs against its clickable band only (`?only=<band>`), so
frames show the step under test, not the whole state stack.

### Findings not taken, and why
- **"Use the list colour as the form card fill" (edit pages):** done instead as
  a colour dot in the back link, to keep the form readable.
- **Group the 6 menu items under "Move…":** that would add an input to every
  keyboard move (J9). The items are grouped by separators instead, and drag is
  now the main path.
- **Open count and next due date on list cards:** no AC provides these, so it is
  an open question for the spec (Ali), not mockup data.
- **Tablet (768) composition for list detail:** 768 keeps the single column
  with chips. Ali chose the rail from 1024 px.
- **"Go back" button on the error page:** AC-073 fixes the page's copy and its
  one link. The critic didn't have the spec. Left as written.
- **A "Name is required" error on Register:** AC-009 gives no message for it, so
  it stays an open question for Ali.
- **"Forgot password?" next step:** AC-009a says there is none.
- **Dark mode:** the brief is light only.

## Round 2 (2026-12-07)

Shots: `docs/ui/shots/r2/`. `checks --tokens-css` ok on all 10 files;
`impeccable detect` `[]`. Every story ran against its clickable band only
(`?only=`), and none had a failed expectation:

| Story | Inputs / budget |
|---|---|
| add-todos (J1) | 6 / 6 |
| tick-off (J2) | 4 / 4 |
| switch-list (J3) | 1 / 1 |
| first-lists (J7) | 6 / 6 |
| sign-in (J10) | 4 / 4 |

### Verdicts

| Group | ui-judge | ux-critic |
|---|---|---|
| core | changes required (MUST PASS 3, 5 failed; quality 3–4) | changes required (MUST PASS 5, 6 failed; heuristics 31/40) |
| secondary | changes required (MUST PASS 3, 5, 6 failed) | changes required (no BLOCKING; heuristics 30/40) |
| auth | changes required (MUST PASS 3, 5 failed; quality 3–4) | **approve** (heuristics 36/40) |

Every reviewer reported most round 1 findings fixed.

### Changes, and why

**200% text.**
- My zoom-based 200% band shrank the phone to 195 px wide and left 768 and 1440
  untouched.
- The band now doubles every text-size token with the layout unchanged
  (WCAG 1.4.4), at every width.
- Layouts reflow with em-based rules and container queries:
  - todo rows drop the drag handle when the list is under 18em wide;
  - the add bar stacks;
  - card and move-button grids switch on em minimums;
  - the date field is 11em wide.
- Display titles and the title field scale with the container (`cqi`), so words
  no longer split.
- The header wraps.

**Dialogs.**
- The scrim covers the whole band, not only the page container.
- One button order everywhere: Cancel, then the action.
- Dialogs are 28rem wide, so "Remove 2 todos" fits on one line.
- The focus ring shows on Cancel.
- A busy button keeps its colour.

**Colour roles.** Written into the brief:
- a new `hover` token (neutral grey) for secondary controls, menu rows and chips;
- confirmation toasts are white with an outline;
- the saved row is highlighted in the list's colour;
- the server error page card is rose;
- no-JS form cards are filled with the list's pastel;
- error text on a pastel is ink with a red icon and a red border (red on
  lilac is 3.8:1);
- `tokens.py --check` passes 22 pairs.

**States added.**

List detail:
- adding a todo while saving, and an add that fails with Retry (title kept);
- no-JS menus as links;
- after "Clear completed";
- 100 lists: the chips start at the current list, and from 1024 px the rail
  scrolls on its own.

Edit todo:
- after Move up (no JS);
- after Delete todo;
- a Japanese and emoji title;
- a title of exactly 200 characters.

Edit list:
- after renaming;
- a stale rename now keeps "Your change" with "Put my change back";
- a Japanese name.

Confirmations:
- clearing (slow network), and a failed clear in the dialog and on the no-JS
  page;
- after "Delete list";
- a Japanese name;
- "Delete list with no todos" shows a real empty list behind the dialog.

**Interaction.** Tapping a todo's title edits it in place in the clickable band
(Enter saves, Esc cancels). J4 is 3 inputs, or 4 with a date. This was already
the plan in `flows.md`.

**Auth.**
- The peach (sign-in) or sky (register) title card is used at every width.
- Register's form is on lilac, so the lime button isn't on mint.
- `dir="auto"` on the inputs.
- The scope now records that the browser owns offline for Keycloak's no-JS form
  posts.
- dribble-* is named as the auth bar in `sources.md`.

**Other.**
- The wordmark uses the display face.
- Move buttons use 14 px labels.
- Secondary and error text on phones is 16 px.
- "No due date" is a hint under the field.
- User text no longer hyphenates short words (`hyphenate-limit-chars`).
- Hebrew aligns by its content (`unicode-bidi: plaintext`).
- Chips carry the full name in `title`.
- Toasts have no shadow.
- The rail's "New list" button is solid.

**Staging.** The UX critics for core and secondary now get both groups' shots.
In round 2 they reported states as missing that were on the other group's
screens.

**Docs.**
- `flows.md` still listed "forgot password" and the error-page copy as TBD. Both
  were settled at gate 1 (AC-009a, AC-073), so the line is corrected.
- The brief's scope table now says a list is renamed, moved and deleted from
  its header menu, one of the two places J8 allows. Overview cards are links,
  with reorder by drag.

### Findings not taken, and why
- **Undo after "Mark all done" (ux core):** this is new behaviour that AC-040
  doesn't describe. Open question for Ali at gate 2.
- **Open count / next due date on cards and the rail:** no AC provides them.
  Open question.
- **Group the four moves under "Move…":** declined again, because it would add
  an input to every keyboard move.
- **Hide the drag handle and "…" until hover at 1440:** the dimmed icons would
  fall below 3:1 non-text contrast, and touch users at that width need them.
- **Rename inline on overview cards:** J8 allows the header menu instead, and
  the brief now says so.
- **A tablet layout for list detail at 768:** Ali chose the rail from 1024 px.
- **An "Add the part after @" email message:** Keycloak's validator gives one
  message for every malformed address.
- **Title at about 104–120 px on the auth card at 1280+:** there is no type
  token for it. 72 px is the largest.

## Round 3 (2026-12-07, last round in the budget)

Shots: `docs/ui/shots/r3/`. `checks --tokens-css` ok on all 10 files;
`impeccable detect` `[]`. Every story ran against its clickable band only, and
none had a failed expectation:

| Story | Inputs / budget |
|---|---|
| add-todos (J1) | 6 / 6 |
| tick-off (J2) | 4 / 4 |
| switch-list (J3) | 1 / 1 |
| first-lists (J7) | 6 / 6 |
| sign-in (J10) | 4 / 4 |

### Verdicts

| Group | ui-judge | ux-critic |
|---|---|---|
| core | changes required (MUST PASS 3, 5 failed: the no-JS band) | changes required (MUST PASS 5 failed; heuristics 33/40) |
| secondary | changes required (MUST PASS 5 failed: move buttons at 768) | changes required (no-JS band only; heuristics 32/40) |
| auth | changes required (MUST PASS 5 failed: title at 200%, column alignment) | **approve** (heuristics 36/40) |

Every reviewer reported every round 2 BLOCKING finding fixed, except "Move to
bottom" wrapping at 768, which was partly fixed.

**Process miss.** The no-JS list band was broken at every width:

- **Cause:** the list's "…" link opened as `<a>` but closed as `</button>`. A
  string replacement in the generator matched nothing, so the open link
  swallowed the rows below it.
- **Why the checks missed it:** HTML parsers forgive this, and none of the
  checks validate tag nesting.
- **Fix:** every round now also runs a tag-nesting check on the generated files.
  The check finds 0 mismatches in all 10 files.

### Changes after round 3, and why

These changes are not re-reviewed, because the budget is spent. They pass
`checks`, `detect` and every story. Shots are in `docs/ui/shots/final/`.

**BLOCKING findings:**
- **The no-JS list:**
  - the markup is fixed;
  - the no-JS rows have no drag handles, because dragging needs JS;
  - the rows use the same grid as the JS rows.
- **The register title at 200% (768, 1440):**
  - the title is sized by its own card (`cqi`);
  - a word never splits.
- **The auth title card:** it aligns to the top of the form at 768 and up,
  instead of centring in the band.
- **The Position buttons at 768:** they are a 2×2 grid, or one column at 200%.
  The labels don't wrap.

**SHOULD FIX findings taken:**
- **Renamed state:** the chip and the rail carry the new name and stay marked
  current.
- **Rail with 100 lists:** the rail scrolls the current list into view, as the
  chip row already did.
- **Inline edit and inline rename:** each now has a failed-save state and a
  stale state that keeps the user's change.
- **Inline rename label:** a visible "List name" label.
- **Hebrew todo titles:** `dir="auto"` on the title itself, so RTL titles align
  right. It was on an inner span, which didn't affect the paragraph.
- **Retry:** one control, icon plus label, on rows and in banners.
- **The last row's menu:** it opens upward.
- **No-JS delete list:** added a failed state and a variant for a list with no
  todos.
- **The title textarea:** padding on both sides and no scrollbar notch.
- **Inline rename field:** sized near the header title.
- **Toasts:** they align to the content edge.
- **Dialogs:** the buttons have equal widths.
- **Edit page:** it has bottom padding.
- **The register header:** peach at every width. Sky means "notice".
- **The auth wordmark:** back to the rounded sans, so "Todo" and "Sign in" don't
  read as one heading.
- **The 200% auth bands:** they show a typed email, so the value size is visible.

### Findings not taken, and why
- **Undo after "Mark all done" (ux core, now BLOCKING):**
  - It is new behaviour that AC-040 doesn't describe, so it needs a spec change.
  - It goes to Ali at gate 2, not into the mockup.
- **Open count / next due date on cards and the rail:** still no AC. Open
  question.
- **Group the moves under "Move…":** declined, as in rounds 1 and 2.
- **Hover-only handle and "…":** declined, as in round 2.
- **Card and input outlines read about 1 px:**
  - The token is 1.5 px.
  - Captures at 1× device pixel ratio round it to 1 px; on 2–3× screens it
    renders at full weight.
  - The approved stroke stays.
- **A 104–120 px auth title at 1440:** there is no type token for it, as in
  round 2.
- **"Add the part after @" email message:** declined, as in round 2.
- **Register clears both passwords after a server error:**
  - Keycloak's stock theme does this, and the browser's own validation catches
    most cases first.
  - Recorded as a decision.
- **Naming the todo in "Todo deleted":** declined. The deleted row is gone from
  view, and a long title would make the toast wrap.
- **16 px secondary text on phones:** the text is 14 px (`text-sm`) with AA
  contrast. Changing the scale is a token change, so it is a gate 2 question.
- **AC-027 list colour control:** not needed. AC-027 derives the colour from
  the list's ID; it is not a setting.
- **Equal Todoist density (36 px rows):** the rows stay at 44 px for touch
  targets.

## Audit (step 11)

Report: `docs/ui/audit.md`. Score 16/20 (Good); P0 0, P1 0. Fixed in this step:
- **Landmarks:** every band has exactly one `<main>`. The todo panel is a
  labelled region, and `stories/tick-off.json` now selects it as `role=region`.
- **Inline rename heading:** a visually hidden h1 while the field replaces the
  title.
- **Register field errors:** the stale `aria-describedby` reference is gone.
- **Decorative tick SVG:** now `aria-hidden`.
- **Dead `.zoom2` rule:** removed.

Left for gate 2: two P2 and three P3, all listed in `audit.md`.

**Process miss.** Converting the panel from `<main>` to `<section>` left two
wrong closing tags:
- the panel closed as `</main>` on every list screen;
- the components page closed as `</section>`.

Browsers forgive both, so neither the DOM audit nor the stories noticed. The
generator now lives in the repo, in `docs/ui/tools/build_screens.py`. A strict
nesting check (`docs/ui/tools/nest.py`) runs after every build.

## Motion (step 12, one round)

**What was built:**
- The spec is in `brief.md` (Motion spec). It covers ticking off, reordering,
  dialog open and close, and the spinner.
- New tokens: `duration-spin` and `ease-linear`.
- `components.html` has a clickable Motion section.
- Frames are captured by pausing and seeking each animation
  (`docs/ui/tools/motion-frames.cjs`, saved to `shots/motion/`).

**ui-judge verdict: changes required.** Move and dialog open matched their spec
rows, and reduced motion kept every state change visible. The judge raised:

| Finding | Severity | What I did |
|---|---|---|
| The tick looked finished at 50 ms | BLOCKING | The transitions do run: the tick draws over 150 ms and the title fades over 200 ms. The `ease-out` token puts about 80% of the change in the first third, so 50 ms frames all looked done. Recaptured at 25 ms steps; the 25 ms frame shows the tick mid-draw. |
| Dialog close not captured | BLOCKING | Added `dialog-close` and its reduced version, plus `untick` and `spinner`. |
| Highlight fade not captured | BLOCKING | The spec row promised a fade, but no AC says when the highlight clears. Removed the row: the highlight now stays until the next action, with no fade. |
| The highlighted row shifted its checkbox 8 px | SHOULD FIX | Highlighted rows now grow outward, so the checkbox column stays put. |
| A divider popped in mid-move | SHOULD FIX | The sliding row's divider is transparent while it slides. |
| The dialog was full-bleed at 390 px | SHOULD FIX | The dialog is inset 20 px. |
| Fixed during capture | | The demo showed a checked box losing its fill under the pointer: round 2's neutral hover overrode `:checked`. A checked box now keeps its fill on hover. |
| Fixed during capture | | My new FLIP class reused the name `is-moving`, which was already the lime keyboard-move state. Renamed it `is-sliding`. |

The budget is one round, so these fixes are not re-judged. After them,
`checks`, `detect`, the nesting check, the DOM audit and all 5 stories are
clean.

## Gate 2 decisions (Ali, 2026-12-07)

| Question | Decision | Changes |
|---|---|---|
| Undo after "Mark all done" | add it | AC-043. Shown as "5 todos marked done" with Undo in the toast slot, kept until the next action. States added: undo failed with Retry, and the no-JS form post. New story `mark-all-undo` (2 / 2). Flows J2 updated |
| Open count / next due date | add it | AC-028. Each card shows its open count ("No todos", "All done"), the next due date and a rose "N overdue" badge. The rail shows open counts, and nothing at 0. A card's link is named by the list name, and the summary is its description |
| Register "Name is required" | my recommendation | "Enter your name" (AC-009), shown in a new band |
| Secondary text at 16 px | yes | Sentences are 16 px and labels 14 px. `text-xs` is removed, so nothing is under 14 px. The badge goes from 13 to 14 px |
| Licence (Q8) | my choice | MIT, in `LICENSE`. The copyright holder is "the todo-app-1 authors" |

These changes are not reviewed, because the budget is spent. After them, all of
these are clean:
- `checks`;
- `detect`;
- the nesting check;
- the DOM audit;
- `tokens.py --check`;
- all 6 stories.

**Caught on the way:** the first card summary made the card's accessible name
run its spans together, as "GroceriesNo todos". The first-lists story found
this. Fixed with `aria-labelledby` and `aria-describedby`. The rail count gets
the same treatment, so the link reads "Home, 5 open".
