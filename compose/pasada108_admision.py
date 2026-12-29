#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`108-P1` -- filtro de ADMISION contra un ORO ETIQUETADO A CIEGAS. CERO RED.
Procedimiento sellado en `compose/predictions_pasada108.md`:
  1. extraer (slug, desc, estrellas) descartando `motivo` y la pertenencia si/no  -> pasada108_oro_ciego.py
  2. etiquetar a mano VIENDO SOLO ese triplete                                     -> ORO de abajo
  3. SOLO ENTONCES unir con el veredicto de `pertenece()` y puntuar                -> este fichero
"""
import json, os, sys, re
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
from pasada106_capas import capa_de, VOCAB_PLANO, _norm

# ---- PASO 2: etiquetas escritas A MANO sobre el listado ciego de 58 ----------------
# NO_ARTEFACTO: fichas de perfil de API auto-generadas en masa por `api-evangelist`.
# El SUJETO es una aerolinea (dominio), pero la FILA es una ficha de catalogo, no un
# artefacto de software de viaje. Es la frontera de esta etiquetacion y se declara.
NO_ARTEFACTO = {"api-evangelist/virgin-atlantic", "api-evangelist/jetblue",
                "api-evangelist/breeze-airways"}
filas = json.load(open("compose/pasada108_oro_ciego.json", encoding="utf-8"))
assert len(filas) == 58
for f in filas: f["oro"] = f["slug"] not in NO_ARTEFACTO

pos = [f for f in filas if f["oro"]]; neg = [f for f in filas if not f["oro"]]
print(f"=== `108-P1a` positivos de oro: {len(pos)} de 58 = {len(pos)/58:.4f}")
print(f"    bar sellado: [0,30 , 0,80] de 58 (18 a 46)")
print(f"    => {'✅ ACIERTO' if 18 <= len(pos) <= 46 else '🔴 REFUTADA'}"
      f"{' por el lado ALTO' if len(pos) > 46 else (' por el lado BAJO' if len(pos) < 18 else '')}")
print(f"    negativos de oro: {len(neg)} -> {sorted(f['slug'] for f in neg)}")

# ---- PASO 3: el veredicto de `pertenece()`, leido AHORA y no antes ------------------
for f in filas:
    ok, motivo = pertenece(f["slug"], f["desc"]); f["pertenece"] = ok; f["motivo"] = motivo
    c, _ = capa_de(f["slug"], f["desc"]); f["capa"] = c

fn_p = [f for f in pos if not f["pertenece"]]
fn_c = [f for f in pos if not f["capa"]]
fp_p = [f for f in neg if f["pertenece"]]
fp_c = [f for f in neg if f["capa"]]
print(f"\n=== `108-P1b` FALSO NEGATIVO de `pertenece()` sobre los {len(pos)} positivos de oro")
print(f"    {len(fn_p)}/{len(pos)} = {len(fn_p)/len(pos):.4f}   bar sellado: >= 0,25  =>"
      f" {'✅ ACIERTO' if len(fn_p)/len(pos) >= 0.25 else '🔴 REFUTADA'}")
print(f"\n=== `108-P1c` FALSO NEGATIVO del filtro de CAPA sobre los mismos")
print(f"    {len(fn_c)}/{len(pos)} = {len(fn_c)/len(pos):.4f}")
print(f"    ESTRICTAMENTE MENOR que `pertenece()` ({len(fn_p)/len(pos):.4f})? =>"
      f" {'✅ ACIERTO' if len(fn_c) < len(fn_p) else '🔴 REFUTADA'}")
print(f"    obligacion 110, la OTRA direccion -- falso POSITIVO sobre los {len(neg)} negativos:")
print(f"      `pertenece()` {len(fp_p)}/{len(neg)}   ·   capa {len(fp_c)}/{len(neg)}")

# ---- `108-P1d`: GATE de la obligacion 134 -- la clase negativa debe ser DIFICIL -----
dificiles = [f for f in neg if re.search(r'(?<![a-z0-9])(' +
             "|".join(re.escape(_norm(w)) for w in VOCAB_PLANO) + r')(?![a-z0-9])',
             _norm(f["slug"].replace("-", " ").replace("/", " ") + " " + f["desc"]))]
print(f"\n=== `108-P1d` GATE obligacion 134: negativos que comparten >= 1 token con VOCAB_PLANO")
if not neg:
    print("    🔴 DENOMINADOR CERO")
else:
    print(f"    {len(dificiles)}/{len(neg)} = {len(dificiles)/len(neg):.4f}   bar: >= 0,50")
print(f"    🔴 DENOMINADOR = {len(neg)}. Con {len(neg)} miembros el gate NO ES PUNTUABLE:"
      f" se declara IMPUNTUABLE, no se cobra.")

print(f"\n=== LOS FALSOS NEGATIVOS de `pertenece()`, los {len(fn_p)}, con su descripcion:")
for f in sorted(fn_p, key=lambda x: -x["estrellas"]):
    print(f"  ❌ {f['slug']} [{f['estrellas']}★]  capa={f['capa']}")
    print(f"     :: {f['desc'][:140]}")

json.dump({"denominador": 58, "positivos_oro": len(pos), "negativos_oro": len(neg),
           "negativos_slugs": sorted(f["slug"] for f in neg),
           "108-P1a": {"valor": len(pos)/58, "bar": [0.30, 0.80],
                       "veredicto": "ACIERTO" if 18 <= len(pos) <= 46 else "REFUTADA"},
           "108-P1b": {"fn_pertenece": len(fn_p), "tasa": len(fn_p)/len(pos), "bar": 0.25,
                       "veredicto": "ACIERTO" if len(fn_p)/len(pos) >= 0.25 else "REFUTADA"},
           "108-P1c": {"fn_capa": len(fn_c), "tasa": len(fn_c)/len(pos),
                       "fp_pertenece": len(fp_p), "fp_capa": len(fp_c),
                       "veredicto": "ACIERTO" if len(fn_c) < len(fn_p) else "REFUTADA"},
           "108-P1d": {"negativos": len(neg), "dificiles": len(dificiles),
                       "veredicto": "IMPUNTUABLE: denominador 3"},
           "falsos_negativos_pertenece": [{"slug": f["slug"], "estrellas": f["estrellas"],
                                           "desc": f["desc"], "capa": f["capa"]} for f in fn_p],
           "filas": filas},
          open("compose/pasada108_admision.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada108_admision.json")
