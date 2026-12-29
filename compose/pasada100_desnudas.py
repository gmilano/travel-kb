#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Las celdas de FAMILIA DESNUDA -- pasada 100 (travel). Nominacion 3.

🔴 OBLIGACION 116 Y POR QUE HIZO FALTA: la nominacion 3 dice *"las 95 celdas
   `INFRAESPECIFICADA`"*. Dos cosas medidas antes de sellar:
     (1) El marcador `INFRAESPECIFICADA:` aparece en **4 lineas de PROSA** de los
         8 ficheros y en **0 CELDAS**. Es una POLITICA anunciada, no un dato.
     (2) El desglose publicado en `verticals/solutions.md:4338` lista **7
         familias** que suman **91**, contra una cabecera de **95 celdas** y una
         columna de **11 valores distintos**. **4 valores y 4 celdas no estan en
         el desglose, y el lector no puede saber cuales.**

REGLA EXPLICITA (no la particion a mano de la 99): una celda es FAMILIA DESNUDA
si su valor declarado, tras `valor_declarado()` de la 99, es EXACTAMENTE un
nombre de familia conocido SIN NINGUN TOKEN DE VERSION. Nada de parecido
tipografico: la pertenencia se decide contra una lista CERRADA de familias y la
ausencia de version se decide por AUSENCIA DE DIGITO.
"""
import re, sys, json, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

FAM = carga("compose/pasada99_familias_publicadas.py", "fam100")

# lista CERRADA de familias, en las grafias con que esta KB las publica
FAMILIAS = {
    "apache": "Apache", "gpl": "GPL", "agpl": "AGPL", "lgpl": "LGPL",
    "eupl": "EUPL", "mpl": "MPL", "bsd": "BSD", "mit": "MIT",
    "cc by": "CC BY", "cc-by": "CC BY", "cc": "CC", "osl": "OSL",
    "epl": "EPL", "cddl": "CDDL", "odbl": "ODbL", "cc0": "CC0",
    "creative commons": "Creative Commons", "zlib": "zlib", "isc": "ISC",
    "unlicense": "Unlicense", "wtfpl": "WTFPL", "artistic": "Artistic",
    "ms-pl": "MS-PL", "cpl": "CPL", "sspl": "SSPL", "bsl": "BSL",
    "elastic": "Elastic", "openldap": "OpenLDAP", "ofl": "OFL",
}
RE_ADORNO = re.compile(r'^[🔴⛔⚠️✅🔑📌🥇⬜\s]+|[🔴⛔⚠️✅🔑📌🥇⬜\s]+$')

def desnuda(v):
    """(familia, razon) si es familia desnuda; (None, razon) si no."""
    s = RE_ADORNO.sub("", v).strip()
    if not s: return None, "vacio"
    if re.search(r'\d', s): return None, "trae digito (version presente)"
    k = s.lower().strip(" .,;:")
    if k in FAMILIAS: return FAMILIAS[k], "familia exacta sin version"
    return None, "no es una familia de la lista cerrada"

if __name__ == "__main__":
    celdas, tablas = FAM.celdas_de_columna_licencia()
    print(f"tablas con columna de licencia: {tablas} · celdas bajo ella: {len(celdas)}")
    vals, donde = collections.Counter(), collections.defaultdict(list)
    for c, f, i in celdas:
        v = FAM.valor_declarado(c)
        if not v or len(v) > 60: continue
        vals[v] += 1; donde[v].append((f, i))
    print(f"valores declarados distintos: {len(vals)}  (la 99 publica 509)\n")

    desn, rechazo = {}, collections.Counter()
    for v, n in vals.items():
        fam, razon = desnuda(v)
        if fam: desn[v] = (fam, n)
        else: rechazo[razon] += 1

    tot_cel = sum(n for _, n in desn.values())
    print("="*78)
    print(f"FAMILIA DESNUDA: {len(desn)} valores distintos · {tot_cel} celdas")
    print(f"  (la 99 publica: 11 valores distintos · 95 celdas)")
    print("="*78)
    porfam = collections.Counter()
    for v, (fam, n) in desn.items(): porfam[fam] += n
    print("\n  por FAMILIA (celdas):")
    for fam, n in porfam.most_common():
        print(f"     {fam:<18} {n:>3}")
    print("\n  por VALOR publicado (grafía tal cual aparece):")
    for v, (fam, n) in sorted(desn.items(), key=lambda x: -x[1][1]):
        f, i = donde[v][0]
        print(f"     [{n:>3}x] {v!r:<28} -> {fam:<16} 1ª en {f}:{i}")

    # el desglose publicado por la 99, para el diff
    PUB = {"Apache": 44, "GPL": 16, "EUPL": 14, "AGPL": 5, "MPL": 4, "BSD": 4, "CC BY": 4}
    print("\n" + "="*78)
    print("DIFF CONTRA EL DESGLOSE PUBLICADO EN `verticals/solutions.md:4338`")
    print("="*78)
    print(f"  suma del desglose publicado: {sum(PUB.values())}  ·  cabecera publicada: 95")
    for fam in sorted(set(PUB) | set(porfam)):
        a, b = PUB.get(fam, 0), porfam.get(fam, 0)
        marca = "  " if a == b else "🔴"
        print(f"  {marca} {fam:<18} publicado={a:>3}   medido hoy={b:>3}")
    faltan = {f: n for f, n in porfam.items() if f not in PUB}
    if faltan:
        print(f"\n  🥇 FAMILIAS AUSENTES DEL DESGLOSE PUBLICADO: {faltan}")

    json.dump({"valores": {v: {"familia": f, "celdas": n, "donde": donde[v][:4]}
                           for v, (f, n) in desn.items()},
               "por_familia": dict(porfam), "total_celdas": tot_cel,
               "total_valores": len(desn), "rechazos": dict(rechazo)},
              open("compose/pasada100_desnudas.json","w"), indent=1, ensure_ascii=False)
    print("\n  escrito compose/pasada100_desnudas.json")
