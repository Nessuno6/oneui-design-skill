---
name: oneui-design
license: MIT (see LICENSE; bundled icons MIT, see assets/icons/LICENSE)
description: Samsung One UI 9 design system — the mandatory visual, layout, motion, material (blur/glass) and icon rules for ANY app or screen you create or modify, plus the official-style One UI icon set (github.com/thatjoshguy67/oneui-icons, 473 icons bundled). Use it whenever you build, design, restyle, review or prototype an app UI (Android Jetpack Compose, Android Views/XML, or web/React), when the user mentions One UI, Samsung, Galaxy, "native Samsung look", glass/blur bars, floating navigation pills, or asks for icons. Values are measured from real One UI 9 devices (Galaxy S25 Ultra + Tab) and decoded from Samsung's own app resources, so follow them exactly.
metadata:
  version: 1.0.0
  platform: One UI 9 / Android 17 (also applies to web mock-ups and React apps)
  sources: 130+130 device screenshots (light+dark), 21 uiautomator dumps, 8 slow-motion recordings, aapt2 resource decode of 8 Samsung apps, oneui-icons (MIT)
---

# One UI 9 Design System (course + rules)

This skill is a complete design course for building apps that look and move exactly like Samsung's own One UI 9 apps. It is written for a design/engineering team: every rule says **what**, **exact value**, **why**, and **how to build it**. Treat it as the spec. If a value is in this skill, use it verbatim; do not round, "improve" or substitute Material 3 defaults.

**Evidence tags used throughout:**
`[DECODED]` read from Samsung's compiled resources (highest confidence) · `[MEASURED]` measured on device pixels/dumps · `[OBSERVED]` consistent across screenshots · `[INFERRED]` best reconstruction (use, but note it).
When two sources disagree, priority is DECODED > MEASURED > OBSERVED > INFERRED.

---

## 1. The 13 non-negotiable rules

1. **Content is full-bleed; chrome floats.** Draw edge-to-edge. Content scrolls under the status bar and under the bottom navigation. Navigation and actions live in detached, fully rounded **glass pills**, never full-width opaque bars. → `references/06-navigation.md`
2. **Bottom navigation = floating capsule**: 56dp tall, 8dp above the bottom safe area, centred, width hugs its items (max 430dp), 4dp inner padding, selected item shown by an inner 48dp-tall capsule. Never Material `NavigationBar`. → `06`
3. **Scrolled toolbar = top-right action pill**: 48dp tall, 10dp below the status bar, 12dp from the end edge, 40dp per action + 4dp padding each side. No solid app bar after collapse. → `06`
4. **Big headers**: main screens open with an expanded app bar ≈35% of window height (289dp on an 832dp phone) holding a large centred title + count; or a compact 64dp left-title toolbar for dashboard-type screens. → `06`
5. **Neutral surfaces from Samsung's gray scale only**: background `#F3F3F5` / card `#FCFCFF` (light); background `#010102` / card `#17171A` (dark). Cards are flat (no shadow, no border), radius **26dp**, 10dp side margin, grouped. → `02`, `04`
6. **Glass recipe**: fill `#CCFCFCFF` light / `#CC3A3A3D` dark (80%), backdrop blur ≈24dp, 1px inner rim, elevation 4dp soft shadow (light only). No-blur fallback alpha 0.92. → `05`
7. **Progressive edges**: content fades AND blurs into the background at the top (status bar + ~35dp) and bottom (~117dp) edges, never a hard bar edge. → `05`
8. **Everything rounded is a capsule or a 26dp squircle-ish card.** Buttons, chips, search fields, selection indicators, toasts, go-to-top: fully rounded (radius 999). → `04`
9. **Motion is decelerate-dominant**: default `PathInterpolator(0.22, 0.25, 0, 1)`; page push `(0.22, 0.5, 0, 1)` 450ms; press "recoil" scale 0.96/0.98/0.99 in 100ms linear → release 350ms. Never symmetric ease-in-out for navigation. → `08`
10. **Icons come from the bundled One UI icon set first** (`assets/icons/`, search with `scripts/find_icon.py`). If missing, use the documented fallback rules — never mix random icon libraries. → `11`
11. **Thumb-zone input**: search, "add …" and quick-entry fields are floating capsules at the bottom (above the nav), not in the top bar. → `07`
12. **Adaptive**: ≥600dp width → bottom pill becomes a left navigation drawer/rail; lists become grids; list-detail panes. Dark mode is mandatory and uses true black. → `09`, `10`
13. **Every app must be built and verified for every window size — this is a platform requirement, not a nicety.** Since Android 16 (API 36), on displays with smallest width ≥600dp Android ignores `screenOrientation`, `resizeableActivity="false"`, `minAspectRatio`/`maxAspectRatio` and `setRequestedOrientation()`; for apps targeting **Android 17 (API 37)** the temporary opt-out is removed. Never lock orientation or size; build every layout in the window-size matrix, keep state across resizes, and test with the `UNIVERSAL_RESIZABLE_BY_DEFAULT` compat flag. Only games (`android:appCategory="game"`) are exempt. → `09` §7

---

## 2. Workflow — follow for every screen you build

1. **Classify the screen** (`references/01-foundations.md` §Screen archetypes): *List/Hub* (hero header), *Dashboard* (compact header + tiles), *Detail/Sub-page* (back + compact title), *Media grid* (full-bleed, two-island top bar), *Utility/Keypad* (no chrome), *Sheet/Dialog/Popup*.
2. **Lay out the shell**: edge-to-edge scaffold → header archetype → content column with 10dp margins and 26dp cards → floating bottom pill (if ≥2 top-level destinations) → bottom input pill (if the screen has search/quick add) → go-to-top button. Use the templates in `assets/compose/` (Compose) or `assets/web/` (web).
3. **Apply tokens only** from `assets/tokens/oneui9.tokens.json` (or the Kotlin/CSS mirrors). No ad-hoc colours, radii, durations.
4. **Pick icons**: `python scripts/find_icon.py <words>` → convert with `python scripts/svg2vd.py <name> --out <res/drawable> --tint` (Android) or import from `@thatjoshguy/oneui-icons` (React, always pass `color`!). Log any icon you could not find.
5. **Add materials**: glass on every floating element, progressive edge blur, optional mesh gradient background (only for "lifestyle" apps — see `02` §Atmospheres).
6. **Add motion** from `08`: transitions, recoil on every tappable, collapse behaviour tied to scroll, go-to-top fade.
7. **Make it adaptive + dark** (`09`, `10`): implement a layout for every row of the window-size matrix (`09` §7.2), not only the phone portrait one.
8. **Build and verify every layout** (`09` §7.3): enable `UNIVERSAL_RESIZABLE_BY_DEFAULT` for the app, run it, and check each matrix row in light and dark, including live resizing with no lost state. A screen is not done until every row passes.
9. **Review** with `references/13-review-checklist.md` and run `python scripts/oneui_lint.py <src dir>` (it also checks `AndroidManifest.xml` for orientation/resizability locks); fix every ERROR, justify every WARN.

---

## 3. Quick reference card (memorise)

| Token | Light | Dark | Tag |
|---|---|---|---|
| Background | `#F3F3F5` gray_05 | `#010102` gray_100 | DECODED |
| Card / surface | `#FCFCFF` gray_01 | `#17171A` gray_95 | DECODED |
| Glass fill | `#CCFCFCFF` | `#CC3A3A3D` | DECODED |
| Pressed overlay | `#1A000000` | `#33FFFFFF` | DECODED |
| Selected capsule (nav) | ≈13% black (`#DBDBDB` on bg) | ≈24% white (`#3D3D3D`) | MEASURED |
| Card radius | 26dp | 26dp | DECODED |
| Floating radius | 999dp (capsule) | | DECODED |
| Side margin | 10dp | | MEASURED |
| Bottom nav | h 56 · pad 4 · item 56–96 · max 430 · 8dp above safe bottom | | DECODED+MEASURED |
| Top action pill | h 48 · 40/action · +4 pad · top statusBar+10 · end 12 | | MEASURED |
| Toolbar | 64dp | | MEASURED |
| Expanded header | 289dp on 832dp (≈0.348 × height) | | MEASURED |
| Go-to-top | 40dp circle · elevation 4dp · 8dp above bottom bar | | DECODED |
| Elevation | sm 2 · md 4 · lg 8 · xl 16 dp | | DECODED |
| Default easing | cubic-bezier(0.22, 0.25, 0, 1) | | DECODED |
| Page push | X 100%→0 · 450ms · (0.22, 0.5, 0, 1); old page → −33% + fade 150ms | | DECODED, validated RMSE 0.008 |
| Press recoil | scale 0.96 btn / 0.98 card / 0.99 row · 100ms linear · release 350ms default easing | | DECODED |
| Popup | scale 0.8→1 · 350ms default easing; exit 200ms (0.4,0,1,1) | | DECODED |

---

## 4. Course map — read the chapter before doing that kind of work

| # | File | Read when… |
|---|---|---|
| 00 | `references/00-how-to-use.md` | First time; precision policy, evidence, deviations |
| 01 | `references/01-foundations.md` | Starting any screen: principles, grid, spacing, archetypes |
| 02 | `references/02-color.md` | Choosing any colour, gradients, accents, atmospheres |
| 03 | `references/03-typography.md` | Any text |
| 04 | `references/04-shape-elevation.md` | Corners, shadows, borders, dividers |
| 05 | `references/05-materials-blur.md` | Glass, blur, progressive edges, Samsung window blur (3-tier) |
| 06 | `references/06-navigation.md` | Bottom pill, top pill, headers, back, tabs, drawer |
| 07 | `references/07-components.md` | Cards, lists, buttons, chips, search, FAB, dialogs, popups, toasts, switches, tiles |
| 08 | `references/08-motion.md` | Any animation, transition, press, scroll physics |
| 09 | `references/09-adaptive-tablet.md` | Tablets, foldables, landscape, windows. **§7 is mandatory for every app: the window-size matrix and compat-flag testing (Android 16/17 rule)** |
| 10 | `references/10-dark-mode.md` | Dark theme mapping |
| 11 | `references/11-icons.md` | Choosing / converting / sizing / tinting icons |
| 12 | `references/12-system-and-app-patterns.md` | Patterns from specific Samsung apps (Clock, Phone, Settings, Health, Bixby…) |
| 13 | `references/13-review-checklist.md` | Before you say "done" |
| 14 | `references/14-platform-recipes.md` | Compose / Views / Web implementation details |

Assets: `assets/tokens/` (JSON, Kotlin, CSS tokens) · `assets/compose/` (ready-to-paste Compose components) · `assets/web/` (CSS + React shell) · `assets/icons/` (473 SVG, catalog.json, catalog.md, gallery.html, LICENSE) · `assets/interpolators/` (Samsung elastic spring paths) · `assets/screens/` (reference crops).
Scripts: `scripts/find_icon.py`, `scripts/svg2vd.py`, `scripts/oneui_lint.py`, `scripts/build_icon_catalog.py`.

---

## 5. Precision policy (short version — full in `00`)

- Use exact token values. If a needed value is missing, derive it from the nearest token family (spacing 2/4/8/10/12/16/24, gray scale steps, elevation steps) and mark it `// INFERRED` in code.
- Do **not** import Material 3 visual defaults (NavigationBar, TopAppBar colours, FAB shape, Card elevation, ripple-only feedback). You may use Material components as *behaviour* scaffolding only if you restyle them completely to these specs.
- Do **not** copy Samsung's proprietary code or bitmap assets. The values here are facts you re-implement; the icons are MIT-licensed from oneui-icons.
- Typography loads Samsung's on-device system font `/system/fonts/OneUISans-VF.ttf` (variable weights 300–700, fallback `Typeface.create("sec", NORMAL)` → `FontFamily.Default`) because Compose `FontFamily.Default` otherwise resolves to Roboto on Galaxy devices; never bundle Samsung font files.
- When you deviate (platform limits, user request), say so explicitly in your summary with the rule number.
