# 13 · Review checklist (run before saying "done")

Run `python scripts/oneui_lint.py <src-dir>` first, then walk this list for every screen. Report any unchecked item as a deviation.

## Shell
- [ ] Edge-to-edge; content visible under status bar and bottom chrome.
- [ ] Correct archetype (A–F) and header type.
- [ ] Hero header ≈34.8% window height (A) / 64dp compact toolbar (B/C).
- [ ] On collapse, actions dock into a 48dp top-right glass pill (statusBar+10, end 12).
- [ ] Bottom nav (if any): floating capsule 56dp, 8dp above safe bottom, 4dp padding, items 56–96dp, max 430dp, inner 48dp selected capsule, label 10sp bold-when-selected.
- [ ] Bottom input pill (search/add) where the screen has search/quick entry.
- [ ] Go-to-top 40dp after scrolling, 8dp above the bar.
- [ ] Last list item clears the chrome (bottom padding = 56 + 8 + inset + 16dp).

## Surfaces & colour
- [ ] Background `#F3F3F5` / `#010102`; cards `#FCFCFF` / `#17171A`.
- [ ] Cards: radius 26dp, 10dp side margin, no shadow, no border, grouped rows, inset hairline dividers.
- [ ] Only gray-scale + allowed accents; values in accent blue, descriptions gray.
- [ ] No pure `#FFFFFF` backgrounds, no pure `#000000` dark backgrounds.
- [ ] Atmosphere gradient only if the app is lifestyle-type.

## Materials
- [ ] Every floating element is glass: fill `#CCFCFCFF`/`#CC3A3A3D`, blur ≈24dp, rim, 4dp soft shadow (light).
- [ ] No-blur fallback alpha 0.92 looks fine (test with blur disabled / battery saver).
- [ ] Top & bottom progressive edge veils present.
- [ ] Overlays that blur other windows use the 3-tier system; never radius 0 while visible on Samsung.

## Typography
- [ ] On-device `OneUISans-VF.ttf` (`sec`, weights 300–700) with `FontFamily.Default` fallback; scale per `03`; sentence case; no all-caps buttons.
- [ ] High refresh rate (120Hz): `preferredDisplayModeId` + `preferredRefreshRate` + `window.frameRateBoostOnTouchEnabled = true` set on `MainActivity`.

## Icons
- [ ] All icons from the One UI set or a logged `// ONEUI-FALLBACK` (Material Symbols Rounded 300).
- [ ] 24dp in 40/48dp slots; tinted with theme colour; multicolour icons untinted.
- [ ] No Material Icons / other libraries.
- [ ] React: every icon has `color` set (package default is white).

## Motion
- [ ] Navigation: push 450ms (0.22,0.5,0,1), old page −33% + 150ms fade; pop 400ms default.
- [ ] Recoil on every tappable (0.96/0.98/0.99, 100ms linear → 350ms default).
- [ ] Popups scale 0.8→1 350ms; exits 200–250ms (0.4,0,1,1).
- [ ] Collapsing header is scroll-linked; snaps with default easing.
- [ ] Content entrance staggered; no symmetric ease-in-out for navigation; no bounce.
- [ ] Reduced-motion path exists.

## Adaptive & dark
- [ ] ≥600dp: left drawer/rail, grids, list-detail where natural.
- [ ] **Every row of the window-size matrix (`09` §7.2) is implemented**: phone portrait and landscape, split screen ½ and ⅓, foldable folded/unfolded/tabletop, tablet portrait and landscape, free-form with live resizing.
- [ ] **Verified with `adb shell am compat enable UNIVERSAL_RESIZABLE_BY_DEFAULT <package>`** on a large-screen device, with each row's result reported. Untested rows are stated as untested, never claimed as passed.
- [ ] Layout chosen by window size class, never by device or orientation; hero header collapsed when the window is under 480dp tall.
- [ ] State survives rotation, fold/unfold and resizing.
- [ ] Manifest has no orientation lock, `resizeableActivity="false"`, min/max aspect ratio, or `PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY` (except games with `appCategory="game"`).
- [ ] Dark mode mapped per `10` and visually checked (glass rim visible, accents lightened).
- [ ] Font scale 2.0 and RTL don't break pills (pills grow, stay capsules; mirrored layouts).

## Accessibility
- [ ] Touch targets ≥48dp; contrast ≥4.5:1 body; labels on actionable icons; focus order logical.

## Anti-patterns (instant fail)
- Locked orientation · non-resizable activity · phone-only layout stretched on tablets · Material `NavigationBar`/`BottomNavigation` full-width bar · solid `TopAppBar` colour after scroll · square-ish M3 FAB / extended FAB · elevated cards with shadows · hard-edged bars · chevrons on every list row · mixed icon libraries · bouncy navigation transitions · pure white/black backgrounds · tiny radii (4–8dp) on cards · ripple-only press feedback.
