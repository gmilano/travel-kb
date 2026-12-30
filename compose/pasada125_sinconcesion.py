#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 125 (travel) -- 125-P6 / nominacion 3: de las filas que este corpus archiva
como SIN CONCESION, cuantas tienen la rama por defecto fuera de main/master.
Extrae la lista SIN RED y la imprime PARA AUDITORIA antes de sondear nada.
125-D2: `owner/repo` y `rama/fichero` tienen LA MISMA FORMA. Se filtra por lista negra
de primeros segmentos que son ramas o directorios conocidos, y lo descartado se IMPRIME.
"""
import re, os, glob, json
R = os.path.dirname(os.path.abspath(__file__))
KB = os.path.dirname(R)
NO_SON_DUENOS = {"main", "master", "develop", "dev", "docs", "src", "blob", "tree", "raw"}

cands, descartados = {}, {}
for f in glob.glob(os.path.join(KB, "**", "*.md"), recursive=True):
    rel = os.path.relpath(f, KB)
    for i, l in enumerate(open(f, encoding="utf-8"), 1):
        if "sin concesi" not in l.lower():
            continue
        for m in re.findall(r'github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)', l):
            slug = "%s/%s" % m
            if m[0].lower() in NO_SON_DUENOS or m[1].lower().endswith((".md", ".txt", ".json")):
                descartados.setdefault(slug, []).append("%s:%d" % (rel, i)); continue
            cands.setdefault(slug, []).append("%s:%d" % (rel, i))
out = {"n_candidatos": len(cands), "candidatos": {k: v[:2] for k, v in sorted(cands.items())},
       "DESCARTADOS_por_forma_ambigua": {k: v[:1] for k, v in sorted(descartados.items())}}
print(json.dumps(out, ensure_ascii=False, indent=1))
