# 06 · Navigation & chrome

All apps share Samsung's `sesl_floating_toolbar_layout` / `floating_bottom_*` framework, which is why these numbers are identical across apps.

## 1. Floating bottom navigation pill
![reference](../assets/screens/nav_clock.jpg)

### Spec
| Property | Value | Tag |
|---|---|---|
| Height | **56dp** (icon+text and icon-only) | DECODED |
| Position | centred; bottom edge **8dp above the safe-area bottom** (navigation bar inset) | MEASURED |
| Outer container | 68dp tall band (56 + 8 bottom + 4 top) | MEASURED |
| Horizontal inner padding | **4dp** (2dp when 5 items) | DECODED |
| Item width | min **56dp**, max **96dp**; items share width equally; typical 3-tab 232dp, 4-tab 241–305dp, 5-tab 344dp | DECODED + MEASURED |
| Max pill width | **430dp** | DECODED |
| Icon | 24dp | DECODED |
| Label | 10sp, regular; **bold** when selected | DECODED |
| Icon-label layout | icon centred, label below, ~2dp gap | OBSERVED |
| Selected indicator | capsule filling the item width, **4dp vertical inset** (→48dp tall), 8dp side padding for content, radius 999 | DECODED |
| Selected colour | light: black ~13% (`#DBDBDB` on gray bg); dark: white ~24% (`#3D3D3D`) | MEASURED |
| Selected icon | filled variant (outline when unselected) | OBSERVED |
| Material | glass (`05` §A), elevation 4dp | DECODED |
| Badge | dot 6dp, or "N" badge offset 3dp start / 6dp top | DECODED |
| Disabled item alpha | 0.4 | DECODED |

### Variants
- **Icon + label** (Phone, Gallery, Health, SmartThings, Store).
- **Icon-only** (Clock): item 48dp-wide icon slots, capsule wraps the icon with 8dp side padding.
- **Pill + separate FAB circle** (Samsung Health): 56dp circle, same glass, 8dp gap to the right of the pill.
- On ≥600dp width → becomes a left navigation drawer/rail (`09`).

### Behaviour
- Tap → indicator **jumps** to the new item (no slide) and plays the press recoil (`08` §4): darker overlay that relaxes over ~200–350ms + slight grow.
- Content swap: old content cuts out (≤50ms), new content fades/slides in with a stagger (header first, then cards) over 150–250ms.
- Stays visible while scrolling; Samsung's floating layouts may hide after **400dp** of scroll (`sesl_floating_layout_hide_start_scroll_range`) — optional, use for long feeds.
- Re-tapping the selected tab scrolls the list to top.

## 2. Top action pill (collapsed toolbar)
| Property | Value | Tag |
|---|---|---|
| Height | **48dp** | MEASURED |
| Top | statusBar inset + **10dp** | MEASURED |
| End margin | **12dp** | MEASURED |
| Width | 8dp padding + 40dp per action: 1 → 48 (circle), 2 → 89, 3 → 129 | MEASURED |
| Icons | 24dp, on_surface colour | OBSERVED |
| Material | glass, elevation 4dp | MEASURED |
| Overflow | ⋮ always last | OBSERVED |

Left side usually empty (content shows through). Exceptions:
- **Two islands** (Gallery, Notes, Voice Recorder): separate 48dp ☰ circle on the left (start margin 12dp).
- **Profile header** (Contacts): avatar + name stay left on the content layer.
- **Inline compact title** (Gaming Hub, Health): title text on the left, no pill behind it.

## 3. Headers (app bars)
### A. Hero header (expanded, collapsing)
| Property | Value | Tag |
|---|---|---|
| Expanded height | **289dp** on an 832dp window ≈ **34.8% of window height** | MEASURED |
| Title | 32sp bold, centred horizontally, vertical centre ≈ 50% of hero height (y≈112–178dp) | MEASURED |
| Subtitle/count | 14sp gray, 4–8dp under title | OBSERVED |
| Toolbar row | 64dp, at the bottom of the hero (y = 225dp), actions right-aligned (plain icons, no pill yet) | MEASURED |
| Optional hero content | a dismissible suggestion card instead of a title (Clock "Group related alarms", Contacts "duplicates"): button row 208×32dp | MEASURED |

**Collapse (scroll-linked, not timed):**
1. Title scales down (to ~60%) and fades to gray/transparent as the hero scrolls up.
2. A compact title may briefly appear in the toolbar row, then scrolls away with content.
3. The action row docks into the **top action pill**; the pill's glass fades in as content passes beneath.
4. At full collapse only the top action pill remains (no title).
5. Fling to top → hero re-expands automatically; pill dissolves back into the action row.
6. Snap: if released mid-collapse, snap to nearest state (expanded/collapsed) with default easing, 250–350ms.

### B. Compact header
64dp toolbar, bold 20sp title at 24dp start, plain 24dp icons at the end (40dp touch slots). Scrolls away; actions dock into the top pill.

### C. Sub-page header
`<` back chevron (24dp, 12dp start) + 19sp semibold title, actions at end. Long sub-pages may use the hero.

## 4. Back & up
- System back gesture → page pop animation (`08` §2). Predictive back: page follows the finger (scale/shift), commits with the pop curve.
- Never add a hamburger *and* a back arrow on the same screen.

## 5. Tabs inside content
- **Segmented chips row** (Store "Featured / Pre-register / Top charts"): capsule chips, selected = gray capsule (same as nav indicator colour), unselected = text only; row scrolls horizontally; can live inside a glass pill when docked to the top.
- **Category icon tab row** (Health top): icons in a rounded container, selected = capsule.

## 6. Go-to-top button [DECODED]
- 40dp circle, glass/white, chevron-up icon (arrow top colour gray_50, bottom gray_100 light), elevation md 4dp.
- Appears (fade + scale 0.8→1, 200ms) after the user scrolls ~1 screen; sits centred, **8dp above** the bottom bar (or 24dp gap from the scrollable bottom when no bar).
- Tap → smooth scroll to top (default easing, ≤450ms) and fade out.

## 7. Sticky date/section capsule
While fast-scrolling long time-sorted lists (Phone recents), a small glass capsule with the current section ("Today", "Sunday 8 November") floats near the top centre (below the top pill line) and fades out ~1s after scrolling stops.

## 8. Fast-scroll index
Contacts: thin dotted A–Z column at the end edge; dragging shows a bubble letter capsule.
