# 07 · Components

Every component lists: anatomy → spec → states → do/don't. Templates live in `assets/compose/Components.kt` and `assets/web/oneui.css`.

## 1. Card & grouped list (the workhorse)
- Container: `#FCFCFF` / `#17171A`, radius 26dp, 10dp side margin, no shadow, no border.
- Group several rows into one card; separate groups with 10–16dp + optional section label (13sp gray, 24dp start inset).
- Hairline dividers between rows, inset to the text start, none after the last row.
- First/last rows inherit the card corners (clip the ripple/pressed overlay to the card shape).

## 2. List row
| Variant | Height | Anatomy |
|---|---|---|
| Single-line | 52–56dp | [icon 24dp or coloured-circle icon 28dp] · 16dp · title 17sp |
| Two-line | 64–72dp | title 17sp + summary 13sp (gray) or value (accent blue) |
| With control | same | trailing switch / radio / chevron-less value; vertical divider before a switch when the row itself navigates |
| Contact/avatar | 56–64dp | 40dp circular avatar (photo or tinted initials) · name |
| Call log / timestamp | 64dp | leading 20dp direction glyph · name/number · trailing time 12sp + SIM badge |
- Leading icon colours (Settings): each category icon sits in a 28dp **coloured circle** (blue, green, orange, purple…) with a white glyph.
- No trailing chevrons for navigation rows (One UI omits them).
- Pressed: overlay `#1A000000` / `#33FFFFFF` clipped to the row + list recoil (scale 0.99).

## 3. Buttons
| Type | Look | Use |
|---|---|---|
| **Capsule tonal (default)** | gray fill (light `#E4E4E7`-ish / dark `#3A3A3D`), on_surface text 15sp semibold, height 40–48dp, horizontal padding 20–24dp | "Set goal", "Merge", "Create group", "Close all", "Fix now" |
| **Text button** | accent-blue text, no container | in-card actions ("Check now", "Focus mode", "Try now") |
| **Filled accent** | accent fill, white text, capsule | rare: primary confirm in dialogs/onboarding, "Install" |
| **Icon button** | 24dp glyph in 40dp slot, no container (inside pills/toolbars) | toolbar actions |
| **Circular action** | 56–72dp circle (Calculator keys, Lap/Start, record FAB) | keypads, media |
Press: recoil scale **0.96**, overlay, 100ms in / 350ms out. Disabled: alpha 0.4.

## 4. Chips
- Capsule, height 32–36dp, 14sp medium, 12–16dp horizontal padding.
- Filter/segment chip: selected = gray capsule fill, unselected = text only.
- Suggestion chip (Bixby): 1dp outline (AI gradient or gray_20), no fill.
- Press: recoil (chip interpolator = default easing).

## 5. Bottom input pill (search / quick add)
| Property | Value | Tag |
|---|---|---|
| Size | ≈245 × 46dp on phone (≈64% width), centred | MEASURED (My Files, Settings) |
| Position | 8dp above safe bottom (same baseline as bottom nav; apps use one or the other) | MEASURED |
| Content | 20dp search glyph · placeholder 16sp gray · trailing mic 24dp | OBSERVED |
| Material | glass (light `#FCFCFF`-ish, dark `#313131`) + elevation 4dp | MEASURED |
| Quick-add variant | "Add on 27 Nov" placeholder + trailing **+** (Calendar) / mic (Reminder); a 52dp circle FAB may sit to its right | MEASURED |
Tap → expands into the full search screen (shared-element or fade-through, 300–450ms, default easing); keyboard rises with the field riding above it (Bixby).

## 6. FAB
- Circle 52–56dp (Calendar 52, Health 56), glass or accent-filled, elevation 4dp, at the bottom-end next to (8dp gap) the bottom pill or centred (Voice Recorder: red filled circle with white mic).
- Never Material's rounded-square FAB, never extended FAB.

## 7. Suggestion / promo card (dismissible)
Card (26dp) · ✕ 24dp top-end (12dp inset) · centred bold 15–16sp title · 13sp gray body · gray capsule CTA. Lives at the top of content or in the hero area. Dismiss: fade + collapse height 300ms default easing.

## 8. "Looking for something else?" card
Last card on settings-like screens: tinted surface (light blue-gray), bold title, list of accent-blue text links.

## 9. Stat tile / dashboard tile
- Card 26dp, 16–20dp padding; caption 13sp top-left; big numeral (bold 34–44sp, or light gray for time); optional ring/bar chart right; status word coloured (green "Good", "Fair").
- Bento grids on dashboards (Health): 2 columns phone, 4–6 tablet, 10dp gaps.

## 10. Switch / radio / checkbox
- Switch: solid `44×24dp` pill track (`CircleShape`) with a solid `20dp` `#FCFCFF` circular thumb inset `2dp` (`2dp` OFF → `22dp` ON). OFF track = solid `#A3A3A7` (light) / `#4D4D52` (dark); ON track = solid `#387AFF` (light) / `#528BFF` (dark). No hollow outline ring.
- Radio: circle, selected = accent fill ring + dot.
- Checkbox in lists (Reminder): circular outline checkbox, completed = filled + strike-through gray text.
- Motion: thumb travel 250ms default easing.

## 11. Sliders
- Thick rounded track (≈ 18–24dp tall in QS, ≈ 6dp in Settings) with round thumb; brightness/volume in QS are **vertical capsules**.

## 12. Dialogs [DECODED motion]
- Card 26dp, centred (phone: 10–16dp from bottom on Samsung "bottom dialogs" is common), content padding 24dp, title 19sp bold, body 15sp, buttons as text buttons or capsule row at the bottom, divider-free.
- Enter: translateY from offset + alpha 0→1 (150ms), 300ms, sine_out_80 `(0.17,0.17,0.2,1)`; Exit: 300ms translate, alpha 100ms.
- Background: blur (tier C) + `#0D000000` dim.

## 13. Popup / overflow menu [DECODED]
- Glass panel, radius 26dp (16dp for small), elevation 8dp, items 48–52dp, 16sp.
- Enter: scale 0.8→1 from the anchor (pivot at anchor corner) 350ms default easing + alpha 200ms. Exit: scale →0.8, alpha →0, 200–250ms `(0.4,0,1,1)`.

## 14. Bottom sheet
- Radius 28dp top corners, handle 32×4dp capsule, blur behind 30dp (SystemUI token), slide in 20% + fade (250–300ms decelerate).

## 15. Toast / snackbar
- Dark gray capsule (`#3A3A3D`@~95% light mode, `#4D4D52` dark), white 14sp text, 16dp horizontal padding, floats ≈16dp above the bottom chrome, centred.

## 16. Progress & indicators
- Usage bars (Device care, My Files storage): 6dp tall rounded bar, accent/green fill, gray_10 track.
- Rings (Wellbeing donut, Health activity heart): thick 10–14dp strokes, multi-colour segments with round caps.
- Page dots: 6dp, selected darker.

## 17. Empty & onboarding states
- Large illustration or icon (60–96dp), 19sp bold title, 15sp gray body, one capsule CTA. Centred vertically in the remaining space.

## 18. Pickers
- Wheel pickers (Timer): 3 columns, centre row bold accent, neighbours fade by distance, colon separators; presets as capsule chips below.
