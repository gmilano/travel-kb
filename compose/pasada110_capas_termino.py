#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`110-P3` -- `capa_de()` TERMINO A TERMINO contra la clase `SIRI-29`. CERO RED.

Nominacion 3 de la 109: *11 de 11 no es un termino malo sino un METODO*. Se mide cuanto FP
aporta CADA termino de `CAPAS`, y si quitarlo cuesta recuperacion (la otra direccion, ob. 137).

🔴 `108-D2`: NO se importa `pasada106_capas` (reescribe su artefacto). Se usa la libreria sin
   efectos `pasada109_capas_lib.py`, que lo extrae por `ast`.
🔴 Obligacion 116: los denominadores 29 / 11 / 55 / 128 se RE-DERIVAN.
🔴 Obligacion 137: toda cota de FP se mide JUNTO al FN sobre los 55 positivos del oro ciego.
"""
import os, sys, json, importlib.util, re
AQUI = os.path.dirname(os.path.abspath(__file__))
os.chdir(os.path.dirname(AQUI))
sys.path.insert(0, AQUI)
spec = importlib.util.spec_from_file_location("capas_lib", os.path.join(AQUI, "pasada109_capas_lib.py"))
lib = importlib.util.module_from_spec(spec); spec.loader.exec_module(lib)
print("=== PROCEDENCIA:", lib.PROCEDENCIA)

CAPAS, capa_de, VOCAB = lib.CAPAS, lib.capa_de, lib.VOCAB_PLANO

# ---- (1) RE-DERIVAR los denominadores (ob. 116) -------------------------------------------
cn = json.load(open("compose/pasada109_clase_negativa.json", encoding="utf-8"))
etiq = cn["etiquetas"]
neg = [e for e in etiq if not e["oro"]]
pos = [e for e in etiq if e["oro"]]
dificiles_her = set(cn["dificiles_slugs"])
print(f"\n=== (1) DENOMINADORES re-derivados (ob. 116)")
print(f"    negativos de `SIRI-29`      heredado 29  re-derivado {len(neg)}  "
      f"{'✅' if len(neg)==29 else '🔴'}")
print(f"    positivos de `SIRI-29`      heredado  1  re-derivado {len(pos)}  "
      f"{'✅' if len(pos)==1 else '🔴'}")
print(f"    terminos de `CAPAS`         heredado 128 re-derivado {len(VOCAB)}  "
      f"{'✅' if len(VOCAB)==128 else '🔴 HEREDADO A CIEGAS, y DIFIERE'}")
print(f"    terminos DISTINTOS de `CAPAS`                        {len(set(VOCAB))}")

# re-derivar el estrato DIFICIL con su FILTRO: comparte >= 1 token con VOCAB_PLANO
def tokens(e):
    return set(re.findall(r'[a-z0-9]+', lib._norm(e["slug"] + " " + (e.get("desc") or ""))))
VOCABN = {lib._norm(w) for w in VOCAB}
dificiles = [e for e in neg if tokens(e) & VOCABN]
print(f"    estrato DIFICIL             heredado 11  re-derivado {len(dificiles)}  "
      f"{'✅' if len(dificiles)==11 else '🔴'}")
print(f"    ¿los mismos slugs? {'✅ SI' if {e['slug'] for e in dificiles}==dificiles_her else '🔴 NO: ' + str({e['slug'] for e in dificiles} ^ dificiles_her)}")

# ---- (2) `110-P3a`: siglas de <= 5 caracteres ---------------------------------------------
cortos = sorted({w for w in VOCAB if len(w) <= 5})
frac = len(cortos) / len(set(VOCAB))
print(f"\n=== (2) `110-P3a`  terminos de <= 5 caracteres: {len(cortos)}/{len(set(VOCAB))} = "
      f"{frac:.4f}   bar >= 0,15  -> {'✅ ACIERTO' if frac >= 0.15 else '🔴 REFUTADA'}")
print(f"    {cortos}")

# ---- (3) `110-P3d`: cuantas de las 10 candidatas a ojo estan de verdad en el vocabulario ---
CAND = ["siri", "otp", "h3", "trias", "crs", "rms", "ota", "pms", "gds", "visa"]
estan = [c for c in CAND if c in VOCABN]
print(f"\n=== (3) `110-P3d`  de las 10 candidatas nombradas A OJO por la nominacion 3, "
      f"estan {len(estan)}: {estan}")
print(f"    NO estan: {[c for c in CAND if c not in VOCABN]}")
print(f"    bar <= 7  -> {'✅ ACIERTO' if len(estan) <= 7 else '🔴 REFUTADA'}")

# ---- (4) FP de `capa_de()` termino a termino sobre el estrato DIFICIL ----------------------
# 🔴 `110-D4`, impreso por el CONTROL POSITIVO antes de medir nada: mi primera replica tenia
#    TRES errores, y los tres habrian producido cifras creibles:
#      (a) `_hay_b(palabras, txt)` recibe una LISTA y devuelve la LISTA de aciertos. Llamarlo
#          con una CADENA itera sobre sus CARACTERES: `_hay_b("siri", t)` prueba s, i, r, i.
#      (b) `capa_de` sustituye `-`, `_` y `/` por ESPACIOS en el slug antes de concatenar; sin
#          eso, `Access-chatGPT-in-Siri` no contiene `siri` con frontera de palabra.
#      (c) `capa_de` devuelve la capa con MAS aciertos, no la PRIMERA que dispara.
#    El control `capa_sin(set()) == capa_de` dio 11 desacuerdos de 30 y ABORTO la medida.
_hay_b = lib._NS["_hay_b"]

def _txt(slug, desc):
    """Identica a la primera linea de `capa_de` (`110-D4b`)."""
    return (slug or "").replace("-", " ").replace("_", " ").replace("/", " ") + " " + (desc or "")

def capa_sin(quitar, slug, desc):
    """Replica FIEL de `capa_de` con el vocabulario MENOS `quitar`. Misma desempate, mismo orden."""
    txt = _txt(slug, desc)
    hits = {c: _hay_b([w for w in v if lib._norm(w) not in quitar], txt) for c, v in CAPAS.items()}
    hits = {c: v for c, v in hits.items() if v}
    if not hits: return None, {}
    mejor = max(hits.items(), key=lambda kv: (len(kv[1]), -list(CAPAS).index(kv[0])))
    return mejor[0], hits

# CONTROL POSITIVO (`89-D2`): sin quitar nada, `capa_sin(set())` DEBE coincidir con `capa_de`
desac = [e["slug"] for e in etiq
         if capa_sin(set(), e["slug"], e.get("desc"))[0] != capa_de(e["slug"], e.get("desc") or "")[0]]
print(f"\n=== (4) CONTROL POSITIVO: `capa_sin(set())` vs `capa_de` sobre las {len(etiq)} fichas -> "
      f"{'✅ IDENTICOS' if not desac else '🔴 ' + str(len(desac)) + ' desacuerdos: ' + str(desac)}")
if desac: sys.exit("🔴 ABORTA: la replica no reproduce el original; nada medido sobre ella vale")
# CONTROL NEGATIVO: quitar un termino que SI dispara DEBE cambiar algun veredicto
_ctrl_neg = [e["slug"] for e in etiq
             if capa_sin({"siri"}, e["slug"], e.get("desc"))[0] != capa_de(e["slug"], e.get("desc") or "")[0]]
print(f"    CONTROL NEGATIVO: quitar `siri` cambia {len(_ctrl_neg)} veredicto(s) -> "
      f"{'✅ la replica SI reacciona al vocabulario' if _ctrl_neg else '🔴 la replica IGNORA `quitar`'}")
if not _ctrl_neg: sys.exit("🔴 ABORTA: `quitar` no tiene efecto; el barrido no mediria nada")

fp_base = [e for e in dificiles if capa_de(e["slug"], e.get("desc") or "")[0]]
print(f"    FP base de `capa_de()` sobre el estrato DIFICIL: {len(fp_base)}/{len(dificiles)}")

# que TERMINOS disparan en cada FP (son varios: `capa_de` devuelve un dict capa -> lista)
disparo = {}
for e in fp_base:
    c, hits = capa_de(e["slug"], e.get("desc") or "")
    for w in {lib._norm(w) for ws in hits.values() for w in ws}:
        disparo.setdefault(w, []).append(e["slug"])
print(f"\n    TERMINOS que disparan en los {len(fp_base)} FP del estrato dificil:")
for w, slugs in sorted(disparo.items(), key=lambda x: -len(x[1])):
    print(f"      `{w}` -> {len(slugs)} FP  {slugs}")

# ---- (5) `110-P3b` y `110-P3c`: quitar UN termino, medir LAS DOS DIRECCIONES (ob. 137) ----
# la otra direccion: FN sobre los 55 positivos del ORO CIEGO de la 108
oro = json.load(open("compose/pasada108_oro_ciego.json", encoding="utf-8"))
if isinstance(oro, dict): oro = oro.get("filas") or oro.get("oro") or list(oro.values())[0]
NO_ART = [o for o in oro if "api-evangelist/" in (o.get("slug") or "")]
positivos55 = [o for o in oro if "api-evangelist/" not in (o.get("slug") or "")]
print(f"\n=== (5) ORO CIEGO re-derivado: {len(oro)} filas, {len(NO_ART)} NO_ARTEFACTO, "
      f"{len(positivos55)} positivos  {'✅' if len(oro)==58 and len(positivos55)==55 else '🔴'}")

def fn_capa(quitar):
    return sum(1 for o in positivos55 if not capa_sin(quitar, o["slug"], o.get("desc"))[0])
fn_base = fn_capa(set())
print(f"    FN base de `capa_de()` sobre los {len(positivos55)} positivos: {fn_base} "
      f"= {fn_base/len(positivos55):.4f}")

print(f"\n=== (6) `110-P3b`/`110-P3c`: quitar UN termino -- LAS DOS DIRECCIONES (ob. 137)")
print(f"    {'termino':<14} {'FP dificil':<12} {'FN de 55':<10} veredicto")
tabla = []
# se barre TODO el vocabulario, no solo los terminos que ya disparan: un termino que hoy no
# dispara podria hacerlo al quitarse otro (el desempate de `capa_de` es por RECUENTO).
for w in sorted(disparo, key=lambda x: -len(disparo[x])) + sorted(set(VOCABN) - set(disparo)):
    if any(t["termino"] == w for t in tabla): continue
    fp = sum(1 for e in dificiles if capa_sin({w}, e["slug"], e.get("desc"))[0])
    fn = fn_capa({w})
    tabla.append({"termino": w, "fp_dificil": fp, "fn_55": fn,
                  "baja_fp_a_2_o_menos": fp <= 2, "sube_fn": fn > fn_base})
    if w in disparo or fp != len(fp_base) or fn != fn_base:
        print(f"    `{w}`{'':<{max(0,12-len(w))}} {fp}/{len(dificiles)}{'':<8} {fn}/{len(positivos55)}"
              f"{'':<5} {'✅ FP<=2' if fp<=2 else '🔴 FP>2'} / {'🔴 FN SUBE' if fn>fn_base else '✅ FN igual'}")

mejor = min(tabla, key=lambda t: (t["fp_dificil"], t["fn_55"]))
P3b = mejor["fp_dificil"] <= 2
P3c = mejor["fn_55"] <= fn_base
print("\n" + "="*78)
print(f"=== `110-P3a`  <= 5 caracteres {len(cortos)}/{len(set(VOCAB))} = {frac:.4f}  bar >= 0,15 -> "
      f"{'✅ ACIERTO' if frac >= 0.15 else '🔴 REFUTADA'}")
print(f"=== `110-P3b`  mejor termino `{mejor['termino']}`: FP dificil "
      f"{len(fp_base)} -> {mejor['fp_dificil']} de {len(dificiles)}  bar <= 2 -> "
      f"{'✅ ACIERTO' if P3b else '🔴 REFUTADA'}")
print(f"=== `110-P3c`  FN tras quitarlo: {fn_base} -> {mejor['fn_55']} de {len(positivos55)}  "
      f"bar: no sube -> {'✅ ACIERTO' if P3c else '🔴 REFUTADA'}")
print(f"=== `110-P3d`  candidatas a ojo presentes: {len(estan)}/10  bar <= 7 -> "
      f"{'✅ ACIERTO' if len(estan) <= 7 else '🔴 REFUTADA'}")

json.dump({"procedencia": lib.PROCEDENCIA,
           "denominadores_rederivados": {"negativos": len(neg), "positivos_siri": len(pos),
               "terminos_CAPAS": len(VOCAB), "terminos_distintos": len(set(VOCAB)),
               "estrato_dificil": len(dificiles), "oro_ciego": len(oro),
               "positivos_oro": len(positivos55)},
           "110-P3a": {"cortos": len(cortos), "denominador": len(set(VOCAB)), "fraccion": frac,
                       "bar": 0.15, "veredicto": "ACIERTO" if frac >= 0.15 else "REFUTADA",
                       "lista": cortos},
           "110-P3b": {"fp_base": len(fp_base), "mejor_termino": mejor["termino"],
                       "fp_tras_quitar": mejor["fp_dificil"], "denominador": len(dificiles),
                       "bar": 2, "veredicto": "ACIERTO" if P3b else "REFUTADA"},
           "110-P3c": {"fn_base": fn_base, "fn_tras_quitar": mejor["fn_55"],
                       "denominador": len(positivos55),
                       "veredicto": "ACIERTO" if P3c else "REFUTADA"},
           "110-P3d": {"presentes": estan, "ausentes": [c for c in CAND if c not in VOCABN],
                       "bar": 7, "veredicto": "ACIERTO" if len(estan) <= 7 else "REFUTADA"},
           "disparo_por_termino": {w: s for w, s in disparo.items()},
           "tabla_dos_direcciones": tabla},
          open("compose/pasada110_capas_termino.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print("\n  escrito compose/pasada110_capas_termino.json")
