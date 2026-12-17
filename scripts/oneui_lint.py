#!/usr/bin/env python3
"""One UI design linter — scans Kotlin, XML, TS/TSX/JS/JSX, CSS/SCSS/HTML for violations of this skill.

Usage: python scripts/oneui_lint.py <dir-or-file> [...] [--strict]
Exit code 1 if any ERROR (or any WARN with --strict).

Suppress a finding on one line with a trailing comment:  // ONEUI-OK: <reason>   (or ONEUI-FALLBACK: <icon>)
"""
import os, re, sys

EXT = {'.kt', '.kts', '.java', '.xml', '.ts', '.tsx', '.js', '.jsx', '.css', '.scss', '.html', '.vue', '.svelte'}
SKIP_DIRS = {'build', '.gradle', 'node_modules', '.git', 'dist', '.idea', 'generated'}
ALLOWED_RADII = {0, 8, 12, 16, 20, 26, 28, 40, 46, 50, 999}
ALLOWED_DURATIONS = {0, 83, 100, 150, 200, 220, 250, 280, 300, 320, 350, 400, 450, 500, 720, 990, 1000}
PALETTE = {c.lower() for c in ['FCFCFF', 'F3F3F5', 'E9E9EC', 'E4E4E7', 'CCCCCE', 'B7B7BB', 'A3A3A7', '848487', '636368', '4D4D52',
           '3A3A3D', '252528', '17171A', '010102', '313131', '387AFF', '528BFF', '3E91FF', '5FA4FF', '25B871', '197E70', 'E8453C', 'FF6B61', 'F59E1B',
           'FFB547', '2FC6F5', '3E6BFF', '8A5CFF', 'FFFFFF', '000000', 'DBDBDB', '3D3D3D']}

RULES = [  # (severity, regex, message, file-extensions or None)
 ('ERROR', r'\bIcons\.(Default|Filled|Outlined|Rounded|Sharp|AutoMirrored)\.', 'Material Icons used — use One UI icons (find_icon.py) or a logged // ONEUI-FALLBACK', None),
 ('ERROR', r'material-icons|@mui/icons-material|lucide-react|react-icons|@heroicons|feather-icons|font-?awesome|phosphor-react|@tabler/icons', 'Foreign icon library — One UI icons only (references/11)', None),
 ('ERROR', r'\bNavigationBar\s*[({]|\bBottomNavigation\s*[({]|BottomNavigationView|\bBottomAppBar\s*[({]', 'Full-width bottom bar — use the floating capsule (references/06 §1)', None),
 ('ERROR', r'\bExtendedFloatingActionButton\b', 'Extended FAB is not One UI — use a 52–56dp circle', None),
 ('WARN', r'\bFloatingActionButton\s*\(', 'Material FAB: ensure shape = CircleShape, 56dp, glass/accent (references/07 §6)', None),
 ('WARN', r'\b(Large|Medium|CenterAligned)?TopAppBar\s*\(', 'TopAppBar: must be restyled to hero/compact header + top action pill (references/06 §3)', None),
 ('ERROR', r'CardDefaults\.(cardElevation|elevatedCardElevation)|\bElevatedCard\s*\(|cardElevation\s*=\s*"?[1-9]', 'Elevated card — One UI cards are flat (references/04)', None),
 ('WARN', r'FastOutSlowInEasing|LinearOutSlowInEasing|EaseInOut\b|ease-in-out', 'Non-One UI easing — use OneUiEasing.Default/Push (references/08)', None),
 ('WARN', r'\bspring\s*\(\s*dampingRatio\s*=\s*Spring\.DampingRatio(High|Medium|Low)Bouncy', 'Bouncy spring for navigation/UI — One UI motion is decelerate, no bounce', None),
 ('ERROR', r'(?i)\b(background|background-color|backgroundColor|containerColor|android:background|colorBackground|colorSurface)\b\s*[=:]\s*["\']?#?(ffffff|fff)\b', 'Pure white background — use #FCFCFF / #F3F3F5', ('.css', '.scss', '.html', '.xml', '.tsx', '.jsx')),
 ('WARN', r'^(?!.*(tint|[Gg]lyph|Icon\(|onToast|contentColor)).*Color\.White\b', 'Color.White — surfaces must be #FCFCFF; white only for glyphs on colour', ('.kt',)),
 ('WARN', r'(?i)\bcolor\s*=\s*\{?["\']white["\']', 'oneui-icons default colour is white — pass color="currentColor"', ('.tsx', '.jsx', '.ts', '.js')),
]


def iter_files(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p; continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in files:
                if os.path.splitext(f)[1] in EXT:
                    yield os.path.join(root, f)


def lint_line(path, ext, n, line, out):
    if 'ONEUI-OK' in line or 'ONEUI-FALLBACK' in line:
        return
    for sev, rx, msg, exts in RULES:
        if exts and ext not in exts:
            continue
        if re.search(rx, line):
            out.append((sev, path, n, msg, line.strip()[:120]))
    # radii
    for m in re.finditer(r'RoundedCornerShape\(\s*(\d+(?:\.\d+)?)\.dp|border-radius\s*:\s*(\d+)px|cornerRadius="(\d+)dp|app:cornerSize="(\d+)dp', line):
        v = float(next(g for g in m.groups() if g))
        if int(v) not in ALLOWED_RADII:
            out.append(('WARN', path, n, f'Radius {v:g} not a One UI token (26 card, 28 panel, 16/12/8 small, capsule)', line.strip()[:120]))
    # durations
    for m in re.finditer(r'tween\(\s*(?:durationMillis\s*=\s*)?(\d+)|android:duration="(\d+)"|(?:transition|animation)[^;]*?\b(\d+)ms', line):
        v = int(next(g for g in m.groups() if g))
        if v not in ALLOWED_DURATIONS:
            out.append(('WARN', path, n, f'Duration {v}ms not in One UI set (100/150/200/250/300/350/400/450…)', line.strip()[:120]))
    # colours
    for m in re.finditer(r'(?:Color\(0x([0-9A-Fa-f]{8})\)|#([0-9A-Fa-f]{6})\b)', line):
        hexv = (m.group(1)[2:] if m.group(1) else m.group(2)).lower()
        if hexv not in PALETTE and ext in ('.kt', '.xml', '.css', '.scss', '.tsx', '.jsx'):
            out.append(('INFO', path, n, f'Colour #{hexv} not in One UI palette — OK for content/brand accent, not for surfaces', line.strip()[:120]))


ALLOWED_ORIENTATIONS = {'unspecified', 'user', 'fullUser', 'fullSensor', 'sensor', 'behind'}
ADAPTIVE_MSG = ' — ignored on large screens since Android 16 and no opt-out from Android 17 (references/09 §7)'


def lint_manifest(path, lines, out):
    """Android 16/17 large-screen rules (references/09 §7.4). Games with appCategory="game" are exempt."""
    text = '\n'.join(lines)
    if re.search(r'android:appCategory\s*=\s*"game"', text):
        return
    for n, line in enumerate(lines, 1):
        if 'ONEUI-OK' in line:
            continue
        m = re.search(r'android:screenOrientation\s*=\s*"([^"]+)"', line)
        if m and m.group(1) not in ALLOWED_ORIENTATIONS:
            out.append(('ERROR', path, n, f'Orientation locked to "{m.group(1)}"' + ADAPTIVE_MSG, line.strip()[:120]))
        if re.search(r'android:resizeableActivity\s*=\s*"false"', line):
            out.append(('ERROR', path, n, 'resizeableActivity="false"' + ADAPTIVE_MSG, line.strip()[:120]))
        if re.search(r'android:(min|max)AspectRatio\s*=', line):
            out.append(('ERROR', path, n, 'Aspect-ratio limit' + ADAPTIVE_MSG, line.strip()[:120]))
        if 'PROPERTY_COMPAT_ALLOW_RESTRICTED_RESIZABILITY' in line:
            out.append(('ERROR', path, n, 'Resizability opt-out property — removed for apps targeting Android 17 (references/09 §7.1)', line.strip()[:120]))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    strict = '--strict' in sys.argv
    try:
        sys.stdout.reconfigure(encoding='utf-8')   # readable dashes/§ on Windows consoles
    except Exception:
        pass
    if not args:
        sys.exit(__doc__)
    out = []
    for f in iter_files(args):
        ext = os.path.splitext(f)[1]
        try:
            lines = open(f, encoding='utf8', errors='ignore').read().splitlines()
        except OSError:
            continue
        if os.path.basename(f) == 'AndroidManifest.xml':
            lint_manifest(f, lines, out)
        for i, line in enumerate(lines, 1):
            lint_line(f, ext, i, line, out)
            if ext in ('.kt', '.java') and 'ONEUI-OK' not in line and re.search(
                    r'(requestedOrientation\s*=|setRequestedOrientation\s*\()\s*(ActivityInfo\.)?SCREEN_ORIENTATION_(PORTRAIT|LANDSCAPE|SENSOR_PORTRAIT|SENSOR_LANDSCAPE|REVERSE_PORTRAIT|REVERSE_LANDSCAPE|USER_PORTRAIT|USER_LANDSCAPE|LOCKED|NOSENSOR)', line):
                out.append(('ERROR', f, i, 'Orientation locked in code' + ADAPTIVE_MSG, line.strip()[:120]))
    order = {'ERROR': 0, 'WARN': 1, 'INFO': 2}
    for sev, p, n, msg, src in sorted(out, key=lambda r: (order[r[0]], r[1], r[2])):
        print(f'{sev:5s} {p}:{n}  {msg}\n      {src}')
    e = sum(r[0] == 'ERROR' for r in out); w = sum(r[0] == 'WARN' for r in out); i = sum(r[0] == 'INFO' for r in out)
    print(f'\n{e} error(s), {w} warning(s), {i} info. See references/13-review-checklist.md')
    sys.exit(1 if e or (strict and w) else 0)


if __name__ == '__main__':
    main()
