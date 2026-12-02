# One UI 9 Design Skill

An agent skill that teaches **Claude** (Claude Code / Claude apps) and **Google Antigravity / Gemini** to design and build apps that look, feel and move like Samsung's own One UI 9 apps, using the [One UI icon set](https://github.com/thatjoshguy67/oneui-icons).

It is written as a design course: 15 chapters, ready-to-paste Jetpack Compose components, web CSS and React components, design tokens, 473 bundled icons, an SVG-to-VectorDrawable converter, an icon search tool, and a design linter.

## How the values were obtained
- **Measured** on a Galaxy S25 Ultra and a Galaxy Tab running One UI 9 / Android 17. This covered 260 screenshots of 21 native apps in light and dark mode, 21 UI-hierarchy dumps, and 8 slow-motion (5Ã—) screen recordings.
- **Decoded** from the compiled resources of Samsung's own apps with `aapt2 dump`: curves, durations, press-feedback ("recoil") specs, floating-navigation dimensions, glass colours, the gray scale and blur radii. The decoded page-push curve matches the recorded motion closely (RMSE 0.008).
- Every value in the skill is tagged `DECODED`, `MEASURED`, `OBSERVED` or `INFERRED`.

## What's inside
```
SKILL.md                    rules, workflow, quick reference, course map
references/00â€“14            the course (foundations â†’ colour â†’ type â†’ shape â†’ blur â†’ navigation â†’ components â†’ motion â†’ tablet â†’ dark â†’ icons â†’ app patterns â†’ checklist â†’ platform recipes)
assets/tokens/              oneui9.tokens.json
assets/compose/             OneUiTheme, OneUiMotion, Recoil, Glass (Haze), FloatingNavigation, HeroScaffold, Components, SamsungWindowBlur, ElasticEasing
assets/web/                 oneui.css, OneUiShell.tsx
assets/icons/               473 SVGs (MIT, from thatjoshguy67/oneui-icons), catalog.json, catalog.md, gallery.html
assets/interpolators/       Samsung elastic spring paths
assets/screens/             reference crops
scripts/                    find_icon.py, svg2vd.py, oneui_lint.py, build_icon_catalog.py
```
Every app must also be built and verified for every window size (phone, landscape, split screen, foldable, tablet, free-form), as required on large screens from Android 16/17. The skill gives a window-size matrix, a test procedure using the `UNIVERSAL_RESIZABLE_BY_DEFAULT` compat flag, and linter checks for orientation and resizability locks.

The Compose components were build-tested with AGP 9.1.1, Kotlin 2.4.21, Compose BOM 2026.11.01 and Haze 1.7.3.

## Install

**Claude Code** (personal, all projects):
```bash
git clone https://github.com/Nessuno6/oneui-design-skill ~/.claude/skills/oneui-design
```
Per project: clone into `.claude/skills/oneui-design` inside the repository.

**Google Antigravity:**
```bash
git clone https://github.com/Nessuno6/oneui-design-skill ~/.gemini/antigravity/skills/oneui-design
```
Per workspace: `.agent/skills/oneui-design`. For tools that read the shared agent skill folder, also use `~/.agents/skills/oneui-design`.

**Gemini CLI:** `~/.gemini/skills/oneui-design`

**Claude.ai / Claude apps:** zip the folder and upload it under *Settings â†’ Capabilities â†’ Skills*.

To make the agent always follow it, add one line to your project's `CLAUDE.md` / `AGENTS.md` / `GEMINI.md`:
> All UI work in this project must follow the `oneui-design` skill exactly (read SKILL.md first, run scripts/oneui_lint.py before finishing).

## Quick use
```bash
python scripts/find_icon.py wifi lock                                     # search icons
python scripts/svg2vd.py tw_ic_ab_setting_mtrl --out app/src/main/res/drawable --tint   # import to Android
python scripts/oneui_lint.py app/src                                      # check a codebase
```

## Licence
MIT: free to use, modify, fork and redistribute, including commercially (see `LICENSE`). Pull requests and forks are welcome.

## Credits & legal
- Icons: [thatjoshguy67/oneui-icons](https://github.com/thatjoshguy67/oneui-icons), MIT licence (`assets/icons/LICENSE`).
- "Samsung", "Galaxy" and "One UI" are trademarks of Samsung Electronics. This is an independent, unofficial project with no affiliation to or endorsement by Samsung. It contains measured and decoded *values*, no Samsung code, fonts or bitmap assets.

## Contributors

- **IlDea** ([@Nessuno6](https://github.com/Nessuno6))
- **Antigravity** (AI coding assistant)