# Directions

All three show the same content: the "Home" list on 7 Dec 2026 (7 todos: 1
overdue, 2 done, 3 with due dates, 1 long title) plus the core components. They
differ in world (type, palette, signature move) **and** in how the product is
organised (how you reach a list, where you add, what leads).

Bars (see `references/sources.md`): **Trello's phone Inbox** for the list on a
phone (big title, capture field pinned in thumb reach) and **Todoist's app
screenshot** for the desktop list (row rhythm, round checkbox, meta line under
the title, add at the end of a list).

Date format in all three: "Fri 12 Dec" (English, day before month, as in the
Amsterdam default zone). This is a design choice, not in the spec.

---

## A. Marigold notepad
- **Organisation:** stack navigation. Home is the lists overview; a list opens
  full screen with a "Lists" back link. Add field pinned to the bottom on a phone
  (the Trello bar), at the end of the list on desktop. Desktop is a single
  centred 640 px column: the same stack, no sidebar.
- **Palette:** paper `#FFFFFF`, marigold tint `#FFF6DC` (bars, selected), ink
  plum `#2B2238` (text), muted `#6B6178`, marigold `#F2B01E` (signature,
  checkbox fill; never text), action plum `#4B2E83` (buttons), overdue
  `#B42318` on `#FDECEA`.
- **Type:** Recursive, one family on two axes: Casual 1 (hand-lettered) for the
  wordmark and list titles, Casual 0 (linear) for everything else. Scale 1.2:
  14 / 16 / 19 / 23 / 28 px.
- **Signature move:** a done todo is crossed out by hand: a wavy marigold stroke
  drawn across the title, and the round checkbox fills marigold with a plum tick.
- **Principle:** a paper list you cross things off, made of standard controls.
- **Against the bar:** matches Trello's pinned capture field and big title on a
  phone; Todoist's row rhythm (title plus meta line, ~44 px rows).
- **Default check:** plum plus marigold on white avoids the cream-serif-terracotta
  and grey-plus-one-accent defaults. The risk is the hand-drawn stroke reading
  as a costume; it only appears on done todos, where it carries meaning.

## B. Mint tabs
- **Organisation:** the last-opened list is home. Lists are tabs (a horizontal
  scrolling row of chips) above the todos, so switching lists is 1 tap with no
  overview screen; "New list" is the last chip. The add field sits at the
  **top** of the list, under the tabs. Desktop: the tabs become a left sidebar.
- **Palette:** ground `#F3FAF5`, surface `#FFFFFF`, ink `#15302A`, muted
  `#4F6B62`, green `#1E7F5C` (actions, selected tab, checked), coral `#F26B4F`
  (overdue badge fill, ink text on it), coral tint `#FFE7E1`.
- **Type:** Figtree, one family. Scale 1.2: 14 / 16 / 19 / 23 / 28 px; list title
  28 semibold.
- **Signature move:** the soft pebble checkbox: a 28 px squircle that fills green
  with a white tick, and a done row settles into a mint band.
- **Principle:** your lists are always one tap apart.
- **Against the bar:** Todoist's list rhythm and sidebar on desktop; on a phone it
  departs from Trello's bottom field (add at the top) to keep the tabs and the
  add field together.
- **Default check:** green plus coral is a common "friendly app" pairing. It's
  kept because it maps to meaning (green = done, coral = overdue), not decoration.

## C. Berry board
- **Organisation:** every list at once. Desktop shows lists side by side as
  columns (a board), each with its own add field at the top; there's no
  navigation at all for 3–6 lists. Phone: one column per screen, swiped
  sideways (scroll snap), with a "Lists" button that opens a picker sheet for
  direct jumps.
- **Palette:** ground `#FFF5F7` (rose tint), surface `#FFFFFF`, ink `#2A1420`,
  muted `#6E5562`, berry `#A3204F` (actions, overdue leaf), sun `#FFC24B`
  (today), border `#F1DCE3`.
- **Type:** Bricolage Grotesque for list titles and the wordmark (warm,
  characterful), Atkinson Hyperlegible for todos and UI (built for legibility).
  Scale 1.2.
- **Signature move:** due dates as tear-off calendar leaves: a small chip with the
  month above a big day number. Overdue leaves turn berry and say "Overdue".
- **Principle:** see everything you have to do without opening anything.
- **Against the bar:** a desktop layout Todoist doesn't have (a board); the phone
  swipe has no Trello-style pinned field, so its add field is at the top of each
  column.
- **Default check:** the column board risks the SaaS card kit. The columns are
  plain panels, with no shadows, gradients or nested cards.

---

## D. Pastel outline (from Ali's Dribbble reference, added 2026-12-07)
- **Organisation:** the lists overview is home: pastel cards, 2 columns on a
  phone, 3 on a tablet and 4 on desktop, each tilted ±1–1.5° with no overlap,
  showing the list name only. A list opens with an outlined chip row of every list
  (lime = current, "All lists" first) for 1-tap switching, a condensed title, the
  bulk actions, the todos as outlined rows in one panel, and the add field pinned
  to the bottom on a phone (static in this mockup so the full-page capture shows
  it in place). From 1024 px a 240 px left rail replaces the chip row (Ali,
  2026-12-07, after review round 1).
- **Palette:** paper `#FFFFFF`, ink `#000000` (text and 1.5 px outlines), muted
  `#5C5C66`, hairline `#E4E4EA`, lime `#D4FF3A` (selected chip, primary action,
  checked), pastels lilac `#D9C6FF`, mint `#B8F5B0`, sky `#BEE6FF`, peach `#FFD9A8`
  (list cards), rose `#FFC7D1` (overdue badge), danger `#C8102E`.
- **List colour:** automatic, stable per list: derived from the list's ID
  (4 colours: lilac, mint, sky, peach; lime is kept for selection and the main action, Ali 2026-12-07), so reorder and rename never change
  it. Not a setting; two lists can share a colour (Ali, 2026-12-07).
- **Type:** Antonio Light (condensed) for screen titles and the first-run
  heading; Outfit for everything else. Title 56 px phone / 72 px desktop.
- **Signature move:** the overview as a desk of slightly tilted pastel cards, each
  straightening on hover or focus.
- **Principle:** bright, outlined and calm: colour lives on the lists, the work
  surface stays white.
- **Against the bar:** follows the Dribbble shot's outlines, chip row, lime
  selection and condensed title; keeps Trello's pinned capture field and
  Todoist's row rhythm for the todos, because the shot has no checklist.
- **Default check:** black outlines plus lime can tip into neobrutalism; D uses no
  offset block shadows and keeps 22 px radii, so it stays soft. The brief said
  *warm*; this palette is brighter and cooler (lilac, sky, lime), with peach and
  mint as the warm notes. Confirm the brief's feel words at the gate.
