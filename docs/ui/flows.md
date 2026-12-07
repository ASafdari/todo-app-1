# Flows: Todo (pilot app)

Status: Flows approved 2026-12-07 (direction D)
Source: docs/spec.md (approved), docs/ui/brief.md, docs/PRODUCT.md, shape interview 2026-12-07.

## Job and audience (shape brief)
- **Who:** Ali and a few pilot testers, mostly on a phone (390 px), in short
  interrupted visits many times a day; sometimes on a desktop browser. Operate mode.
- **Outcome:** capture todos fast, tick them off, and see what is overdue. Success
  is the frequent jobs (add, tick off, open a list) done with no wasted input on a
  phone, with and without JavaScript.
- **Typical data:** 3–6 lists (for example Groceries, Work, Home, Errands), 5–30
  todos per list, about a third done but not cleared, 0–3 overdue. About 1 in 4
  new todos has a due date. Todos are usually captured several in a row (a
  grocery run: 5–10).
- **Ranges for every screen:** lists 0 / 3–6 / 100 (limit); todos per list
  0 / 5–30 / 500 (limit); list name 1 / 8–20 / 100 visible characters; title
  1 / 10–40 / 200 visible characters, in any script (Latin, CJK, RTL, emoji).
- **Boundaries:** no counts on list rows (the spec has no AC for them); no
  dark mode; English UI only; no undo for a single delete (AC-036); no
  notifications. Directions vary the organisation (navigation model, how the
  screen divides, density), not only the look.
- **Settled at gate 1 (2026-12-07):** registration fields and rules (AC-009),
  no password reset (AC-009a), the error page copy (AC-073).

Effort is counted as **inputs**: a tap, a click, a key press that submits, or a
field typed into (typing one field counts as 1 input).

---

## J1 Add todos to a list — frequent (many times a day)
- **Who / device:** user, phone first.
- **Data:** 1 / 3 / 10 todos per visit; titles 10–40 characters; ~1 in 4 with a
  due date, usually today to 2 weeks ahead.
- **Plan (typical: 3 todos, no due date, list already open):** the add field sits
  at a fixed, thumb-reachable place on the list screen and is empty and ready.
  Type a title → Enter (or "Add"). The todo appears at the bottom (AC-030), the
  field clears and keeps focus, ready for the next one. With JS: no page reload.
  Without JS: the page reloads with the field autofocused.
- **Due date:** one tap ("Add date") reveals a native date input next to the
  title; it is not shown by default. The date doesn't carry over to the next todo.
- **Bulk path:** several in a row is the bulk path: focus stays in the field, so
  there's no extra tap per todo.
- **Budget:** 2 inputs per todo without a date (type, Enter); 4 with a date
  (type, "Add date", pick, Enter). Typical case of 3 todos: **6 inputs**.
- **Errors:** empty or over 200 characters → "Title must be 1–200 characters",
  value kept (AC-031); bad date → "Enter a date between 2000 and 2100" (AC-032);
  501st todo → "A list can hold at most 500 todos", nothing saved (AC-033). Undo:
  delete the todo (1 tap, AC-036).
- **Real products:** Apple Reminders: tap the empty row under the last item;
  Return saves and opens the next empty row, so a run of items needs no extra
  taps. Todoist: "Add task" opens a form that stays open after each save, with
  the date as an optional chip beside the title rather than a required field.
- **Storyboard:** yes (`stories/add-todos.json`).

## J2 Tick a todo off (and back) — frequent (many times a day)
- **Who / device:** user, phone first.
- **Data:** 1–10 ticks per visit in a list of 5–30.
- **Plan:** one tap on the todo's checkbox, which has a target of at least
  44 px. The todo stays in place (AC-035) and looks done (checked, and the title
  is visibly marked done, for example struck through). An overdue badge disappears
  at once (AC-051). Without JS: each tap is a form post and the page returns to
  the same scroll position (anchor on the todo).
- **Bulk path:** "Mark all done" (AC-040): one tap, all or nothing. It's hidden
  when nothing is open (AC-042). Afterwards "5 todos marked done · Undo" sits in
  the toast slot above the add bar until the next action; Undo reopens exactly
  the todos it changed (AC-043, Ali at gate 2). Without JS: the same message and
  an Undo button on the reloaded page.
- **Budget:** 1 input per todo; "Mark all done" 1 input.
- **Errors:** failed save → error message, and the checkbox shows its saved state.
  Undo: tap again (AC-035, the badge returns at once, AC-054). A mis-tap on
  "Mark all done": Undo, 1 input (AC-043); a failed undo changes nothing and
  offers Retry.
- **Real products:** Microsoft To Do: a round checkbox completes in place, then
  moves the task into a collapsible "Completed" section; Todo keeps done todos in
  place instead (spec AC-035). Google Tasks: one tap on the circle completes and
  moves it to a "Completed" group with an undo snackbar.
- **Storyboard:** yes (`stories/tick-off.json`; the bulk path and its undo in
  `stories/mark-all-undo.json`, budget 2: "Mark all done", then Undo).

## J3 Open a list / switch between lists — frequent (several times a day)
- **Who / device:** user, phone first.
- **Data:** 3–6 lists; names 8–20 characters.
- **Plan (direction D):** inside a list, a row of list chips (lime = current,
  "All lists" first) switches lists in one tap. From the overview, one tap on a
  list card. Sign-in lands on the page that was asked for (AC-001). Each card
  shows its open count, its next due date and an overdue count (AC-028), so the
  overview says which list needs attention; the rail shows open counts.
- **Wide screens (1024 px and up, Ali 2026-12-07):** a 240 px left rail lists
  All lists, every list with its colour dot, and "+ New list"; the chip row is
  for narrower screens.
- **Budget:** 1 input from inside a list to another list's todos (at most 2 when
  the chip is scrolled out of view; always 1 with the rail).
- **Errors:** a list deleted in another tab → 404 page with a way back to the
  lists (AC-010).
- **Real products:** Apple Reminders: the lists screen is home and a list opens
  in 1 tap, with back returning to it. Todoist: a drawer or sidebar lists the
  projects, 2 taps on a phone (open drawer, pick) and 1 on desktop.
- **Storyboard:** yes (`stories/switch-list.json`).

## J4 Edit a todo — weekly
- **Data:** change the title or the due date of 1 todo; sometimes remove the date.
- **Plan:** tap the todo's title (or an "Edit" control) → the title and date
  become editable in place (JS) or open on an edit page (no JS) → change → "Save".
  "Cancel" leaves it unchanged. Its position is kept (AC-034).
- **Budget:** 4 inputs (open, change, save, plus 1 for a date change).
- **Errors:** invalid title or date as in J1; stale → "This todo changed since you
  opened it" with the current values shown (AC-038).
- **Real products:** Apple Reminders: tap a title to edit it in place, with an
  info button for the date. Todoist: tapping a task opens a detail sheet with
  the title and date editable.
- **Storyboard:** no (weekly, single item).

## J5 Delete a todo — weekly
- **Plan:** one "Delete" control per todo; it deletes at once, with no
  confirmation and no undo (AC-036). It must not sit where a tick-off tap can hit
  it by mistake: the control is spaced away from the checkbox, or lives in the
  edit mode.
- **Budget:** 1 input, or 2 if it lives in edit mode.
- **Real products:** Apple Reminders: swipe left → Delete. Google Tasks: delete
  from the task detail screen.
- **Storyboard:** no.

## J6 Clear completed — weekly
- **Data:** 3–10 done todos per clear.
- **Plan:** "Clear completed" (hidden when nothing is done, AC-042) → confirmation
  stating "Remove N completed todos?" → confirm. All or nothing (AC-041).
  Cancel changes nothing.
- **Budget:** 2 inputs.
- **Real products:** Google Tasks: "Delete all completed tasks" from the list
  menu, with a confirmation. Microsoft To Do: completed tasks are hidden in a
  collapsed section, and each one is deleted on its own.
- **Storyboard:** no (weekly; covered in its screen's states).

## J7 Create the first lists — setup (once, then rare)
- **Data:** 1 / 3 / 6 lists at first run.
- **Plan:** the first-run empty state (AC-002) explains in one line and offers the
  "New list" field right there, already focused. Type a name → Enter → the list is
  created at the bottom (AC-020). The field stays ready for the next list.
  Whether the user lands in the new list or stays to add more is a direction
  choice; either way the budget holds.
- **Budget:** 2 inputs per list; typical first run of 3 lists: **6 inputs**.
- **Errors:** "List name must be 1–100 characters" (AC-021); "You can have at most
  100 lists" (AC-022).
- **Real products:** Microsoft To Do: "New list" at the bottom of the sidebar
  opens a name field, and Enter creates the list and opens it. Apple Reminders:
  "Add List" opens a sheet with name, colour and icon (more inputs than Todo
  needs).
- **Storyboard:** yes (`stories/first-lists.json`).

## J8 Rename, reorder or delete a list — rare
- **Plan:** list actions live behind a per-list control on the overview or on
  the list's own header. Rename: edit in place (JS) or a rename page; stale →
  "This list changed since you opened it" (AC-026). Delete: confirmation states
  "Delete '<name>' and its N todos?" (AC-024). Reorder: drag (JS), plus "Move up"
  / "Move down" / "Move to top" / "Move to bottom", with and without JS (AC-025,
  QS-005).
- **Budget:** rename 4, delete 3, move one place 2 (open actions, move), move to
  either end 2.
- **Storyboard:** no (rare; `goto` steps in the screen file).

## J9 Reorder todos — weekly
- **Data:** move 1 todo, usually 1–5 places in a list of 5–30.
- **Plan:** drag by a handle (JS), or "Move up" / "Move down" / "Move to top" /
  "Move to bottom" from the todo's actions (with and without JS, keyboard and
  screen reader, AC-037, QS-005). Done and open todos move the same way.
- **Budget:** drag 1 input; to either end 2 (open actions, move); k places with
  up/down 2k. Typical move of 1–5 places within budget by drag; to the ends by
  "Move to top/bottom".
- **Real products:** Todoist: drag a handle to reorder, with keyboard
  shortcuts to move up and down on desktop. Apple Reminders: long-press and drag.
- **Storyboard:** no.

## J10 Sign in — setup, and after a session expires
- **Data:** username or email, and a password; "Remember me" is off by default.
- **Plan (custom Keycloak theme):** sign-in page with the two fields, "Remember
  me" and "Sign in". Lands on the page first asked for (AC-001). Without
  "Remember me": 30 min idle / 10 h max; with it, 30 days (AC-007).
- **Budget:** 3 inputs with a password manager (fill, tick Remember me, Sign in);
  4 typed. After an expired session the email is pre-filled and Password has the
  focus (AC-006): 2 inputs (password, Sign in).
- **Errors:** wrong credentials → Keycloak's error, with the username field kept.
  Expired session → back on this page, and any form input is discarded (AC-006).
- **Real products:** Google Tasks and Todoist both use one sign-in form with a
  "keep me signed in" or long-lived default session, the password field
  password-manager friendly.
- **Storyboard:** yes (`stories/sign-in.json`), run against the theme mockup.

## J11 Register — once
- **Plan:** a "Register" link on sign-in → registration form → lands in the app
  (first-run empty state, J7).
- **Fields (AC-009):** Email, Name, Password (at least 8 characters), Confirm
  password. No "Forgot password?" (AC-009a).
- **Budget:** 5 inputs (4 fields, Register); 3 with a password manager.
- **Storyboard:** no (once; the fields are open).

## J12 See what is overdue — frequent (passive)
- **Data:** 0–3 overdue todos in a list of 5–30.
- **Plan:** an "Overdue" badge on each overdue open todo (AC-050), with its due
  date visible. The badge and date carry meaning in text, not only colour. No
  separate view (none in the spec).
- **Budget:** 0 extra inputs when the list is open.
- **Real products:** Todoist: the overdue date is shown in red under the task.
  Microsoft To Do: the due date turns red, with "Overdue" in the date text.
- **Storyboard:** no (covered by the J2 storyboard's frames).
