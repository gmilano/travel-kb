#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 140 -- `140-P1` y `140-P2`: los 10 cuerpos de recorte, LEIDOS POR CODIGO.

La nominacion 2 de la 140 dice literal: *«Esta pasada supo DONDE estan los ficheros; no leyo
las 8 formas con un instrumento, las leyo a mano»*. Esto es el instrumento.

DOS COSAS DISTINTAS, Y SE MIDEN POR SEPARADO:

  `140-P1`  que devuelve `lector_concesion_v9` -- un lector de CONCESION -- cuando se le da
            un documento que NO concede: un LICENSING.md es un ENRUTADOR y un COMMERCIAL.md
            es una LISTA DE PRECIOS.
  `140-P2`  la FORMA del recorte, asignada por un clasificador propio.

🔴 LAS REGLAS DE LAS SEIS FORMAS SE ESCRIBEN AQUI, ANTES DE CORRER NADA, Y NO SE TOCAN DESPUES
DE VER EL RESULTADO (`obligacion 145` / `Patron 280`). Si un arreglo mueve el numero hacia la
prediccion, el numero nuevo se publica SIN PUNTUAR.

🔴 `138-D5` / `89-P1` de retail: `OTRA` es CLASE RESIDUAL. Se cuenta aparte y NO suma aciertos.
🔴 LA TRAMPA QUE LA NOMINACION DECLARA: la forma 4 (ANUNCIO DE INTENCION) **no es un recorte**.
   Lleva control POSITIVO propio y se imprime antes del veredicto.
"""
import os, re, sys, json, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
COMPOSE = os.path.abspath(os.path.join(AQUI, "..", ".."))

def _carga(ruta, alias):
    sp = importlib.util.spec_from_file_location(alias, ruta)
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
V9 = _carga(os.path.join(COMPOSE, "lector_concesion_v9.py"), "V9")

# =================================================================== LAS SEIS FORMAS
# Cada forma = (nombre, señal OBLIGATORIA, señal de APOYO). Una forma dispara solo si la
# obligatoria casa; la de apoyo desempata entre formas que comparten vocabulario.

FUTURO = re.compile(r'\b(we\s+(plan|intend)\s+to|will\s+be\s+(released|licen[cs]ed|published)'
                    r'|is\s+(planned|intended)|in\s+a\s+future\s+release|not\s+yet\s+(decided|final)'
                    r'|to\s+be\s+determined|\bTBD\b|roadmap|under\s+consideration'
                    r'|may\s+(be\s+)?(offer|offered|introduce|introduced))\b', re.I)
AHORA_NO = re.compile(r'\b(no\s+commercial\s+licen[cs]e\s+is\s+(currently\s+)?(offered|available)'
                      r'|there\s+is\s+(currently\s+)?no\s+(paid|commercial)'
                      r'|nothing\s+(here\s+)?is\s+for\s+sale)\b', re.I)

RELICENCIA = re.compile(r'\b(alternative\s+licen[cs]e|commercial\s+licen[cs]e\s+(is\s+)?available'
                        r'|re-?licen[cs]\w*|dual[- ]licen[cs]\w*|licen[cs]ed\s+under\s+either'
                        r'|without\s+the\s+(copyleft|AGPL|GPL)\s+obligation'
                        r'|exemption\s+from\s+the\s+(AGPL|GPL)'
                        r'|contact\s+(us|the\s+author)[^.\n]{0,60}(commercial|proprietary|licen[cs]e))\b', re.I)
COPYLEFT = re.compile(r'\b(AGPL|GPL|Affero|copyleft)\b', re.I)

PRECIO = re.compile(r'(?:[€$£]\s?\d|\b\d+\s?(?:EUR|USD|GBP)\b|\bEUR\s?\d|\bUSD\s?\d'
                    r'|\bper\s+(month|year|seat|user|instance|property|room)\b)', re.I)
NO_COMERCIAL = re.compile(r'\b(non-?commercial|PolyForm\s+Noncommercial|not\s+for\s+commercial\s+use'
                          r'|commercial\s+use\s+(is\s+)?(prohibited|not\s+permitted|requires))\b', re.I)

UMBRAL = re.compile(r'\b(?:up\s+to|fewer\s+than|less\s+than|under|below|at\s+most|max(?:imum)?\s+of)'
                    r'\s+\d[\d,.]*\s*(?:\+\s*)?'
                    r'(?:propert|room|unit|user|seat|booking|reservation|listing|host|employee|'
                    r'developer|site|hotel|k\b|thousand|million|M\b|EUR|USD)', re.I)
UMBRAL_REV = re.compile(r'\b(?:annual\s+)?(?:gross\s+)?revenue[^.\n]{0,40}'
                        r'(?:below|under|less\s+than|up\s+to)\s*[€$£]?\s?\d', re.I)

RUTA = re.compile(r'(?:^|[\s`(])((?:[\w.-]+/){1,}[\w.*-]*)', re.M)
SUBARBOL = re.compile(r'\b(ee/|enterprise/|src/commercial|/enterprise|packages/enterprise'
                      r'|modules?/|plugins?/|addons?/)', re.I)
RESTRICTIVO = re.compile(r'\b(BUSL|Business\s+Source|Enterprise\s+(Edition|License)|not\s+licen[cs]ed'
                         r'|proprietary|all\s+rights\s+reserved|Additional\s+Use\s+Grant)\b', re.I)

# 🔴 `140-D1`, IMPRESO POR UN CONTROL NEGATIVO ANTES DE ABRIR UN SOLO CUERPO, y es `137-D2`
# otra vez: la primera version exigia solo `software ... and ... documentation`, y eso es
# LITERAL el aviso de permiso de la MIT -- *«this software and associated documentation files
# (the "Software"), to deal in the Software»*. Un barrido de alcance escrito contra la prosa
# cuenta el ARTICULADO de las dos licencias permisivas mas comunes de esta KB. La leccion se
# compro en la 137 y se volvio a pagar aqui.
# EL ARREGLO: la conjuncion suelta NO cuenta. El segundo tipo de artefacto tiene que llevar
# su PROPIO verbo de concesion al lado, y el aviso MIT va como NEGACION explicita.
MIT_AVISO = re.compile(r'software\s+and\s+associated\s+documentation\s+files'
                       r'|copies\s+or\s+substantial\s+portions\s+of\s+the\s+software', re.I)
ARTEFACTO = re.compile(r'\b(code|source\s+code|software)\b[^.\n]{0,80}'
                       r'\b(?:and|while|whereas|but)\b[^.\n]{0,80}'
                       r'\b(data|dataset|content|documentation|docs|text|translations?|'
                       r'schemas?|templates?|media|images?)\b[^.\n]{0,60}'
                       r'\b(?:is|are)\s+(?:licen[cs]ed|released|distributed|covered)\b', re.I)
ARTEFACTO2 = re.compile(r'\b(?:the\s+)?(data|dataset|content|documentation|docs|translations?|'
                        r'schemas?|templates?|media)\b[^.\n]{0,60}\b(?:is|are)\s+licen[cs]ed\s+under', re.I)

def forma(txt):
    """Devuelve (forma, evidencia). Orden de prioridad DECLARADO, no descubierto."""
    # -- 4 primero y a proposito: un anuncio de intencion NO es un recorte, y si se evalua
    #    el ultimo lo captura cualquier otra regla por vocabulario compartido.
    if (FUTURO.search(txt) or AHORA_NO.search(txt)) and not PRECIO.search(txt):
        m = FUTURO.search(txt) or AHORA_NO.search(txt)
        return "4_ANUNCIO_DE_INTENCION", m.group(0)
    # -- 3: prohibe lo comercial Y pone tarifa
    if NO_COMERCIAL.search(txt) and PRECIO.search(txt):
        return "3_NO_COMERCIAL_CON_TARIFA", (NO_COMERCIAL.search(txt).group(0) + " + " +
                                             PRECIO.search(txt).group(0))
    # -- 5: umbral numerico de uso
    m = UMBRAL.search(txt) or UMBRAL_REV.search(txt)
    if m:
        return "5_UMBRAL_DE_USO", m.group(0)
    # -- 6: reparto por TIPO DE ARTEFACTO (no por ruta)
    m = ARTEFACTO.search(txt) or ARTEFACTO2.search(txt)
    if m and MIT_AVISO.search(txt[max(0, m.start() - 60): m.end() + 60]):
        m = None                                    # `140-D1`: el aviso MIT no es alcance
    if m and not SUBARBOL.search(txt):
        return "6_PARTIDO_POR_TIPO_DE_ARTEFACTO", m.group(0)[:70]
    # -- 2: ofrece salir del copyleft
    if RELICENCIA.search(txt) and COPYLEFT.search(txt):
        return "2_RELICENCIA_dual_offer", RELICENCIA.search(txt).group(0)
    # -- 1: recorta un SUBARBOL del arbol abierto
    if SUBARBOL.search(txt) and RESTRICTIVO.search(txt):
        return "1_RESTRICTIVO_open_core", (SUBARBOL.search(txt).group(0) + " + " +
                                           RESTRICTIVO.search(txt).group(0))
    if RELICENCIA.search(txt):
        return "2_RELICENCIA_dual_offer", RELICENCIA.search(txt).group(0)
    return "0_SIN_FORMA", ""

# =================================================================== CONTROLES
FIXTURES = [
 ("POS forma 4 (la trampa de la nominacion)",
  "Licensing. This project is MIT today. We plan to offer a commercial support tier in a future "
  "release; the terms are to be determined.", "4_ANUNCIO_DE_INTENCION"),
 ("POS forma 3",
  "This software is licensed under the PolyForm Noncommercial License 1.0.0. Commercial licences "
  "start at EUR 500 per month.", "3_NO_COMERCIAL_CON_TARIFA"),
 ("POS forma 5",
  "Free for operators managing up to 50 properties. Above that a commercial agreement is required.",
  "5_UMBRAL_DE_USO"),
 ("POS forma 6",
  "The source code is licensed under Apache-2.0, while the data and documentation are licensed "
  "under CC-BY-SA-4.0.", "6_PARTIDO_POR_TIPO_DE_ARTEFACTO"),
 ("POS forma 2",
  "This program is distributed under the GNU AGPL v3. An alternative licence is available for "
  "organisations that cannot accept the copyleft obligation.", "2_RELICENCIA_dual_offer"),
 ("POS forma 1",
  "All files outside src/commercial are Apache-2.0. Files under src/commercial are licensed "
  "under the Business Source License 1.1 with Additional Use Grant: None.",
  "1_RESTRICTIVO_open_core"),
 # -- NEGATIVOS, al lado de los positivos (`89-D2`)
 ("NEG articulado MIT integro -> SIN FORMA",
  "MIT License\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of "
  "this software and associated documentation files (the \"Software\"), to deal in the Software "
  "without restriction. The above copyright notice and this permission notice shall be included "
  "in all copies or substantial portions of the Software.", "0_SIN_FORMA"),
 ("NEG aviso MIT con 'data' detras -> SIN FORMA",
  "MIT License. Permission is hereby granted to deal in this software and associated "
  "documentation files, including the sample data, which is licensed under the same terms.",
  "0_SIN_FORMA"),
 ("NEG fichero vacio -> SIN FORMA", "", "0_SIN_FORMA"),
 ("NEG prosa sobre licencias -> SIN FORMA",
  "The AGPL is a copyleft licence widely used in the industry.", "0_SIN_FORMA"),
]

def controles():
    mal = 0
    print("=== CONTROLES DEL CLASIFICADOR DE FORMA (antes de abrir un solo cuerpo) ===")
    for et, txt, esp in FIXTURES:
        got, ev = forma(txt)
        ok = got == esp
        mal += (not ok)
        print("  %-44s -> %-32s %s" % (et, got, "OK" if ok else "FALLA (esperaba %s)" % esp))
    pos = sum(1 for e, _, x in FIXTURES if x != "0_SIN_FORMA")
    print("  %d controles: %d POSITIVOS + %d negativos -> %s"
          % (len(FIXTURES), pos, len(FIXTURES) - pos,
             "TODOS PASAN" if not mal else "%d FALLAN" % mal))
    return mal

# 139 asigno las formas A MANO. Esto es su asignacion, copiada de
# `compose/pasada139_recorte.json` -> `FORMAS_DEL_RECORTE`, para comparar.
MANO = {
 "medusajs/medusa": "1_RESTRICTIVO_open_core",
 "sensepraxis/fangmanle-ai-native-pms": "1_RESTRICTIVO_open_core",
 "MRJonam91/eu261-claim": "2_RELICENCIA_dual_offer",
 "alexgoldhoorn/legal-eta": "2_RELICENCIA_dual_offer",
 "MikkoParkkola/trvl": "3_NO_COMERCIAL_CON_TARIFA",
 "aks129/HealthClawGuardrails": "4_ANUNCIO_DE_INTENCION",
 "ivannikolovbg/repull-channel-manager": "5_UMBRAL_DE_USO",
 "MRJonam91/OpenBureaucracy": "6_PARTIDO_POR_TIPO_DE_ARTEFACTO",
}

def main():
    if controles():
        print("\nCONTROLES FALLAN -> no se lee ni un cuerpo."); return 1
    print()
    p, f = V9.autotest()
    print("=== CONTROLES DE `lector_concesion_v9` === %d/%d pasan" % (p - len(f), p))
    for x in f: print("  FALLO:", x)
    if f:
        print("\nCONTROLES DE v9 FALLAN -> no se lee ni un cuerpo."); return 1
    print()

    D = os.path.join(COMPOSE, "pasada140_recortes")
    filas, por_repo = [], {}
    for n in sorted(os.listdir(D)):
        txt = open(os.path.join(D, n), encoding="utf-8", errors="replace").read()
        slug_f, rama, fich = n.split("__")
        slug = slug_f.replace("_", "/", 1) if slug_f.count("_") else slug_f
        # el owner puede llevar guion bajo; se reconstruye contra la lista conocida
        for k in MANO:
            if k.replace("/", "_") == slug_f: slug = k
        r = V9.analiza9(txt)
        fm, ev = forma(txt)
        filas.append({"repo": slug, "rama": rama, "fichero": fich, "bytes": len(txt.encode()),
                      "familia_EFECTIVA": r["familia_EFECTIVA"], "via": r["via_EFECTIVA"],
                      "concede_v9": bool(r.get("CONCEDE")),
                      "articulado": r["articulado_presente"],
                      "forma": fm, "evidencia": ev})
        # por repo se queda la forma MAS fuerte (la de menor indice que no sea 0)
        prev = por_repo.get(slug)
        if prev is None or (fm != "0_SIN_FORMA" and (prev == "0_SIN_FORMA" or fm < prev)):
            por_repo[slug] = fm

    print("=== `140-P1`: QUE DEVUELVE UN LECTOR DE CONCESION ANTE UN DOCUMENTO QUE NO CONCEDE ===")
    print("%-38s %-24s %-13s %-11s %s" % ("fichero", "repo", "familia_v9", "via", "art?"))
    otra = 0
    for x in filas:
        if x["familia_EFECTIVA"] == "OTRA": otra += 1
        print("%-38s %-24s %-13s %-11s %s"
              % (x["fichero"][:38], x["repo"].split("/")[-1][:24], x["familia_EFECTIVA"],
                 x["via"][:11], "si" if x["articulado"] else "no"))
    print("\n  `OTRA` (clase RESIDUAL, se cuenta aparte y NO suma aciertos): %d de %d" % (otra, len(filas)))

    print("\n=== `140-P2`: LA FORMA, ASIGNADA POR CODIGO, CONTRA LA ASIGNACION A MANO DE LA 139 ===")
    print("%-38s %-34s %-34s %s" % ("repo", "codigo (140)", "a mano (139)", ""))
    de_acuerdo = 0
    for slug in sorted(MANO):
        c, m = por_repo.get(slug, "(sin cuerpo)"), MANO[slug]
        ok = c == m
        de_acuerdo += ok
        print("%-38s %-34s %-34s %s" % (slug[:38], c, m, "COINCIDE" if ok else "DISCREPA"))
    print("\n  COINCIDENCIA: %d de %d" % (de_acuerdo, len(MANO)))

    json.dump({"filas": filas, "por_repo": por_repo, "mano_139": MANO,
               "OTRA": otra, "n_cuerpos": len(filas), "coincidencia": de_acuerdo},
              open(os.path.join(AQUI, "formas140.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
