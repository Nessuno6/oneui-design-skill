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

## 7. Mandatory: build and verify every window size (Android 16/17 platform rule)

### 7.1 Why this is mandatory
- **Android 16 (API 36):** for apps targeting API 36, on displays whose **smallest width is ≥600dp**, Android **ignores** `android:screenOrientation`, `android:resizeableActivity="false"`, `android:minAspectRatio`, `android:maxAspectRatio`, and `setRequestedOrientation()` / `getRequestedOrientation()`. The app is resized to fill the window. A temporary opt-out existed: the manifest property `android.window.PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY`.
- **Android 17 (API 37):** for apps targeting API 37+, the **opt-out is removed**. Large screens always get a resizable, any-orientation app. One UI 9 runs on Android 17.
- **Exempt:** only games declared with `android:appCategory="game"`, screens below sw600dp, and users who explicitly choose the app's default behaviour in the device's aspect-ratio settings.
- **Consequence:** a phone-portrait-only layout *will* be shown stretched on tablets, foldables, landscape, split screen and desktop windows. Every layout in §7.2 must exist and be checked.

Sources: developer.android.com/about/versions/17/changes/ff-restrictions-ignored · developer.android.com/about/versions/16/behavior-changes-16

### 7.2 The window-size matrix (implement every row)
| # | Window | Approx. size (dp) | Width class | Required layout |
|---|---|---|---|---|
| 1 | Phone portrait | 360–430 × 800–930 | compact | Floating bottom pill, single column, hero header ≈34.8% height |
| 2 | Phone landscape | 800–930 × 360–430 | medium/expanded, **short height** | Left rail/drawer instead of the bottom pill; hero header **collapsed by default** (height < 480dp); 2 columns where natural |
| 3 | Split screen ½ (phone or tablet) | ~360–840 × 400–1000 | compact/medium | Same rules by width; must work down to **360×480** |
| 4 | Split screen ⅓ / pop-up / small free-form | ~300–400 × 480–700 | compact | Single column; pills keep their size; nothing clipped; scrollable |
| 5 | Foldable folded (cover screen) | ~340–420 × 700–900 | compact | As row 1 |
| 6 | Foldable unfolded | ~670–900 × 700–900 | medium/expanded | Drawer/rail + list-detail; nothing interactive across the hinge |
| 7 | Foldable tabletop / book posture | half-open | — | Content on the top half, controls on the bottom half (`FoldingFeature` HALF_OPENED) |
| 8 | Tablet portrait | ~800 × 1280 | medium | Drawer/rail, 2-column grids, list-detail if natural |
| 9 | Tablet landscape | ~1280–1700 × 800–1060 | expanded | Drawer + list-detail panes + multi-column grids; readable text column ≤640dp |
| 10 | Free-form / desktop window (DeX, desktop windowing) | any, resized live | any | Layout reflows continuously while resizing; no crash, no state loss |

Rules for every row:
- Choose the layout from the **window size** (`currentWindowAdaptiveInfo()` / `WindowSizeClass`). Never from device type, orientation or `Build.MODEL`.
- **Height matters too:** when the window is under 480dp tall, collapse the hero header, and keep bottom sheets ≤60% of the height.
- **Keep state across configuration changes** (rotation, fold/unfold, resize) with `rememberSaveable`, a `ViewModel` and `SavedStateHandle`. Scroll position, selected tab, text input and open dialogs must survive.
- **Never letterbox on purpose:** no fixed-width phone layout centred on a tablet. The only exception is text columns capped at ~640dp inside a full-width layout.
- **Camera/media previews:** handle rotation inside the view. Never lock the activity orientation.

### 7.3 How to verify: the `UNIVERSAL_RESIZABLE_BY_DEFAULT` compat flag (the required test method)
The flag turns on the API 37 behaviour (orientation and resizability restrictions ignored on large screens) for your app without changing `targetSdk`.

```bash
# 1. Install a debuggable build on a large-screen device (tablet or unfolded foldable, e.g. Galaxy Tab)
adb install -r app-debug.apk
# 2. Turn the API 37 behaviour on for your package (the app is restarted)
adb shell am compat enable UNIVERSAL_RESIZABLE_BY_DEFAULT com.your.package
# 3. Run the app and walk every row of the matrix on the device: rotate, split screen (½ and ⅓),
#    pop-up / free-form window resized live, fold/unfold — in light and dark mode
# 4. Restore the default when done
adb shell am compat reset UNIVERSAL_RESIZABLE_BY_DEFAULT com.your.package
```
Pass criteria for each row:
- [ ] The required layout from §7.2 appears (pill ↔ drawer, columns, panes).
- [ ] Nothing is stretched, clipped, overlapping or letterboxed. Pills keep their exact sizes (56/48/46dp) and stay capsules.
- [ ] Edge-to-edge insets are correct (status bar, taskbar, cutout, hinge).
- [ ] State survives the change (scroll, tab, input, dialog).
- [ ] No crash or ANR during live resizing, and motion still follows `08`.

Report the result of every row in your final summary. If a row could not be tested (no suitable device), say so explicitly. Never claim it passed.

### 7.4 Manifest rules
- Do **not** set `android:screenOrientation` to a locked value (only `unspecified`, `user`, `fullUser` or `fullSensor` are allowed). Do not set `android:resizeableActivity="false"`, `android:minAspectRatio`, `android:maxAspectRatio` or `PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY`. Do not call `setRequestedOrientation()` to lock.
- Games only: declare `android:appCategory="game"` on `<application>` if a fixed orientation is truly required.
- `scripts/oneui_lint.py` flags all of these.
