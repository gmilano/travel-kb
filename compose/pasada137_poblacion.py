#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 (`travel`) -- POBLACIONES, contadas ANTES de sellar el sobre.

🔴 Esto NO mide ningun resultado de ninguna cota: cuenta DENOMINADORES.
`obligacion 126`: una pregunta ya contestada no se sella. Por eso aqui se cuenta
lo que ya esta publicado (419 ficheros, 38 MENCIONADA) y NO se cuenta nada de lo
que preguntan `137-P1` y `137-P2`.

Salida: compose/pasada137_poblacion.json
"""
import os, re, json, collections

AQUI = os.path.dirname(os.path.abspath(__file__))

DIRS = sorted(d for d in os.listdir(AQUI)
              if d.endswith("_cuerpos") and os.path.isdir(os.path.join(AQUI, d)))

FICHEROS = []
for d in DIRS:
    for f in sorted(os.listdir(os.path.join(AQUI, d))):
        FICHEROS.append((d, f))

# El convenio de nombre es `owner_repo__rama__fichero`.
def parte(nombre):
    t = nombre.split("__")
    if len(t) >= 3:
        return t[0], t[1], "__".join(t[2:])
    return nombre, None, None

filas = [(d, f) + parte(f) for d, f in FICHEROS]

por_fichero = collections.Counter(x[4] for x in filas if x[4])
por_rama = collections.Counter(x[3] for x in filas if x[3])
slugs = collections.Counter(x[2] for x in filas if x[2])
nombres = collections.Counter(f for _, f in FICHEROS)

# Cuantos slugs tienen cuerpos en mas de un directorio (duplicado de corpus)
dir_por_nombre = collections.defaultdict(set)
for d, f in FICHEROS:
    dir_por_nombre[f].add(d)
multi_dir = {k: sorted(v) for k, v in dir_por_nombre.items() if len(v) > 1}

# Pares main+master del MISMO slug y MISMO fichero
pares = []
visto = {}
for d, f, slug, rama, fich in filas:
    if rama in ("main", "master") and fich:
        visto.setdefault((slug, fich), set()).add(rama)
for k, v in visto.items():
    if v == {"main", "master"}:
        pares.append(k)

out = {
    "directorios_de_cuerpos": DIRS,
    "n_directorios": len(DIRS),
    "n_ficheros": len(FICHEROS),
    "n_nombres_distintos": len(nombres),
    "n_nombres_en_mas_de_un_directorio": len(multi_dir),
    "n_slugs_distintos_por_convenio_de_nombre": len(slugs),
    "pares_main_master": len(pares),
    "por_tipo_de_fichero": dict(por_fichero.most_common()),
    "por_rama": dict(por_rama.most_common(12)),
    "ADVERTENCIA_slug": ("el convenio `owner_repo__rama__fichero` usa `_` como separador "
                         "de owner/repo y `_` tambien aparece DENTRO de nombres reales; "
                         "el slug derivado del nombre de fichero es una APROXIMACION y "
                         "no se usa como clave de ninguna cota sin verificar"),
    "NO_MEDIDO_AQUI": ["via_familia de los cuerpos (lo pregunta 137-P1)",
                       "marcas de alcance (lo pregunta 137-P2)",
                       "cualquier cifra de concesion o licencia"],
}
with open(os.path.join(AQUI, "pasada137_poblacion.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

for k, v in out.items():
    if isinstance(v, (int, str)) or k in ("directorios_de_cuerpos",):
        print(f"{k}: {v}")
print("por_tipo_de_fichero:", json.dumps(out["por_tipo_de_fichero"], ensure_ascii=False))
print("por_rama:", json.dumps(out["por_rama"], ensure_ascii=False))
