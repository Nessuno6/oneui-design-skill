"""Builds assets/icons/catalog.json, catalog.md and gallery.html from assets/icons/svg.
Usage: python scripts/build_icon_catalog.py   (run from the skill root)"""
import os, re, json, glob, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG = os.path.join(ROOT, 'assets', 'icons', 'svg')
CATS = [  # (prefix, category, intended use)
 ('stat_sys_', 'status-bar', 'Status bar / small 14dp-tall indicators (signal, wifi, battery, data type)'),
 ('stat_notify_', 'status-bar', 'Status bar notification glyphs'),
 ('ic_stat_', 'status-bar', 'Status bar glyphs'),
 ('datatype_', 'status-bar', 'Mobile data type badges (3G/4G/5G)'),
 ('list_ic_', 'devices', 'Device / accessory type glyphs for device lists (24dp, outline)'),
 ('sec_ic_', 'wifi', 'Wi-Fi signal strength glyphs incl. Wi-Fi 6E / 7 and locked variants'),
 ('tw_ic_do_', 'power-menu', 'Power / device-options menu (64dp coloured discs)'),
 ('tw_ic_', 'action', 'Toolbar / action bar actions (24dp)'),
 ('quick_panel_', 'quick-panel', 'Quick settings tiles'), ('quickpanel_', 'quick-panel', 'Quick settings tiles'),
 ('ic_quick', 'quick-panel', 'Quick settings tiles'), ('qs_', 'quick-panel', 'Quick settings'),
 ('ic_audio', 'audio', 'Audio output / sound'), ('ic_category', 'settings-category', 'Settings / app category glyphs (Display, Sound, Connections...)'),
 ('nowbar_', 'now-bar', 'Now Bar / live activity'), ('ic_', 'general', 'General purpose glyphs'),
]
def cat(n):
    for p, c, u in CATS:
        if n.startswith(p): return c, u
    return 'general', 'General purpose glyphs'
STOP = {'ic','tw','sec','list','stat','sys','mtrl','svg','oui','sesl'}
items = []
for f in sorted(glob.glob(os.path.join(SVG, '*.svg'))):
    n = os.path.basename(f)[:-4]; s = open(f, encoding='utf8').read()
    vb = re.search(r'viewBox="([^"]+)"', s).group(1).split()
    w, h = float(vb[2]), float(vb[3])
    cols = sorted({c.lower() for c in re.findall(r'(?:fill|stroke)="(#[0-9a-fA-F]{6})"', s)} - {'#000000'})
    ops = re.findall(r'(fill|stroke)="(#[0-9a-fA-F]{6})"[^/]*?(?:fill|stroke)-opacity="([\d.]+)"', s)
    visible = sorted({c.lower() for k, c, o in ops if float(o) > 0})
    multicolor = len(set(visible) - {'#000000','#020303','#030404','#1d1d1b','#1c1b1a','#252525','#010102','#231f20'} - {'#ffffff','#fcfcff','#fafafa'}) > 0
    on_dark = bool(visible) and set(visible) <= {'#ffffff','#fcfcff','#fafafa'}
    c, use = cat(n)
    words = [w_ for w_ in re.split(r'[_\-]+', n) if w_ and w_ not in STOP and not w_.isdigit()]
    items.append(dict(name=n, file=f'svg/{n}.svg', category=c, use=use, viewbox=[w, h],
                      monochrome=not multicolor, on_dark=on_dark, colors=visible, keywords=words,
                      compose_name=''.join(p.capitalize() for p in re.split(r'[_\-]+', n)),
                      react_name=''.join(p.capitalize() for p in re.split(r'[\s_\-]+', n)) if not n[0].isdigit() else 'Icon' + ''.join(p.capitalize() for p in re.split(r'[\s_\-]+', n))))
json.dump(items, open(os.path.join(ROOT, 'assets', 'icons', 'catalog.json'), 'w'), indent=1)
by = {}
for i in items: by.setdefault(i['category'], []).append(i)
with open(os.path.join(ROOT, 'assets', 'icons', 'catalog.md'), 'w', encoding='utf8') as o:
    o.write(f'# One UI icon catalog ({len(items)} icons)\n\nSource: github.com/thatjoshguy67/oneui-icons (MIT). Search with `python scripts/find_icon.py <words>`.\n\n')
    for c in sorted(by):
        o.write(f'## {c} ({len(by[c])}): {by[c][0]["use"]}\n\n| name | viewBox | colour |\n|---|---|---|\n')
        for i in by[c]: o.write(f'| `{i["name"]}` | {i["viewbox"][0]:g}×{i["viewbox"][1]:g} | {("mono, white glyph (on dark/colour)" if i["on_dark"] else "mono") if i["monochrome"] else "multi " + " ".join(i["colors"])} |\n')
        o.write('\n')
with open(os.path.join(ROOT, 'assets', 'icons', 'gallery.html'), 'w', encoding='utf8') as o:
    o.write('<!doctype html><meta charset=utf-8><title>One UI icons</title><style>body{font:12px system-ui;background:#F3F3F5;margin:16px}h2{font-size:15px;margin:22px 0 8px}.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px}.c{background:#FCFCFF;border-radius:16px;padding:10px;text-align:center;word-break:break-all}.c img{width:40px;height:40px;object-fit:contain;display:block;margin:4px auto 6px}.c span{color:#636368;font-size:10px}</style>')
    o.write(f'<h1>One UI icons ({len(items)})</h1>')
    for c in sorted(by):
        o.write(f'<h2>{html.escape(c)} ({len(by[c])})</h2><div class=g>')
        for i in by[c]: o.write(f'<div class=c'+(' style="background:#3A3A3D"' if i['on_dark'] else '')+'><img src="{i["file"]}"><span>{html.escape(i["name"])}</span></div>')
        o.write('</div>')
print(len(items), 'icons;', {c: len(v) for c, v in sorted(by.items())})
