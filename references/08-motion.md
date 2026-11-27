# 08 · Motion

One UI motion = **fast start, long soft landing**. ~50% of the distance happens in the first ~20% of the time; ~90% by the half-way point. No bouncy navigation, no symmetric ease-in-out for screens.

## 1. Easing library [DECODED — Samsung resource names]
| Name | cubic-bezier | Use |
|---|---|---|
| **`sesl_interpolator_22_25_0_1` (DEFAULT)** | **0.22, 0.25, 0, 1** | Default for almost everything: back/pop, popups, chips, recoil release, snapping, expand/collapse |
| `interpolator_022_05_0_1` | 0.22, 0.5, 0, 1 | Page push (forward navigation) |
| `interpolator_04_06_0_1` | 0.4, 0.6, 0, 1 | Secondary decelerate |
| `sesl_interpolator_33_0_67_1` = sine_in_out_33 | 0.33, 0, 0.67, 1 | Symmetric morphs only (looping, progress) |
| `sine_out_N` | 0.17, 0.17, **1−N/100**, 1 | Decelerate family (N = 33,50,60,70,80,90); dialogs use sine_out_80 |
| `sine_in_N` | **N/100**, 0, 0.83, 0.83 | Accelerate family (exits) |
| `sine_in_out_N` | 0.33, 0, **1−N/100**, 1 | Standard family; menu exit uses sine_in_out_33 |
| `sem_list_popup_exit` / `sesl_dialog_exit` | 0.4, 0, 1, 1 | Exits (popups shrinking away) |
| `sem_easing_custom_…1_215` | 0.365, 0.483, 0, 1.215 | Gentle overshoot (≈21%) for playful pops |
| `elastic_5 … elastic_90` | sampled spring paths | Overshoot springs: peak 1.020, 1.032, 1.053, 1.068, 1.088, 1.116, 1.153, 1.203, 1.273, 1.370 for N = 5,10,20…90; elastic_50 lasts ≈990ms. Paths in `assets/interpolators/el_N.txt` |
| Linear `0,0,1,1` | | alpha cross-fades, recoil press phase |

Compose: `CubicBezierEasing(0.22f, 0.25f, 0f, 1f)`; Views: `PathInterpolator(0.22f, 0.25f, 0f, 1f)`; CSS: `cubic-bezier(0.22, 0.25, 0, 1)`.

## 2. Transitions [DECODED + MEASURED]
| Transition | Spec |
|---|---|
| **Page push (enter)** | translateX **100% → 0**, **450ms**, (0.22, 0.5, 0, 1) — validated vs recording (RMSE 0.008). Visible motion ends ≈360ms (long tail). Starts ≈12–28ms after tap. |
| Page push (exit, old page) | translateX 0 → **−33.3%**, 450ms, (0.22, 0.5, 0, 1) + alpha 1 → 0 over **150ms linear** (old page also appears dimmed) |
| **Page pop (enter, previous page)** | translateX −33.3% → 0, **400ms**, default (0.22,0.25,0,1) + alpha 0→1 150ms linear |
| Page pop (exit) | translateX 0 → 100%, 400ms, default |
| Framework activity open (generic) | ±96dp shift, 450ms, fast_out_extra_slow_in; enter alpha 0→1 83ms after 50ms delay |
| **App launch from icon** | window grows from the icon: width ≈335ms `≈(0, 0.8, 0.15, 1)`, height ≈385ms `≈(0.1, 0.55, 0.1, 1)` — width leads so the window is a tall pill mid-way; corners shrink from capsule to display radius; total ≈450ms. MEASURED |
| App close to home | ≈720ms: window shrinks toward its icon, cross-fades to the icon colour, then becomes the icon. MEASURED |
| Recents open | ≈280ms near-linear: home blurs/dims/scales down; cards fade+scale in (0.8→1, 250ms DECODED `from_recent`); "Close all" + app row fade last |
| Recents → home | ≈225ms decelerate |
| Launcher pinch launch | scale 1.2/0.8 → 1, 320ms DECODED |
| Fragment open in-place (SESL) | same as page push (`sesl_fragment_open_enter/exit`) |
| Hierarchy up (tablet panes) | translateX from −120dp → 0, 400ms default |

## 3. Component motion [DECODED]
| Element | Enter | Exit |
|---|---|---|
| Popup / overflow / list popup | scale 0.8 → 1 (pivot = anchor), **350ms default**; alpha 0→1 **200ms** | scale 1 → 0.8 + alpha 1→0, **200–250ms (0.4,0,1,1)** |
| Bottom (more) menu | same as popup, pivot bottom | same |
| Dialog | translateY offset→0 **300ms sine_out_80**; alpha 150ms | translate 300ms; alpha 100ms |
| Bottom sheet | translateY 20%→0 + alpha, 250–300ms decelerate | 200ms |
| Tooltip | 150ms (`sesl_config_tooltipAnimTime`) | 150ms |
| Generic short / default | 150ms / 220ms (`sesl_config_activityShortDur` / `DefaultDur`) | |
| Tab indicator (Material-based tabs) | 300ms (`design_tab_indicator_anim_duration_ms`) | |
| Bottom bar slide-up | 400ms (`bottom_bar_slide_up_duration`) | |
| Go-to-top | fade+scale 0.8→1, 200ms | 150ms |
| Switch thumb | 250ms default | |
| Expand/collapse card | 300–350ms default; content alpha 150ms | |

## 4. Press "recoil" [DECODED] — apply to EVERY tappable
| Target | Press (scale) | Release |
|---|---|---|
| Button / chip / icon button / nav item | **0.96** | → 1.0 |
| Card / tile | **0.98** | → 1.0 |
| List row | **0.99** | → 1.0 |
| Press phase | **100ms, linear** | |
| Release phase | | **350ms, (0.22, 0.25, 0, 1)** |
| Overlay | `#1A000000` light / `#33FFFFFF` dark, fades with the same timing | |
Pivot = centre. Combine with (not replace by) a subtle ripple if you want, but the recoil is mandatory.
**Bottom-nav tab:** indicator jumps to the new tab instantly, appears darker (≈35% black) and relaxes to the resting ≈13% over ≈200–350ms while growing ~6dp (recoil release). No sliding indicator.

## 5. Scroll physics [MEASURED]
- Fling decays ~exponentially, k ≈ 8–9 s⁻¹ (τ ≈ 115ms); a hard fling from ~20,000 dp/s travelled ≈2,840dp and stopped after ≈460ms — heavier/shorter than stock Android. Compose: `exponentialDecay(frictionMultiplier = 2f)` as starting point; tune so a max fling stops < 500ms.
- Overscroll: Samsung uses a stretch/glow-free bounce-less edge; use Android 12+ stretch overscroll (default) — do not add bounce.
- Collapsing header is **scroll-position driven**; only the snap after release is timed (250–350ms default).
- Sticky date capsule: fade in 150ms on scroll start, fade out after ~1000ms idle.

## 6. Choreography rules
1. **Stagger** content entrance: header → first card → following cards, 30–50ms apart, each 150–250ms fade + 8–16dp rise.
2. Outgoing content leaves fast (≤150ms alpha), incoming arrives slow (300–450ms).
3. Never animate colour of large surfaces faster than 200ms.
4. Number changes (timers/wheels) roll vertically with the default easing; values settle bold.
5. Blur radius animates with the alpha of its veil (never pop blur on/off).
6. Respect reduced motion: replace movement with 150ms cross-fades; keep recoil scale at 0.98 max.

## 7. Code snippets
```kotlin
object OneUiEasing {
    val Default = CubicBezierEasing(0.22f, 0.25f, 0f, 1f)
    val Push    = CubicBezierEasing(0.22f, 0.5f, 0f, 1f)
    val Exit    = CubicBezierEasing(0.4f, 0f, 1f, 1f)
    fun sineOut(n: Int) = CubicBezierEasing(0.17f, 0.17f, 1f - n / 100f, 1f)
    fun sineIn(n: Int) = CubicBezierEasing(n / 100f, 0f, 0.83f, 0.83f)
    fun sineInOut(n: Int) = CubicBezierEasing(0.33f, 0f, 1f - n / 100f, 1f)
}
// NavHost
enterTransition = { slideInHorizontally(tween(450, easing = OneUiEasing.Push)) { it } }
exitTransition  = { slideOutHorizontally(tween(450, easing = OneUiEasing.Push)) { -it / 3 } + fadeOut(tween(150, easing = LinearEasing)) }
popEnterTransition = { slideInHorizontally(tween(400, easing = OneUiEasing.Default)) { -it / 3 } + fadeIn(tween(150, easing = LinearEasing)) }
popExitTransition  = { slideOutHorizontally(tween(400, easing = OneUiEasing.Default)) { it } }
```
```css
:root{--oui-ease:cubic-bezier(.22,.25,0,1);--oui-ease-push:cubic-bezier(.22,.5,0,1);--oui-ease-exit:cubic-bezier(.4,0,1,1)}
```
Full implementations: `assets/compose/OneUiMotion.kt`, `assets/compose/Recoil.kt`, `assets/compose/ElasticEasing.kt`.
