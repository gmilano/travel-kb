#!/usr/bin/env python3 -I
# -*- coding: utf-8 -*-
"""
pasada126_transcripciones.py  --  CERO RED.

Nominacion 1 de la pasada 125, literal:
  "BARRER `Patron 240` SOBRE EL RESTO DE INSTRUMENTOS. (...) cuantos de los
   compose/pasada*.{py,sh} declaran en un comentario haber <<leido>> una lista o
   regla de otro fichero, y en cuantos de esos la cardinalidad NO coincide con la
   del fichero citado? Sellese el bar tras contar cuantos comentarios de ese tipo hay."

ESTE SCRIPT NO TRANSCRIBE NINGUNA LISTA A MANO. Esa es justamente la falta que
`Patron 240` describe. Todo lo que compara lo extrae de los ficheros en tiempo de
ejecucion. La unica cosa escrita a mano aqui son los VERBOS de reclamo y las
EXTENSIONES, que son el objeto de busqueda, no el dato comparado.

Salida: compose/pasada126_transcripciones.json
"""
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(RAIZ)

# Verbos de reclamo. Tolerantes a la falta de acento (los scripts de esta KB
# estan escritos sin tildes en los comentarios).
VERBOS = r"(le[ií]d|extra[ií]d|seg[uú]n|copiad|sacad|tomad|exact)"
RE_VERBO = re.compile(VERBOS, re.IGNORECASE)
RE_FICHERO = re.compile(r"[\w./-]+\.(?:py|sh|json|tsv|md)", re.IGNORECASE)
RE_NUM = re.compile(r"\b(\d{1,4})\b")


def instrumentos():
    """Todos los .py y .sh de compose/, incluidos los lector_*. Sin transcribir."""
    out = []
    for dirpath, _dirnames, filenames in os.walk(RAIZ):
        for fn in sorted(filenames):
            if fn.endswith((".py", ".sh")):
                out.append(os.path.relpath(os.path.join(dirpath, fn), REPO))
    return sorted(out)


def bloques_comentario(ruta_abs):
    """
    Devuelve [(linea_inicial, [lineas...])] de cada bloque CONTIGUO de comentario.
    Cuenta como comentario: una linea que empieza por '#' tras strip, y cualquier
    linea dentro de un docstring de triple comilla. pasada103_serie_ruido.py:7
    esta en un docstring y SIN esto no se veria.
    """
    try:
        texto = open(ruta_abs, "r", encoding="utf-8", errors="replace").read()
    except OSError:
        return []
    lineas = texto.split("\n")
    dentro = False
    marca = None
    flags = []
    for ln in lineas:
        es_com = False
        s = ln.strip()
        if dentro:
            es_com = True
            if marca and marca in ln:
                dentro = False
                marca = None
        else:
            for m in ('"""', "'''"):
                if m in ln:
                    # abre docstring si la marca no se cierra en la misma linea
                    if ln.count(m) == 1:
                        dentro = True
                        marca = m
                    es_com = True
                    break
            if not es_com and s.startswith("#"):
                es_com = True
        flags.append(es_com)

    bloques = []
    i = 0
    while i < len(lineas):
        if flags[i]:
            j = i
            while j < len(lineas) and flags[j]:
                j += 1
            bloques.append((i + 1, lineas[i:j]))
            i = j
        else:
            i += 1
    return bloques


def cardinalidad(ruta_rel):
    """
    Cardinalidad de la lista/regla del fichero CITADO, calculada, no transcrita.
    Devuelve (n, metodo) o (None, motivo).
    """
    abs_ = os.path.join(REPO, ruta_rel)
    if not os.path.exists(abs_):
        return None, "NO_EXISTE_EN_EL_REPO"
    try:
        texto = open(abs_, "r", encoding="utf-8", errors="replace").read()
    except OSError as e:
        return None, "ILEGIBLE:%s" % e
    ext = ruta_rel.rsplit(".", 1)[-1].lower()

    if ext == "json":
        try:
            dato = json.loads(texto)
        except ValueError:
            return None, "JSON_INVALIDO"
        if isinstance(dato, list):
            return len(dato), "len(lista json)"
        if isinstance(dato, dict):
            return len(dato), "len(claves json)"
        return None, "JSON_ESCALAR"

    if ext == "tsv":
        filas = [l for l in texto.split("\n") if l.strip()]
        return len(filas), "filas no vacias (cabecera incluida)"

    if ext == "md":
        filas = [l for l in texto.split("\n")
                 if l.strip().startswith("|") and not re.match(r"^\s*\|[\s|:-]+\|\s*$", l)]
        return len(filas), "filas de tabla markdown"

    # .py / .sh : la lista literal mas grande del fichero.
    mejor = None
    mejor_n = -1
    for m in re.finditer(r"[\[\(]([^][()]{0,4000})[\]\)]", texto, re.DOTALL):
        cuerpo = m.group(1)
        elems = re.findall(r"""["']([^"']+)["']""", cuerpo)
        if len(elems) > mejor_n:
            mejor_n = len(elems)
            mejor = elems
    if mejor_n <= 0:
        return None, "SIN_LISTA_LITERAL"
    return mejor_n, "mayor lista literal de cadenas (%d elems)" % mejor_n


def main():
    censo = []
    for rel in instrumentos():
        abs_ = os.path.join(REPO, rel)
        for linea0, lineas in bloques_comentario(abs_):
            bloque = "\n".join(lineas)
            if not RE_VERBO.search(bloque):
                continue
            citados = []
            for m in RE_FICHERO.finditer(bloque):
                cand = m.group(0).lstrip("`").strip("`,.;:")
                if cand.lower() == os.path.basename(rel).lower():
                    continue  # se cita a si mismo
                citados.append(cand)
            # dedup conservando orden
            vistos = set()
            citados = [c for c in citados if not (c in vistos or vistos.add(c))]
            nums = [int(n) for n in RE_NUM.findall(bloque)
                    if not (1900 <= int(n) <= 2100)]
            censo.append({
                "instrumento": rel,
                "linea": linea0,
                "verbos": sorted(set(v.lower() for v in RE_VERBO.findall(bloque))),
                "ficheros_citados": citados,
                "numeros_en_el_bloque": nums,
                "extracto": bloque.strip()[:300],
            })

    con_fichero = [c for c in censo if c["ficheros_citados"]]
    con_fichero_y_numero = [c for c in con_fichero if c["numeros_en_el_bloque"]]

    # Resolucion de cada fichero citado -> cardinalidad calculada
    for c in con_fichero:
        c["resolucion"] = []
        for f in c["ficheros_citados"]:
            cand = f
            if not os.path.exists(os.path.join(REPO, cand)):
                alt = os.path.join("compose", os.path.basename(cand))
                if os.path.exists(os.path.join(REPO, alt)):
                    cand = alt
            n, metodo = cardinalidad(cand)
            c["resolucion"].append({
                "citado": f, "resuelto": cand, "cardinalidad": n, "metodo": metodo,
            })

    salida = {
        "pasada": 126,
        "red": "CERO",
        "instrumentos_barridos": len(instrumentos()),
        "POBLACION_bloques_con_verbo_de_reclamo": len(censo),
        "POBLACION_con_fichero_citado": len(con_fichero),
        "POBLACION_con_fichero_Y_numero": len(con_fichero_y_numero),
        "instrumentos_distintos_con_fichero": sorted(
            set(c["instrumento"] for c in con_fichero)),
        "censo_con_fichero": con_fichero,
    }
    ruta = os.path.join(RAIZ, "pasada126_transcripciones.json")
    with open(ruta, "w", encoding="utf-8") as fh:
        json.dump(salida, fh, ensure_ascii=False, indent=1)

    print("instrumentos barridos .............. %d" % salida["instrumentos_barridos"])
    print("bloques con VERBO de reclamo ....... %d" % salida["POBLACION_bloques_con_verbo_de_reclamo"])
    print("  de esos, con FICHERO citado ...... %d" % salida["POBLACION_con_fichero_citado"])
    print("  de esos, con FICHERO Y NUMERO .... %d" % salida["POBLACION_con_fichero_Y_numero"])
    print("instrumentos distintos implicados .. %d" % len(salida["instrumentos_distintos_con_fichero"]))
    for i in salida["instrumentos_distintos_con_fichero"]:
        print("   - %s" % i)
    return 0


if __name__ == "__main__":
    sys.exit(main())
