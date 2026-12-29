#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`104-P1a`/`104-P1b` + `104-P2a`/`104-P2b` -- pasada 104 (travel). CERO RED.

NOMINACION 1 de la 103: reconstruir el conjunto de prueba y CORREGIR EL GOLD STANDARD
**EN EL ARTEFACTO** (obligacion 126: un defecto que afecta a un artefacto se arregla en
el artefacto o se marca DENTRO de el, nunca solo en la prosa).
NOMINACION 2 de la 103: integrar `anti_cjk` en `pertenece()` y medirlo contra los 350.

🔴 LAS DOS DIRECCIONES. La 103 midio solo cuantos de `industria` RECHAZA pertenece().
   Cuantos de los 48 descartes ACEPTA no se ha medido nunca. Un acuerdo de una sola
   direccion no es un acuerdo.
"""
import json, os, sys, hashlib, re, unicodedata, collections

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ); sys.path.insert(0, os.path.join(RAIZ, "compose"))
from pasada103_antidominio import pertenece, ANTI, _hay, _norm, DOMINIO, VIAJE_PROPIO

GOLD = "compose/pasada102_barrido_clasificado.json"
d = json.load(open(GOLD, encoding="utf-8"))
# obligacion 116: la cifra heredada se re-deriva de los bytes antes de usarse de denominador
print(f"=== DENOMINADORES RE-DERIVADOS DE LOS BYTES (obligacion 116)")
print(f"    industria={len(d['industria'])} · sin_palabra_dominio={len(d['sin_palabra_dominio'])}"
      f" · descartes={d['descartes']} (DOS ENTEROS, no listas: `103-D5`)")

# ---- (a) CORREGIR EL GOLD STANDARD EN EL ARTEFACTO ----------------------------
RELIGIOSOS = ["DevNoshi/site-ensinamentos", "LPSS10/Sao-Miguel-Arcanjo", "RogerioLimas/bible-mcp"]
faltan = [s for s in RELIGIOSOS if s not in d["industria"]]
assert not faltan, f"🔴 el gold no contiene {faltan} -- ABORTA antes de escribir"
print(f"\n=== (a) CORRECCION DEL GOLD STANDARD, EN EL ARTEFACTO (obligacion 126)")
print(f"    3 esperados · 3 encontrados · se retiran de `industria` a `no_industria_103P1c`")  # obligacion 113

# ---- `104-P1a`: direccion 1 -- de los 53, cuantos RECHAZA pertenece() ---------
industria_corr = {k: v for k, v in d["industria"].items() if k not in RELIGIOSOS}
rechazados = []
for slug, f in industria_corr.items():
    ok, motivo = pertenece(slug, f.get("desc") or "")
    if not ok: rechazados.append({"slug": slug, "stars": f.get("stars"),
                                  "desc": (f.get("desc") or "")[:110], "motivo": motivo})
print(f"\n=== `104-P1a` DIRECCION 1 -- rechazos sobre los {len(industria_corr)} corregidos")
print(f"    bar: exactamente 0 · MEDIDO: {len(rechazados)}")
for r in rechazados:
    print(f"    🔴 {r['slug']} [{r['stars']}★] motivo={r['motivo']}")
    print(f"        :: {r['desc'][:100]}")
P1a = "ACIERTO" if len(rechazados) == 0 else "REFUTADA"
print(f"    => {P1a}")

# ---- `104-P1b`: direccion 2 -- de los 48 descartes, cuantos ACEPTA ------------
aceptados = []
for slug in d["sin_palabra_dominio"]:
    ok, motivo = pertenece(slug, "")      # el gold NO guardo descripcion de los descartes
    if ok: aceptados.append({"slug": slug, "motivo": motivo})
n48 = len(d["sin_palabra_dominio"])
prop = len(aceptados) / n48
print(f"\n=== `104-P1b` DIRECCION 2 (VIRGEN) -- aceptados sobre los {n48} de `sin_palabra_dominio`")
print(f"    bar: <= 0,0536 (<= 2 de 48, la cifra exacta de la 103 en la direccion contraria)")
print(f"    MEDIDO: {len(aceptados)} de {n48} = {prop:.4f}")
for a in aceptados: print(f"    ⚠️ {a['slug']} dominio={a['motivo']['dominio']} vp={a['motivo']['viaje_propio']}")
P1b = "ACIERTO" if prop <= 0.0536 else "REFUTADA"
VACIO = len(aceptados) == 0
print(f"    => {P1b}{'  ⚠️ VACIO: la cota pudo clarearse sola (riesgo declarado en el sello)' if VACIO else ''}")
print(f"    🔴 LIMITE DEL CONJUNTO HEREDADO: el gold guardo los 48 como SLUGS DESNUDOS, sin")
print(f"       descripcion. pertenece() se corre sobre el slug solo => menos informacion que")
print(f"       en la direccion 1. Es la MISMA clase de defecto que `103-D5`: el artefacto")
print(f"       guardo cifras y nombres donde hacia falta el ITEM entero.")

# ---- NOMINACION 2: integrar anti_cjk ------------------------------------------
anti_cjk = json.load(open("compose/pasada103_anti_cjk.json", encoding="utf-8"))["anti_cjk"]
CJK_PLANA = [w for v in anti_cjk.values() for w in v]

def _hay_cjk(palabras, txt):
    """Subcadena DECLARADA como tal: el CJK no tiene frontera de palabra latina."""
    t = _norm(txt); return [w for w in palabras if _norm(w) in t]

def pertenece2(slug, desc=""):
    """pertenece() + anti-dominio CJK. Devuelve (bool, motivo)."""
    ok, motivo = pertenece(slug, desc)
    txt = (slug or "").replace("-", " ").replace("_", " ").replace("/", " ") + " " + (desc or "")
    cjk = _hay_cjk(CJK_PLANA, txt)
    motivo["anti_cjk"] = cjk[:6]
    motivo["clase_anti_cjk"] = sorted({k for k, v in anti_cjk.items() if _hay_cjk(v, txt)}) if cjk else []
    if cjk: ok = False
    return ok, motivo

barrido = json.load(open("compose/pasada103_barrido_cjk.json", encoding="utf-8"))
print(f"\n=== FORMA del barrido CJK (obligacion 125): claves={list(barrido)[:8]}")
