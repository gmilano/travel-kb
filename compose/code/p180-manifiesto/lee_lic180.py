#!/usr/bin/env python3
"""pasada 180 -- extractor de concesion de un MANIFIESTO. Distingue GRANT de PUNTERO (Patron 425).
Arregla el defecto que 180-P5 demuestra en barre179.sh (sed que dejaba `Apache-2.0"}` y `MIT" }`)."""
import sys, json, re
kind = sys.argv[1]
body = sys.stdin.read()
val = ''
try:
    if kind == 'DESCRIPTION':
        m = re.search(r'^License:\s*(.+)$', body, re.M | re.I)
        val = m.group(1).strip() if m else ''
    elif kind in ('package.json', 'composer.json'):
        d = json.loads(body)
        v = d.get('license') or d.get('licenses')
        val = v if isinstance(v, str) else (json.dumps(v) if v else '')
    else:  # pyproject.toml / Cargo.toml / setup.cfg
        m = re.search(r'^\s*license\s*=\s*(.+)$', body, re.M | re.I)
        if m:
            raw = m.group(1).strip()
            t = re.search(r'text\s*=\s*"([^"]+)"', raw)
            fl = re.search(r'file\s*=\s*"([^"]+)"', raw)
            if t:
                val = t.group(1)
            elif fl:
                val = 'PUNTERO:' + fl.group(1)
            else:
                val = raw.strip('"\'[]{} ')
except Exception:
    val = ''
print(val)
