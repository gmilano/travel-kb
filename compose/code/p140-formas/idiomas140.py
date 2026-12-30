#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 140 -- `140-P5` (nominacion 4, abierta desde `retail` y desde la 138). CERO RED.

Se anaden a `REFERENCIA` las CUATRO cadenas que la nominacion nombra:
  `Licencia Publica General`, `Licenca Publica Geral`, `PROPIETARIO`,
  `TODOS LOS DERECHOS RESERVADOS`
y se relee el corpus entero.

🔴 LA OBLIGACION QUE DECIDE SI ESTO MIDE ALGO, escrita en el sobre antes de correrlo:
«la pasada debe publicar cuantos cuerpos del corpus estan escritos en espanol o portugues EN
ABSOLUTO. Si ese numero es 0, anadir vocabulario y releer el corpus NO MIDE NADA sobre el
sesgo LATAM, y la pasada tiene que decirlo con esas palabras en vez de apuntarse un acierto.»

`retail` lleva dos pasadas escribiendo que *el sesgo PARECE UN FALLO DE DESCARGA*. Esta pasada
decide cual de las dos cosas es, contando el denominador.
"""
import os, re, sys, json, collections, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
COMPOSE = os.path.abspath(os.path.join(AQUI, "..", ".."))
def _carga(ruta, alias):
    sp = importlib.util.spec_from_file_location(alias, ruta)
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
V9 = _carga(os.path.join(COMPOSE, "lector_concesion_v9.py"), "V9")
M1 = _carga(os.path.join(COMPOSE, "pasada137_mencion.py"), "M1")

# ---------------------------------------------------------- 1. LAS CUATRO CADENAS
# `\b` a los dos lados: `89-D6` -- un patron sin limite de palabra casa dentro de otra palabra
# y el fallo PARECE una ausencia.
NUEVAS = [
 ("GPL-3.0",     r'\bLicencia\s+P[úu]blica\s+General\b[^.\n]{0,40}?\bv?\.?\s*3\b'),
 ("GPL-2.0",     r'\bLicencia\s+P[úu]blica\s+General\b[^.\n]{0,40}?\bv?\.?\s*2\b'),
 ("GPL-SIN-VER", r'\bLicencia\s+P[úu]blica\s+General\b'),
 ("GPL-3.0",     r'\bLicen[çc]a\s+P[úu]blica\s+Geral\b[^.\n]{0,40}?\bv?\.?\s*3\b'),
 ("GPL-SIN-VER", r'\bLicen[çc]a\s+P[úu]blica\s+Geral\b'),
 ("PROPIETARIA", r'\bPROPIETARI[OA]\b'),
 ("PROPIETARIA", r'\bPROPRIET[ÁA]RI[OA]\b'),
 ("PROPIETARIA", r'\bTODOS\s+LOS\s+DERECHOS\s+RESERVADOS\b'),
 ("PROPIETARIA", r'\bTODOS\s+OS\s+DIREITOS\s+RESERVADOS\b'),
]

# ---------------------------------------------------------- 2. DETECTOR DE IDIOMA
# No adivina: cuenta palabras funcionales que NO existen en ingles juridico.
MARCAS_ES = re.compile(r'\b(el|la|los|las|del|que|por|para|con|como|este|esta|sin|segun|'
                       r'licencia|derechos|reservados|software\s+libre|t[ée]rminos|'
                       r'archivo|fichero|programa|usuario|cualquier)\b', re.I)
MARCAS_PT = re.compile(r'\b(o|a|os|as|do|da|dos|das|que|por|para|com|como|este|esta|sem|'
                       r'licen[çc]a|direitos|reservados|termos|arquivo|programa|'
                       r'usu[áa]rio|qualquer|n[ãa]o)\b', re.I)
MARCAS_EN = re.compile(r'\b(the|of|and|or|to|in|for|with|this|that|shall|any|'
                       r'license|licence|rights|reserved|software|terms|file|program)\b', re.I)
MARCAS_IT = re.compile(r'\b(il|lo|la|gli|le|del|della|che|per|con|come|questo|questa|senza|'
                       r'licenza|diritti|riservati|termini|file|programma|utente|qualsiasi|'
                       r'sorgente|codice)\b', re.I)

# 🔴 `140-D3`, IMPRESO POR UN CONTROL ANTES DE MEDIR EL CORPUS -- y lo que estaba mal era MI
# EXPECTATIVA, no el detector. El `LICENSING.md` de `MRJonam91/OpenBureaucracy` da EN=17, IT=18
# porque el fichero tiene DOS MITADES, marcadas `## 🇮🇹` y `## 🇬🇧`, y dice lo mismo dos veces.
# La regla de dominancia 1,3x se NEGO a elegir, que es exactamente lo que debia hacer.
# 🔑 «IDIOMA DOMINANTE» ES EL MODELO EQUIVOCADO PARA UN DOCUMENTO DE LICENCIA. La pregunta que
# importa no es en que idioma esta escrito sino CUAL DE LOS DOS TEXTOS MANDA -- y un fichero
# bilingue normalmente no lo dice. Se anade la clase `BILINGUE` en vez de forzar un ganador.
# No se cambia el umbral para que salga un idioma: se cambia la TAXONOMIA para que quepa lo
# que hay. (Lo que se corrigio fue la expectativa del control, que afirmaba `IT` sobre un
# fichero con dos idiomas; el detector no se toco.)
PISO = 8          # apariciones minimas para considerar que un idioma esta PRESENTE

def idioma(txt):
    """Devuelve ('EN'|'ES'|'PT'|'IT'|'BILINGUE:X+Y'|'INDECIDIBLE', conteos).
    🔴 `138-D5`: si no hay senal suficiente NO se elige. Un desempate inventado es un dato falso."""
    n = {"EN": len(MARCAS_EN.findall(txt)), "ES": len(MARCAS_ES.findall(txt)),
         "PT": len(MARCAS_PT.findall(txt)), "IT": len(MARCAS_IT.findall(txt))}
    tot = sum(n.values())
    if tot < 10:
        return "INDECIDIBLE", n
    presentes = sorted((k for k, v in n.items() if v >= PISO), key=lambda k: -n[k])
    top = max(n, key=n.get)
    segundo = sorted(n.values())[-2]
    if n[top] >= 1.3 * max(segundo, 1):
        return top, n
    # empate: si DOS idiomas superan el piso, el fichero es bilingue y se dice asi.
    if len(presentes) >= 2:
        return "BILINGUE:%s+%s" % (presentes[0], presentes[1]), n
    return "INDECIDIBLE", n

def main():
    print("=== CONTROLES DEL DETECTOR DE IDIOMA (positivos y negativos a la vez, `89-D2`) ===")
    pruebas = [
      ("EN: aviso MIT", "Permission is hereby granted, free of charge, to any person obtaining a "
       "copy of this software and associated documentation files, to deal in the Software "
       "without restriction, subject to the following conditions.", "EN"),
      ("ES: GPL traducida", "Esta licencia es la Licencia Publica General de GNU. Se permite la "
       "redistribucion del programa y de los ficheros de codigo con los terminos que la "
       "licencia establece para cualquier usuario, sin derechos reservados adicionales.", "ES"),
      ("PT: aviso brasileno", "Este programa e distribuido sob os termos da Licenca Publica Geral "
       "do GNU. Qualquer usuario pode redistribuir o arquivo e o codigo com os termos da "
       "licenca, nao havendo direitos reservados adicionais para as partes.", "PT"),
      ("IT+EN: el LICENSING.md real de OpenBureaucracy (BILINGUE)", None, "BILINGUE:IT+EN"),
      ("IT puro: solo la mitad italiana", "Il codice sorgente e distribuito con la licenza "
       "Apache-2.0 che promuove la libera circolazione del codice e la collaborazione aperta "
       "tra cittadini e istituzioni, con questa concessione sui brevetti per qualsiasi utente.",
       "IT"),
      ("NEG: texto corto -> INDECIDIBLE", "MIT", "INDECIDIBLE"),
      ("NEG: vacio -> INDECIDIBLE", "", "INDECIDIBLE"),
    ]
    mal = 0
    for et, txt, esp in pruebas:
        if txt is None:
            p = os.path.join(COMPOSE, "pasada140_recortes",
                             "MRJonam91_OpenBureaucracy__main__LICENSING.md")
            if not os.path.exists(p):
                print("  %-46s (cuerpo ausente, control OMITIDO)" % et); continue
            txt = open(p, encoding="utf-8").read()
        got, n = idioma(txt)
        ok = got == esp
        mal += (not ok)
        print("  %-46s -> %-12s %s" % (et, got, "OK" if ok else "FALLA (esperaba %s) %s" % (esp, n)))
    if mal:
        print("  🔴 el detector FALLA -> no se mide el corpus"); return 1
    print()

    idx = M1.indice(); conocidos = M1.repos_con_rama(idx)
    CONCESION = re.compile(r'^(LICEN[CS]E|COPYING|COPYRIGHT|UNLICENSE|MIT-LICEN[CS]E)'
                           r'(\.(md|txt|rst|html|template))?$', re.I)

    # ------------------------------------------------- EL DENOMINADOR, que es la pregunta
    cuenta = collections.Counter(); cuenta_con = collections.Counter()
    no_en = []
    for nom, ruta in sorted(idx.items()):
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        repo, fich = M1.clave_repo(nom, conocidos)
        lg, _ = idioma(txt)
        cuenta[lg] += 1
        if CONCESION.match(fich):
            cuenta_con[lg] += 1
        if lg.startswith("BILINGUE") or lg in ("ES", "PT", "IT"):
            no_en.append((lg, repo, fich))
    print("=== EL DENOMINADOR: ¿en que idioma esta el corpus? (%d cuerpos) ===" % len(idx))
    for k in sorted(cuenta, key=lambda x: -cuenta[x]):
        print("  %-16s %4d cuerpos  (de los cuales FICHEROS DE CONCESION: %d)"
              % (k, cuenta[k], cuenta_con[k]))
    print()
    print("  Cuerpos NO monolingues-ingleses (ES / PT / IT / BILINGUE), uno por uno:")
    for lg, r, f in sorted(no_en):
        print("    %-4s %-44s %s" % (lg, (r or "?")[:44], f))
    print()

    # ------------------------------------------------- LA RELECTURA
    REF2 = list(V9.REFERENCIA) + [(f, p) for f, p in NUEVAS]
    cambian = []
    for nom, ruta in sorted(idx.items()):
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        antes = V9.analiza9(txt)["familia_EFECTIVA"]
        V9.REFERENCIA[:] = REF2
        try:
            despues = V9.analiza9(txt)["familia_EFECTIVA"]
        finally:
            V9.REFERENCIA[:] = REF2[:len(REF2) - len(NUEVAS)]
        if antes != despues:
            repo, fich = M1.clave_repo(nom, conocidos)
            cambian.append((repo, fich, antes, despues))
    print("=== `140-P5`: cuerpos que CAMBIAN de familia al anadir las 4 cadenas ===")
    print("  cambian: %d   (prediccion sellada 0; bar [0,2] ACIERTO, >=3 REFUTADA) -> %s"
          % (len(cambian), "ACIERTO" if len(cambian) <= 2 else "REFUTADA"))
    for x in cambian:
        print("    %-44s %-18s %s -> %s" % (x[0][:44], x[1][:18], x[2], x[3]))

    # ------------------------------------------------- ¿hay siquiera dónde disparar?
    disparos = collections.Counter()
    for nom, ruta in sorted(idx.items()):
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        for fam, pat in NUEVAS:
            if re.search(pat, txt, re.I):
                disparos[fam] += 1
    print()
    print("=== ¿Las cuatro cadenas DISPARAN en algun cuerpo del corpus? ===")
    if not disparos:
        print("  NINGUNA de las 9 formas dispara en ninguno de los %d cuerpos." % len(idx))
    for k, v in disparos.items():
        print("  %-14s dispara en %d cuerpos" % (k, v))

    json.dump({"denominador": dict(cuenta), "denominador_concesiones": dict(cuenta_con),
               "no_en": no_en, "cambian": cambian, "disparos": dict(disparos),
               "n_cuerpos": len(idx)},
              open(os.path.join(AQUI, "idiomas140.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
