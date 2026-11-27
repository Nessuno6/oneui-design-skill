# 09 · Adaptive layouts (tablet, foldable, landscape)

Reference: Galaxy Tab (SM-X940) 2960×1848px @1.75 → 1691×1056dp landscape.

## 1. Breakpoints
| Window width | Layout |
|---|---|
| < 600dp (compact) | Phone patterns: floating bottom pill, single column |
| 600–839dp (medium) | Navigation drawer/rail on the left; content single column max ~640dp centred **or** list-detail if natural |
| ≥ 840dp (expanded) | Left navigation drawer + list-detail panes + grids |
Samsung's tab layout switches modes above 480dp (`sesl_tablayout_over_screen_width_dp`) [DECODED]; the bottom pill's max width is 430dp.

## 2. Navigation transformation
- **Bottom floating pill → left navigation drawer** (Clock, Gallery, Store, Health, Notes, My Files):
  - Top row: ☰ (collapse to rail) and ⚙ (settings) icons, 24dp, 16dp padding.
  - Rows: 24dp icon + 16sp label, 48dp tall, **rounded-rectangle selection** (radius ≈ 12–16dp, gray fill same colour as phone capsule), 8dp inset from drawer edges.
  - Drawer width ≈ 280–320dp; background = page background (no separate surface), separated by space not borders.
  - Collapsible to an icon rail (≈72dp).
- Top action icons stay at the top-right as plain icons (no pill when there is no content scrolling under them) or a pill over grids.

## 3. Content transformation
| Phone | Tablet |
|---|---|
| Single-column list | **List-detail** (Settings: list pane ~1/3, detail ~2/3; Calendar: month + day pane) |
| Alarm list | 4-column card grid |
| Health stacked tiles | Bento grid (4–6 columns) over the same gradient |
| Wellbeing cards | 2-column masonry |
| Gallery 4-col grid | 8–10 columns, still full-bleed |
| Bottom search pill | Pinned at the bottom of the **left/list pane** (Settings), not the whole window |
Margins: 16–24dp outer, 10–16dp gutters; cards keep 26dp radius; max readable text column ~640dp.

## 4. Panels & system
- Quick settings / notifications open as **floating panels** on the right/left (radius 28–46dp), tinted by the wallpaper.
- Taskbar: floating dock capsule at the bottom; your bottom chrome must respect `WindowInsets.tappableElement`/`navigationBars` so it sits above it.
- Recents: grid of window cards + "Close all" capsule.
- Multi-window/split view: design every screen to work down to 360×480dp.

## 5. Foldables
- Folded: compact rules. Unfolded (~700dp+): medium/expanded. Avoid placing controls across the hinge (`WindowInfoTracker` / `FoldingFeature`).

## 6. Implementation
- Compose: `currentWindowAdaptiveInfo()` + `NavigationSuiteScaffold` (restyle: custom drawer per spec) or manual `if (widthDp >= 600)`; `ListDetailPaneScaffold` for settings-like flows.
- Keep one source of truth for destinations; the pill and the drawer render the same list.
