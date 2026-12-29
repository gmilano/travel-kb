#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""117-P2 -- CERO RED. ¿116 menciones de `PolyForm` son 116 filas, o son prosa?

Obligación 143 aplicada a un TERMINO y no a una marca tipografica: el operador se ancla
en lo que cuenta (un SLUG declarado bajo familia no comercial) y DECLARA el cardinal de
lo que el recuento de termino admite de mas.

89-D4 (retail), familia importada: un recuento de CONTENIDO duplicado leido como recuento
de ENTIDADES sobrestima. Aqui se mide en la direccion contraria: menciones -> slugs.
"""
import re, json, os, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FICHEROS = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
            "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
NO_COMERCIAL = ["PolyForm","Prosperity","BUSL","Business Source","Elastic License","SSPL",
                "Commons Clause"]
RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9][A-Za-z0-9._-]*)/([A-Za-z0-9][A-Za-z0-9._-]*)')

# --- CONTROL DEL OPERADOR, los dos sentidos, ANTES de contar nada (obligacion 140) ---
CTRL_POS = "| [a/b](https://github.com/a/b) | PolyForm Noncommercial 1.0.0 | x |"
CTRL_NEG = "PolyForm es una familia de licencias source-available; no hay repo en esta linea."
def slugs_de_fila(linea):
    return {f"{o}/{r.rstrip('.')}" for o, r in RE_SLUG.findall(linea)}
cp = slugs_de_fila(CTRL_POS) if "PolyForm" in CTRL_POS else set()
cn = slugs_de_fila(CTRL_NEG) if "PolyForm" in CTRL_NEG else set()
assert cp == {"a/b"}, f"ABORTA: control positivo dio {cp}"
assert cn == set(), f"ABORTA: control negativo dio {cn}"
print("CONTROL DEL OPERADOR (140): positivo ⇒ {'a/b'}, negativo ⇒ set()  ⇒ PASA\n")

res = {}
for termino in NO_COMERCIAL:
    menciones, lineas_con_slug, slugs = 0, 0, collections.OrderedDict()
    ubicaciones = []
    for f in FICHEROS:
        txt = open(os.path.join(RAIZ, f), encoding="utf-8").read()
        menciones += len(re.findall(re.escape(termino), txt))
        for i, linea in enumerate(txt.splitlines(), 1):
            if termino in linea:
                s = slugs_de_fila(linea)
                # solo cuenta como FILA de datos si empieza por | (tabla) y trae slug
                if linea.lstrip().startswith("|") and s:
                    lineas_con_slug += 1
                    for x in s:
                        slugs.setdefault(x, []).append(f"{f}:{i}")
                else:
                    ubicaciones.append({"fichero": f, "linea": i,
                                        "tipo": "tabla_sin_slug" if linea.lstrip().startswith("|") else "prosa",
                                        "extracto": linea.strip()[:110]})
    res[termino] = {
        "menciones": menciones,
        "filas_de_tabla_con_slug": lineas_con_slug,
        "slugs_distintos": len(slugs),
        "slugs": {k: v for k, v in slugs.items()},
        "menciones_que_NO_son_fila_de_datos": len(ubicaciones),
        "muestra_de_prosa": ubicaciones[:6],
    }

pf = res["PolyForm"]
veredicto = "ACIERTO" if pf["slugs_distintos"] <= 3 else "REFUTADA"
total_slugs = sorted({s for t in res.values() for s in t["slugs"]})
salida = {
 "cota_sellada_117_P2": "las 116 menciones de PolyForm resuelven a <= 3 slugs distintos",
 "menciones_PolyForm": pf["menciones"],
 "slugs_distintos_PolyForm": pf["slugs_distintos"],
 "VEREDICTO_117_P2": veredicto,
 "razon_del_cociente": (f"{pf['menciones']} menciones / {pf['slugs_distintos']} slugs = "
                        f"{round(pf['menciones']/max(pf['slugs_distintos'],1),1)} menciones por slug"),
 "por_termino": res,
 "UNION_de_slugs_no_comerciales_del_corpus": total_slugs,
 "cardinal_de_la_union": len(total_slugs),
}
json.dump(salida, open(os.path.join(RAIZ,"compose/pasada117_p2_resultado.json"),"w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps({k: salida[k] for k in ("menciones_PolyForm","slugs_distintos_PolyForm",
      "VEREDICTO_117_P2","razon_del_cociente","cardinal_de_la_union","UNION_de_slugs_no_comerciales_del_corpus")},
      ensure_ascii=False, indent=1))
print("\n--- por termino ---")
for t, v in res.items():
    print(f"  {t:<18} menciones={v['menciones']:>4}  filas_con_slug={v['filas_de_tabla_con_slug']:>3}  "
          f"slugs={v['slugs_distintos']:>2}  no_son_fila={v['menciones_que_NO_son_fila_de_datos']:>4}")
