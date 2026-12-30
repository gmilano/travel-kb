#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 125 (travel) -- CERO RED.
Nominacion 2 de la 124 dice: "arreglar la caja en lector_concesion_v2.py ... en la 124
ha vuelto a costar una fila (license.txt)". Este instrumento comprueba la PREMISA antes
de gastar la pasada en el arreglo: compara la lista de grafias que el script de la 124
DECLARA haber leido de v2 contra la lista que v2 REALMENTE tiene.
"""
import json, re, os

RAIZ = os.path.dirname(os.path.abspath(__file__))

# --- lista REAL de v2, extraida del propio fichero, no transcrita a mano ---
src = open(os.path.join(RAIZ, "lector_concesion_v2.py"), encoding="utf-8").read()
m = re.search(r"NOMBRES = \[(.*?)\]", src, re.S)
V2 = re.findall(r'"([^"]+)"', m.group(1))

# --- lista del script de la 124, extraida del propio fichero ---
sh = open(os.path.join(RAIZ, "pasada124_canal_tree0.sh"), encoding="utf-8").read()
m2 = re.search(r'GRAFIAS="(.*?)"', sh, re.S)
SH = m2.group(1).split()

# --- afirmacion literal del script de la 124 ---
afirma = re.search(r'#\s*(Las \d+ grafias EXACTAS leidas de [^\n]*)', sh).group(1)

falta_en_sh = [n for n in V2 if n not in SH]
sobra_en_sh = [n for n in SH if n not in V2]

# --- las filas que la 124 marco fuera_de_21 ---
filas = []
with open(os.path.join(RAIZ, "pasada124_canal_tree0.tsv"), encoding="utf-8") as f:
    cab = f.readline().rstrip("\n").split("\t")
    for l in f:
        c = l.rstrip("\n").split("\t")
        filas.append(dict(zip(cab, c)))
marcadas = [r for r in filas if r.get("fuera_de_21") == "SI"]
veredicto = [{"slug": r["slug"], "ruta": r["ruta_concesion"],
              "esta_en_v2": r["ruta_concesion"] in V2,
              "esta_en_lista_del_script_124": r["ruta_concesion"] in SH}
             for r in marcadas]

# --- control POSITIVO: una grafia que SI esta en ambas listas no debe marcarse ---
pos = [r for r in filas if r.get("ruta_concesion") in ("LICENSE", "LICENSE.md")]
control_positivo = {"n": len(pos),
                    "todas_marcadas_no": all(r["fuera_de_21"] == "no" for r in pos)}
# --- control NEGATIVO: una grafia inventada no esta en ninguna lista ---
control_negativo = {"__NO_EXISTE__ en V2": "__NO_EXISTE__" in V2,
                    "__NO_EXISTE__ en SH": "__NO_EXISTE__" in SH}

out = {
 "afirmacion_literal_del_script_124": afirma,
 "n_declarado_por_el_script": 21,
 "n_real_en_el_script": len(SH),
 "n_real_en_v2": len(V2),
 "grafias_de_v2_QUE_EL_SCRIPT_NO_TIENE": falta_en_sh,
 "n_falta_en_sh": len(falta_en_sh),
 "grafias_del_script_QUE_V2_NO_TIENE": sobra_en_sh,
 "filas_marcadas_fuera_de_21": veredicto,
 "control_positivo_LICENSE_no_marcada": control_positivo,
 "control_negativo_grafia_inventada": control_negativo,
}
print(json.dumps(out, ensure_ascii=False, indent=1))
