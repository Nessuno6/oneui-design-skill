# 10 · Dark mode (mandatory)

Every screen ships light and dark. Dark is **true black** (OLED), with brighter cards for elevation.

## Token mapping [DECODED/MEASURED]
| Token | Light | Dark | Note |
|---|---|---|---|
| Background | `#F3F3F5` | **`#010102`** | gray_100, effectively black |
| Card | `#FCFCFF` | **`#17171A`** | gray_95 — elevation = brightness |
| Container / tile | `#E4E4E7` | `#252528`–`#3A3A3D` | |
| Glass fill | `#CCFCFCFF` | `#CC3A3A3D` (+ `#1AFFFFFF` tint) | |
| Nav pill on plain bg | `#F6F6F9` | `#0A0A0B` | glass nearly invisible on black → rim does the work |
| Selected capsule | `#DBDBDB` (~13% black) | `#3D3D3D` (~24% white) | inverted |
| Bottom search pill | `#FCFCFF` | `#313131` | lighter than cards so it floats |
| Pressed overlay | `#1A000000` | `#33FFFFFF` | |
| Primary text | `#010102` | `#FCFCFF` | |
| Secondary text | `#636368`/`#848487` | `#A3A3A7` | |
| Calculator "=" | `#25B871` | `#197E70` | hue shifts to teal |
| Calculator keys | `#FCFCFF` / op `#DFDFE0` | `#171717` / op `#242424` | |
| Edge veil | → `#F3F3F5` | → `#010102` | |
| Clock mesh | `#DEF2F1`→`#E4F7F9` | `#1F1D29`→`#081C27` | jewel tones |
| SmartThings mesh | sky → peach | `#715038`→`#473731` | |
| Health mesh | yellow → peach | `#112544`→`#231F1A` | |

## Rules
1. Never use shadows to separate in dark — use brightness steps (bg 100 → card 95 → container 90/80).
2. Glass rim becomes a **light top edge** (white 8–12%); selected capsule gets a soft inner radial highlight.
3. Accents get lighter/less saturated for contrast (accent blue → lighter; green → teal).
4. Illustrations, photos, coloured Health tiles, red FAB: **unchanged saturation**.
5. Gradient text (AI/Bixby) unchanged.
6. Status bar icons light.
7. Test glass over black AND over bright photos in dark mode.
8. Gaming-style always-dark apps (Gaming Hub `#584F6C` purple bg, `#332338` pill) ignore the system theme — only if the product is inherently dark.
