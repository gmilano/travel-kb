#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`109-P1` -- NOMINACION 1: APLICAR `Patron 163`. CERO RED.

El parche sellado, los tres puntos del patron:
  (1) 17 terminos nuevos en `DOMINIO`
  (2) partir por CamelCase antes de normalizar (`108-D1`)
  (3) componer EN OR con `capa_de`
🔴 `108-D2`-evitado: `capa_de` entra por `pasada109_capas_lib` (extraccion `ast`, sin efectos).
🔴 Obligacion 135: el oro son las MISMAS 58 filas con las MISMAS etiquetas de la 108,
   reconstruidas desde `pasada108_admision.py`, NO re-etiquetadas a ojo esta pasada.
🔴 Obligacion 116: los denominadores 58 / 55 / 3 / 98 se RE-DERIVAN aqui (mide `109-P6`).
"""
import json, os, re, sys, unicodedata
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece, DOMINIO, VIAJE_PROPIO, ANTI_PLANA, ANTI, _norm
from pasada109_capas_lib import capa_de, PROCEDENCIA

print("=== " + PROCEDENCIA)

# ---- EL PARCHE DE `Patron 163` -------------------------------------------------------
NUEVOS_17 = ["bus","coach","timetable","transport","tube","metro","stop","route",
             "departure","arrival","tnds","transxchange","netex","siri","datex","atoc","cif"]
assert len(NUEVOS_17) == 17, len(NUEVOS_17)
# 🔴 Los SEIS que son NOMBRE DE AGUJA de la 108 -- contaminacion declarada en el sello.
NOMBRES_DE_AGUJA = {"atoc","cif","siri","datex","transxchange","netex"}
LIMPIOS_11 = [w for w in NUEVOS_17 if w not in NOMBRES_DE_AGUJA]
print(f"=== parche: 17 terminos; {len(NOMBRES_DE_AGUJA)} son nombre de aguja de la 108 "
      f"=> descontaminado = {len(LIMPIOS_11)} terminos")

def _camel(s):
    """Punto 3 de `Patron 163` / `108-D1`: `TransXchangeExamples` -> `Trans Xchange Examples`."""
    return re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', s or "")

def _ngramas(txt, n=3):
    """🔴 `109-D1`: el punto 3 de `Patron 163` NO ARREGLA `108-D1`, lo CAMBIA DE LADO.
    `TransXchangeExamples`: SIN partir, la frontera de palabra falla (`transxchange` va pegado
    a `examples`); PARTIDO, el termino queda roto en `trans` + `xchange`. No casa en NINGUNA.
    ✅ Arreglo: un nombre CamelCase es una SECUENCIA DE PALABRAS y un termino puede ocupar de 1
    a `n` de ellas. Se parte y se vuelven a UNIR las ventanas adyacentes. Asi `transxchange`
    aparece como bigrama `trans`+`xchange` SIN relajar la frontera de palabra (`102-D1` intacto).
    """
    tok = [t for t in re.split(r'[^a-z0-9]+', _norm(_camel(txt))) if t]
    out = set(tok)
    for k in range(2, n + 1):
        for i in range(len(tok) - k + 1):
            out.add("".join(tok[i:i + k]))
    return out

def _hay(palabras, txt):
    """DOS caminos, y el acierto en cualquiera cuenta:
    (a) frontera de palabra sobre el texto normalizado -- lo de siempre, y lo unico que
        puede casar un termino DE VARIAS PALABRAS (`gran turismo`);
    (b) igualdad EXACTA contra un n-grama unido de los tokens CamelCase (`109-D1`).
    Ninguno de los dos relaja la frontera: (b) exige token COMPLETO, no subcadena."""
    t = _norm(txt); toks = _ngramas(txt); out = []
    for w in palabras:
        wn = _norm(w)
        if re.search(r'(?<![a-z0-9])' + re.escape(wn) + r'(?![a-z0-9])', t) or wn in toks:
            out.append(w)
    return out

def pertenece_v2(slug, desc="", extra=NUEVOS_17, en_viaje_propio=True):
    """`pertenece()` + CamelCase + terminos extra. `en_viaje_propio` es la MITAD QUE IMPORTA:
    `pertenece()` exige dom AND viaje_propio AND NOT anti, asi que anyadir SOLO a `DOMINIO`
    -- que es lo que `Patron 163` dice literalmente -- no puede admitir nada nuevo."""
    crudo = (slug or "").replace("-", " ").replace("_", " ").replace("/", " ")
    txt = crudo + " " + (desc or "")   # `_hay` parte por CamelCase y une n-gramas por dentro
    dom  = _hay(list(DOMINIO) + list(extra), txt)
    vp   = _hay(list(VIAJE_PROPIO) + (list(extra) if en_viaje_propio else []), txt)
    anti = _hay(ANTI_PLANA, txt)
    ok = bool(dom) and bool(vp) and not anti
    return ok, {"dominio": dom[:6], "viaje_propio": vp[:6], "anti": anti[:6]}

def compuesto(slug, desc="", extra=NUEVOS_17, en_viaje_propio=True):
    """Punto 1 de `Patron 163`: la capa EN OR, no en sustitucion."""
    a, m = pertenece_v2(slug, desc, extra, en_viaje_propio)
    if a: return True, "v2"
    c, _ = capa_de(slug, desc)
    return (True, f"capa:{c}") if c else (False, m)

# ---- CONTROLES antes de todo veredicto (`104-D2`, y `89-D2`: positivo AL LADO del negativo)
print("\n=== CONTROLES del parche (ninguna cifra se lee antes de que pasen)")
CTRL = [("mem48/TransXchangeExamples", "", True,  "CamelCase, el caso exacto de `108-D1`"),
        ("mem48/transxchange_examples", "", True, "el mismo con guion bajo (ya pasaba)"),
        ("graphhopper/graphhopper", "", True,     "control POSITIVO de capa"),
        ("SwedbankAB/Swedbank", "", False,       "control NEGATIVO: banco"),
        ("ManojKumarPatnaik/Major-project-list", "", False, "control NEGATIVO: lista generica")]
vale = True
for slug, d, esperado, por_que in CTRL:
    got, _ = compuesto(slug, d)
    ok = (got == esperado)
    vale &= ok
    print(f"  {'✅' if ok else '🔴'} {slug:<40} -> {got} (esperado {esperado})  {por_que}")
if not vale: sys.exit("🔴 ABORTA: los controles no pasan; el veredicto no seria legible")

# ---- EL ORO, reconstruido (obligacion 135) -------------------------------------------
NO_ARTEFACTO = {"api-evangelist/virgin-atlantic", "api-evangelist/jetblue",
                "api-evangelist/breeze-airways"}
filas = json.load(open("compose/pasada108_oro_ciego.json", encoding="utf-8"))
den58 = len(filas)
for f in filas: f["oro"] = f["slug"] not in NO_ARTEFACTO
pos = [f for f in filas if f["oro"]]; neg = [f for f in filas if not f["oro"]]
print(f"\n=== DENOMINADORES RE-DERIVADOS (obligacion 116, mide `109-P6`)")
print(f"    oro ciego: {den58} (sellado 58) {'✅' if den58==58 else '🔴 DIFIERE'}")
print(f"    positivos: {len(pos)} (sellado 55) {'✅' if len(pos)==55 else '🔴 DIFIERE'}")
print(f"    negativos: {len(neg)} (sellado 3)  {'✅' if len(neg)==3 else '🔴 DIFIERE'}")

def tasas(fn_filtro):
    fn = [f for f in pos if not fn_filtro(f["slug"], f["desc"])[0]]
    fp = [f for f in neg if fn_filtro(f["slug"], f["desc"])[0]]
    return fn, fp

VAR = {
 "pertenece() (la de la 108)":            lambda s, d: pertenece(s, d),
 "v2 SOLO en DOMINIO (literal del 163)":  lambda s, d: pertenece_v2(s, d, NUEVOS_17, False),
 "v2 en DOMINIO Y VIAJE_PROPIO":          lambda s, d: pertenece_v2(s, d, NUEVOS_17, True),
 "capa_de() sola":                        lambda s, d: (capa_de(s, d)[0] is not None, {}),
 "COMPUESTO v2(literal) OR capa":         lambda s, d: compuesto(s, d, NUEVOS_17, False),
 "COMPUESTO v2(ambas) OR capa  <= COBRA": lambda s, d: compuesto(s, d, NUEVOS_17, True),
}
print(f"\n=== `109-P1a/b` sobre el oro ciego ({len(pos)} positivos, {len(neg)} negativos)")
print(f"    {'variante':<40} {'FN':>12}  {'FP':>7}")
res = {}
for nom, fn_f in VAR.items():
    fn, fp = tasas(fn_f)
    res[nom] = {"fn": len(fn), "tasa_fn": len(fn)/len(pos), "fp": len(fp),
                "fn_slugs": [f["slug"] for f in fn]}
    print(f"    {nom:<40} {len(fn):>3}/{len(pos)} = {len(fn)/len(pos):.4f}  {len(fp)}/{len(neg)}")

clave = "COMPUESTO v2(ambas) OR capa  <= COBRA"
t = res[clave]["tasa_fn"]; fp = res[clave]["fp"]
print(f"\n    `109-P1a` bar sellado: FN < 0,10   (tasa base 0,1636 = la union SIN parche; factor 1,64x)")
print(f"    MEDIDO {t:.4f}  =>  {'✅ ACIERTO' if t < 0.10 else '🔴 REFUTADA'}")
print(f"    `109-P1b` bar: FP = 0 sobre {len(neg)}  => MEDIDO {fp}  "
      f"{'(se cumple)' if fp == 0 else '(NO se cumple)'}  🔴 DENOMINADOR 3: SE DECLARA, NO SE COBRA")
if res[clave]["fn_slugs"]:
    print(f"\n    Los {len(res[clave]['fn_slugs'])} falsos negativos QUE QUEDAN:")
    for s in res[clave]["fn_slugs"]:
        f = next(x for x in filas if x["slug"] == s)
        print(f"      ❌ {s} [{f['estrellas']}★] :: {f['desc'][:120]}")

# ---- `109-P1c/d`: el lote INDEPENDIENTE de 98 ----------------------------------------
d108 = json.load(open("compose/pasada108_ruido_resultado.json", encoding="utf-8"))
lote, por_aguja = [], {}
for s in d108["sondas"]:
    fs = s.get("si", []) + s.get("no", [])
    por_aguja[s["aguja"]] = len(fs)
    for r in fs: lote.append({"slug": r["slug"], "desc": r["desc"], "estrellas": r["estrellas"],
                              "aguja": s["aguja"], "ya_en_la_kb": r.get("ya_en_la_kb")})
den98 = len(lote)
print(f"\n=== `109-P1c/d` lote de las SEIS agujas de la 108")
print(f"    denominador RE-DERIVADO: {den98} (sellado 98) {'✅' if den98==98 else '🔴 DIFIERE'}"
      f"   por aguja: {por_aguja}")
base_c = sum(1 for r in lote if pertenece(r["slug"], r["desc"])[0])
print(f"    tasa base (`pertenece()` sola, = `108-P2a`): {base_c}/{den98} = {base_c/den98:.4f}")
for etq, extra in [("109-P1d CONTAMINADA (17, NO se cobra)", NUEVOS_17),
                   ("109-P1c DESCONTAMINADA (11)  <= COBRA", LIMPIOS_11)]:
    adm = [r for r in lote if compuesto(r["slug"], r["desc"], extra, True)[0]]
    nuevos = [r for r in adm if not r["ya_en_la_kb"]]
    print(f"    {etq}: DOMINIO_si = {len(adm)}/{den98} = {len(adm)/den98:.4f} "
          f"(+{len(adm)-base_c} sobre la base) · de ellos NUEVOS para la KB = {len(nuevos)}")
    res[etq] = {"admitidos": len(adm), "nuevos": len(nuevos), "base": base_c,
                "slugs": [r["slug"] for r in adm]}
cobra = res["109-P1c DESCONTAMINADA (11)  <= COBRA"]["admitidos"]
print(f"\n    `109-P1c` bar sellado: >= 14 de 98 (tasa base 7; factor 2x)")
print(f"    MEDIDO {cobra}  =>  {'✅ ACIERTO' if cobra >= 14 else '🔴 REFUTADA'}")

json.dump({"procedencia_capa": PROCEDENCIA, "nuevos_17": NUEVOS_17,
           "nombres_de_aguja": sorted(NOMBRES_DE_AGUJA), "limpios_11": LIMPIOS_11,
           "denominadores_rederivados": {"oro": den58, "positivos": len(pos),
                                         "negativos": len(neg), "lote_agujas": den98,
                                         "sellados": {"oro": 58, "positivos": 55,
                                                      "negativos": 3, "lote_agujas": 98}},
           "oro_por_variante": {k: v for k, v in res.items() if "fn" in v},
           "lote_por_variante": {k: v for k, v in res.items() if "admitidos" in v},
           "109-P1a": {"tasa_fn": t, "bar": 0.10, "tasa_base": 0.1636,
                       "veredicto": "ACIERTO" if t < 0.10 else "REFUTADA"},
           "109-P1b": {"fp": fp, "denominador": len(neg), "veredicto": "DECLARADA, no cobrada"},
           "109-P1c": {"admitidos": cobra, "bar": 14, "tasa_base": base_c,
                       "veredicto": "ACIERTO" if cobra >= 14 else "REFUTADA"}},
          open("compose/pasada109_admision_v2.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada109_admision_v2.json")
