#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 (`travel`) -- `137-P1`: cuando la familia viene por MENCION, hay ademas
una concesion propia en este corpus?  Nominacion 1 de la 136. CERO RED.

Bar sellada: los `MENCIONADA` nombrados TODOS, cada uno clasificado, y prediccion
numerica **[8, 18]** para los que NO tienen concesion propia.

🔴 `137-D1`, cazado por este mismo script en su primera corrida: el corpus guarda DOS
convenios de nombre y la primera version solo entendia uno.
   - convenio A (126/127): `owner_repo_FICHERO`      -- SIN rama, un solo `_`
   - convenio B (128+):    `owner_repo__rama__FICHERO`
   Con solo el convenio B, **9 cuerpos** quedaban con clave = nombre entero y por tanto
   **no podian emparejar nunca** con un hermano. Es la familia de `89-D4` de `retail`
   (dos convenios de nombre competiendo dentro del mismo corpus).

🔴 `137-D2`, cazado por la misma corrida: la bar heredada de la nominacion 1 dice
«marcar la celda como DECLARACION DE README». **Medido: de los 38 `MENCIONADA` solo 28
son `README.md`.** Llamar «declaracion de README» a un fichero `LICENSE` es FALSO. Por
eso la clasificacion de abajo tiene TRES clases y no dos.
"""
import os, sys, json, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lector_concesion_v8 as V8

assert V8.autotest(verboso=False), "autotest v8 NO pasa: no se mide nada"

DIRS = sorted(d for d in os.listdir(AQUI)
              if d.endswith("_cuerpos") and os.path.isdir(os.path.join(AQUI, d)))

# Tipos de fichero conocidos. Orden: los mas largos primero, para que `LICENSE.md` no
# se parta como `LICENSE`.
TIPOS = sorted({"README.md", "LICENSE", "LICENSE.md", "LICENSE.txt", "LICENSE.TXT",
                "license.txt", "LICENCE", "LICENSE-MIT", "LICENSE.LESSER",
                "LICENSE.template", "NOTICE", "NOTICE.md", "COPYING", "COPYRIGHT",
                "THIRD_PARTY_LICENSES"}, key=len, reverse=True)

# Lo que NO es una concesion: avisos, atribuciones de terceros y plantillas vacias.
NO_CONCESION = {"README.md", "NOTICE", "NOTICE.md", "COPYRIGHT",
                "THIRD_PARTY_LICENSES", "LICENSE.template"}

def parte(nombre):
    """(clave_repo, rama, tipo, convenio). Entiende los DOS convenios."""
    if "__" in nombre:
        t = nombre.split("__")
        if len(t) >= 3:
            return t[0], t[1], "__".join(t[2:]), "B"
    for tipo in TIPOS:                      # convenio A: sufijo de tipo conocido
        if nombre.endswith("_" + tipo):
            return nombre[: -(len(tipo) + 1)], None, tipo, "A"
    if nombre.startswith("text_"):          # los canonicos SPDX de la 130
        return None, None, nombre, "CANON"
    return nombre, None, None, "DESCONOCIDO"

cuerpos = []
for d in DIRS:
    for f in sorted(os.listdir(os.path.join(AQUI, d))):
        p = os.path.join(AQUI, d, f)
        if not os.path.isfile(p):
            continue
        txt = open(p, encoding="utf-8", errors="replace").read()
        clave, rama, tipo, conv = parte(f)
        cuerpos.append({"dir": d, "fichero": f, "clave_repo": clave, "rama": rama,
                        "tipo": tipo, "convenio": conv,
                        "es_concesion_por_tipo": (tipo not in NO_CONCESION) if tipo else None,
                        **V8.analiza(txt)})

convenios = collections.Counter(c["convenio"] for c in cuerpos)
sin_tipo = [c["fichero"] for c in cuerpos if c["tipo"] is None]

vistos, unicos = set(), []
for c in cuerpos:
    if c["fichero"] not in vistos:
        vistos.add(c["fichero"]); unicos.append(c)

reparto = collections.Counter(c["via_familia"] for c in cuerpos)
reparto_unicos = collections.Counter(c["via_familia"] for c in unicos)

# Indice de concesion propia: OTRO cuerpo del MISMO repo, de tipo concesion, que nombre
# familia por TITULO o CABECERA (auto-designacion dura).
propia = collections.defaultdict(list)
for c in cuerpos:
    if c["clave_repo"] and c["es_concesion_por_tipo"] and c["via_familia"] in ("TITULO", "CABECERA"):
        propia[c["clave_repo"]].append({"fichero": c["fichero"],
                                        "familia": c["familia_NOMBRADA"],
                                        "via": c["via_familia"]})

filas = []
for c in sorted((x for x in unicos if x["via_familia"] == "MENCIONADA"),
                key=lambda x: (x["clave_repo"] or "", x["fichero"])):
    k = c["clave_repo"]
    hermanos = [h for h in propia.get(k, []) if h["fichero"] != c["fichero"]]
    if hermanos:
        ver = "CON CONCESION PROPIA"
    elif c["es_concesion_por_tipo"]:
        # el cuerpo ES el fichero de concesion: la mencion vive DENTRO del grant
        ver = "ES FICHERO DE CONCESION, familia solo en el cuerpo"
    else:
        ver = "SOLO DECLARACION DE README"
    filas.append({"fichero": c["fichero"], "clave_repo": k, "tipo": c["tipo"],
                  "convenio": c["convenio"], "familia_por_mencion": c["familia_NOMBRADA"],
                  "CONCEDE": c["CONCEDE"], "SPDX": c["SPDX"], "bytes": c["bytes"],
                  "veredicto": ver, "concesion_propia": hermanos, "titulo": c["titulo"]})

g = collections.Counter(f["veredicto"] for f in filas)
# La bar sellada pregunta por «sin concesion propia» = las dos clases que no la tienen
sin_propia = [f for f in filas if f["veredicto"] != "CON CONCESION PROPIA"]

out = {
  "cota": "137-P1",
  "n_cuerpos": len(cuerpos), "n_nombres_distintos": len(unicos),
  "convenios_de_nombre": dict(convenios), "ficheros_sin_tipo_resoluble": sin_tipo,
  "reparto_via_familia_FICHEROS": dict(reparto.most_common()),
  "reparto_via_familia_NOMBRES_DISTINTOS": dict(reparto_unicos.most_common()),
  "RE_DERIVACION_136": {"la_136_publico": "38 de 405 por MENCION",
      "hoy_nombres_distintos": reparto_unicos.get("MENCIONADA", 0),
      "hoy_ficheros": reparto.get("MENCIONADA", 0),
      "casa": reparto_unicos.get("MENCIONADA", 0) == 38},
  "MENCIONADA_por_tipo": dict(collections.Counter(f["tipo"] for f in filas).most_common()),
  "clasificacion": dict(g.most_common()),
  "n_sin_concesion_propia": len(sin_propia),
  "prediccion_sellada_[8,18]": 8 <= len(sin_propia) <= 18,
  "filas": filas,
}
with open(os.path.join(AQUI, "pasada137_mencion.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

print("cuerpos:", len(cuerpos), "| nombres distintos:", len(unicos))
print("convenios de nombre:", dict(convenios))
print("sin tipo resoluble:", sin_tipo)
print("via_familia (nombres distintos):", json.dumps(out["reparto_via_familia_NOMBRES_DISTINTOS"], ensure_ascii=False))
print("RE-DERIVACION 38:", json.dumps(out["RE_DERIVACION_136"], ensure_ascii=False))
print("MENCIONADA por tipo:", json.dumps(out["MENCIONADA_por_tipo"], ensure_ascii=False))
print()
for k, v in g.most_common():
    print(f"  {v:>3}  {k}")
print(f"\nSIN concesion propia = {len(sin_propia)} | prediccion sellada [8,18] -> DENTRO: {out['prediccion_sellada_[8,18]']}")
print("\n--- LOS QUE NO TIENEN CONCESION PROPIA, uno a uno ---")
for f in sin_propia:
    print(f"  {str(f['clave_repo']):<44} {str(f['tipo']):<22} fam={str(f['familia_por_mencion']):<24} CONCEDE={f['CONCEDE']}  [{f['veredicto']}]")
