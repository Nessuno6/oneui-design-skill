# 04 · Shape, elevation, borders

## 1. Radius tokens
| Token | Value | Used for | Tag |
|---|---|---|---|
| `radius.capsule` | 999dp (= half height) | Bottom nav, top action pill, ☰ island, search/input pills, buttons, chips, selected-tab indicator, toasts, go-to-top, FAB | DECODED (`sesl_figma_floating_component_background_radius`) |
| `radius.card` | **26dp** | Content cards, grouped lists, tiles, suggestion cards, dialogs | DECODED (`sesl_rounded_corner_radius`) |
| `radius.panel` | 28dp | Quick panel, large floating panels, sheets | DECODED (SystemUI `qs_corner_radius`, `panel_radius`) |
| `radius.panel.overlay` | 46dp | Tablet overlay shade panel | DECODED |
| `radius.window.swipe` | 40dp | Window during swipe-back / app launch end | DECODED |
| `radius.tile.small` | 16dp | Small sheets, popups, preview windows | DECODED (launcher) |
| `radius.thumb` | 12dp | Recents thumbnails, image thumbnails inside cards | DECODED |
| `radius.mini` | 8dp | Tiny thumbnails, badges | DECODED |

Corner style: plain circular arcs (`RoundedCornerShape`) are acceptable; Samsung's look is closer to a continuous curve — if available use a smoothed/squircle shape at the same radius.

## 2. Elevation tokens [DECODED]
`sm 2dp · md 4dp · lg 8dp · xl 16dp`
| Element | Elevation |
|---|---|
| Cards, list groups | **0** (flat) |
| Floating toolbar / bottom pill / top pill | md 4dp |
| Go-to-top button | md 4dp |
| FAB | md 4dp |
| Popup menus | lg 8dp |
| Dialogs | xl 16dp (+ blur/dim behind) |

**Shadow appearance [MEASURED]:** very soft and wide — the background darkens only 4–6% over ~25px (~9dp) around a pill; no visible hard edge. In Compose use `shadow(elevation = 4.dp, shape = CircleShape, ambientColor = Black.copy(.06f), spotColor = Black.copy(.10f))` or a custom blurred shadow. **In dark mode shadows are invisible — rely on the rim (below).**

## 3. Rim (edge highlight) [MEASURED]
Floating glass has a 1px rim:
- Light: slightly darker edge (`#000000` @ 5%) — reads as `#D4E6E8` against `#E4F7F9` in Clock.
- Dark: **lighter top edge** (`#FFFFFF` @ 8–12%), fading toward the bottom, plus a soft inner glow on the selected capsule.
Exception: Samsung window-level blur (QS style) draws **no rim** (`05` §6).

## 4. Borders & dividers
- Cards: **no border, no shadow.** Separation = brightness difference (card `#FCFCFF` on bg `#F3F3F5`).
- Dividers: only *inside* a card between rows, hairline (1px), inset to the text start (not under the leading icon), never touching the card edges, never after the last row.
- Outlined elements: only chips (1dp outline, gray_20 or AI gradient) and the toggle OFF track.

## 5. Shape language summary
- Floating = capsule. Content container = 26dp. System panel = 28dp. Media thumbnail = 12dp. Never mix two radii on one card.
- Never use sharp corners (0dp) on any visible container except full-bleed media grids (Gallery thumbnails are square edge-to-edge with 1–2dp gaps).
