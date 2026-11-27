# 05 · Materials: glass, blur, progressive edges

One UI 9 has **four** blur-related materials. Know which one you are building.

| Material | Where | How it is built |
|---|---|---|
| **A. In-app glass** | Bottom nav pill, top action pill, ☰ island, bottom search/input pill, FAB, go-to-top, toasts | Backdrop blur of the app's own content inside the same window + 80% fill + rim + soft shadow |
| **B. Progressive edge veil** | Top (status bar zone) and bottom (behind bottom chrome) of every scrolling screen | Gradient-masked blur + background-colour scrim, both ramping toward the edge |
| **C. Window blur (cross-window)** | Popups/dialogs/overlays that must blur *other apps/wallpaper* behind them (QS-style glass) | Android `setBackgroundBlurRadius` or Samsung `semSetBlurInfo` or solid fallback — 3 tiers |
| **D. System blur** | Notification shade, QS, recents, power menu | SystemUI only — copy the radii for your own overlays |

---

## A. In-app glass [DECODED + MEASURED]
| Property | Light | Dark |
|---|---|---|
| Fill | `#CCFCFCFF` (gray_01 @ 80%) | `#CC3A3A3D` (gray_80 @ 80%) |
| Extra floating tint (dark) | — | `#1AFFFFFF` |
| Backdrop blur radius | ≈24dp (MEASURED range 20–30dp; exact in-app value is set in code) | same |
| Saturation boost | slight (+20–40%): Galaxy Store pill shows vivid tints | same |
| Rim | 1px, black @ 5% | 1px, white @ 8–12% (top-weighted) |
| Shadow | elevation md (4dp), very soft ambient (≈6% black, ~28dp blur) | none visible |
| No-blur fallback alpha | 0.92 (md) · 0.88 sm · 0.96 lg · 0.98 xl | same | 

**Evidence:** over Clock's mint background the pill reads `#F5F7F7`; over Health's yellow `#F9F7E6`; over Store content `#BBBBCA`→`#D4E9E9` — i.e. translucent over a blurred backdrop. Gallery shows readable-but-blurred text through the pill edge.

**Selected indicator inside glass** is itself translucent (black ~13% / white ~24%) so it inherits the tint.

### Build it (Compose, Haze 1.7.x)
```kotlin
val haze = rememberHazeState()
Box {
    LazyColumn(Modifier.fillMaxSize().hazeSource(haze)) { /* content */ }
    FloatingBottomBar(
        modifier = Modifier
            .align(Alignment.BottomCenter)
            .navigationBarsPadding()
            .padding(bottom = 8.dp)
            .oneUiGlass(haze, CircleShape)          // assets/compose/Glass.kt
    )
}
```
`oneUiGlass` = `shadow(4.dp)` + `clip(shape)` + `hazeEffect(style = HazeStyle(backgroundColor = bg, tints = listOf(HazeTint(glassFill)), blurRadius = 24.dp, noiseFactor = 0f))` + 1px rim border. On API < 31 Haze falls back to a scrim — set the fallback fill alpha to 0.92.

Views: render content into a `RenderNode` with `RenderEffect.createBlurEffect(r, r, CLAMP)` behind the pill (API 31+), or use the window-level tier C if the pill is its own window.

---

## B. Progressive edge veil [MEASURED]
Measured on Gallery (bottom 24px bands):

| y (px of 2340) | 1996 | 2044 | 2092 | 2140 | 2188 | 2236 | 2284 | 2308 |
|---|---|---|---|---|---|---|---|---|
| luminance | 148 | 184 | 202 | 211 | 219 | 237 | 246 | 250 |
| sharpness (edge energy) | 34 | 25 | 23 | 18 | 11 | 6 | 5 | 3 |

So: **bottom veil ≈117dp tall**, opacity and blur ramp together from 0 at the top of the zone to ~100% background colour + full blur at the screen edge. **Top veil**: status bar height + ≈35dp, same idea, shorter.

### Build it
- Compose/Haze: `Modifier.hazeEffect(haze) { progressive = HazeProgressive.verticalGradient(startIntensity = 0f, endIntensity = 1f); blurRadius = 24.dp; backgroundColor = bg }` on a `Box` of height 117dp aligned bottom (and a top one with `startIntensity = 1f, endIntensity = 0f`).
- Then add a `Brush.verticalGradient(listOf(bg.copy(0f), bg.copy(.85f), bg))` scrim over it.
- No blur available → the scrim alone (it carries ~70% of the effect).
- Dark mode: the veil goes to `#010102` (measured `#383939`→`#020203`).

---

## C. Window blur — 3-tier system (for popups, overlays, dialogs that blur what is *behind the window*)
Use this when your glass element is its own window (Dialog, popup, WindowManager overlay). A view inside a window cannot blur other windows.

### C1. Choose the tier at runtime (every time the window is shown)
1. **Android blur** — if `windowManager.isCrossWindowBlurEnabled` (API 31+): `window.setBackgroundBlurRadius(px)`.
2. **Samsung blur** — if Android blur is off but Samsung's private API exists: `View.semSetBlurInfo(SemBlurInfo)` via reflection (common on One UI tablets where cross-window blur is disabled for third-party apps).
3. **Solid card** — otherwise opaque/near-opaque background (fallback alpha 0.92–0.98). Battery saver turns blur off, so tier 3 must always look good.

Register `windowManager.addCrossWindowBlurEnabledListener(executor, listener)` while the window is visible; remove it on dismiss. In the listener re-pick the tier (handles battery saver toggling mid-session).

### C2. Samsung API by reflection (never crash)
Template: `assets/compose/SamsungWindowBlur.kt`. Key facts:
- Classes: `android.view.SemBlurInfo`, `android.view.SemBlurInfo$Builder`; field `BLUR_MODE_WINDOW`; method `View.semSetBlurInfo(SemBlurInfo)`.
- Builder calls: `setRadius(int)`, `setBackgroundCornerRadius(float)`, optional `setBGColorAdjustment(0.10f, 0.18f, 0.85f)` (QS colour adjustment — dims light backgrounds and lifts dark ones; missing on some firmware → wrap in its own `runCatching`).
- **Radius 300** = Quick Settings' radius (Samsung range, not Android px).
- Apply to `window.decorView`.

### C3. Window setup
- Must be a real Window (Dialog/ComponentDialog or a WindowManager view).
- Background drawable: transparent, draws nothing, but `getOutline()` returns the card's rounded rect (platform takes blur corners from it).
- `FLAG_HARDWARE_ACCELERATED` on; clear `FLAG_DIM_BEHIND`; `setWindowAnimations(0)` if you animate the card yourself.
- **Apply the blur before `show()`**, not on the first frame (otherwise it arrives late).

### C4. Blur covers the root view rectangle, not your shape
If the card animates (grows/unfolds/folds):
- In `ViewTreeObserver.OnPreDrawListener`, set root bounds to the visible part: `root.setLeftTopRightBottom(0, top, w, bottom)`, update the outline corner, `root.invalidateOutline()`.
- Only set when values differ from last frame (otherwise it redraws at 60fps while idle). Re-check every frame because layout resets bounds.
- Card growing upward from a bottom bar: cut the top edge and shift content up by the same amount (`content.translationY = -top`). Do **not** slide a cut frame down (Samsung blurs the pre-slide area → frosted patch).

### C5. Samsung pitfalls
- **Never pass radius 0 while the window is visible** (window turns black for its last frames). Clamp to ≥1 until removed.
- Map Android radii to Samsung's range: `samsungRadius = (r / androidMaxRadius * 300 * fade).roundToInt().coerceAtLeast(1)`.
- Thin cards smear: fade blur by visible height share — full above 60%, none below 30%; let your own veil carry the rest.
- Call `semSetBlurInfo` only when the value changes (cache last radius).

### C6. Make the Samsung tier look native (QS glass)
- **No white rim, no hairline border.**
- Choose text tone from a tone setting, not just system theme (with the colour adjustment the glass reads as dark frosted).
- Optional veil over the blur: none = exact QS glass; lighter glass = light surface colour up to ~0.55 alpha; deeper = dark colour up to ~0.40 alpha.

### C7. Verification
- Test on real Samsung hardware (no emulator support for tier 2).
- Debug toggle forcing tiers 1/2/3.
- Log failures: `"Samsung blur failed: ${e.javaClass.simpleName}"`, incl. whether `setBGColorAdjustment` was missing.
- Check: open/close animations (no black frames, no smear), battery saver toggled while open, light & dark backgrounds, corner match.
- Unit-test the pure parts (tier choice, radius mapping, fade curve, bounds/corner maths) separately from reflection.

---

## D. System blur reference values [DECODED from SystemUI]
| Surface | Blur radius |
|---|---|
| Notification shade window (max) | 34dp |
| Notification background | 25dp |
| Bottom sheet | 30dp |
| Global actions (power menu) | 34dp |
| Dream overlay | 50dp |
| Generic window blur max | 23px |
| QS / panel corner | 28dp |
Use these for your own overlays of the same kind (e.g. a bottom sheet → 30dp).

## Do / Don't
- ✅ Blur + fill + rim + soft shadow on every floating element.
- ✅ Test glass over the busiest content (photos) — text inside must stay legible with blur OFF.
- ❌ Opaque white bars. ❌ Heavy drop shadows. ❌ Coloured glass (except the AI/brand tint cases). ❌ Blur on cards in the content layer.
