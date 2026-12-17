# 02 · Colour

## 1. Samsung gray scale [DECODED] — the backbone
| Token | Hex | Light-mode role | Dark-mode role |
|---|---|---|---|
| gray_01 | `#FCFCFF` | **surface / card**, surface_bright, surface_brightest | primary text on dark |
| gray_05 | `#F3F3F5` | **background** | — |
| gray_10 | `#E9E9EC` | subtle fills, pressed list bg | — |
| gray_15 | `#E4E4E7` | surface_container | — |
| gray_20 | `#CCCCCE` | surface_container_high, dividers (strong) | — |
| gray_30 | `#B7B7BB` | disabled glyphs | — |
| gray_40 | `#A3A3A7` | surface_container_higher, tertiary text | secondary text on dark |
| gray_50 | `#848487` | surface_container_highest, secondary text | — |
| gray_60 | `#636368` | — | surface_container_higher |
| gray_70 | `#4D4D52` | surface_fixed | surface_container_high, surface_fixed |
| gray_80 | `#3A3A3D` | — | **surface_brightest** / container, glass base |
| gray_90 | `#252528` | — | surface_bright |
| gray_95 | `#17171A` | — | **surface / card** |
| gray_100 | `#010102` | primary text (near-black) | **background** (true black) |

Note the faint blue tint in the lights (`#FCFCFF`, `#F3F3F5`) — never replace with pure `#FFFFFF`/`#F5F5F5`.

## 2. Semantic tokens
| Role | Light | Dark | Tag |
|---|---|---|---|
| background | `#F3F3F5` | `#010102` | DECODED |
| surface (card) | `#FCFCFF` | `#17171A` | DECODED |
| surface_container (input pills, tiles) | `#E4E4E7` or card colour | `#252528` / `#313131` search pill | DECODED / MEASURED |
| on_surface (primary text) | `#010102`-ish (`#000000` glyphs ok) | `#FCFCFF` | DECODED |
| on_surface_variant (secondary text) | `#636368`–`#848487` | `#A3A3A7` | OBSERVED |
| divider (in-card) | `#000000` @ ~8% (≈`#E9E9EC`) | `#FFFFFF` @ ~10% | OBSERVED |
| glass | `#CCFCFCFF` | `#CC3A3A3D` | DECODED |
| floating blur tint (dark) | `#1AFFFFFF` | | DECODED |
| pressed overlay | `#1A000000` | `#33FFFFFF` | DECODED |
| selected capsule | black @ 12–14% | white @ 22–26% | MEASURED |
| dialog scrim (on top of blur) | `#0D000000` (5%) | same | DECODED |
| disabled alpha | 0.4 | 0.4 | DECODED (bottom nav) |

## 3. Accent colours [OBSERVED/MEASURED]
One UI uses **few accents**, each with a job:
| Accent | Approx. | Use |
|---|---|---|
| Accent blue | `#387AFF` light / `#528BFF` dark (measured One UI 9; legacy `#3E91FF`/`#5FA4FF`) | links, secondary values ("System default", "60% used", "Light"), switches ON, text buttons, selected radio |
| Green | `#25B871` light → `#197E70` dark (shifts to teal) | Calculator "=", positive status, "Good" |
| Red | `#E8453C`-ish | record FAB, destructive, Sunday dates, errors |
| Orange/amber | `#F59E1B`-ish | warnings ("Issues found") |
| Brand gradient (AI) | cyan `#2FC6F5` → blue `#3E6BFF` → violet `#8A5CFF` | Galaxy AI / Bixby only: gradient text, chip outlines |

Exact accent hex values are app-themable on Samsung (palette/colour themes); when the user's app has a brand colour, use it in the accent-blue slots only.

## 4. Atmospheres (mesh-gradient backgrounds) [MEASURED]
"Lifestyle" apps paint 2–3 huge, very soft radial blobs behind everything; utility apps stay on flat `#F3F3F5`.
| App | Light | Dark |
|---|---|---|
| Clock | blush pink (top-left) → mint/cyan `#DEF2F1`→`#E4F7F9` | plum `#1F1D29` → petrol `#081C27` |
| SmartThings | sky blue (top) → peach (bottom) | bronze `#715038` → `#473731` |
| Samsung Health | butter yellow → peach | navy `#112544` → warm `#231F1A` |
| Bixby | flat light bg + 2 blurred light blobs (cyan, lavender) | dim blue haze |

**Recipe:** 3 radial gradients, radius 60–80% of the screen, centre colours at saturation ≤ 25% and lightness ≥ 88% (light mode) / lightness 8–25% (dark mode), each fading to transparent; base = background token. Glass chrome over it picks up the tint automatically.
**When:** only for apps with an emotional/lifestyle purpose (time, home, health, AI). Never for settings, files, productivity lists.

## 5. Gradient text & glow cards [OBSERVED]
- **Gradient headline** (care/hero cards): Device care "Issues found" = orange→amber; Digital Wellbeing = blue→teal; Bixby "You can say" = cyan→blue→violet. Size 22–28sp bold, linear gradient left→right.
- **Glow card**: white card whose edges have a soft inner colour glow (radial, 10–20% alpha) — Wellbeing hero, Device care hero, Tips Galaxy AI card.
- **Vivid illustrated tiles** (Health only): saturated gradient fills (orange food, magenta heart, teal vitals) with 3D objects bleeding past the tile edge. Keep their saturation identical in dark mode.

## 6. Colour rules
1. Cards never use colour fills except in atmosphere apps (Health tinted tiles).
2. Never use pure white `#FFFFFF` as background; never pure black `#000000` for dark background (use `#010102`).
3. Secondary text is gray, *values* are accent blue.
4. Status colours appear as small dots/text, rarely as large fills.
5. In dark mode, accents get lighter/desaturated, gradients become deep jewel tones, illustrations keep saturation.
