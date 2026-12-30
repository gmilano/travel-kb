#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`142-P2` y `142-P3` — CERO RED. Bares sellados en `predictions_pasada142.md`.

`142-P2`: H4 con ancla de FRASE (no de ventana de +-160 caracteres) y los 10 CUERPOS REALES
          DENTRO del conjunto de controles. Bar: coincidencia [6,8] ACIERTO / [0,5] REFUTADA.
`142-P3`: el canal de TABLA, BILINGUE (`141-D4`). Bar sobre la GANANCIA: >=2 ACIERTO.

🔴 El 4 de la 141 NO es la linea base (`obligacion 145`): es un resultado YA PUNTUADO.
"""
import os, re, json, importlib.util

AQUI = os.path.dirname(os.path.abspath(__file__))
P140 = os.path.join(AQUI, "..", "p140-formas")
P141 = os.path.join(AQUI, "..", "p141-contradiccion")
CUERPOS = os.path.join(AQUI, "..", "..", "pasada140_recortes")

def _carga(ruta, alias):
    spec = importlib.util.spec_from_file_location(alias, ruta)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

F140 = _carga(os.path.join(P140, "formas140.py"), "f140")
F141 = _carga(os.path.join(P141, "formas141.py"), "f141")

# ===================================================== `142-P2`: H4 CON ANCLA DE FRASE
# La 141 exigia el ancla de licencia dentro de una VENTANA de +-160 caracteres y `141-D3` midio
# que esa ventana deja fuera un cuerpo real. El sobre de la 142 sella el cambio: el numero y su
# unidad tienen que estar en la MISMA FRASE que la palabra de licencia.
# Frase = trozo cortado por `.` `;` `:` salto de linea o barra de celda de tabla `|`.
_CORTE = re.compile(r'[.;:\n|]')

def frases(txt):
    """Devuelve (inicio, fin, texto) de cada frase."""
    out, ini = [], 0
    for m in _CORTE.finditer(txt):
        if m.start() > ini:
            out.append((ini, m.start(), txt[ini:m.start()]))
        ini = m.end()
    if ini < len(txt):
        out.append((ini, len(txt), txt[ini:]))
    return out

def umbral_h4_frase(txt):
    """H4 con ANCLA DE FRASE. La forma ESTRECHA (numero pegado a su unidad) sigue
    disparando sin ancla, para no tocar lo que los 10 fixtures de la 140 ya acreditan."""
    m = F141.UMBRAL_ESTRECHO.search(txt)
    if m:
        return m, "ESTRECHA"
    m = F141.UMBRAL_ANCHO.search(txt)
    if not m:
        return None, ""
    for ini, fin, frase in frases(txt):
        if ini <= m.start() < fin and F141.ANCLA_LIC.search(frase):
            return m, "ANCHA+FRASE"
    return None, ""

# ===================================================== `142-P3`: EL CANAL DE TABLA, BILINGUE
# `141-D4`: `ARTEFACTO_CEL` exige que el tipo de artefacto este en INGLES y AL PRINCIPIO de la
# celda. `MRJonam91/OpenBureaucracy` escribe `Codice sorgente / Source code`. La 140 ya habia
# medido que ese fichero es bilingue (`140-D3`) y el canal nuevo volvio a asumir ingles.
ARTEFACTO_VOC = (
    # ingles (el de la 141, sin tocar)
    r'code|source\s*code|software|library|data|dataset|content|documentation|docs|text|'
    r'translations?|schemas?|templates?|media|images?|assets?|examples?|samples?|'
    # italiano
    r'codice(?:\s+sorgente)?|documentazione|dati|contenut[oi]|immagini|schemi(?:\s+e\s+\w+)*|'
    r'librer[ií]a|modelli|testo|traduzioni|material[ei]|'
    # espanol
    r'c[oó]digo(?:\s+fuente)?|documentaci[oó]n|datos|contenidos?|im[aá]genes|esquemas?|'
    r'plantillas?|texto|traducciones|biblioteca|ejemplos?|activos|'
    # portugues
    r'c[oó]digo[- ]fonte|documenta[cç][aã]o|dados|conte[uú]dos?|imagens|esquemas?|modelos?|'
    r'textos?|tradu[cç][oõ]es|exemplos?|'
    # frances / aleman (baratos de anadir y el corpus de la flota los tiene)
    r'code\s+source|documentation|donn[eé]es|contenus?|quellcode|dokumentation|daten|inhalte'
)
# El ancla BILINGUE: la celda puede traer `<idioma> / <ingles>` o `<ingles> / <idioma>`, en
# CUALQUIER ORDEN, y basta con que UNA de las partes separadas por `/` nombre un artefacto.
_VOC = re.compile(r'^\s*[`*_]*\s*(?:' + ARTEFACTO_VOC + r')\b', re.I)

def celda_artefacto_bilingue(cuerpo):
    """True si ALGUNA de las partes separadas por `/` nombra un tipo de artefacto."""
    primera = cuerpo.split("|")[0]
    for parte in primera.split("/"):
        if _VOC.match(parte.strip()):
            return True
    return False

def celda_artefacto_141(cuerpo):
    """El ancla de la 141: ingles, anclado al principio de la celda entera."""
    return bool(F141.ARTEFACTO_CEL.match(cuerpo))

def censo_celdas_tipo(txt):
    """Denominador + las dos mediciones, sobre el MISMO conjunto de filas candidatas."""
    cand = hoy = bil = 0
    ej_bil, ej_hoy = [], []
    for ln in txt.splitlines():
        if ln.count("|") < 2:
            continue
        cuerpo = ln.strip().lstrip("|")
        if re.match(r'^[\s|:-]+$', ln):          # fila separadora de markdown
            continue
        cand += 1
        if celda_artefacto_141(cuerpo):
            hoy += 1; ej_hoy.append(cuerpo.split("|")[0].strip()[:42])
        if celda_artefacto_bilingue(cuerpo):
            bil += 1; ej_bil.append(cuerpo.split("|")[0].strip()[:42])
    return cand, hoy, bil, ej_hoy, ej_bil

def canal_tabla_bilingue(txt):
    filas, fams = [], set()
    for ln in txt.splitlines():
        if ln.count("|") < 2:
            continue
        cuerpo = ln.strip().lstrip("|")
        if not celda_artefacto_bilingue(cuerpo):
            continue
        if F141.COMPARATIVA.search(ln):
            continue
        ms = F141.FAMILIA_CEL.findall(ln)
        if ms:
            filas.append(ln.strip()[:90])
            fams.update(m.upper().replace(" ", "-") for m in ms)
    if len(filas) >= 2 and len(fams) >= 2:
        return True, " || ".join(filas[:2])
    return False, ""

# ===================================================== LA FORMA, v142
def forma142(txt_bruto):
    txt = F141.normaliza(txt_bruto)
    if (F140.FUTURO.search(txt) or F140.AHORA_NO.search(txt)) and not F140.PRECIO.search(txt):
        m = F140.FUTURO.search(txt) or F140.AHORA_NO.search(txt)
        return "4_ANUNCIO_DE_INTENCION", m.group(0)
    if F140.NO_COMERCIAL.search(txt) and F140.PRECIO.search(txt):
        return "3_NO_COMERCIAL_CON_TARIFA", (F140.NO_COMERCIAL.search(txt).group(0) + " + " +
                                             F140.PRECIO.search(txt).group(0))
    m, via = umbral_h4_frase(txt)
    if not m:
        m2 = F140.UMBRAL_REV.search(txt)
        if m2:
            m, via = m2, "UMBRAL_REV"
    if m:
        return "5_UMBRAL_DE_USO", f"[{via}] " + m.group(0)
    m = F140.ARTEFACTO.search(txt) or F140.ARTEFACTO2.search(txt)
    if m and F140.MIT_AVISO.search(txt[max(0, m.start() - 60): m.end() + 60]):
        m = None
    if m and not F140.SUBARBOL.search(txt):
        return "6_PARTIDO_POR_TIPO_DE_ARTEFACTO", m.group(0)[:70]
    ok, ev = canal_tabla_bilingue(txt)
    if ok and not F140.SUBARBOL.search(txt):
        return "6_PARTIDO_POR_TIPO_DE_ARTEFACTO", "TABLA-BILINGUE: " + ev
    if F140.RELICENCIA.search(txt) and F140.COPYLEFT.search(txt):
        return "2_RELICENCIA_dual_offer", F140.RELICENCIA.search(txt).group(0)
    if F140.SUBARBOL.search(txt) and F140.RESTRICTIVO.search(txt):
        return "1_RESTRICTIVO_open_core", (F140.SUBARBOL.search(txt).group(0) + " + " +
                                           F140.RESTRICTIVO.search(txt).group(0))
    if F140.RELICENCIA.search(txt):
        return "2_RELICENCIA_dual_offer", F140.RELICENCIA.search(txt).group(0)
    return "0_SIN_FORMA", ""

# ===================================================== CONTROLES
# `142` exige, ademas de los 16 sinteticos de la 141 SIN TOCAR, los 10 CUERPOS REALES dentro del
# conjunto de controles (`141-D3`: 16/16 sinteticos no ven el intercambio precision/recall).
NEG_MIT_INTEGRO = (
 "NEG: articulado INTEGRO de la MIT -> ninguna forma",
 """MIT License

Copyright (c) 2026 Example

Permission is hereby granted, free of charge, to any person obtaining a copy of this software
and associated documentation files (the "Software"), to deal in the Software without
restriction, including without limitation the rights to use, copy, modify, merge, publish,
distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the
Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or
substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED.""",
 "0_SIN_FORMA")

def cuerpos_reales():
    out = {}
    for n in sorted(os.listdir(CUERPOS)):
        out[n] = open(os.path.join(CUERPOS, n), encoding="utf-8", errors="replace").read()
    return out

def controles():
    mal = 0
    print("=== CONTROLES v142, IMPRESOS ANTES DE PUNTUAR ===")
    print("-- los 16 SINTETICOS de la 141, REUSADOS SIN TOCARLOS --")
    sint = list(F140.FIXTURES) + list(F141.NUEVOS) + [F141.POS_H1, F141.POS_H3, F141.POS_H4]
    for etq, txt, esp in sint:
        got, _ = forma142(txt); ok = got == esp; mal += not ok
        print(f"   [{'ok' if ok else 'FALLO'}] {etq[:60]:60s} -> {got}")
    print("-- NEGATIVO nuevo: articulado integro de la MIT --")
    etq, txt, esp = NEG_MIT_INTEGRO
    got, _ = forma142(txt); ok = got == esp; mal += not ok
    print(f"   [{'ok' if ok else 'FALLO'}] {etq[:60]:60s} -> {got}")
    print("-- POSITIVO de CUERPO REAL para H4 (`141-D3`): repull-channel-manager --")
    cr = cuerpos_reales()
    k = "ivannikolovbg_repull-channel-manager__main__COMMERCIAL.md"
    got, ev = forma142(cr[k]); ok = got == "5_UMBRAL_DE_USO"; mal += not ok
    print(f"   [{'ok' if ok else 'FALLO'}] {k[:60]:60s} -> {got}  {ev[:50]}")
    print("-- los 10 CUERPOS REALES, dentro del conjunto de controles: NINGUNO puede caer en"
          " `0_SIN_FORMA`, porque los 10 son ficheros de RECORTE --")
    sinforma = 0
    for n, txt in cr.items():
        got, _ = forma142(txt)
        if got == "0_SIN_FORMA":
            sinforma += 1
            print(f"   [FALLO] {n[:60]:60s} -> 0_SIN_FORMA")
    mal += sinforma
    if not sinforma:
        print(f"   [ok] los {len(cr)} cuerpos reales devuelven una forma")
    tot = len(sint) + 1 + 1 + len(cr)
    print(f"\n   {tot - mal}/{tot} controles pasan" + ("" if not mal else f"   🔴 {mal} FALLAN"))
    return mal

def main():
    mal = controles()
    cr = cuerpos_reales()

    print("\n=== `142-P3`: EL CANAL DE TABLA, BILINGUE — denominador y ganancia ===")
    tot_c = tot_h = tot_b = 0
    for n, txt in sorted(cr.items()):
        cand, hoy, bil, ejh, ejb = censo_celdas_tipo(txt)
        tot_c += cand; tot_h += hoy; tot_b += bil
        if cand:
            print(f"   {n[:56]:56s} filas={cand:2d}  ancla141={hoy}  bilingue={bil}"
                  + (f"   nuevas: {[e for e in ejb if e not in ejh]}" if bil > hoy else ""))
    gan = tot_b - tot_h
    print(f"\n   DENOMINADOR (filas de tabla candidatas en los 10 cuerpos): {tot_c}")
    print(f"   casan con el ancla de la 141 (ingles, al principio): {tot_h}")
    print(f"   casan con el ancla BILINGUE:                         {tot_b}")
    print(f"   GANANCIA = {gan}      (sellado: 9 contra 6 · ACIERTO >=2 · REFUTADA [0,1] · negativa ⇒ REFUTADA+defecto)")

    print("\n=== `142-P2`: LA FORMA POR CODIGO (v142, H4 con ancla de FRASE) CONTRA LA MANO DE LA 139 ===")
    por_repo, filas = {}, []
    for n, txt in sorted(cr.items()):
        slug_f = n.split("__")[0]
        slug = next((k for k in F140.MANO if k.replace("/", "_") == slug_f), slug_f)
        fm, ev = forma142(txt)
        fm141, _ = F141.forma141(txt)
        filas.append({"repo": slug, "fichero": n.split("__")[-1], "forma142": fm,
                      "forma141": fm141, "evidencia": ev[:80]})
        prev = por_repo.get(slug)
        if prev is None or (fm != "0_SIN_FORMA" and (prev == "0_SIN_FORMA" or fm < prev)):
            por_repo[slug] = fm
    print("%-38s %-33s %-33s %s" % ("repo", "v142", "a mano (139)", ""))
    ac = 0
    for slug in sorted(F140.MANO):
        c, m = por_repo.get(slug, "(sin cuerpo)"), F140.MANO[slug]
        ok = c == m; ac += ok
        print("%-38s %-33s %-33s %s" % (slug[:38], c, m, "COINCIDE" if ok else "DISCREPA"))
    print(f"\n   COINCIDENCIA v142: {ac} de {len(F140.MANO)}"
          f"   (sellado: 6 · ACIERTO [6,8] · REFUTADA [0,5])")
    print(f"   (la 141 PUNTUO 4; ese 4 NO es la linea base de este bar: `obligacion 145`)")

    print("\n=== CUERPO A CUERPO: donde v142 cambia respecto de v141 ===")
    cambios = 0
    for x in filas:
        if x["forma142"] != x["forma141"]:
            cambios += 1
            print(f"   {x['repo'][:30]:30s} {x['fichero'][:26]:26s} {x['forma141']} -> {x['forma142']}")
            if x["evidencia"]: print(f"       evidencia: {x['evidencia']}")
    if not cambios:
        print("   ninguno")

    json.dump({"controles_fallan": mal, "coincidencia_142": ac, "mano_139": F140.MANO,
               "filas": filas, "p3": {"denominador": tot_c, "ancla141": tot_h,
                                      "bilingue": tot_b, "ganancia": gan}},
              open(os.path.join(AQUI, "formas142.json"), "w"), indent=1, ensure_ascii=False)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
