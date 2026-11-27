# 11 · Icons

**Source of truth:** [github.com/thatjoshguy67/oneui-icons](https://github.com/thatjoshguy67/oneui-icons) (MIT). All **473 SVGs are bundled** in `assets/icons/svg/` (same as the repo's `SVG/` folder). npm: `@thatjoshguy/oneui-icons` (React). Keep `assets/icons/LICENSE` with any copy you ship.

Tools:
- Browse: `assets/icons/gallery.html` (open in a browser; white glyphs shown on dark tiles).
- Search: `python scripts/find_icon.py <words> [--category <cat>]`.
- Catalog: `assets/icons/catalog.json` / `catalog.md` (name, category, viewBox, mono/multicolour, white-on-dark flag, React component name).
- Convert (Android): `python scripts/svg2vd.py <name ...> --out app/src/main/res/drawable --tint`.

## 1. What is in the set
| Category | Count | Prefix | Content | Typical size |
|---|---|---|---|---|
| status-bar | 219 | `stat_sys_`, `stat_notify_`, `datatype_`, `ic_stat_` | signal bars, Wi-Fi, battery (incl. %/charging/protection), data types 2G–5G/LTE/E/H, operator logos, alarm, data saver | 14dp tall, width varies (viewBox 11–25 × 14) |
| devices | 95 | `list_ic_` | device/accessory types: phone, tablet, watch, buds, headphones, TV, speaker, car, camera, fridge, washer, dryer, vacuum, AC, oven, router, tag, Ballie, S Pen… | 24dp outline |
| wifi | 45 | `sec_ic_` | Wi-Fi strength 0–4, Wi-Fi 6E / 7 variants, locked variants | 24dp |
| general | 59 | `ic_`, `fab_`, `fg_`, `systemui_` … | info, notifications (sound/mute/vibrate), screen capture/record, split view, resize, magnification, satellite, charging, rotate, close, flash on/off, Auracast, head tracking, HDMI, news, promotions, summarize | 24dp |
| audio | 12 | `ic_audio_` | accessibility, Bixby, Bluetooth, call, media note/wave/mute (outline + `_solid`) | 24dp |
| settings-category | 11 | `ic_category_` | accessibility, battery/performance, capture, connected devices, connections, display, mode, now playing, security/privacy, sound, utilities | 24dp |
| quick-panel | 13 | `quick_panel_`, `quickpanel_`, `ic_quick_`, `qs_` | Wi-Fi, data, blue light, eye comfort, camera access off, mic mode, video call effects, audio eraser, extra dim | 24dp |
| action | 7 | `tw_ic_` | edit, power, settings, AI assistant, accessibility, alarm, wired earphone | 24dp |
| power-menu | 10 | `tw_ic_do_` | **multicolour** 64dp discs: power off, restart, emergency SOS, emergency mode, lockdown, medical info, mobile data, safe mode, end session, kiosk | 64dp |
| now-bar | 2 | `nowbar_` | charging / fast charging (white) | 24dp |

Colour types: **446 monochrome** (black glyphs → tint them), **27 white-on-dark** glyphs (for coloured/dark discs), **27 multicolour** (power menu etc. — never tint).

## 2. Common actions → icon to use
| Need | Use | Notes |
|---|---|---|
| Settings | `tw_ic_ab_setting_mtrl` | |
| Edit | `tw_ic_ab_edit_mtrl` | |
| Power | `tw_ic_ab_power_mtrl` | |
| Alarm | `tw_ic_audio_alarm_mtrl` | |
| Accessibility | `tw_ic_audio_accessibility_mtrl` / `ic_category_accessibility` | |
| AI / assistant | `tw_ic_ai_assistant`, `ic_summarize_notification` | |
| Info | `ic_info` | |
| Close (floating) | `fab_sys_close` | |
| Notifications on / mute / vibrate | `ic_notifications_sound` / `_mute` / `_vibrate` | |
| Call | `ic_audio_call`, `ic_stat_sys_phone_call` | |
| Bluetooth | `ic_audio_bluetooth` | |
| Screenshot / screen record | `ic_screen_capture` / `ic_screen_record` | |
| Split view / resize | `ic_split_view`, `ic_horizontal_resizing`, `ic_vertical_resizing` | |
| Send / emoji / voice (compose bar) | `ic_foldable_send`, `ic_foldable_emoji`, `ic_foldable_voice` | |
| Music / audio | `ic_audio_media_note(_solid)`, `ic_audio_media_wave_*` | |
| Flash on/off | `fg_flash_on`, `fg_flash_off` | |
| Eye comfort / blue light | `quick_panel_icon_eye_comfort_shield`, `quick_panel_icon_blue_light_filter` | |
| Wi-Fi (state) | `sec_ic_wifi_signal_0…4` (+ `_lock`, `wifi6e`, `wifi7`) | |
| Battery (state) | `stat_sys_battery_*` | |
| Device types | `list_ic_*` (search the device name) | |
| Settings categories | `ic_category_*` | in 28dp coloured circles |

**Not in the set** (generic UI actions): back `<`, search, more ⋮, add +, share, delete, home, menu ☰, check, chevrons, filter/sort, favourite, location, calendar, mail, camera shutter, play/pause, download… → section 5.

## 3. Sizing & placement
| Context | Glyph size | Slot | Colour |
|---|---|---|---|
| Toolbar / top pill action | 24dp | 40dp slot in 48dp pill | on_surface |
| Bottom nav item | 24dp | item ≥56dp | on_surface; selected = filled variant |
| List leading (plain) | 24dp | 56dp row, 16dp start | on_surface_variant/on_surface |
| List leading (Settings style) | 18–20dp white glyph | 28dp coloured circle | white on category colour |
| Status/indicator inline | 14dp tall | inline with 12–13sp text | on_surface_variant |
| Power-menu disc | 64dp multicolour | grid | as drawn |
| Empty-state | 60–96dp | centred | gray_40 |
Never scale a 14dp status glyph up to 24dp; pick a 24dp family icon instead.

## 4. Tinting & states
- Monochrome icons are drawn in black → always tint: Android `--tint` (adds `android:tint="?attr/colorControlNormal"` and white paths) or Compose `Icon(painterResource(R.drawable.oui_x), null, tint = OneUi.colors.onSurface)`.
- Selected/active state: use the `_solid` / filled variant where it exists (`ic_audio_media_note_solid`); otherwise keep the outline glyph and rely on the selected capsule.
- Disabled: alpha 0.4.
- White-on-dark glyphs (`catalog.json` → `on_dark: true`): place on a coloured/dark disc; do not tint black.
- Multicolour: never tint, never recolour.

## 5. When the icon does not exist (fallback policy — follow in order)
1. **Search harder**: synonyms (`find_icon.py` has a synonym map), device names, `_solid` variants.
2. **Check upstream for newer icons**: `gh api repos/thatjoshguy67/oneui-icons/contents/SVG` or `npm view @thatjoshguy/oneui-icons version`; if found, copy the SVG into `assets/icons/svg/` and rerun `python scripts/build_icon_catalog.py`.
3. **Fallback library: Material Symbols *Rounded*, weight 300, grade 0, optical size 24, FILL 0** (FILL 1 for selected states) — closest grammar to One UI (rounded caps/joins, light strokes). Get SVGs from fonts.google.com/icons or npm `@material-symbols/svg-300` (`rounded/<name>.svg`), convert with `svg2vd.py` (handles the `0 -960 960 960` viewBox). Mark each use with a code comment `// ONEUI-FALLBACK: <symbol_name>` so the linter allows it.
   - Map: back → `arrow_back_ios_new`(One UI uses a thin `<` chevron) · search → `search` · more → `more_vert` · add → `add` · share → `share` · delete → `delete` · menu → `menu` · home → `home` · close → `close` · check → `check` · sort → `sort` · filter → `filter_list` · favourite → `star` / `favorite` · calendar → `calendar_today` · mail → `mail` · location → `location_on` · download → `download` · play/pause → `play_arrow`/`pause`.
4. **Custom glyph** (only if 1–3 fail): draw on a 24×24 grid, 2dp safe padding (live area 20×20), stroke 1.5–1.7dp (One UI device icons measure 1.0–1.7 in a 24 viewBox), round caps & joins, corner radii ≥2dp, outline style, optical weight matching `list_ic_*`. Export SVG with plain `<path>` only.
5. **Never**: mix Material Icons (`Icons.Default/Filled/Outlined/Rounded/Sharp`), Font Awesome, Lucide, Feather, Heroicons, emoji, or random PNGs into a One UI app.
6. **Report** every fallback in your final summary (icon need → what you used).

## 6. Using the icons per platform
### Android (Compose or Views)
```bash
python scripts/svg2vd.py tw_ic_ab_setting_mtrl list_ic_car ic_info --out app/src/main/res/drawable --tint
```
```kotlin
Icon(painterResource(R.drawable.oui_tw_ic_ab_setting_mtrl), contentDescription = "Settings",
     tint = OneUi.colors.onSurface, modifier = Modifier.size(24.dp))
```
Resource names are prefixed `oui_` to avoid clashes. Use `--all` to import the whole set (≈1.2 MB of XML; prefer importing only what you use).

### React / web
```bash
npm i @thatjoshguy/oneui-icons
```
```tsx
import { TwIcAbSettingMtrl, ListIcCar } from '@thatjoshguy/oneui-icons';
<TwIcAbSettingMtrl size={24} color="currentColor" aria-label="Settings" />
```
⚠️ **The package's default `color` is `'white'`** — always pass `color="currentColor"` (and set `color` via CSS tokens) or icons disappear on light backgrounds. Component names are PascalCase of the file name (`list_ic_car` → `ListIcCar`; names starting with a digit get an `Icon` prefix); see `react_name` in `catalog.json`.
Plain HTML: inline the SVG from `assets/icons/svg/` and replace `fill="#000000"`/`stroke="#000000"` with `currentColor`.

### Accessibility
Decorative icons: `contentDescription = null` / `aria-hidden="true"`. Actionable icons: always a label.
