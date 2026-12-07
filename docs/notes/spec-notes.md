Pilot app "Todo" — tier 1 (Next.js modulith). Purpose: a small but complete app
that exercises the whole factory stack end to end. Public GitHub repo.

Users and auth
- Users sign in with Keycloak (OIDC, local Keycloak in Docker Compose) and sign out.
- Signing out in Keycloak ends the app session too (back-channel logout).
- Sessions refresh server-side; an expired session sends the user back to sign-in.

Lists and todos
- A signed-in user creates, renames and deletes lists.
- A list holds todos: title (required), optional due date, done/not done.
- Create, edit, complete/uncomplete and delete todos.
- Users only ever see and change their own lists and todos.

Bulk actions
- "Mark all done" for a list.
- "Clear completed" removes all done todos from a list, after a confirmation.

Due reminders
- A scheduled background job flags todos that are past their due date.
- Overdue todos show an "overdue" badge in the list.

Operations
- Traces and logs visible in a local OpenTelemetry collector.
- Health endpoints /health/live and /health/ready.
- Every form works without JavaScript.

Out of scope
- Sharing lists between users, email or push notifications, mobile apps,
  public API.