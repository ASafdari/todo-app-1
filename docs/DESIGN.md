---
name: Todo
description: Personal todo lists, bright and pastel, phone first.
colors:
  surface: "#FFFFFF"
  ink: "#000000"
  muted-slate: "#5C5C66"
  outline: "#000000"
  hairline: "#E4E4EA"
  lime: "#D4FF3A"
  lime-deep: "#C2F01F"
  lime-wash: "#F4FFD6"
  lilac: "#D9C6FF"
  mint: "#B8F5B0"
  sky: "#BEE6FF"
  peach: "#FFD9A8"
  rose: "#FFC7D1"
  signal-red: "#C8102E"
  disabled-grey: "#F1F1F4"
typography:
  display:
    fontFamily: "Antonio, sans-serif"
    fontSize: "56px"
    fontWeight: 300
    lineHeight: 1.05
  display-lg:
    fontFamily: "Antonio, sans-serif"
    fontSize: "72px"
    fontWeight: 300
    lineHeight: 1.05
  headline:
    fontFamily: "Antonio, sans-serif"
    fontSize: "32px"
    fontWeight: 400
    lineHeight: 1.3
  title:
    fontFamily: "Outfit, sans-serif"
    fontSize: "23px"
    fontWeight: 500
    lineHeight: 1.3
  body:
    fontFamily: "Outfit, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.5
  label:
    fontFamily: "Outfit, sans-serif"
    fontSize: "14px"
    fontWeight: 600
    lineHeight: 1.5
rounded:
  sm: "8px"
  chip: "12px"
  control: "14px"
  card: "22px"
  full: "999px"
spacing:
  "1": "4px"
  "2": "8px"
  "3": "12px"
  "4": "16px"
  "5": "20px"
  "6": "24px"
  "8": "32px"
  "12": "48px"
  "18": "72px"
components:
  button-primary:
    backgroundColor: "{colors.lime}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    height: "52px"
    padding: "0 22px"
  button-primary-hover:
    backgroundColor: "{colors.lime-deep}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    height: "52px"
  button-danger:
    backgroundColor: "{colors.signal-red}"
    textColor: "{colors.surface}"
    rounded: "{rounded.control}"
    height: "52px"
  chip:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.chip}"
    height: "44px"
  chip-selected:
    backgroundColor: "{colors.lime}"
  list-card:
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: "16px"
  field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    height: "52px"
  badge-overdue:
    backgroundColor: "{colors.rose}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
---
<!-- Generated from docs/ui/ (tokens.json, directions/notes.md, brief.md); edit those, not this file. -->

# Design System: Todo

## Overview

**Creative North Star: "The Pastel Desk"**

A white desk with a few bright, outlined cards on it. Each list is a pastel card,
slightly askew, as if just put down; open one and the work surface is white and
calm, outlined in thin black lines, with lime marking the one thing you can act on
or have chosen. Colour lives on the lists; the todos stay plain so they scan fast
on a phone.

Taken from Ali's Dribbble reference (`docs/ui/references/dribble-*.webp`): the
outline weight, the pastel set with lime, the condensed title, the chip row and the
square "+". Not taken: a card per todo, overlapping cards, grey text on pastel.

**Key Characteristics:**
- 1.5 px black outlines instead of shadows.
- Lime for selection and the primary action only.
- Four pastels for lists, never for state.
- A condensed light title over a rounded geometric sans.
- List cards tilted ±1–1.5°, never overlapping; they straighten on hover and focus.

## Colors

Bright pastels and one electric lime on white, drawn in black.

### Primary
- **Lime** (#D4FF3A): the selected list chip, the primary button, a checked box,
  the field focus glow. Hover: **Lime Deep** (#C2F01F). Wash (#F4FFD6) tints
  outlined controls on hover.

### Secondary
- **Lilac** (#D9C6FF), **Mint** (#B8F5B0), **Sky** (#BEE6FF), **Peach** (#FFD9A8):
  list cards only. A list's colour is derived from its ID (AC-027).

### Tertiary
- **Rose** (#FFC7D1): the "Overdue" badge fill, with ink text and an outline.
- **Signal Red** (#C8102E): destructive buttons, error text and error borders.

### Neutral
- **Ink** (#000000): all text, outlines and the focus ring.
- **Muted Slate** (#5C5C66): dates, hints, done titles.
- **Hairline** (#E4E4EA): row separators inside a panel.
- **Surface** (#FFFFFF): the page and every panel.

### Named Rules
**The Lime Means Yours Rule.** Lime marks what is selected or the next action.
It never fills a list card or decorates.
**The Ink on Pastel Rule.** Text on any pastel is ink. Never grey.

## Typography

**Display Font:** Antonio (sans-serif fallback), Light 300.
**Body Font:** Outfit (sans-serif fallback).

**Character:** a tall, quiet condensed title against a round, friendly sans.

### Hierarchy
- **Display** (300, 56 px phone / 72 px from 768 px, 1.05): the screen title
  ("Your lists", a list's name). One per screen.
- **Headline** (400, 32 px, 1.3): section headings in sheets and the first-run
  heading.
- **Title** (500, 23 px, 1.3): the list name on a card; dialog headings at 21 px.
- **Body** (400, 16 px, 1.5): todo titles, fields, buttons (600), and every
  sentence: hints, error lines, banners, toasts, dialog and empty-state copy.
- **Label** (600, 14 px): meta lines, field labels, small and text buttons,
  badges, list summaries and rail counts. Nothing is smaller than 14 px.

### Named Rules
**The One Tall Title Rule.** Antonio appears once per screen, as its title. Never
in buttons, labels or todos.

## Layout

Phone first. One column of at most 760 px for a list; the overview grid widens to
1080 px with 2 / 3 / 4 columns at under 768 / 768 / 1200 px. Spacing is a 4 px
scale (4–72 px); 20 px side padding on a phone. Tap targets are at least 44 px;
buttons and fields are 52 px. On a phone the add field is pinned to the bottom of
the list screen; from 768 px it sits after the list.

## Elevation & Depth

Flat. Depth comes from outlines and colour, not shadow. The only shadow is
`overlay` (0 16 px 40 px #00000029), for dialogs and toasts above a scrim
(#00000066).

## Shapes

Rounded rectangles with 1.5 px ink outlines: badges 8 px, chips 12 px, buttons
and fields 14 px, cards, panels and dialogs 22 px. Checkboxes are 26 px circles (`full`)
with a 2 px outline. The list cards' tilt (−1.5°, 1.5°, 1°, −1°, repeating) is the
only rotation in the system.

## Motion

Motion answers an action and shows what changed; nothing moves on its own
except the pending spinner. Durations: `fast` 150 ms (checkbox fill, tick draw,
dialog close), `base` 200 ms (title fade, reorder slide, dialog open), `slow`
250 ms, `spin` 800 ms (one spinner turn). Easing: `out` for things arriving,
`in-out` for things moving or leaving, `linear` for the spinner only. Under
reduced motion nothing moves: colours and opacity still change, rows jump, and
the spinner stands still beside its label. Per element: `docs/ui/brief.md`,
Motion spec.

## Components

- **Buttons:** primary lime, secondary white, danger red; all outlined, 52 px,
  semibold 16 px. Disabled: grey fill, grey outline, muted text.
- **Chips:** outlined, 44 px, 12 px radius; the current list is lime.
- **List card:** a pastel, outlined, 22 px card with the list name (23 px) and a
  round outlined arrow; tilted, straightening on hover or focus (200 ms, ease out).
- **Todo row:** checkbox, title with an optional meta line (date, "Overdue"
  badge), actions button; rows separated by hairlines inside one outlined panel.
  Done: lime check, muted title, struck through.
- **Field:** outlined, 52 px; focus adds a 3 px lime glow; error: 2 px red
  outline and a red message below.
- **Dialog:** an outlined white panel on a scrim with the overlay shadow;
  buttons share the width, Cancel first.

## Do's and Don'ts

- **Do** keep text ink on every pastel and on lime.
- **Do** keep every todo a row; colour belongs to lists.
- **Don't** use offset block shadows; this is not neobrutalism.
- **Don't** overlap cards or tilt anything other than list cards.
- **Don't** use lime for a list colour or decoration.
