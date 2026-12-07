<!-- Generated from docs/spec.md and docs/ui/brief.md; edit those, not this file. -->
# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack
Next.js modulith (tier 1), Postgres, Keycloak (OIDC) for sign-in, Docker Compose.
Server-rendered forms that work without JavaScript; JS enhances them. The sign-in
and registration screens are a custom Keycloak login theme.

## Users
Ali and a few pilot testers. Mostly on a phone, capturing todos and ticking them
off on the go, with many short visits a day; sometimes on a desktop browser.
Each user sees only their own lists and todos.

## Product Purpose
Personal todo lists: create lists, add todos with an optional due date, tick them
off, and see what is overdue. The product also exists to exercise the whole
build stack end to end; success is a small app that is complete and works
correctly, not a large feature set.

## Positioning
TBD (Ali): a pilot app, no market position stated.

## Operating Context
Quick, interrupted use on a phone. A due date is a calendar date in the user's
time zone; a todo becomes overdue the day after its due date. An overdue badge
appears within about a minute, or at once after the user's own change.

## Capabilities and Constraints
- Lists: create, rename, delete (with confirmation, deletes its todos), reorder.
  At most 100 per user; names 1–100 visible characters.
- Todos: title (1–200 visible characters), optional due date (2000–2100),
  done/not done; create, edit, complete/uncomplete, delete (instant, no undo),
  reorder. At most 500 per list. Completing a todo leaves it in place.
- "Mark all done" (all or nothing) and "Clear completed" (after confirmation).
  Each is hidden when it has nothing to act on.
- Edits from a stale form (another tab changed the item) are rejected with the
  current values shown.
- Every form works without JavaScript.
- Out of scope: sharing, notifications, mobile apps, public API, dark mode,
  languages other than English.
- Registration asks for email, name and password (at least 8 characters); no
  password reset (no email server). Reorder by drag or move up / down / to top /
  to bottom. Each list has a fixed pastel colour derived from its ID.
- An unexpected failure shows "Something went wrong on our side" with a way
  back to the lists.

## Brand Commitments
None. No logo, colours or typefaces exist. The name is "Todo". Fonts must allow
commercial self-hosting.

## Evidence on Hand
None. No users, data or testimonials exist; do not invent them.

## Product Principles
- The frequent job (add, tick off) takes the fewest possible steps on a phone.
- Destructive bulk actions confirm and say how many items they affect; single
  todo deletes are instant.
- Works without JavaScript first; JS only makes it smoother.
- The user's own text is shown in full and in any script, never truncated
  without a way to read it.

## Accessibility & Inclusion
WCAG 2.2 AA. Every action, including reordering, can be done by keyboard alone
and with a screen reader.
