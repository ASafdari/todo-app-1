# Audit (step 11, 2026-12-07)

Target: `docs/ui/components.html` and `docs/ui/screens/*.html` (static mockups,
light only per the brief). Evidence:
- `checks --tokens-css`: contrast, 24 px targets, overflow, off-token colours.
- `impeccable detect`: `[]`.
- A Playwright DOM pass per band: accessible names, labels, duplicate ids,
  `aria-*` references, landmarks, h1 per band, heading order, decorative SVGs.
- All 5 stories at 390.

## Audit health score

| # | Dimension | Score | Key finding |
|---|-----------|-------|-------------|
| 1 | Accessibility | 3 | AA met in the mockups. Screen-reader announcements can only be verified in the built app |
| 2 | Performance | 4 | Static pages: one spinner animation and two CSS masks. App performance is not measurable here |
| 3 | Theming | 3 | Everything is on tokens, except the spinner's `800ms` literal |
| 4 | Responsive design | 3 | Reflows at 390/768/1440 and at 200% text. Rail and chip names are truncated at 200% |
| 5 | Implementation integrity | 3 | Coherent token system. Round 3 found an unbalanced tag that no check caught; now checked |
| **Total** | | **16/20** | **Good** |

## Implementation integrity verdict
**Pass.**
- **Colour roles:** every colour, size and radius comes from `tokens.css`.
  `checks --tokens-css` finds no off-token value, and the palette roles in
  `brief.md` match what the screens use.
- **Detector:** `impeccable detect` reports nothing.
- **Visual judgement (reviewers):** the rows inside the list card are a
  generic task-list kit. The direction lives in the tilted pastel cards, the
  condensed titles and the pastel list header.

## Findings fixed in this step

These were P2/P3 by the playbook's scale. They were cheap, so I fixed them
anyway.

| Sev | Issue | Fix |
|---|---|---|
| P2 | Most bands had no `<main>`, and on list screens it wrapped only the todo panel | Every band has exactly one `<main>`. The todo panel is a labelled region ("Todos in Home"), and `stories/tick-off.json` selects it as `role=region` |
| P2 | No heading while a list is renamed inline (the field replaces the h1) | Visually hidden h1 "Rename list" |
| P3 | Register field-error state referenced a hint id that isn't rendered (`aria-describedby`) | The hint is referenced only while it is shown |
| P3 | The checkbox tick SVG wasn't `aria-hidden` | Hidden |
| P3 | A dead `.zoom2` rule from round 2 | Removed |

After the fixes:
- the DOM pass finds 0 issues in all 11 files;
- `checks` and `detect` are clean;
- every story passes within budget.

## Remaining (P2–P3), for gate 2

**[P2] Long names truncated in the rail and chips at 200% text**
- **Location:** `list.html`, the 100-lists band and the 200% band.
- **Category:** Responsive.
- **Impact:** a user sees "Books to re…". The full name is the link's
  accessible name and the list's own h1, so nothing is lost, but it can't be
  read in place.
- **Recommendation:** let rail names wrap to two lines at 200%.
- **Suggested command:** `/impeccable adapt`.

**[P2] Register clears both passwords after a server-side error**
- **Location:** `register.html`, field-errors band.
- **Category:** Accessibility (WCAG 3.3.7 Redundant Entry; passwords are
  exempt, so this is a UX cost, not a failure).
- **Impact:** about 2 retyped inputs per bad submit, mainly without JS.
- **Recommendation:** this is the stock Keycloak behaviour, kept on purpose and
  recorded in `rounds.md`. Add the hint "Enter your password again" if Ali
  wants it.
- **Suggested command:** `/impeccable clarify`.

**[P3] Icons and the checkbox don't scale with 200% text**
- **Location:** todo rows, add bar.
- **Category:** Responsive.
- **Impact:** a 26 px checkbox next to 32 px text. Still operable and above
  24 px.
- **Recommendation:** size icons in `em` in the app components.
- **Suggested command:** `/impeccable adapt`.

**[P3] Spinner duration `800ms` is a literal**
- **Location:** `app.css` `.spinner`.
- **Category:** Theming.
- **Recommendation:** add a `duration-spin` token in the motion step.
- **Suggested command:** `/impeccable animate`.

**[P3] Secondary text is 14 px (`text-sm`) on phones**
- **Category:** Accessibility (no WCAG requirement; AA contrast is met).
- **Recommendation:** a type-scale change is a token change, so it's Ali's
  call at gate 2.
- **Suggested command:** `/impeccable typeset`.

## Patterns and systemic issues
- The mockups come from a generator, and its string replacements can fail
  silently. Every round now also runs a tag-nesting check.
- Screen-reader announcements are declared but can't be verified in static
  mockups:
  - `role="status"` on toasts;
  - `role="alert"` on error banners;
  - `aria-busy` on loading states.

  `/build` must verify them in the app.

## Positive findings
- Every interactive element has an accessible name, and every field has a
  label.
- Focus rings are visible on every control (shown in the components sheet).
- A keyboard and no-JS alternative exists for every drag: the Move items in
  the menu and on the edit pages.
- 200% text reflows at all three widths, with no horizontal scroll.
- Hebrew, Japanese and emoji text renders correctly; `dir="auto"` is on user
  text.
- 22 contrast pairs are declared and checked in `tokens.json`.

## Recommended actions
1. **[P2] `/impeccable adapt`:** wrap rail names at 200%, and size icons in `em`.
2. **[P3] `/impeccable animate`:** tokenise the spinner duration (part of the
   motion step).
3. **[P3] `/impeccable polish`:** a final pass once Ali decides the gate 2
   questions.
