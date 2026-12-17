# 03 · Typography

## 1. Typeface
- Samsung renders **One UI Sans** (`/system/fonts/OneUISans-VF.ttf`, system family `sec`). In Jetpack Compose, `FontFamily.Default` often falls back to Roboto instead of One UI Sans, so load `/system/fonts/OneUISans-VF.ttf` at runtime with `FontVariation.Settings(FontVariation.weight(300..700))` (falling back to `Typeface.create("sec", Typeface.NORMAL)` → `FontFamily.Default` on non-Samsung devices). Never bundle Samsung font files in the APK.
- Web: `font-family: "One UI Sans", "SamsungOneUI", "Samsung Sans", "SamsungOne", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;`
- Numerals: proportional default; use `fontFeatureSettings = "tnum"` for clocks, timers, counters that tick.

## 2. Type scale [OBSERVED from 384dp phone; sizes in sp]
| Style | Size | Weight | Line height | Use |
|---|---|---|---|---|
| **Hero title** | 32 | Bold (700) | 38 | Expanded header title ("Phone", "Settings", "All recordings") — centred |
| Hero subtitle | 14 | Regular | 20 | Count under hero ("9 notes", "12 recordings"), gray |
| **Toolbar title (compact)** | 20 | Bold (700) | 26 | "My Files", "Reminder", "Samsung Health" — left |
| Sub-page title | 20 | Bold (700) | 26 | "Settings" / "Display" next to `<` |
| Section header (in content) | 17–18 | Bold | 24 | "Highlights", "Get the most from your phone", "Popular categories" |
| Section label (between cards) | 13 | SemiBold (600) | 18 | "General", "Advanced", "Today" — gray `#636368` / dark `#A3A3A7` |
| List primary | 17 | Regular | 22 | Row title |
| List secondary | 13 | Regular | 18 | Row summary (gray) or value (accent blue) |
| Body | 15 | Regular | 22 | Card paragraphs |
| Button (capsule) | 15 | SemiBold (600) | 20 | "Set goal", "Merge", "Close all" |
| Chip | 14 | Medium | 18 | Filter/suggestion chips |
| Nav label (floating pill) | **10** | Regular / **Bold when selected** | 13 | DECODED `sesl_bottom_navigation_floating_icon_text_mode_text_size` |
| Nav label (docked mode) | 12 | Regular | 16 | DECODED |
| Caption | 12 | Regular | 16 | timestamps, metadata |
| **Display numeral — light** | 40–48 | Light (300) gray | 1.0 | Clock alarm times, Calculator display |
| **Display numeral — bold** | 34–44 | Bold | 1.0 | Health scores ("76"), Wellbeing "4 h 11 m" |

> The nav label measured on screen reads ~12–13sp at the screenshot scale because of display zoom; the decoded resource value (10sp floating / 12sp docked) is authoritative.

## 3. Rules
1. **Weight sets mood**: light thin numerals for calm/time; bold numerals for scores and achievements.
2. Titles are **sentence case** ("Dark mode schedule", not "Dark Mode Schedule").
3. Never all-caps (except data-type badges like 5G/LTE).
4. Max two text styles per row (primary + secondary).
5. Values (state/current setting) appear under the row title in **accent blue**; descriptions in gray.
6. Hero title: single line at default font scale; ellipsize only on sub-pages.
7. Letter-spacing: default (0) everywhere; hero/display may use −0.5% to −1%.
