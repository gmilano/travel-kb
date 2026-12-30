#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`141-P2` -- el clasificador de forma con las CUATRO causas del `Patron 291` arregladas.
CERO RED. Las reglas se escriben AQUI y el bar esta sellado en `predictions_pasada141.md` (7 de 8).

Las cuatro causas que `140-P2` midio (REFUTADA en 3 de 8), ninguna de ellas la taxonomia:
  H1  el enfasis `**` de markdown PARTE la frase        -> se normaliza el markdown antes de casar
  H2  el plural no casa el singular                      -> tolerancia de plural en el vocabulario
  H3  el reparto de licencia esta en una TABLA            -> canal de TABLA, propio y separado
  H4  un ADJETIVO entre el numero y su unidad            -> ventana de 0-2 palabras intermedias

🔴 El 6 de 8 de la 140 NO es la linea base: fue un resultado SIN PUNTUAR (`obligacion 145`).
"""
import os, re, json, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
P140 = os.path.join(AQUI, "..", "p140-formas")

def _carga(ruta, alias):
    spec = importlib.util.spec_from_file_location(alias, ruta)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

F140 = _carga(os.path.join(P140, "formas140.py"), "f140")

# ========================================================= H1: NORMALIZACION DE MARKDOWN
# `**Code**` y `Code` tienen que ser la misma palabra para una regla de adyacencia.
# Se quitan los marcadores de enfasis y los backticks; NO se toca el resto del texto, para que
# los controles negativos del articulado MIT sigan valiendo sobre el mismo contenido.
_EMF = re.compile(r'(\*\*|__|`)')
def normaliza(txt):
    return _EMF.sub('', txt)

# ========================================================= H4: ADJETIVO ENTRE NUMERO Y UNIDAD
# *«up to 50 **active** properties»*, *«fewer than 10 concurrent users»*.
UNIDAD = (r'(?:propert|room|unit|user|seat|booking|reservation|listing|host|employee|'
          r'developer|site|hotel|k\b|thousand|million|M\b|EUR|USD)')
INTERMEDIA = r'(?:\s+[A-Za-z][A-Za-z-]{2,14}){0,2}\s*'
_CABEZA = (r'\b(?:up\s+to|fewer\s+than|less\s+than|under|below|at\s+most|max(?:imum)?\s+of)'
           r'\s+\d[\d,.]*\s*(?:\+\s*)?')
# La forma ESTRECHA es la de la 140: numero PEGADO a su unidad. Dispara sin mas.
UMBRAL_ESTRECHO = re.compile(_CABEZA + UNIDAD, re.I)
# La forma ANCHA (H4) admite 1-2 palabras intermedias.
UMBRAL_ANCHO = re.compile(_CABEZA + INTERMEDIA + UNIDAD, re.I)

# 🔴 `141-D2`, IMPRESO POR UN CONTROL NEGATIVO ANTES DE ABRIR UN SOLO CUERPO.
# Ensanchar la ventana para dejar pasar el adjetivo convierte la regla de UMBRAL DE LICENCIA en
# una regla de «un numero cerca de un sustantivo»: el fixture
#   *«Our cluster scales to under 50 concurrent users per node for performance reasons»*
# no concede ni limita nada y disparaba `5_UMBRAL_DE_USO`. La 140, con la ventana ESTRECHA, no
# lo casaba -- es decir, la cuarta causa NO se arregla ensanchando, y ensanchar a secas habria
# metido un falso positivo nuevo mientras cerraba uno viejo.
# EL ARREGLO: la forma ANCHA exige un ANCLA DE LICENCIA en su entorno; la ESTRECHA no la pide,
# para no tocar el comportamiento que los 10 fixtures de la 140 ya acreditan.
ANCLA_LIC = re.compile(r'\b(licen[cs]\w*|free\s+for|commercial\s+(agreement|use|licen[cs]e)|'
                       r'subscription|paid\s+(tier|plan)|above\s+that|beyond\s+(that|this)|'
                       r'requires\s+a|contact\s+us|pricing|tarifa|plan\s+de\s+pago)\b', re.I)

def umbral_h4(txt):
    """Devuelve el match de umbral, con `141-D2` arreglado."""
    m = UMBRAL_ESTRECHO.search(txt)
    if m:
        return m
    m = UMBRAL_ANCHO.search(txt)
    if m and ANCLA_LIC.search(txt[max(0, m.start() - 160): m.end() + 160]):
        return m
    return None

# ========================================================= H3: EL CANAL DE TABLA
# Un reparto de licencia por tipo de artefacto escrito como TABLA markdown, no como frase.
# Dispara solo si >= 2 filas reparten y nombran >= 2 familias DISTINTAS: una tabla que habla de
# licencias en general (comparativa) no reparte nada y NO debe disparar.
ARTEFACTO_CEL = re.compile(r'^\s*\|?\s*[`*_]*\s*(code|source\s*code|software|library|data|dataset|'
                           r'content|documentation|docs|text|translations?|schemas?|templates?|'
                           r'media|images?|assets?|examples?|samples?)\b', re.I)
FAMILIA_CEL = re.compile(r'\b(AGPL-?3(?:\.0)?|LGPL-?3(?:\.0)?|GPL-?3(?:\.0)?|Apache[- ]?2(?:\.0)?|'
                         r'MIT|MPL-?2(?:\.0)?|BSD-?[23]-?Clause|CC[- ]?BY(?:-SA)?(?:[- ]?4\.0)?|'
                         r'CC0(?:-1\.0)?|OSL-?3(?:\.0)?|AFL-?3(?:\.0)?|BUSL-?1\.1|Elastic-?2\.0|'
                         r'EPL-?2\.0|PolyForm[\w-]*|proprietary|propietari[ao])\b', re.I)
# Una fila COMPARATIVA habla DE la licencia en vez de repartir con ella.
COMPARATIVA = re.compile(r'\b(copyleft|permissive|permisiva|weak|strong|compatible|compatibilidad|'
                         r'obligation|requirement|pros?|cons?|ventaja|desventaja|'
                         r'approved|aprobada|OSI|FSF)\b', re.I)

def canal_tabla(txt):
    """Devuelve (dispara, evidencia). H3 como canal PROPIO."""
    filas, fams = [], set()
    for ln in txt.splitlines():
        if ln.count("|") < 2:
            continue
        cuerpo = ln.strip().lstrip("|")
        if not ARTEFACTO_CEL.match(cuerpo):
            continue
        if COMPARATIVA.search(ln):          # fila comparativa: no reparte
            continue
        ms = FAMILIA_CEL.findall(ln)
        if ms:
            filas.append(ln.strip()[:90])
            fams.update(m.upper().replace(" ", "-") for m in ms)
    if len(filas) >= 2 and len(fams) >= 2:
        return True, " || ".join(filas[:2])
    return False, ""

# ========================================================= LA FORMA, v141
def forma141(txt_bruto):
    txt = normaliza(txt_bruto)                      # H1
    # -- 4 primero y a proposito (mismo orden DECLARADO que la 140)
    if (F140.FUTURO.search(txt) or F140.AHORA_NO.search(txt)) and not F140.PRECIO.search(txt):
        m = F140.FUTURO.search(txt) or F140.AHORA_NO.search(txt)
        return "4_ANUNCIO_DE_INTENCION", m.group(0)
    if F140.NO_COMERCIAL.search(txt) and F140.PRECIO.search(txt):
        return "3_NO_COMERCIAL_CON_TARIFA", (F140.NO_COMERCIAL.search(txt).group(0) + " + " +
                                             F140.PRECIO.search(txt).group(0))
    # -- 5 con H2 (plural, ya tolerado por los prefijos) y H4 (adjetivo intermedio)
    m = umbral_h4(txt) or F140.UMBRAL_REV.search(txt)
    if m:
        return "5_UMBRAL_DE_USO", m.group(0)
    # -- 6: reparto por tipo de artefacto -- primero el canal de FRASE, luego el de TABLA (H3)
    m = F140.ARTEFACTO.search(txt) or F140.ARTEFACTO2.search(txt)
    if m and F140.MIT_AVISO.search(txt[max(0, m.start() - 60): m.end() + 60]):
        m = None                                    # `140-D1`: el aviso MIT no es alcance
    if m and not F140.SUBARBOL.search(txt):
        return "6_PARTIDO_POR_TIPO_DE_ARTEFACTO", m.group(0)[:70]
    ok, ev = canal_tabla(txt)
    if ok and not F140.SUBARBOL.search(txt):
        return "6_PARTIDO_POR_TIPO_DE_ARTEFACTO", "TABLA: " + ev
    if F140.RELICENCIA.search(txt) and F140.COPYLEFT.search(txt):
        return "2_RELICENCIA_dual_offer", F140.RELICENCIA.search(txt).group(0)
    if F140.SUBARBOL.search(txt) and F140.RESTRICTIVO.search(txt):
        return "1_RESTRICTIVO_open_core", (F140.SUBARBOL.search(txt).group(0) + " + " +
                                           F140.RESTRICTIVO.search(txt).group(0))
    if F140.RELICENCIA.search(txt):
        return "2_RELICENCIA_dual_offer", F140.RELICENCIA.search(txt).group(0)
    return "0_SIN_FORMA", ""

# ========================================================= CONTROLES
# Los 10 fixtures de la 140 se reusan SIN TOCARLOS, mas 3 NEGATIVOS NUEVOS que exige el sobre.
NUEVOS = [
 ("NEG H3: tabla COMPARATIVA de licencias -> no reparte, SIN FORMA",
  "| Licence | Type | Notes |\n|---|---|---|\n| MIT | permissive | no copyleft obligation |\n"
  "| AGPL-3.0 | strong copyleft | network clause |\n", "0_SIN_FORMA"),
 ("NEG H1: articulado INTEGRO de la MIT con enfasis markdown -> SIN FORMA",
  "**MIT License**\n\nPermission is hereby granted, free of charge, to any person obtaining a copy "
  "of this **software** and associated **documentation** files (the \"Software\"), to deal in the "
  "Software without restriction. The above copyright notice shall be included in all copies or "
  "substantial portions of the Software.", "0_SIN_FORMA"),
 ("NEG H4: adjetivo entre numero y unidad en frase que NO reparte licencia -> SIN FORMA",
  "Our cluster scales to under 50 concurrent users per node for performance reasons. "
  "See the tuning guide.", "0_SIN_FORMA"),
]
POS_H3 = ("POS H3: reparto por tipo de artefacto escrito en TABLA",
          "## Licensing\n\n| Component | Licence |\n|---|---|\n| Code | Apache-2.0 |\n"
          "| Documentation | CC BY-SA 4.0 |\n", "6_PARTIDO_POR_TIPO_DE_ARTEFACTO")
POS_H4 = ("POS H4: adjetivo entre numero y unidad SI reparte",
          "Free for operators managing up to 50 active properties. Above that a commercial "
          "agreement is required.", "5_UMBRAL_DE_USO")
POS_H1 = ("POS H1: enfasis markdown partiendo la frase de reparto",
          "The **code** is licensed under Apache-2.0 while the **documentation** is licensed "
          "under CC BY-SA 4.0.", "6_PARTIDO_POR_TIPO_DE_ARTEFACTO")

def controles():
    print("=== CONTROLES DEL CLASIFICADOR v141, ANTES DE ABRIR UN SOLO CUERPO ===")
    mal = 0
    print("-- los 10 FIXTURES de la 140, REUSADOS SIN TOCARLOS --")
    for etq, txt, esp in F140.FIXTURES:
        got, _ = forma141(txt)
        ok = got == esp
        mal += not ok
        print(f"   [{'ok' if ok else 'FALLO'}] {etq[:62]:62s} -> {got}")
    print("-- 3 NEGATIVOS NUEVOS que exige el sobre --")
    for etq, txt, esp in NUEVOS:
        got, _ = forma141(txt)
        ok = got == esp
        mal += not ok
        print(f"   [{'ok' if ok else 'FALLO'}] {etq[:62]:62s} -> {got}")
    print("-- 3 POSITIVOS de las causas arregladas (un negativo solo es control si algo POSITIVO pasa a su lado: `140-D2`/`89-D2`) --")
    for etq, txt, esp in (POS_H1, POS_H3, POS_H4):
        got, _ = forma141(txt)
        ok = got == esp
        mal += not ok
        print(f"   [{'ok' if ok else 'FALLO'}] {etq[:62]:62s} -> {got}")
    tot = len(F140.FIXTURES) + len(NUEVOS) + 3
    print(f"\n   {tot - mal}/{tot} controles pasan" + ("" if not mal else f"  🔴 {mal} FALLAN"))
    return mal

def main():
    if controles():
        print("\nCONTROLES FALLAN -> no se lee ni un cuerpo."); return 1
    D = os.path.join(AQUI, "..", "..", "pasada140_recortes")
    por_repo, filas = {}, []
    for n in sorted(os.listdir(D)):
        txt = open(os.path.join(D, n), encoding="utf-8", errors="replace").read()
        slug_f = n.split("__")[0]
        slug = next((k for k in F140.MANO if k.replace("/", "_") == slug_f), slug_f)
        fm, ev = forma141(txt)
        fm140, _ = F140.forma(txt)
        filas.append({"repo": slug, "fichero": n.split("__")[-1], "forma141": fm,
                      "forma140": fm140, "evidencia": ev[:80]})
        prev = por_repo.get(slug)
        if prev is None or (fm != "0_SIN_FORMA" and (prev == "0_SIN_FORMA" or fm < prev)):
            por_repo[slug] = fm
    print("\n=== `141-P2`: LA FORMA POR CODIGO (v141) CONTRA LA ASIGNACION A MANO DE LA 139 ===")
    print("%-38s %-33s %-33s %s" % ("repo", "v141", "a mano (139)", ""))
    ac = 0
    for slug in sorted(F140.MANO):
        c, m = por_repo.get(slug, "(sin cuerpo)"), F140.MANO[slug]
        ok = c == m; ac += ok
        print("%-38s %-33s %-33s %s" % (slug[:38], c, m, "COINCIDE" if ok else "DISCREPA"))
    print(f"\n  COINCIDENCIA v141: {ac} de {len(F140.MANO)}   (sellado: 7 · ACIERTO [6,8] · REFUTADA <=4)")
    print(f"  (la 140 con H1+H2+H3 llego a 6 SIN PUNTUAR; su clasificador publicado dio 3)")
    print("\n=== CUERPO A CUERPO: donde v141 cambia respecto de v140 ===")
    for x in filas:
        if x["forma141"] != x["forma140"]:
            print(f"   {x['repo'][:30]:30s} {x['fichero'][:26]:26s} {x['forma140']} -> {x['forma141']}")
            if x["evidencia"]: print(f"       evidencia: {x['evidencia']}")
    json.dump({"filas": filas, "por_repo": por_repo, "coincidencia": ac,
               "mano_139": F140.MANO}, open(os.path.join(AQUI, "formas141.json"), "w"),
              indent=1, ensure_ascii=False)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
