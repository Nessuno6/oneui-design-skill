# 14 · Platform recipes

## A. Jetpack Compose (default for Android)
### Setup
```kotlin
// build.gradle.kts (app)
implementation(platform("androidx.compose:compose-bom:2026.11.01"))   // verified build: AGP 9.1.1, Kotlin 2.4.21
implementation("androidx.compose.material3:material3")
implementation("androidx.navigation:navigation-compose:2.9.+")
implementation("dev.chrisbanes.haze:haze:1.7.3")                      // glass & progressive blur
```
Copy the files from `assets/compose/` into your app (rename `package com.example.oneui`):
| File | Gives you |
|---|---|
| `OneUiTheme.kt` | `OneUiTheme {}`, `OneUi.colors`, `OneUi.type`, `OneUiShapes`, `OneUiDimens`, gray scale |
| `OneUiMotion.kt` | `OneUiEasing`, `OneUiDuration`, `OneUiNavTransitions`, popup enter/exit |
| `Recoil.kt` | `Modifier.recoilClickable(kind, shape) {}` — mandatory press feedback |
| `Glass.kt` | `Modifier.oneUiGlass(hazeState, shape)`, fallback, top/bottom progressive veils |
| `FloatingNavigation.kt` | `OneUiFloatingBottomBar`, `OneUiTopActionPill`, `OneUiGoToTop` |
| `HeroScaffold.kt` | `OneUiHeroScaffold` — archetype A shell with collapse logic |
| `Components.kt` | card group, list row, section label, capsule/text buttons, chip, search pill, suggestion card, stat tile |
| `SamsungWindowBlur.kt` | 3-tier window blur for dialogs/overlays (`OneUiWindowBlur`) |
| `ElasticEasing.kt` | Samsung elastic springs from `assets/interpolators/` |

### Activity
```kotlin
override fun onCreate(savedInstanceState: Bundle?) {
    enableEdgeToEdge()                         // transparent status + nav bars
    super.onCreate(savedInstanceState)
    setContent { OneUiTheme { AppNav() } }
}
```
### Navigation
```kotlin
NavHost(nav, "home",
    enterTransition = OneUiNavTransitions.enter, exitTransition = OneUiNavTransitions.exit,
    popEnterTransition = OneUiNavTransitions.popEnter, popExitTransition = OneUiNavTransitions.popExit) { … }
```
### Screen
```kotlin
val haze = remember { HazeState() }
OneUiHeroScaffold(
    title = "Phone", subtitle = "12 recordings",
    actions = listOf(OneUiAction(painterResource(R.drawable.oui_tw_ic_ab_setting_mtrl), "Settings") { … }),
    upIcon = painterResource(R.drawable.oui_fallback_expand_less), // ONEUI-FALLBACK: expand_less
    hazeState = haze,
    bottomBar = { m -> OneUiFloatingBottomBar(items, selected, onSelect, haze, m) },
) {
    item { OneUiSectionLabel("Today") }
    item { OneUiCardGroup { OneUiListRow("Alex Kim", summary = "Mobile", leadingIcon = …, onClick = {}) } }
}
```
### Material components you may use (restyled)
- `LazyColumn/LazyVerticalGrid`, `ModalBottomSheet` (shape 28dp top, no tonal elevation, container = surface), `OneUiSwitch` (solid `44×24dp` pill track `#387AFF`/`#A3A3A7` with solid `20dp` `#FCFCFF` inset thumb), `AlertDialog` replaced by a custom 26dp card dialog, `DropdownMenu` → custom glass popup with `oneUiPopupEnter()`.
- Detail sub-screens: clean `64dp` top bar with a `44dp` `<` chevron button directly next to a `20sp Bold` One UI Sans title, and `20dp` horizontal list row padding with inset `0.5dp` hairline dividers.
- 120Hz display mode: in `Activity.onCreate()` / `onResume()`, pick the highest `refreshRate` from `display.supportedModes` matching the current physical resolution and set `window.attributes.preferredDisplayModeId`, `preferredRefreshRate`, and `window.frameRateBoostOnTouchEnabled = true`.
### Forbidden in Compose
`NavigationBar`, `BottomAppBar`, `TopAppBar`/`LargeTopAppBar` with default colours, `FloatingActionButton` default shape, `ExtendedFloatingActionButton`, `Card(elevation…)`, `Icons.Default/Filled/Outlined/Rounded/Sharp.*`, `FastOutSlowInEasing` for navigation.

## B. Android Views / XML
- Theme: `Theme.Material3.DayNight.NoActionBar`, override `android:colorBackground=#F3F3F5`, `colorSurface=#FCFCFF` (night: `#010102`, `#17171A`), status/nav bars transparent, `windowLightStatusBar` per mode.
- Interpolators: create `res/interpolator/oneui_default.xml`:
```xml
<pathInterpolator xmlns:android="http://schemas.android.com/apk/res/android"
    android:controlX1="0.22" android:controlY1="0.25" android:controlX2="0" android:controlY2="1"/>
```
  and `oneui_push.xml` (0.22, 0.5, 0, 1). Activity/fragment anims: enter `translate fromXDelta=100%` 450ms push; exit `toXDelta=-33.3%` + alpha 1→0 150ms; pop enter `fromXDelta=-33.3%` + alpha 0→1 150ms 400ms default; pop exit `toXDelta=100%` 400ms.
- Recoil: `StateListAnimator` with `scaleX/scaleY` 0.96 (pressed, 100ms linear) → 1 (350ms oneui_default), as in Samsung's `sesl_recoil_button_selector`.
- Glass: `RenderEffect.createBlurEffect` on a `RenderNode` snapshot behind the bar (API 31+) or window tier C for floating windows; fallback colour `#EBFCFCFF` (0.92).
- Shapes: `ShapeAppearanceModel` corner 26dp (cards), 50% (pills).
- Icons: `svg2vd.py … --tint` → `app:srcCompat="@drawable/oui_…"`.
- If the project can depend on community SESL ports (e.g. OneUI Design / sesl libraries on GitHub), you may use them for behaviour, but tokens here win on visuals.

## C. Web / React
- Include `assets/web/oneui.css`; structure per `assets/web/OneUiShell.tsx`.
- Icons: `@thatjoshguy/oneui-icons` with `color="currentColor"` (default is white!), `size={24}`.
- Mobile viewport: `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">` so `env(safe-area-inset-*)` works.
- Page transitions: View Transitions API with the push keyframes in the CSS.
- Desktop (≥600px): replace the bottom nav with a left drawer (`09`).

## D. Testing on a real Galaxy
- **Window sizes (mandatory, `09` §7):** run `adb shell am compat enable UNIVERSAL_RESIZABLE_BY_DEFAULT <package>` on a tablet or unfolded foldable, walk every row of the window-size matrix, then run `adb shell am compat reset UNIVERSAL_RESIZABLE_BY_DEFAULT <package>`.
- `adb shell settings put global animator_duration_scale 5` to inspect motion (restore to 1).
- `adb shell cmd uimode night yes|no` to check dark mode (restore).
- Screenshot compare against `assets/screens/`.
- Verify blur tiers on hardware (no emulator support for Samsung blur).
