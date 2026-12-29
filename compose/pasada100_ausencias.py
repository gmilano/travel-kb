#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`100-P4` -- ¿cuanto del vocabulario de ausencia en prosa es DECLARACION y
cuanto es COMENTARIO? Pasada 100 (travel). Nominacion 2 de la 99.

`100-M4` = 704 lineas de prosa (fuera de filas de tabla) con vocabulario de
ausencia, medidas antes de sellar con distincion USO/MENCION (`99-D9`).

Pregunta sellada: de esas 704, ¿cuantas son una declaracion de ausencia SOBRE UN
REPOSITORIO CONCRETO, y cuantas son comentario metodologico, narracion de un
defecto o enunciado de una regla? Bar sellado: **< 50 % = <= 351**.

MUESTRA: n = 60, semilla 100, ambas DECLARADAS EN EL SOBRE antes de medir.

🔴 LA REGLA DE CLASIFICACION ES UN PROXY Y SE DECLARA COMO TAL, con su direccion
   de sesgo: una linea cuenta como DECLARACION si nombra un slug `owner/repo`
   (enlace o comillas invertidas) EN LA PROPIA LINEA. 🔑 El sesgo va en el
   sentido de SUBESTIMAR las declaraciones -- una fila de prosa puede declarar
   la ausencia de un repositorio nombrado en la linea ANTERIOR -- asi que el
   proxy favorece al falsador y la prediccion se pone a si misma en el lado
   dificil. La muestra se IMPRIME ENTERA para que la auditoria sea posible.
"""
import re, json, random, collections, importlib.util

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m

LOC = carga("compose/pasada100_medida_local.py", "loc100b")

RE_SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*)/([\w.-]+)')
RE_BT   = re.compile(r'`([A-Za-z0-9][\w.-]*)/([\w.-]+)`')
# vocabulario de META-DISCURSO: marca narracion de defecto o enunciado de regla
RE_META = re.compile(
    r'\b(?:defecto|`?\d{2,3}-[DPMGR]\d|Patr[oó]n\s*\d|obligaci[oó]n\s*\d|'
    r'nominaci[oó]n|falsador|sellad|predicci[oó]n|instrumento|lector|sonda|'
    r'bar\b|denominador|se mide|se cuenta|regla|habr[ií]a|clase|por qu[eé])', re.I)

def clasifica(linea):
    tiene_slug = bool(RE_SLUG.search(linea)) or bool(
        [1 for o, r in RE_BT.findall(linea)
         if not r.lower().startswith(("licen", "copying", "notice"))])
    meta = bool(RE_META.search(linea))
    if tiene_slug and not meta: return "DECLARACION_REPO"
    if tiene_slug and meta:     return "MIXTA"
    if meta:                    return "META_DISCURSO"
    return "PROSA_SIN_SUJETO"

if __name__ == "__main__":
    fuera, dentro = LOC.ausencias()
    print(f"`100-M4` líneas de prosa con vocabulario de ausencia: {len(fuera)}")
    print(f"  (en filas de tabla, fuera del denominador: {len(dentro)})\n")

    cls_total = collections.Counter(clasifica(l) for _, _, _, l in fuera)
    print("CENSO COMPLETO (las 704, con el proxy):")
    for k, n in cls_total.most_common():
        print(f"   {k:<20} {n:>4}  ({100*n/len(fuera):.1f} %)")

    rnd = random.Random(100)                      # semilla SELLADA
    muestra = rnd.sample(fuera, 60)               # n SELLADO
    print(f"\nMUESTRA AUDITABLE n=60 semilla=100 (impresa entera):")
    print("="*78)
    cls_m = collections.Counter()
    for k, (f, i, v, l) in enumerate(muestra, 1):
        c = clasifica(l); cls_m[c] += 1
        print(f"{k:>2}. [{c:<17}] {f}:{i}")
        print(f"    «{l[:150]}»")
    print("="*78)
    print("MUESTRA, por clase:")
    for k, n in cls_m.most_common():
        print(f"   {k:<20} {n:>3}  ({100*n/60:.1f} %)")

    decl = cls_m["DECLARACION_REPO"]
    # intervalo binomial de Wald al 95 % sobre la muestra
    import math
    p = decl/60; se = math.sqrt(p*(1-p)/60); lo, hi = max(0,p-1.96*se), min(1,p+1.96*se)
    est = p*len(fuera)
    print(f"\n  DECLARACION sobre repositorio concreto: {decl}/60 = {100*p:.1f} %")
    print(f"  IC 95 % (Wald): [{100*lo:.1f} %, {100*hi:.1f} %]")
    print(f"  ⇒ estimación sobre las {len(fuera)}: {est:.0f} líneas"
          f"  (IC [{lo*len(fuera):.0f}, {hi*len(fuera):.0f}])")
    print(f"\n  `100-P4` bar sellado: DECLARACIONES ≤ 351 (< 50 %)"
          f"  -> {'✅ ACIERTO' if est <= 351 else '🔴 REFUTADA'}")
    json.dump({"total": len(fuera), "censo": dict(cls_total), "muestra": dict(cls_m),
               "p": p, "ic": [lo, hi], "estimacion": est,
               "muestra_lineas": [(f, i, clasifica(l), l[:200]) for f, i, _, l in muestra]},
              open("compose/pasada100_ausencias_resultado.json","w"), indent=1, ensure_ascii=False)
    print("  escrito compose/pasada100_ausencias_resultado.json")
