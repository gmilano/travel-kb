#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`104-P4a`/`104-P4b` (NOMINACION 4: la consulta de DATASET, que nunca se ha corrido)
y `104-P5c` (NOMINACION 5: las cuatro agujas con eje de ARTEFACTO). pasada 104 (travel).

🔴 RIESGO DECLARADO DE ANTEMANO, heredado literal de la nominacion 4: los datasets viven
   en Hugging Face y Kaggle mas que en GitHub. Si salen <= 4, el resultado es un LIMITE
   DE CANAL y se escribe como tal (obligacion 82 + obligacion 127: con el idioma del canal).

📌 EL LECTOR SE AMPLIA, Y SE DECLARA: el de la 103 trae `CC-BY` y `CC0` pero NO
   `CC-BY-SA`, `CC-BY-NC`, `ODbL` ni `ODC-By`, que son LAS familias del estrato de datos.
   Sin ampliarlo, `104-P4b` mediria la ceguera del lector y no la licencia del dato
   -- que es exactamente `101`: el defecto estaba en el LECTOR.
"""
import subprocess, json, re, os, sys, hashlib, importlib.util, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
spec = importlib.util.spec_from_file_location("lc", "compose/pasada103_lector_concesion.py")
lc = importlib.util.module_from_spec(spec); spec.loader.exec_module(lc)

# --- ampliacion declarada del lector, para el estrato de DATOS ---
EXTRA = [
 ("CC-BY-SA",  r'Attribution-ShareAlike|CC BY-SA'),
 ("CC-BY-NC",  r'Attribution-NonCommercial|CC BY-NC'),
 ("CC-BY-4.0", r'Attribution 4\.0 International|creativecommons\.org/licenses/by/4\.0'),
 ("ODbL",      r'Open Database License|ODbL'),
 ("ODC-By",    r'Open Data Commons Attribution'),
 ("CDLA",      r'Community Data License Agreement'),
]
lc.FAMILIAS = EXTRA + lc.FAMILIAS      # las de datos PRIMERO: CC-BY-SA es subcadena de CC-BY
CONT = ["agents/top.md","agents/trending.md","repos/foundations.md","repos/trending.md",
        "verticals/solutions.md","intel/market.md","intel/trends.md","compose/patterns.md"]
corpus = "".join(open(f, encoding="utf-8").read() for f in CONT)

def busca(q, per_page=30):
    r = subprocess.run(["gh","api","-X","GET","search/repositories","-f",f"q={q}",
        "-f",f"per_page={per_page}","-f","page=1","-f","sort=stars","-f","order=desc"],
        capture_output=True, text=True)
    if r.returncode != 0: return None, f"api_error:{r.stderr.strip()[:90]}"
    try: d = json.loads(r.stdout)
    except Exception: return None, "json_ilegible"
    if not isinstance(d, dict) or "items" not in d: return None, "sin_items"
    return (d.get("items") or []), d.get("total_count")

# ================= `104-P4` LA CONSULTA DE DATASET =================
DATASET = ["travel dataset", "tourism dataset", "hotel reviews dataset",
           "flight delay dataset", "旅游 语料", "travel corpus labeled"]
DATOS = ["dataset","datasets","corpus","语料","corpora","annotated","labeled","labelled",
         "benchmark","reviews","etiquetad","anotad"]
vistos, por_aguja = {}, {}
print("=== `104-P4a` LA CONSULTA DE DATASET (nunca corrida antes en esta KB)")
for q in DATASET:
    items, tc = busca(q)
    if items is None: por_aguja[q] = {"ERROR": tc}; print(f"  🔴 `{q}`: {tc}"); continue
    n_dom = n_nuevo = 0
    for i in items:
        slug = i["full_name"]; desc = (i.get("description") or "")
        txt = f"{slug} {desc} {' '.join(i.get('topics') or [])}".lower()
        es_dato = any(w in txt for w in DATOS)
        ok, mot = pertenece(slug, desc)
        if ok: n_dom += 1
        if ok and es_dato and slug not in corpus and slug not in vistos:
            vistos[slug] = {"slug": slug, "stars": i.get("stargazers_count"),
                            "lic_api": (i.get("license") or {}).get("spdx_id"),
                            "desc": desc[:170], "pushed": (i.get("pushed_at") or "")[:10],
                            "aguja": q, "topics": (i.get("topics") or [])[:6]}
            n_nuevo += 1
    por_aguja[q] = {"total_count": tc, "pagina": len(items), "dominio": n_dom, "nuevos_dato": n_nuevo}
    print(f"  `{q}` total_count={tc} pagina={len(items)} dominio={n_dom} NUEVOS de dato={n_nuevo}")

print(f"\n  bar sellado: >= 5 repositorios de datos nuevos · MEDIDO: {len(vistos)}")
P4a = "ACIERTO" if len(vistos) >= 5 else "REFUTADA"
print(f"  => `104-P4a` {P4a}")
for s, i in sorted(vistos.items(), key=lambda x: -(x[1]["stars"] or 0)):
    print(f"    🆕 {s} [{i['stars']}★ api={i['lic_api']}] ({i['aguja']})")
    print(f"        :: {i['desc'][:100]}")

# ---- `104-P4b`: la concesion LEIDA DEL FICHERO --------------------------------
PERMISIVA_DE_CODIGO = {"MIT","Apache-2.0","BSD-3-Clause","BSD-2-Clause","MIT (zh)","Apache-2.0 (zh)"}
print(f"\n=== `104-P4b` -- la concesion LEIDA DEL FICHERO (18 grafias x 2 ramas, +6 familias de datos)")
concesiones, n_perm = {}, 0
for s in vistos:
    r = lc.lee(s)
    concesiones[s] = r
    # 🔴 `104-D3`, MIO: el lector heredado NO devuelve None cuando no hay concesion --
    # devuelve un dict de OTRA FORMA (sin `bytes`, con `nota`). Asumir un centinela
    # `None` donde el productor devuelve una forma distinta es la familia de `89-D8`:
    # LA FORMA SE COMPRUEBA, no se supone. Lo cazo un KeyError, no un chequeo mio.
    if r is None or "bytes" not in r:
        nota = (r or {}).get("nota", "lector devolvio None")
        print(f"    {s}: 🔴 SIN CONCESION LEGIBLE en 18 grafias x 2 ramas -- {nota}")
    else:
        es_p = r["concesion"] in PERMISIVA_DE_CODIGO
        n_perm += es_p
        print(f"    {s}: {r['concesion']} [{r['bytes']} B · {r['huella']} · {r['ruta']}] "
              f"{'PERMISIVA-CODIGO' if es_p else '← NO es permisiva de codigo'}")
if not vistos:
    P4b, prop = "IMPUNTUABLE", None; print("    => IMPUNTUABLE: sin denominador")
else:
    prop = n_perm/len(vistos)
    P4b = "ACIERTO" if prop < 0.50 else "REFUTADA"
    print(f"\n  bar sellado: < 0,50 permisivas de CODIGO · MEDIDO: {n_perm} de {len(vistos)} = {prop:.4f}")
    print(f"  => `104-P4b` {P4b}")

# ================= `104-P5c` LAS CUATRO AGUJAS DE ARTEFACTO =================
ARTEFACTO = ["travel agent skill", "MCP server hotel booking",
             "GDS NDC open source client", "travel dataset labeled"]
print(f"\n=== `104-P5c` LAS CUATRO AGUJAS CON EJE DE ARTEFACTO (propuesta de la nominacion 5)")
nuevos_art, art_aguja = {}, {}
for q in ARTEFACTO:
    items, tc = busca(q)
    if items is None: art_aguja[q] = {"ERROR": tc}; print(f"  🔴 `{q}`: {tc}"); continue
    n = 0
    for i in items:
        slug = i["full_name"]; desc = (i.get("description") or "")
        ok, mot = pertenece(slug, desc)
        if ok and slug not in corpus and slug not in nuevos_art:
            nuevos_art[slug] = {"slug": slug, "stars": i.get("stargazers_count"),
                "lic_api": (i.get("license") or {}).get("spdx_id"), "desc": desc[:170],
                "pushed": (i.get("pushed_at") or "")[:10], "aguja": q}
            n += 1
    art_aguja[q] = {"total_count": tc, "pagina": len(items), "nuevos": n}
    print(f"  `{q}` total_count={tc} pagina={len(items)} NUEVOS={n}")
print(f"\n  bar sellado: >= 1 · MEDIDO: {len(nuevos_art)}")
P5c = "ACIERTO" if len(nuevos_art) >= 1 else "REFUTADA"
print(f"  => `104-P5c` {P5c}")
for s, i in sorted(nuevos_art.items(), key=lambda x: -(x[1]["stars"] or 0))[:18]:
    print(f"    🆕 {s} [{i['stars']}★ api={i['lic_api']}] ({i['aguja']})")
    print(f"        :: {i['desc'][:100]}")

json.dump({"104-P4a": {"estado": P4a, "bar": ">= 5", "medido": len(vistos),
                       "por_aguja": por_aguja, "detalle": vistos},
           "104-P4b": {"estado": P4b, "bar": "< 0,50", "permisivas_de_codigo": n_perm,
                       "denominador": len(vistos), "proporcion": prop,
                       "concesiones": concesiones},
           "104-P5c": {"estado": P5c, "bar": ">= 1", "medido": len(nuevos_art),
                       "por_aguja": art_aguja, "detalle": nuevos_art}},
          open("compose/pasada104_dataset_resultado.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada104_dataset_resultado.json")
