#!/usr/bin/env python3
"""Convert One UI icon SVGs (assets/icons/svg) into Android VectorDrawable XML.

The icons in this set use only <svg>, <g> and <path> with fill/stroke attributes,
so the conversion is lossless.

Usage (run from the skill root or give paths explicitly):
  python scripts/svg2vd.py <icon-name-or-svg-path> [...] --out app/src/main/res/drawable [--size 24] [--tint] [--prefix oui_]

  --size N   output width/height in dp (default: 24 for 24-viewBox icons, else the viewBox size).
             The aspect ratio is kept; N sets the height.
  --tint     monochrome icons get android:tint="?attr/colorControlNormal" and white paths,
             so they follow the theme like every One UI glyph. Multicolour icons are left alone.
  --prefix   resource-name prefix (default "oui_"), so icons are easy to find and never clash.
  --all      convert every icon in assets/icons/svg.

Example:
  python scripts/svg2vd.py list_ic_car tw_ic_ab_setting_mtrl --out ../app/src/main/res/drawable --tint
"""
import argparse, os, re, sys
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG_DIR = os.path.join(ROOT, 'assets', 'icons', 'svg')
NS = '{http://www.w3.org/2000/svg}'
DARK = {'#000000', '#020303', '#030404', '#1d1d1b', '#1c1b1a', '#252525', '#010102', '#231f20'}


def argb(color, opacity):
    color = color.lstrip('#')
    if len(color) == 3:
        color = ''.join(c * 2 for c in color)
    a = max(0, min(255, round(float(opacity) * 255)))
    return '#%02X%s' % (a, color.upper())


def is_mono(root):
    cols = set()
    for el in root.iter():
        for k in ('fill', 'stroke'):
            c = el.get(k)
            if c and c.startswith('#') and float(el.get(k + '-opacity', '1')) > 0:
                cols.add(c.lower())
    return all(c in DARK for c in cols) or all(c in {'#ffffff', '#fcfcff', '#fafafa'} for c in cols)


def convert(svg_path, size=None, tint=False):
    root = ET.parse(svg_path).getroot()
    vb = [float(v) for v in root.get('viewBox').split()]
    vw, vh = vb[2], vb[3]
    if size is None:
        size = 24.0 if (vw, vh) == (24.0, 24.0) else vh
    h = float(size); w = round(vw / vh * h, 2)
    mono = is_mono(root) and tint
    out = ['<?xml version="1.0" encoding="utf-8"?>',
           '<!-- One UI icon: %s (github.com/thatjoshguy67/oneui-icons, MIT) -->' % os.path.basename(svg_path),
           '<vector xmlns:android="http://schemas.android.com/apk/res/android"',
           '    android:width="%gdp" android:height="%gdp"' % (w, h),
           '    android:viewportWidth="%g" android:viewportHeight="%g"' % (vw, vh)]
    if mono:
        out.append('    android:tint="?attr/colorControlNormal"')
    out[-1] += '>'
    # viewBox with a non-zero origin (e.g. Material Symbols "0 -960 960 960") needs a translate group
    shift = (vb[0] != 0 or vb[1] != 0)
    if shift:
        out.append('    <group android:translateX="%g" android:translateY="%g">' % (-vb[0], -vb[1]))

    def walk(node, depth):
        pad = '    ' * depth
        for child in node:
            tag = child.tag.replace(NS, '')
            if tag == 'g':
                out.append(pad + '<group>')
                walk(child, depth + 1)
                out.append(pad + '</group>')
            elif tag == 'path':
                a = ['android:pathData="%s"' % child.get('d').strip()]
                fill = child.get('fill', node.get('fill', '#000000') if hasattr(node, 'get') else '#000000')
                fo = child.get('fill-opacity', '1')
                if fill == 'currentColor':
                    fill = '#000000'
                if fill != 'none' and float(fo) > 0:
                    a.append('android:fillColor="%s"' % (argb('#FFFFFF', fo) if mono else argb(fill, fo)))
                    if child.get('fill-rule') == 'evenodd':
                        a.append('android:fillType="evenOdd"')
                stroke, so = child.get('stroke'), child.get('stroke-opacity', '1')
                if stroke and stroke != 'none' and float(so) > 0:
                    a.append('android:strokeColor="%s"' % (argb('#FFFFFF', so) if mono else argb(stroke, so)))
                    a.append('android:strokeWidth="%s"' % child.get('stroke-width', '1'))
                    if child.get('stroke-linecap'):
                        a.append('android:strokeLineCap="%s"' % child.get('stroke-linecap'))
                    if child.get('stroke-linejoin'):
                        a.append('android:strokeLineJoin="%s"' % child.get('stroke-linejoin'))
                if len(a) > 1:
                    out.append(pad + '<path ' + ('\n' + pad + '    ').join(a) + ' />')
    walk(root, 2 if shift else 1)
    if shift:
        out.append('    </group>')
    out.append('</vector>')
    return '\n'.join(out) + '\n'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('icons', nargs='*')
    ap.add_argument('--out', required=True)
    ap.add_argument('--size', type=float)
    ap.add_argument('--tint', action='store_true')
    ap.add_argument('--prefix', default='oui_')
    ap.add_argument('--all', action='store_true')
    o = ap.parse_args()
    names = sorted(f[:-4] for f in os.listdir(SVG_DIR) if f.endswith('.svg')) if o.all else o.icons
    if not names:
        sys.exit('give icon names or --all')
    os.makedirs(o.out, exist_ok=True)
    for n in names:
        p = n if n.endswith('.svg') and os.path.exists(n) else os.path.join(SVG_DIR, n.removesuffix('.svg') + '.svg')
        if not os.path.exists(p):
            print('missing:', n, '(search: python scripts/find_icon.py', n.split('_')[-1] + ')'); continue
        res = o.prefix + re.sub(r'[^a-z0-9_]', '_', os.path.basename(p)[:-4].lower())
        with open(os.path.join(o.out, res + '.xml'), 'w', encoding='utf8') as f:
            f.write(convert(p, o.size, o.tint))
        print('wrote', res + '.xml')


if __name__ == '__main__':
    main()
