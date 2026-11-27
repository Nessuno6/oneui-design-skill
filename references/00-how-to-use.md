# 00 · How to use this course

## Who this is for
Designers, Android engineers and AI coding agents (Claude, Antigravity/Gemini) who must ship screens that are indistinguishable from Samsung's first-party One UI 9 apps (Clock, Phone, Contacts, Settings, My Files, Gallery, Samsung Health, SmartThings, Reminder, Calendar, Notes, Voice Recorder, Galaxy Store, Tips, Bixby).

## Where the numbers come from
| Source | What it gave us | Tag |
|---|---|---|
| `aapt2 dump` of Clock, Phone, Gallery, Settings, My Files, Launcher, SystemUI, framework-res (One UI 9, Android 17) | Interpolators, durations, recoil, gray scale, glass colours, floating-nav dimensions, blur radii, corner radius | DECODED |
| `uiautomator dump` (21 screens) | dp bounds of bars, pills, headers, FABs, search fields | MEASURED |
| Pixel sampling of 260 screenshots (light + dark, phone 1080×2340 @2.8125 and tablet 2960×1848 @1.75) | Colours, fades, shadows, rims | MEASURED |
| 5× slow-motion screen recordings (8 scenarios, ~600 fps effective) | Durations, curves, fling decay, tab behaviour | MEASURED |
| Visual review | Layout patterns, hierarchy, archetypes | OBSERVED |

The decoded page-push curve was replayed against the recording: RMSE 0.0079 (near-perfect). Trust DECODED values over everything.

## Precision policy (full)
1. **Exact values.** Use token values verbatim: `26.dp`, not `24.dp`; `#F3F3F5`, not `#F2F2F2`; `450ms`, not `400ms`.
2. **Phone reference frame** is 384×832dp (S25 Ultra at default zoom). Proportional values (expanded header ≈34.8% of height) scale with the window; fixed values (56dp nav, 48dp pill, 26dp radius) never scale.
3. **Missing value?** Derive from the nearest family and mark `// INFERRED: <reason>`:
   - spacing family: 2, 4, 8, 10, 12, 16, 20, 24, 32 dp
   - radius family: 8 (tiny thumbnails), 12 (recents thumbnails), 16 (small sheets/tiles), 20 (notification panel), 26 (cards), 28 (QS/panels), 999 (capsules)
   - elevation family: 0, 2, 4, 8, 16 dp
   - duration family: 100, 150, 200, 250, 300, 350, 400, 450 ms
4. **Material is scaffolding, not styling.** If you use `Scaffold`, `LazyColumn`, `ModalBottomSheet`, etc., override every visual default. Never ship Material's NavigationBar, TopAppBar fills, square-ish FAB, tonal elevation, or ripple-only feedback.
5. **Legal hygiene.** Re-implement from values. Do not paste Samsung decompiled code, fonts or bitmaps. Icons: oneui-icons (MIT) — keep `assets/icons/LICENSE` with any redistribution.
6. **Deviation log.** Any time you cannot follow a rule (e.g. blur unavailable, user asked otherwise), state: `Deviation: rule N — what and why` in your final summary.

## Vocabulary
- **Chrome**: navigation and action UI (bars, pills, headers).
- **Glass**: translucent blurred surface (`05`).
- **Pill / capsule**: shape with radius = half its height (999dp token).
- **Island**: a detached floating pill (e.g. ☰ island on the left + actions island on the right).
- **Hero header**: the tall expanded app bar.
- **Recoil**: Samsung's press feedback (scale down + overlay), see `08`.
- **Safe area**: window minus system bar insets (status bar, gesture/navigation bar, cutout).

## Course structure
Read `01` → `08` in order once. After that, use the course map in `SKILL.md` to jump to the right chapter, and always finish with `13` (checklist) + `scripts/oneui_lint.py`.
