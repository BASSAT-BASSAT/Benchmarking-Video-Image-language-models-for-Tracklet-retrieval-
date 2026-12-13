---
name: SHAWAF light table
description: Contact-sheet lab log for PE-B/16 fine-tuning and pruning results.
colors:
  lightbox: "#d5dee6"
  lightbox-deep: "#c5d0da"
  film: "#161311"
  gate: "#0e0c0b"
  paper: "#f3f6f8"
  ink: "#1a1c1e"
  ink-soft: "#3a4652"
  grease: "#e2a51a"
  keep: "#1f6b45"
  stain: "#8d2f3c"
typography:
  display:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "4.6rem"
    fontWeight: 700
    lineHeight: 0.92
    letterSpacing: "-0.03em"
  body:
    fontFamily: "Barlow, Segoe UI, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.5
    letterSpacing: "0em"
  slate:
    fontFamily: "Barlow Condensed, Arial Narrow, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "0.04em"
rounded:
  none: "0px"
spacing:
  sm: "0.7rem"
  md: "1.25rem"
  lg: "2.75rem"
components:
  frame:
    backgroundColor: "{colors.film}"
    textColor: "{colors.paper}"
    rounded: "{rounded.none}"
    padding: "0.55rem 0.45rem 0.7rem"
    width: "168px"
  log:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.none}"
    padding: "0.7rem 0.75rem"
---

# Design System: SHAWAF light table

## Overview

A cool lightbox with film frames pulled across it. Numbers sit inside the frame, like an exposure, and a grease-pencil ring marks a cut that held Rank-1. The lab log underneath is paper on the same table. The system is for reading measurements, not for a product dashboard.

## Colors

### Primary

Grease pencil `#e2a51a` marks a kept result and the text links in the film-black header. It is not a general accent.

### Secondary

Stain `#8d2f3c` is only for a measurement that was not run. Keep `#1f6b45` is only for a recovered Rank-1 in the log.

### Neutral

Lightbox `#d5dee6` is the page ground. Film `#161311` is the header and the frames. Paper `#f3f6f8` is the log and the charts. Ink `#1a1c1e` is body text. Soft ink `#3a4652` is secondary text, tinted from the lightbox rather than gray.

### Named Rules

Grease pencil marks one decision. It does not color headings, buttons, or body text.

## Typography

Barlow Condensed carries the headline, the slate under each frame, and the table headers. Barlow carries the prose and the numbers. Numerals are tabular. Checkpoint paths stay in Barlow at a smaller size. Monospace is not part of this system.

### Hierarchy

Display is the one sentence in the black header, up to 4.6rem. Section headings are Condensed, about 2.4rem. Body is 1.0625rem, measure under 68ch.

## Layout

Content width is 1120px. The film strip is the first thing under the header and scrolls sideways on a wide screen. Below 800px it becomes two columns. More space sits above a section heading than below it.

## Elevation & Depth

One shadow, under the frames: `0 18px 40px rgba(22, 19, 17, 0.28)`. The log uses a lighter one: `0 10px 28px rgba(22, 19, 17, 0.12)`. Corners stay square.

## Shapes

Frames are rectangles. Sprocket holes are a row of circles along the top and bottom edge of a frame. Charts are bars on paper, with amber fill or an amber outline for blocks that were removed.

## Components

### Film frame

A black rectangle, perforation dots, a dark gate with the measurement, and a condensed slate. A kept attempt adds a tilted amber ellipse. Hover lifts the frame 3px.

### Lab log

A paper table. The row targeted by a frame link picks up a grease-pencil wash `#f8e7b8`.

## Do's and Don'ts

### Do

- Put the measurement inside the frame.
- Leave an unrun held-out cell visibly empty.
- Keep body text on the lightbox or on paper, never on grease pencil.

### Don't

- Turn the frames into rounded cards.
- Use the amber as a background for a section.
- Add a second display face.
