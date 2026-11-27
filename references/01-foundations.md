# 01 · Foundations

## 1. Design principles (why One UI looks the way it does)
1. **Reachability first.** Interactive content starts low (expanded headers push the first item to ~35% of the screen), primary input sits at the bottom. The top third of the screen is for reading, not tapping.
2. **Content is the surface.** Chrome is minimised to floating islands so photos, lists and gradients run edge to edge.
3. **Calm neutrals, colour with meaning.** Almost everything is gray-scale (`02`). Colour appears in content (photos, illustrations), status (green "=" in Calculator, red record FAB), and in app "atmospheres" (pastel mesh backgrounds).
4. **Soft geometry.** Large radii (26dp cards, capsules everywhere), no hard lines, hairline dividers only inside cards.
5. **Physical, decelerating motion.** Things arrive fast and settle long; presses "recoil".
6. **Depth through material, not shadow.** Floating elements are glass (blur + translucency); flat cards separate by brightness only.

## 2. The canvas
- Draw **edge-to-edge** (`WindowCompat.setDecorFitsSystemWindows(window,false)` / `enableEdgeToEdge()`). Status bar and gesture area are transparent; content scrolls beneath them.
- Status bar icons: dark on light theme, light on dark theme. Never put a solid colour band behind the status bar.
- **Reference phone frame:** 384×832dp; status bar 34dp (use `WindowInsets.statusBars`, do not hard-code).
- **Reference tablet frame:** 1691×1056dp landscape (2960×1848 @1.75).

## 3. Grid & spacing
| Use | Value | Tag |
|---|---|---|
| Screen side margin for cards | **10dp** (cards sit 10dp from window edge) | MEASURED |
| Content padding inside a card (start) | 16–24dp (text starts ~24dp from card edge in Settings/Phone rows; icon column 16dp) | OBSERVED |
| Gap between grouped cards | 10–16dp; a section label sits in the gap | OBSERVED |
| Section label | 13sp medium gray, 24dp start inset, ~8dp above its card | OBSERVED |
| Top action pill offset | statusBar + 10dp; 12dp from end | MEASURED |
| Bottom floating pill | 8dp above safe bottom | MEASURED |
| Inner pill padding | 4dp | DECODED |
| Spacing scale | 2 · 4 · 8 · 10 · 12 · 16 · 20 · 24 · 32 dp | INFERRED from tokens |

Rule of thumb: **4dp base grid**, with the special **10dp** used only for card/page side margins.

## 4. Layering model (back → front)
1. **Atmosphere** — background colour or mesh gradient (`02`).
2. **Content** — cards, lists, grids, media. Scrolls.
3. **Progressive edge veils** — top & bottom fade+blur (`05`).
4. **Floating chrome** — glass pills: bottom nav, top actions, bottom input, FAB, go-to-top.
5. **Transient** — toasts, popups, dialogs (with blur/dim behind), sheets.

Never put floating chrome inside the scrolling content; it is overlaid on the scaffold.

## 5. Screen archetypes (pick one per screen)
| Archetype | Header | Bottom | Examples |
|---|---|---|---|
| **A. List / Hub** | Hero header (≈35% height): centred title (+count/subtitle), action row at its bottom-right | Floating nav pill (if top-level) | Phone, Contacts, Settings, Voice Recorder, Notes |
| **B. Dashboard** | Compact 64dp toolbar, bold left title ~20sp, icons right | Floating nav pill or bottom input pill | My Files, Reminder, Digital Wellbeing, Device care, Samsung Health, Store, Tips, Gaming Hub |
| **C. Sub-page / Detail** | Compact toolbar with `<` back + title (left), actions right; may use hero on long lists | None (or contextual bottom bar) | Settings › Display |
| **D. Media grid** | Two islands: ☰ circle left + actions pill right; full-bleed grid under status bar | Floating nav pill | Gallery, Notes grid, Voice Recorder list |
| **E. Utility** | Minimal icon row, no title | None | Calculator, Camera |
| **F. Overlay** | — | — | Dialogs, popups, sheets, Bixby panel |

### Scroll behaviour by archetype
- A: hero collapses with scroll (title shrinks/fades), action row docks into the top action pill (`06` §3).
- B: compact toolbar scrolls away; actions dock into the top pill.
- D: content always under the islands; islands never collapse.

## 6. Hierarchy recipe inside a screen
1. Optional **suggestion card** (dismissible) at the top of content.
2. **Primary content group(s)**: cards of rows, tiles or media.
3. **Section labels** between groups (small gray).
4. **"Looking for something else?"** card at the end of settings-like screens (links in accent blue).
5. Bottom padding = bottom pill height + 8dp + safe inset + 16dp, so the last row clears the chrome.

## 7. Accessibility baselines
- Touch targets ≥ 48dp (nav item min 56dp, action slot 40dp visual inside a 48dp pill).
- Text contrast ≥ 4.5:1 for body; secondary gray text uses gray_50 `#848487` on light only for ≥13sp.
- Never rely on blur for legibility: glass fill alone (80%) must keep text readable.
- Respect `animator_duration_scale` (Compose does automatically) and reduced motion.
- Support font scale up to 2.0: hero headers may wrap to 2 lines; pills grow in height only if text requires (keep capsule shape).
