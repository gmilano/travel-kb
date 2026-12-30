#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`130-P3` -- LAS CELDAS DE `7.047 B` MIDEN UN CUERPO RECORTADO? CERO RED.

Dos preguntas separadas a proposito (`Patrón 244`: la unidad decide el numero):
  1. Cuantas CELDAS publican `7.047`, frente a cuantas OCURRENCIAS de la cadena.
  2. El cuerpo de 7.047 B es el canonico de 7.048 B menos el salto final?
     Se prueba con `sha256`, contra las dos huellas que esta KB YA publica.
"""
import hashlib, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(HERE)
FICHEROS = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
            "repos/trending.md", "verticals/solutions.md",
            "intel/market.md", "intel/trends.md", "compose/patterns.md"]

# Las dos huellas que esta KB publica para «el mismo texto» (`128-D6`, `129-P2`).
HUELLA_7048 = "a2010f343487"
HUELLA_7047 = "6d489af62926"


def sha12(b):
    return hashlib.sha256(b).hexdigest()[:12]


if __name__ == "__main__":
    canon = open(os.path.join(HERE, "pasada130_spdx", "CC0-1.0.txt"),
                 encoding="utf-8").read().encode()
    recortado = canon.rstrip(b"\n")
    prueba = {
     "canonico_bytes": len(canon), "canonico_sha12": sha12(canon),
     "recortado_bytes": len(recortado), "recortado_sha12": sha12(recortado),
     "reproduce_huella_7048": sha12(canon) == HUELLA_7048,
     "reproduce_huella_7047": sha12(recortado) == HUELLA_7047,
     "el_discriminante_es_un_salto_final": len(canon) - len(recortado) == 1,
    }

    # --- 1. ocurrencias vs celdas ---
    oc_total, celdas_total, por_fichero = 0, 0, {}
    celdas = []
    for rel in FICHEROS:
        p = os.path.join(RAIZ, rel)
        txt = open(p, encoding="utf-8").read()
        oc = len(re.findall(r'7\.047', txt))
        c = 0
        for n, linea in enumerate(txt.splitlines(), 1):
            if "7.047" not in linea:
                continue
            if linea.lstrip().startswith("|"):
                for cel in linea.split("|"):
                    if "7.047" in cel:
                        c += 1
                        celdas.append({"fichero": rel, "linea": n,
                                       "celda": cel.strip()[:110]})
            else:
                celdas.append({"fichero": rel, "linea": n, "celda": "NO_ES_TABLA: "
                               + linea.strip()[:110], "en_tabla": False})
        oc_total += oc; celdas_total += c
        por_fichero[rel] = {"ocurrencias": oc, "celdas_de_tabla": c}

    en_tabla = [c for c in celdas if not c.get("celda", "").startswith("NO_ES_TABLA")]
    out = {
     "prueba_sha256": prueba,
     "OCURRENCIAS_de_7.047": oc_total,
     "CELDAS_DE_TABLA_con_7.047": celdas_total,
     "menciones_fuera_de_tabla": len(celdas) - len(en_tabla),
     "la_nominacion_decia": 19,
     "coincide_con_19": {"por_ocurrencia": oc_total == 19,
                         "por_celda": celdas_total == 19},
     "por_fichero": por_fichero,
     "BAR_130_P3": ">= 80 % de las celdas corresponden al canonico menos el salto",
     "detalle": celdas,
    }
    print(json.dumps(out, ensure_ascii=False, indent=1))
