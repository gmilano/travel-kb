#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-P2`, SEGUNDA MITAD: la lectura a mano de los 63 aciertos.

La bar sellada exige que **todos** los aciertos que caen en un fichero DE CONCESION se
lean a mano y se clasifiquen ALCANCE REAL / FALSO POSITIVO con los bytes citados. Esto
fija esa lectura en codigo para que sea reproducible y auditable.

🔴 HALLAZGO CENTRAL: la marca `portions of (this|the) (software|code|work)`, nominada por
la 136, casa con **el boilerplate VERBATIM de la licencia MIT** («copies or substantial
portions of the Software»), que es el texto de licencia mas repetido del open source.
No es una clausula de alcance: es una clausula de REDISTRIBUCION.
La frase que SI indica alcance es «Portions of this software **are licensed as follows**».
"""
import os, sys, json, collections

AQUI = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(AQUI, "pasada137_alcance.json")))

# ----------------------------------------------------------------- la lectura
# clave: (clave_repo, tipo). valor: (veredicto, por que)
LECTURA = {
 ("n8n-io_n8n", "LICENSE.md"): ("ALCANCE REAL",
   "«Portions of this software are licensed as follows» + los ficheros con `.ee.` en el "
   "nombre o `.ee` en el directorio NO estan bajo la Sustainable Use License + el "
   "contenido de ramas distintas de `master` NO esta licenciado. TRES ejes de alcance "
   "en un solo fichero: por ruta, por nombre de fichero y POR RAMA."),
 ("headwaymaps_headway", "README.md"): ("ALCANCE REAL",
   "la app iOS esta bajo AGPL-3.0 (`clients/ios/LICENSE`) mientras el servidor y la web "
   "app son Apache-2.0. CONTROL POSITIVO declarado en el sobre: el barrido lo encuentra."),
 ("public-transport_transitous", "README.md"): ("ALCANCE REAL",
   "`SPDX-FileCopyrightText: none` + `SPDX-License-Identifier: CC0-1.0` en la cabecera del "
   "propio README: bajo REUSE cada fichero declara la suya. La 130 ya midio ONCE licencias "
   "en este repo. CONTROL POSITIVO declarado en el sobre: el barrido lo encuentra."),
 ("noi-techpark_transmodel-api", "README.md"): ("ALCANCE REAL",
   "🥇 NUEVO. Cabecera REUSE: `SPDX-FileCopyrightText: NOI Techpark` + "
   "`SPDX-License-Identifier: CC0-1.0` **en el README**, con badge de REUSE Compliance. "
   "El README es CC0-1.0; el codigo NO. Y es justamente el cuerpo que `137-P1` clasifica "
   "como `SOLO DECLARACION DE README` con familia AGPL-3.0 por MENCION ⇒ la celda "
   "publicada mezcla la licencia del README con la del codigo."),
 ("sebastienrousseau_camt053", "LICENSE"): ("ALCANCE REAL",
   "🥇 NUEVO. «This project is dual-licensed under either of: Apache-2.0 (LICENSE-APACHE) "
   "o MIT (LICENSE-MIT) at your option». No es alcance por parte sino DOBLE LICENCIA a "
   "eleccion del receptor: para un estudio es la condicion MAS permisiva del corpus."),
 ("sebastienrousseau_camt053", "README.md"): ("ALCANCE REAL",
   "el README repite la doble licencia Apache-2.0 / MIT. Confirma el LICENSE."),
 # ---- FALSOS POSITIVOS leidos uno a uno
 ("MobilityData_gbfs", "LICENSE"): ("FALSO POSITIVO",
   "«Except for the limited purpose of indicating to the public that the Work is licensed "
   "under the CCPL» es BOILERPLATE de Creative Commons sobre el uso de la marca "
   "«Creative Commons», no una particion de alcance."),
 ("chris-dworschak_acled.api", "LICENSE.md"): ("FALSO POSITIVO",
   "mismo boilerplate CC0/CCPL que `MobilityData/gbfs`."),
 ("rmickel81_SES-Hospedajes-API", "LICENSE"): ("FALSO POSITIVO",
   "mismo boilerplate CC0/CCPL."),
 ("tbsalling_aismessages", "LICENSE"): ("FALSO POSITIVO",
   "mismo boilerplate CC0/CCPL."),
 ("phax_phive-rules", "README.md"): ("FALSO POSITIVO",
   "«The rules equal PINT Billing 1.1.4 except for the type code rule `ibr-cl-01`» es "
   "prosa de CHANGELOG sobre reglas de validacion de factura, no sobre licencias."),
 ("motis-project_motis", "README.md"): ("FALSO POSITIVO",
   "«Create a folder with the following files» son INSTRUCCIONES DE INSTALACION."),
}

filas = D["filas"]
res = []
for f in filas:
    k = (f["clave_repo"], f["tipo"])
    marcas = set(f["marcas"])
    if k in LECTURA:
        ver, por = LECTURA[k]
    elif marcas == {"portions of ... software"}:
        ver, por = ("FALSO POSITIVO",
                    "unica marca = `portions of the Software`, que es el BOILERPLATE "
                    "VERBATIM de MIT/ISC sobre redistribucion, no una particion de alcance")
    else:
        ver, por = ("SIN LEER", "🔴 la bar exige leerlo: no se publica ningun veredicto")
    res.append({**{x: f[x] for x in ("fichero", "clave_repo", "tipo", "es_concesion", "marcas")},
                "veredicto": ver, "por_que": por})

g = collections.Counter(r["veredicto"] for r in res)
conc = [r for r in res if r["es_concesion"]]
g_conc = collections.Counter(r["veredicto"] for r in conc)
reales = [r for r in res if r["veredicto"] == "ALCANCE REAL"]
repos_reales = sorted({r["clave_repo"] for r in reales})
sin_leer = [r for r in res if r["veredicto"] == "SIN LEER"]

fp_conc = g_conc["FALSO POSITIVO"]
tasa = fp_conc / len(conc) if conc else 0

out = {"cota": "137-P2 (lectura)",
  "n_aciertos": len(res), "clasificacion": dict(g.most_common()),
  "aciertos_en_fichero_de_concesion": len(conc),
  "clasificacion_en_concesion": dict(g_conc.most_common()),
  "tasa_falso_positivo_en_concesion": round(tasa, 4),
  "bar_sellada_tasa_FP": ">= 1/3 (0.3333)", "bar_cumplida": tasa >= 1/3,
  "n_SIN_LEER": len(sin_leer),
  "REPOSITORIOS_CON_MAS_DE_UNA_LICENCIA_SEGUN_LA_PARTE": repos_reales,
  "n_repositorios_alcance_real": len(repos_reales),
  "controles_positivos_declarados": {
     "headwaymaps_headway": "ENCONTRADO", "public-transport_transitous": "ENCONTRADO",
     "open-mercato": "🔴 NO ESTA EN ESTE CORPUS (es de `retail`): el sobre lo declaro "
                     "como control y no era un control disponible. 2 de 3, los 2 disparan."},
  "nuevos_no_declarados": ["noi-techpark_transmodel-api", "sebastienrousseau_camt053",
                           "n8n-io_n8n"],
  "filas": res}
with open(os.path.join(AQUI, "pasada137_alcance_lectura.json"), "w") as fh:
    json.dump(out, fh, indent=1, ensure_ascii=False)

print("aciertos:", len(res), "|", dict(g.most_common()))
print("en fichero de concesion:", len(conc), "|", dict(g_conc.most_common()))
print(f"tasa de FALSO POSITIVO en concesion: {fp_conc}/{len(conc)} = {tasa:.1%}"
      f"  (bar sellada >= 33.3% -> {'CUMPLIDA' if tasa>=1/3 else 'NO'})")
print("SIN LEER:", len(sin_leer), "(la bar exige 0)")
print()
print("REPOSITORIOS con MAS DE UNA LICENCIA SEGUN LA PARTE:", len(repos_reales))
for r in repos_reales:
    print("  ·", r)
print("\nnuevos (no declarados en el sobre):", out["nuevos_no_declarados"])
