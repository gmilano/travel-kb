#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""123-M1 (travel). CERO RED.

La nominacion 1 de la 122 propone: "marcar toda celda retractada con un prefijo fijo
y medir cuantas de las 8 contradicciones de pasada122_rol.json desaparecen. Bar: >= 5 de 8."

Antes de sellar esa cota hay que contar DE QUE son las 8. Este instrumento:
  (1) comprueba si el puntero `ejemplo` (fichero:linea) RESUELVE -- es decir, si esa
      linea contiene todavia el slug que dice contener;
  (2) clasifica cada una de las 8 por el ROL del token en la linea, leyendo la linea.

Clases:
  A_TABLA_CORRECCION : la linea es una fila de una tabla de correccion. La CELDA del
                       slug trae el valor RETRACTADO y el token "contradictorio" es el
                       valor VERDADERO. La regla de rol esta INVERTIDA aqui.
  B_RETRACCION_PROSA : el token aparece en prosa como valor retractado/erroneo narrado.
  C_OTRO_PROYECTO    : el token pertenece a OTRO nombre citado en la misma linea
                       (upstream, alternativa, otra pasada). No hay retraccion alguna.
  D_NO_RESUELVE      : el puntero no resuelve.
"""
import json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROL = json.load(open(os.path.join(RAIZ, "compose/pasada122_rol.json"), encoding="utf-8"))

# Marcadores de RETRACCION narrada, leidos de las propias lineas (no inventados).
RETRACTA = [r'mi primer lector', r'la fil[oó]', r'ten[ií]a raz[oó]n', r'\bMAL\b',
            r'habr[ií]a hecho rechazar', r'RESTRICTIVA', r'en direcci[oó]n permisiva',
            r'🔴 \*\*`']
# Marcadores de que el token es de OTRO proyecto nombrado en la linea.
OTRO = [r'frente a OTP', r'\(LGPL\)', r'pasa de LGPL', r'de la pasada \d+',
        r'Odoo \(LGPL-3\.0\)', r'original']

def fila_de_tabla(l):
    return l.lstrip().startswith("|")

def campos(l):
    return [c.strip() for c in l.strip().strip('|').split('|')]

sal = {"CERO_RED": True, "instrumento": "123-M1 (clases de las 8 de 122-D5)",
       "denominador": ROL["n_CONTRADICE_su_propia_celda"], "casos": {}}

for slug, v in ROL["CONTRADICE"].items():
    fich, num = v["ejemplo"].rsplit(":", 1)
    num = int(num)
    ruta = os.path.join(RAIZ, fich)
    lineas = open(ruta, encoding="utf-8").read().split("\n")
    linea = lineas[num - 1] if 0 < num <= len(lineas) else ""
    resuelve = slug in linea
    # si no resuelve, buscar donde SI esta, para no confundir ausencia con error
    donde = [i + 1 for i, l in enumerate(lineas) if slug in l]
    atado = v["familias_que_122_M3_le_ato"]
    celda = v["lo_que_dice_SU_CELDA"]

    if not resuelve:
        clase = "D_NO_RESUELVE"
    else:
        # tabla de correccion: >=4 campos y algun campo posterior trae el token atado
        cs = campos(linea) if fila_de_tabla(linea) else []
        post = " | ".join(cs[2:]) if len(cs) > 2 else ""
        tok_en_post = any(re.search(r'\b' + re.escape(t) + r'\b', post) for t in atado)
        tok_en_c2 = len(cs) > 1 and any(re.search(r'\b' + re.escape(c) + r'\b', cs[1]) for c in celda)
        if tok_en_post and tok_en_c2 and any(re.search(p, linea) for p in RETRACTA):
            clase = "A_TABLA_CORRECCION"
        elif any(re.search(p, linea) for p in OTRO):
            clase = "C_OTRO_PROYECTO"
        elif any(re.search(p, linea) for p in RETRACTA):
            clase = "B_RETRACCION_PROSA"
        else:
            clase = "C_OTRO_PROYECTO"

    sal["casos"][slug] = {
        "clase": clase, "puntero": v["ejemplo"], "resuelve": resuelve,
        "lineas_con_el_slug_en_ese_fichero": donde[:6],
        "atado": atado, "celda_segun_122": celda,
        "linea_120": linea[:120],
    }

cuenta = {}
for d in sal["casos"].values():
    cuenta[d["clase"]] = cuenta.get(d["clase"], 0) + 1
sal["reparto"] = cuenta
sal["n_con_retraccion_alguna"] = cuenta.get("A_TABLA_CORRECCION", 0) + cuenta.get("B_RETRACCION_PROSA", 0)
sal["techo_de_la_nominacion_1"] = sal["n_con_retraccion_alguna"]

# CONTROL POSITIVO: un puntero que sabemos bueno debe resolver.
ctrl_ok = "fleetbase/fleetbase" in open(os.path.join(RAIZ, "verticals/solutions.md"),
                                       encoding="utf-8").read().split("\n")[1175]
# CONTROL NEGATIVO: un slug inventado no debe resolver en ninguna linea.
ctrl_no = any("zzz-no-existe-123/zzz" in l for l in
              open(os.path.join(RAIZ, "verticals/solutions.md"), encoding="utf-8"))
sal["control_POSITIVO_puntero_bueno_resuelve"] = ctrl_ok
sal["control_NEGATIVO_slug_inventado_no_resuelve"] = (ctrl_no is False)

print(json.dumps(sal, ensure_ascii=False, indent=1))
