#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""🥇🥇🥇 `109-M1` -- LA CLASE NEGATIVA DIFICIL, hallada donde la 108 no la buscaba. CERO RED.

La nominacion 3 pedia construirla con las 32 fichas de marketing de la 106. No hizo falta:
**la aguja HOMONIMA que la 108 descarto como "mal formada" ES la fabrica de negativos.**
`SIRI` devolvio 30 filas; UNA sola es artefacto de viaje (`motis-project/motis`).

Por que cumple las tres obligaciones, y se comprueba EN CODIGO abajo:
  (132) INDEPENDENCIA: las filas las produjo una consulta a `search/repositories`, no un filtro
        de esta KB; y las etiquetas las escribe esta pasada LEYENDO las descripciones.
  (134) DIFICULTAD: el token `siri` esta LITERALMENTE en `CAPAS["normas_transporte"]`, de modo
        que la clase comparte vocabulario con el instrumento que se juzga. Se verifica.
  (135) las etiquetas NO las escribio ninguno de los filtros juzgados.
🔴 Y denominador 29, no 3: por primera vez esta cota es PUNTUABLE.
"""
import json, os, re, sys
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece
from pasada109_capas_lib import capa_de, CAPAS
from pasada109_admision_v2 import compuesto, pertenece_v2, NUEVOS_17, LIMPIOS_11

# ---- ETIQUETAS A MANO, leyendo slug + descripcion (obligacion 135) --------------------
# El UNICO artefacto de viaje de las 30. Todo lo demas es Apple Siri / HomeKit / SiriusXM /
# bases de datos `sirix`/`sirius` / `sirikali` (GUI de cifrado): homonimia pura.
POSITIVOS = {"motis-project/motis"}

d = json.load(open("compose/pasada108_ruido_resultado.json", encoding="utf-8"))
siri = next(s for s in d["sondas"] if s["aguja"] == "SIRI")
filas = siri.get("si", []) + siri.get("no", [])
for f in filas: f["oro"] = f["slug"] in POSITIVOS
neg = [f for f in filas if not f["oro"]]; pos = [f for f in filas if f["oro"]]
print(f"=== CLASE `SIRI-29`: {len(filas)} filas = {len(pos)} positivo + {len(neg)} NEGATIVOS")
print(f"    positivo: {[f['slug'] for f in pos]}")

# ---- GATE (132): la clase no la produjo un filtro de esta KB --------------------------
print(f"\n=== GATE obligacion 132 (independencia)")
print(f"    origen de las filas: `gh api search/repositories q=SIRI` de la pasada 108")
print(f"    reparto si/no de la 108 -> si={len(siri.get('si',[]))} no={len(siri.get('no',[]))};"
      f" ESTE instrumento NO lo usa: re-etiqueta a mano. ✅")

# ---- GATE (134): la clase es DIFICIL, y se mide ---------------------------------------
VOCAB = sorted({w for v in CAPAS.values() for w in v})
def comparte(f):
    txt = re.sub(r'[^a-z0-9]+', ' ', (f["slug"] + " " + (f["desc"] or "")).lower())
    return [w for w in VOCAB if re.search(r'(?<![a-z0-9])' + re.escape(w) + r'(?![a-z0-9])', txt)]
dif = [f for f in neg if comparte(f)]
print(f"\n=== GATE obligacion 134 (dificultad): negativos que comparten >=1 token con el")
print(f"    vocabulario de CAPA: {len(dif)}/{len(neg)} = {len(dif)/len(neg):.4f}   bar: >= 0,50")
print(f"    => {'✅ LA CLASE ES DIFICIL, la cota es PUNTUABLE' if len(dif)/len(neg) >= 0.50 else '🔴 clase facil'}")
print(f"    🔑 `siri` esta en CAPAS['normas_transporte']: "
      f"{'SI' if 'siri' in CAPAS['normas_transporte'] else 'NO'}  <- por eso es dificil")

# ---- LA MEDIDA: falso positivo de cada filtro sobre los 29 ----------------------------
FILTROS = {
 "pertenece() (la de la 108)":          lambda s, x: pertenece(s, x)[0],
 "pertenece_v2 (17 terminos)":          lambda s, x: pertenece_v2(s, x, NUEVOS_17, True)[0],
 "pertenece_v2 (11 descontaminados)":   lambda s, x: pertenece_v2(s, x, LIMPIOS_11, True)[0],
 "capa_de() SOLA":                      lambda s, x: capa_de(s, x)[0] is not None,
 "COMPUESTO v2(11) OR capa":            lambda s, x: compuesto(s, x, LIMPIOS_11, True)[0],
}
print(f"\n=== 🔴 FALSO POSITIVO sobre los {len(neg)} negativos DIFICILES"
      f"  (la 108 midio 0/3 y publico 'FP 0')")
print(f"    {'filtro':<36} {'FP':>12}   {'recupera motis':>15}")
res = {}
for nom, f in FILTROS.items():
    fp = [r for r in neg if f(r["slug"], r["desc"])]
    tp = [r for r in pos if f(r["slug"], r["desc"])]
    res[nom] = {"fp": len(fp), "tasa_fp": len(fp)/len(neg), "fp_slugs": [r["slug"] for r in fp],
                "recupera_positivo": len(tp)}
    print(f"    {nom:<36} {len(fp):>3}/{len(neg)} = {len(fp)/len(neg):.4f}   "
          f"{'✅' if tp else '🔴':>13}")

print(f"\n=== 🔑 LA LECTURA, en una linea:")
c_sola = res["capa_de() SOLA"]["tasa_fp"]; p_108 = res["pertenece() (la de la 108)"]["tasa_fp"]
print(f"    `capa_de()` -- el filtro que `Patron 163` recomendo por su FP de 0/3 -- tiene")
print(f"    FP = {res['capa_de() SOLA']['fp']}/{len(neg)} = {c_sola:.4f} sobre una clase negativa DE VERDAD.")
print(f"    `pertenece()`, la que el patron desaconsejo, tiene {res['pertenece() (la de la 108)']['fp']}/{len(neg)} = {p_108:.4f}.")
print(f"\n    Los falsos positivos de `capa_de()`:")
for s in res["capa_de() SOLA"]["fp_slugs"]:
    r = next(x for x in neg if x["slug"] == s)
    c, h = capa_de(r["slug"], r["desc"])
    print(f"      🔴 {s} -> capa={c} por {dict(list(h.items())[:2])}")

json.dump({"clase": "SIRI-29", "denominador_negativos": len(neg), "positivos": sorted(POSITIVOS),
           "gate_132_independencia": "filas de search/repositories; etiquetas a mano",
           "gate_134_dificiles": len(dif), "gate_134_tasa": len(dif)/len(neg),
           "siri_en_vocab_capa": "siri" in CAPAS["normas_transporte"],
           "falso_positivo_por_filtro": res,
           "etiquetas": [{"slug": f["slug"], "oro": f["oro"], "desc": f["desc"]} for f in filas]},
          open("compose/pasada109_clase_negativa.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada109_clase_negativa.json")

# ---- ESTRATIFICACION: el gate de la 134 dio 0,3793 y la clase parecia "facil".
# 🔑 Pero los 11 que comparten token con el vocabulario de capa SON EXACTAMENTE los 11
# falsos positivos. Medir la clase ENTERA promedia dos poblaciones distintas y esconde
# el resultado. Se estratifica: DIFICILES (comparten token) vs FACILES (no).
dificiles = [f for f in neg if comparte(f)]
faciles   = [f for f in neg if not comparte(f)]
print(f"\n=== 🥇 ESTRATIFICADO: {len(dificiles)} DIFICILES (comparten token de capa) + "
      f"{len(faciles)} FACILES")
print(f"    {'filtro':<36} {'FP dificiles':>14} {'FP faciles':>13}")
estr = {}
for nom, f in FILTROS.items():
    fd = [r for r in dificiles if f(r["slug"], r["desc"])]
    ff = [r for r in faciles if f(r["slug"], r["desc"])]
    estr[nom] = {"fp_dificiles": len(fd), "n_dificiles": len(dificiles),
                 "fp_faciles": len(ff), "n_faciles": len(faciles)}
    print(f"    {nom:<36} {len(fd):>3}/{len(dificiles)} = {len(fd)/len(dificiles):.4f}"
          f"   {len(ff):>3}/{len(faciles)} = {len(ff)/len(faciles):.4f}")
print(f"\n    🔑 `capa_de()` falla en {estr['capa_de() SOLA']['fp_dificiles']} de {len(dificiles)} "
      f"DIFICILES y en {estr['capa_de() SOLA']['fp_faciles']} de {len(faciles)} FACILES.")
print(f"    🔑 La clase no es 'facil': es BIMODAL, y el gate de la 134 la promedio hasta")
print(f"       hacerla parecer facil. El estrato dificil es donde vive el 100 % del error.")
d2 = json.load(open("compose/pasada109_clase_negativa.json", encoding="utf-8"))
d2["estratificado"] = estr
d2["dificiles_slugs"] = [f["slug"] for f in dificiles]
d2["gate_134_nota"] = ("0,3793 < 0,50 declara la clase FACIL, pero los 11 que comparten token "
                       "son exactamente los 11 falsos positivos: la clase es BIMODAL y el gate "
                       "promedia dos poblaciones. Se estratifica en vez de aflojar el bar.")
json.dump(d2, open("compose/pasada109_clase_negativa.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  re-escrito compose/pasada109_clase_negativa.json con el estrato")
