# Todo (pilot app): Specification

Status: Approved 2026-12-07  ·  UI: yes  ·  Owner: Ali Safdari

## Problem
The factory stack and workflow (spec → design → build → test → deploy, tier 1
Next.js modulith, Keycloak, Postgres, OpenTelemetry, Docker Compose) have not yet
been exercised end to end on one app. Until they are, gaps in the stack, the
templates and the skills only surface on real projects, where they cost more.
Todo is a small but complete app built to surface them. It lives in a public
GitHub repo.

## Goals
- A signed-in user manages their own lists and todos through a web UI that works
  with and without JavaScript.
- Exercise OIDC sign-in, server-side session refresh and back-channel logout
  against a local Keycloak.
- Exercise a scheduled background job (overdue flagging) inside the modulith.
- Traces and logs for every request and job run are visible in a local
  OpenTelemetry collector. Health endpoints are ready for orchestration.

## Non-goals
- Sharing lists between users.
- Email or push notifications (including for overdue todos).
- Mobile apps.
- A public API.
- In-app account deletion or data export.
- Any deploy target other than local Docker Compose (for this spec).

## Users and context
- **User:** a person with a Keycloak account in the app's realm. Accounts come
  from Keycloak self-registration. The app creates its own user record on the
  user's first successful sign-in.
- **Operator:** runs the Docker Compose stack, manages Keycloak, and removes a
  departed user's data by hand.
- Platform: web, in current desktop and mobile browsers, with and without
  JavaScript.
- Environment: local Docker Compose (app, Postgres, Keycloak, OpenTelemetry
  collector).

Clients of the system: web UI only.

## Definitions
- **Title / list name rule:** leading and trailing whitespace is trimmed before
  validation and storage. After trimming, a title must be 1–200 characters and a
  list name 1–100 characters. List names need not be unique. "Characters" means
  user-visible characters (Unicode extended grapheme clusters): 👨‍👩‍👧 counts as 1.
- **Due date:** an optional calendar date (no time of day) from 2000-01-01 to
  2100-12-31 inclusive. Past dates are accepted.
- **User time zone:** an IANA time-zone name stored per user (see Settings).
- **Overdue:** a todo is overdue when it is not done, has a due date, and that
  date is before today's date in the user's time zone.
- **Limits:** at most 100 lists per user, and at most 500 todos per list.

## Settings
| Setting | Options | Default | Fresh install |
|---|---|---|---|
| Remember me (checkbox on the Keycloak sign-in page) | on / off | off | off |
| User time zone (not user-editable) | any IANA time-zone name | detected from the browser | `Europe/Amsterdam` until first detected |

User time zone rules:
- Every sign-in with JavaScript detects the browser's zone and stores it,
  replacing the previous value.
- A sign-in without JavaScript keeps the stored zone. A user whose zone was never
  detected gets `Europe/Amsterdam`.
- The user cannot change their time zone in the app.

Session lifetimes:
- Remember me off: 30 min idle, 10 h max.
- Remember me on: 30 days idle, 30 days max.
- Access token lifetime: 5 min, refreshed server-side.

## Acceptance criteria

### Authentication and session
- **AC-001** Sign-in required
  Given a visitor without a session / When they request any app page / Then they
  are redirected to Keycloak sign-in, and after signing in they land on the page
  they first requested.
- **AC-002** First sign-in creates the user
  Given a Keycloak user who has never signed in to the app / When they complete
  sign-in / Then the app creates their user record and shows an empty list
  overview.
- **AC-008** Signed-in name
  Given a signed-in user / When any app page is shown / Then it shows "Signed in
  as <name>", where <name> is the `name` claim from the ID token, stored by the
  app and updated at every sign-in. The app does not store the email address.
- **AC-003** Sign-out
  Given a signed-in user / When they choose "Sign out" / Then both the app
  session and the Keycloak session end, and the next app request redirects to
  sign-in.
- **AC-004** Back-channel logout
  Given a user signed in to the app / When their Keycloak session ends outside the
  app (sign-out in another client, or an admin ending the session) / Then the app
  session ends, and the user's next app request redirects to sign-in.
- **AC-005** Server-side refresh
  Given a signed-in user whose access token has expired but whose Keycloak session
  is still within its idle and max lifetimes / When they make a request / Then the
  app refreshes the tokens server-side and serves the request with no redirect.
- **AC-006** Expired session
  Given a user whose Keycloak session has passed its idle or max lifetime / When
  they make a request / Then they are redirected to sign-in. If the request was a
  form post, its input is discarded: nothing is saved, and after signing in the
  user lands on the page the form was on (a GET). The sign-in page opens with the
  user's email pre-filled (passed to Keycloak as the OIDC `login_hint`) and the
  focus in Password. The app does not store the email for this; it reads it from
  the session's ID token at the redirect.
- **AC-007** Remember me
  Given the Keycloak sign-in page / When the user signs in with "Remember me"
  ticked / Then the session lasts up to 30 days (idle and max). With it unticked,
  the session lasts 30 min idle and 10 h max.
- **AC-009** Register
  Given the sign-in page / When a visitor chooses "Register" / Then the form asks
  for Email, Name, Password and Confirm password. On success the account is
  created and the user lands in the app (AC-002). The Name becomes the `name`
  claim (AC-008). Rules and messages: Email must be an email address Keycloak
  accepts and not already registered ("An account with this email already
  exists"; this reveals that an account exists, an accepted exception to the
  security rule for the local pilot without an email server, to revisit when
  email exists); Name is required ("Enter your name"), at most 255 characters (Keycloak's
  limit);
  Password at least 8 characters ("Password must be at least 8 characters"),
  with no other rule; Confirm password must match ("Passwords don't match").
  On any error nothing is created and the entered Email and Name are kept.
- **AC-009a** No password reset
  Given the sign-in page / When it is shown / Then it offers no "Forgot
  password?" link. A user who forgets their password asks the operator, who
  resets it in the Keycloak admin console.

### Isolation
- **AC-010** Own data only
  Given user A and user B / When A requests, edits, reorders or deletes a list or
  todo owned by B (for example, by changing an ID in a URL or form) / Then the app
  responds as if the item does not exist (404), and B's data is unchanged.

### Lists
- **AC-020** Create list
  Given a signed-in user with fewer than 100 lists / When they submit a list name
  that meets the list-name rule / Then the list is created at the bottom of their
  lists, with the trimmed name.
- **AC-021** Invalid list name
  Given the create or rename list form / When the submitted name is empty after
  trimming or longer than 100 characters / Then nothing is saved, and the form is
  shown again with the entered value and the message "List name must be 1–100
  characters".
- **AC-022** List limit
  Given a user with 100 lists / When they submit a new list / Then nothing is
  saved, and they see "You can have at most 100 lists".
- **AC-023** Rename list
  Given an existing list / When the user submits a new name that meets the
  list-name rule / Then the list shows the new trimmed name and keeps its position.
- **AC-026** Stale rename rejected
  Given a rename form opened while the list had name N / When the list was renamed
  elsewhere (another tab) before this form is submitted / Then nothing is saved,
  and the form is shown again with the message "This list changed since you
  opened it" and the list's current name.
- **AC-024** Delete list
  Given a list with any number of todos / When the user chooses "Delete list" /
  Then they are asked to confirm, and the prompt states how many todos will be
  deleted. On confirm, the list and all its todos are permanently deleted. On
  cancel, nothing changes.
- **AC-025** Reorder lists
  Given a user with two or more lists / When they drag a list to a new position,
  or use its "Move up", "Move down", "Move to top" or "Move to bottom" controls /
  Then the new order is saved and shown on every later page load.
- **AC-028** List summary
  Given a list / When the lists overview is shown / Then its card shows the
  number of its open todos ("4 open"; "No todos" when the list is empty; "All
  done" when every todo is done), the earliest due date among its open todos if
  any of them has one, and, when at least one open todo is overdue (AC-050 to
  AC-054), a badge with the count ("1 overdue"). From 1024 px, each list in the
  rail shows its number of open todos, and nothing when it is 0. The values
  reflect the saved state when the page is loaded.
- **AC-027** List colour
  Given any list / When it is shown on the lists overview / Then its card has one
  of four colours (lilac, mint, sky, peach), derived from the list's ID. The
  colour never changes when the list is renamed or reordered. It is not a
  setting, and two lists can share a colour.

### Todos
- **AC-030** Create todo
  Given a list with fewer than 500 todos / When the user submits a title that
  meets the title rule, and optionally a due date / Then the todo is created at
  the bottom of the list, not done, with the trimmed title.
- **AC-031** Invalid title
  Given the create or edit todo form / When the submitted title is empty after
  trimming or longer than 200 characters / Then nothing is saved, and the form is
  shown again with the entered values and the message "Title must be 1–200
  characters".
- **AC-032** Invalid due date
  Given the create or edit todo form / When the due date is not a real calendar
  date in `YYYY-MM-DD` form, or is outside 2000-01-01 to 2100-12-31 / Then nothing
  is saved, and the form is shown again with the entered values and the message
  "Enter a date between 2000 and 2100".
- **AC-033** Todo limit
  Given a list with 500 todos / When the user submits a new todo / Then nothing is
  saved, and they see "A list can hold at most 500 todos".
- **AC-034** Edit todo
  Given an existing todo / When the user submits a changed title and/or due date
  (including removing the due date) that meet the rules / Then the changes are
  saved, and the todo keeps its position.
- **AC-038** Stale todo edit rejected
  Given an edit form opened on a todo / When the todo's title, due date or done
  state was changed elsewhere (another tab) before this form is submitted / Then
  nothing is saved, and the form is shown again with the message "This todo
  changed since you opened it" and the todo's current values. Toggling done,
  deleting and reordering are not checked this way: they apply to the current
  state.
- **AC-035** Complete / uncomplete
  Given a todo / When the user toggles it done or not done / Then its state is
  saved, and it keeps its position in the list.
- **AC-036** Delete todo
  Given a todo / When the user chooses "Delete" / Then the todo is permanently
  deleted immediately, with no confirmation and no undo.
- **AC-037** Reorder todos
  Given a list with two or more todos / When the user drags a todo to a new
  position, or uses its "Move up", "Move down", "Move to top" or "Move to
  bottom" controls / Then the new order is saved and shown on every later page
  load. Done and not-done todos are reordered the same way.

### Bulk actions
- **AC-040** Mark all done
  Given a list with at least one todo that is not done / When the user chooses
  "Mark all done" / Then every todo in the list becomes done in one all-or-nothing
  operation. If it fails, no todo changes and the user sees an error message.
  Positions are unchanged.
- **AC-041** Clear completed
  Given a list with at least one done todo / When the user chooses "Clear
  completed" / Then they are asked to confirm, and the prompt states how many
  todos will be removed. On confirm, all done todos in the list are permanently
  deleted in one all-or-nothing operation. On cancel, nothing changes.
- **AC-043** Undo "Mark all done"
  Given "Mark all done" has just succeeded / When the list is shown / Then a
  message states how many todos it marked done ("5 todos marked done") with an
  "Undo" action. The message stays until the user's next action on the page or
  until they leave it, with no time limit; only the latest "Mark all done" can be
  undone. When the user chooses "Undo", the todos that "Mark all done" changed
  become not done again in one all-or-nothing operation, except those deleted or
  already reopened since. Positions are unchanged, and overdue badges return at
  once (AC-054). If the undo fails, no todo changes, and the user sees an error
  message and can try again.
- **AC-042** Bulk actions unavailable
  Given a list where no todo is open (for "Mark all done") or no todo is done
  (for "Clear completed") / When the list is shown / Then that action is hidden.

### Overdue
- **AC-050** Job flags overdue todos
  Given an open todo whose due date has passed in its owner's time zone / When the
  scheduled job runs (every 1 min) / Then the todo is flagged overdue, and the
  list shows an "overdue" badge on it.
- **AC-051** Flag clears immediately
  Given a todo flagged overdue / When the user completes it, removes its due date,
  or changes its due date to today or later (in their time zone) / Then the
  overdue badge is gone in the response to that action, without waiting for the
  job.
- **AC-054** Flag sets immediately on user action
  Given an open todo / When the user un-completes it, creates it, or sets its due
  date such that it is overdue (due date before today in their time zone) / Then
  the overdue badge shows in the response to that action, without waiting for the
  job.
- **AC-052** Done todos never show overdue
  Given a done todo whose due date has passed / When the list is shown / Then it
  has no overdue badge.
- **AC-053** Job run overlap and failure
  Given a job run that is still running or has failed / When the next run is due /
  Then two runs never process the same todos at the same time, and a failed run's
  todos are flagged by a later successful run. The failure is logged with its
  trace ID.

### No-JavaScript
- **AC-060** Every form works without JS
  Given a browser with JavaScript disabled / When the user performs any action in
  AC-003 and AC-020 to AC-043 / Then it completes with full-page form posts and
  gives the same saved result as with JS. Reordering uses "Move up", "Move
  down", "Move to top" and "Move to bottom", and confirmations use a
  confirmation page.

### Operations
- **AC-070** Liveness
  Given the app process is running / When `GET /health/live` is requested / Then
  it returns 200 without checking dependencies.
- **AC-071** Readiness
  Given the app is running / When `GET /health/ready` is requested / Then it
  returns 200 if Postgres is reachable, and 503 if not. Keycloak reachability is
  not checked.
- **AC-072** Traces and logs
  Given the local Compose stack with the OpenTelemetry collector / When a user
  makes a request, or the overdue job runs / Then a trace for it, with spans for
  its database calls, and its logs carrying the same trace ID, are visible in the
  collector's output.
- **AC-073** Error page
  Given any app request / When it fails with an unexpected server error / Then
  the user sees a page with the heading "Something went wrong on our side", the
  text "Your last change may not have been saved. Go back and try again." and a
  "Back to your lists" link. No error code is shown; the error is logged with its
  trace ID.

## Quality scenarios
- **QS-001** performance
  Stimulus: page loads and form posts · Environment: local Compose, 10 concurrent
  users, each with 100 lists of 500 todos · Response: served · Measure: p95
  ≤ 300 ms server response time.
- **QS-002** performance / reliability
  Stimulus: overdue job run · Environment: same data volume as QS-001 · Response:
  every todo overdue at run start is flagged · Measure: a todo becomes overdue and
  shows the badge within 2 min of local midnight in its owner's time zone
  (1 min schedule plus run time).
- **QS-003** security
  Stimulus: back-channel logout from Keycloak · Environment: local Compose ·
  Response: app session ended · Measure: 100% of requests made after Keycloak
  acknowledges the logout are redirected to sign-in.
- **QS-004** security
  Stimulus: cross-user access attempts on every list and todo route and action ·
  Environment: automated test with two users · Response: 404, no data change ·
  Measure: 0 successful cross-user reads or writes.
- **QS-005** accessibility
  Stimulus: all pages and flows, including reordering · Environment: keyboard only
  and screen reader · Response: every action can be completed · Measure: no
  WCAG 2.2 AA failures in an automated audit (axe) on every page; every action
  can be done with the keyboard alone.
- **QS-006** observability
  Stimulus: any request or job run · Environment: local Compose · Response:
  exported to the collector · Measure: 100% of requests and job runs have a trace
  visible within 10 s.

## Constraints
- Tier 1: Next.js modulith (`~/.claude/skills/design/tiers.md`).
- Identity: Keycloak via OIDC, run locally in Docker Compose. Back-channel logout
  is required. The sign-in and registration pages use a custom Keycloak login
  theme in the app's visual design. No email server: no password reset or email
  verification.
- Data: Postgres. Runtime: Docker Compose (self-hosted). CI: GitHub Actions.
- Every form works without JavaScript (progressive enhancement).
- Public GitHub repo: no secrets in the repo. Licence: MIT (`LICENSE`).
- No deadline.

## Data and privacy
- Personal data: the Keycloak subject ID, the `name` claim, the user's time
  zone, and the free text in list names and todo titles, which may hold personal
  information. The email address is not stored.
- Who may see it: only the owning user in the app; operators through the
  database.
- Retention: kept until an operator deletes it. A user deleted in Keycloak loses
  access, but their app data remains until an operator removes it.
- Telemetry: list names, todo titles and user names never appear in logs, trace
  attributes or span names. IDs (user, list, todo) may appear.

## Open questions
| # | Question | Owner | Blocks |
|---|---|---|---|
| — | None open. Q8 (licence) resolved: MIT. | — | — |

## Changelog
- 2026-12-07: created from `docs/notes/spec-notes.md` and the interview.
- 2026-12-07: resolved Q1–Q7 and Q9–Q12; added AC-008, AC-026, AC-038, AC-054.
- 2026-12-07: approved.
- 2026-12-07: amended at /ui-design gate 1, each change answered by Ali: AC-009
  register (email, name, password ≥ 8), AC-009a no password reset, AC-025 and
  AC-037 add "Move to top" / "Move to bottom", AC-027 list colour, AC-060 updated,
  AC-073 error page, constraint for the custom Keycloak theme.
- 2026-12-07: amended at /ui-design round 1, answered by Ali: AC-006 pre-fills
  the email on sign-in after an expired session (`login_hint`); AC-009 records the
  account-enumeration message as an accepted pilot exception.
- 2026-12-07: amended at /ui-design gate 2, each change answered by Ali: AC-009
  "Enter your name"; AC-028 list summary (open count, next due date, overdue
  count on cards; open count in the rail); AC-043 undo "Mark all done"; AC-060
  covers AC-043; Q8 resolved (MIT).
