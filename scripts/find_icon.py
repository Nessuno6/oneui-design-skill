#!/usr/bin/env python3
"""Search the bundled One UI icon catalog.

Usage:  python scripts/find_icon.py <word> [word ...] [--category devices] [--json]
Examples:
  python scripts/find_icon.py wifi lock
  python scripts/find_icon.py headphone --category devices
  python scripts/find_icon.py settings

Matching: every word must appear in the icon name or its synonyms. Results show the
category, viewBox, colour type and the names to use on Android (oui_<name>) and React (<Name/>).
If nothing matches, the icon is NOT in the set: follow references/11-icons.md, section "When the icon does not exist".
"""
import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAT = json.load(open(os.path.join(ROOT, 'assets', 'icons', 'catalog.json'), encoding='utf8'))
SYN = {
    'settings': ['setting', 'gear', 'cog'], 'headphone': ['headphones', 'headset', 'earphone', 'buds', 'earbud'],
    'phone': ['call', 'mobile'], 'call': ['phone'], 'tv': ['television', 'monitor', 'display'],
    'speaker': ['audio', 'sound'], 'sound': ['audio', 'ringtone', 'speaker'], 'mute': ['silent', 'off'],
    'battery': ['charging', 'power'], 'power': ['poweroff', 'restart'], 'wifi': ['wlan', 'signal'],
    'signal': ['strength', 'bars'], 'lock': ['locked', 'secure', 'security'], 'notification': ['notifications', 'noti', 'bell'],
    'bell': ['notification', 'notifications'], 'edit': ['pencil', 'pen'], 'camera': ['capture', 'photo'],
    'record': ['recording', 'rec'], 'screenshot': ['screen_capture', 'capture'], 'car': ['vehicle', 'auto'],
    'watch': ['wearable', 'band'], 'bluetooth': ['bt'], 'flash': ['flashlight', 'torch'], 'accessibility': ['a11y'],
    'ai': ['assistant', 'bixby', 'summarize'], 'split': ['multiwindow', 'mw', 'divider'], 'info': ['information'],
}


def matches(item, word):
    hay = item['name'].lower()
    return any(w in hay for w in [word] + SYN.get(word, []))


def main():
    args = sys.argv[1:]
    as_json = '--json' in args
    cat = None
    if '--category' in args:
        i = args.index('--category'); cat = args[i + 1]; del args[i:i + 2]
    words = [a.lower() for a in args if not a.startswith('--')]
    res = [it for it in CAT if all(matches(it, w) for w in words) and (cat is None or it['category'] == cat)]
    if as_json:
        print(json.dumps(res, indent=1)); return
    if not res:
        print('No One UI icon matches', words, '- see references/11-icons.md "When the icon does not exist".'); return
    for it in res:
        kind = 'multicolour' if not it['monochrome'] else ('white glyph (dark/colour bg)' if it.get('on_dark') else 'mono')
        print(f"{it['name']:58s} {it['category']:18s} {it['viewbox'][0]:g}x{it['viewbox'][1]:g}  {kind:28s} android: oui_{it['name']}  react: <{it['react_name']} />")
    print(len(res), 'match(es). Preview: assets/icons/gallery.html')


if __name__ == '__main__':
    main()
