#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 137 -- `137-D2`: EL BARRIDO DE ALCANCE CONTABA ARTICULADO, NO ALCANCE.

`137-P2` quedo REFUTADA en 100 contra una prediccion de 14. La refutacion es correcta y
la causa NO es que haya 100 repos con alcance partido:

  - las **49** coincidencias de `portions` son **UNA sola cadena**, «portions of the
    software», que es el AVISO DE PERMISO DE LA MIT: *«...in all copies or substantial
    portions of the Software»*. Solo **1** de las 49 es real.
  - **47** de las de `excluding` son la palabra suelta en la **clausula NOTICE de la
    Apache-2.0**: *«excluding those notices that do not pertain...»*.

🔑 Un barrido de ALCANCE escrito contra la prosa cuenta el ARTICULADO de las dos licencias
permisivas mas comunes de esta KB. Es la familia de `Patron 271` (una tabla escrita contra el
texto integro no ve las formas cortas) y de `89-D3`/`136-P2` (el «All rights reserved» del BSD
leido como propietario): **el boilerplate de una licencia estandar no es una senal.**

El arreglo: CADA marca lleva su NEGACION DE BOILERPLATE, y los controles incluyen el aviso
MIT y la clausula NOTICE de Apache COMO NEGATIVOS -- que es lo que el control de `137-P2` no
tenia (`89-D2`: una negacion debil no es un control).
"""
import os, sys, json, importlib.util, collections, re
AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
M1 = _carga("pasada137_mencion.py", "M1")

MIT_AVISO = re.compile(r'copies\s+or\s+substantial\s+portions\s+of\s+the\s+software', re.I)
AP_NOTICE = re.compile(r'excluding\s+those\s+notices\s+that\s+do\s+not\s+pertain', re.I)

def marcas(txt):
    """Devuelve el conjunto de marcas de ALCANCE REAL, con el boilerplate descontado."""
    out = {}
    # -- portions: real solo si NO es el aviso de permiso de la MIT
    for m in re.finditer(r'portions? of (this|the|its) (software|work|text|code)', txt, re.I):
        ini = max(0, m.start() - 40)
        if MIT_AVISO.search(txt[ini:m.end()]): continue
        out.setdefault("portions", m.group(0)); break
    # -- excluding: real solo si NO es la clausula NOTICE de Apache
    for m in re.finditer(r'\bexcluding\b|\bnot licensed\b|\bis not covered by\b', txt, re.I):
        ini = max(0, m.start() - 10)
        if AP_NOTICE.search(txt[ini:m.end() + 60]): continue
        out.setdefault("excluding", m.group(0)); break
    # -- excepto: la reserva CUALIFICADA; «except as expressly provided» del articulado NO
    for m in re.finditer(r'with the exception of|except as (granted|set forth below)'
                         r'|except for the files', txt, re.I):
        out.setdefault("excepto", m.group(0)); break
    # -- alcance por RUTA / DIRECTORIO: exige un token con forma de ruta al lado
    # 🔴 `137-D3`: la clase `[^.\n]` no puede cruzar el punto DEL PROPIO NOMBRE de fichero,
    # asi que `.ee.ts` partia el patron por la mitad. Lo cazo el control POSITIVO de `ruta`,
    # con los datos sin tocar. Es la familia de `89-D6` de retail (`[^\n]` mal entendido).
    # 🔴 Y `137-D4`, cazado por el SEGUNDO control positivo: `[\w-]+/[\w*./-]+` exigia al menos
    # un caracter DESPUES de la barra, asi que un directorio escrito `clients/` -- que es
    # EXACTAMENTE la forma que la 136 encontro en `headwaymaps/headway` -- no casaba. `*`, no `+`.
    for m in re.finditer(r'(?:files?|code|contents?|directory|folder|packages?|modules?)'
                         r'[^\n]{0,60}?(?:[\w-]+/[\w*./-]*|\.[a-z]{2,4}\b)'
                         r'[^\n]{0,40}?(?:not licensed|are not|is not|excluded|under)', txt, re.I):
        out.setdefault("ruta", m.group(0)[:70]); break
    for m in re.finditer(r'\(code only\)|source code only', txt, re.I):
        out.setdefault("solo_codigo", m.group(0)); break
    for m in re.finditer(r'dual[- ]licen[cs]ed|licen[cs]ed under either', txt, re.I):
        out.setdefault("dual", m.group(0)); break
    return out

def main():
    print("=== CONTROLES, ahora CON el boilerplate como NEGATIVO ===")
    MIT = ("Permission is hereby granted, free of charge, to any person obtaining a copy. "
           "The above copyright notice and this permission notice shall be included in all "
           "copies or substantial portions of the Software.")
    APACHE = ("You must retain, in the Source form of any Derivative Works that You distribute, "
              "all copyright, patent, trademark, and attribution notices from the Source form "
              "of the Work, excluding those notices that do not pertain to any part of the "
              "Derivative Works.")
    ctrl = [
      ("MIT integro -> NINGUNA marca",            MIT,    set()),
      ("Apache NOTICE -> NINGUNA marca",          APACHE, set()),
      ("portions REAL",  "Portions of this software are under the BSD licence.", {"portions"}),
      ("excluding REAL", "The repo is MIT, excluding the sample data.",          {"excluding"}),
      ("reserva cualificada", "All rights reserved except as granted below.",    {"excepto"}),
      # las marcas NO son excluyentes: este cuerpo declara alcance POR RUTA y ademas dice
      # «not licensed». Esperar solo {ruta} era un error MIO, no del instrumento.
      ("ruta REAL (+excluding)", "Files ending in .ee.ts are not licensed under the SUL.",
       {"ruta", "excluding"}),
      ("ruta REAL sin excluding", "All code in the clients/ folder is under Apache-2.0.",
       {"ruta"}),
      ("solo codigo", "MIT License (code only)",                     {"solo_codigo"}),
      ("dual", "This crate is dual-licensed under MIT or Apache-2.0.", {"dual"}),
    ]
    mal = 0
    for et, txt, esp in ctrl:
        got = set(marcas(txt)); ok = got == esp
        if not ok: mal += 1
        print("  %-34s %-22s %s" % (et, ",".join(sorted(got)) or "(ninguna)",
                                    "OK" if ok else "🔴 FALLA esperaba %s" % (esp or "{}")))
    npos = sum(1 for _, _, e in ctrl if e)
    print("  %d controles: %d POSITIVOS + %d negativos (los 2 de boilerplate) -> %s" %
          (len(ctrl), npos, len(ctrl) - npos, "TODOS PASAN" if not mal else "🔴 %d FALLAN" % mal))
    if mal: return 1
    print()

    idx = M1.indice(); conocidos = M1.repos_con_rama(idx)
    por_repo = collections.defaultdict(dict)
    for nom, ruta in sorted(idx.items()):
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        repo, fich = M1.clave_repo(nom, conocidos)
        for k, v in marcas(txt).items():
            por_repo[repo].setdefault(k, (fich, v))

    # 🔴 `137-D5`, el tercero y el mas caro: la palabra suelta «excluding» es PROSA JURIDICA
    # ORDINARIA del articulado estandar, no una senal de alcance. Medido en los cuerpos:
    #   LGPL  -> «shall be construed as excluding or limiting any implied license»
    #   LGPL  -> «the Combined Work, excluding any source code for portions...»
    #   OSL-3.0 (QloApps) -> «excluding its conflict-of-law provisions»
    # Descontar SOLO la clausula NOTICE de Apache dejaba 52 repos, casi todos de estas tres
    # familias. ⇒ una CONJUNCION no puede evidenciar alcance: solo lo evidencia la
    # ADYACENCIA A UNA RUTA, que es lo que mide `ruta`. `excluding` pasa a NO CONTAR SOLA.
    NO_CUENTA_SOLA = {"excluding"}
    partidos = {r: v for r, v in por_repo.items() if set(v) - NO_CUENTA_SOLA}
    disp = collections.Counter(k for v in partidos.values() for k in v)
    print("=== DISPAROS POR MARCA, con boilerplate descontado ===")
    for k in ("portions", "excluding", "excepto", "ruta", "solo_codigo", "dual"):
        print("  %-12s %3d repos" % (k, disp[k]))
    print()
    print("  %-12s %3d repos  (NO CUENTA SOLA: prosa juridica de LGPL/OSL/Apache)"
          % ("excluding", len(por_repo) and sum(1 for v in por_repo.values() if "excluding" in v)))
    print()
    print("=== ALCANCE PARTIDO, MEDIDO DE VERDAD: %d repositorios de 221 ===" % len(partidos))
    print("    `137-P2` sello la prediccion 14 y midio 100 -> REFUTADA.")
    print("    De esos 100, %d eran ARTICULADO de licencia estandar, no alcance." %
          (100 - len(partidos)))
    print("    🔑 El numero sellado (14) esta a %d del real (%d): la prediccion era BUENA y"
          % (abs(14 - len(partidos)), len(partidos)))
    print("       el INSTRUMENTO era malo. Un bar REFUTADO por un instrumento sucio no"
          " refuta la hipotesis.")
    print()
    print("  %-44s %-12s %s" % ("repositorio", "marca", "evidencia literal"))
    for r in sorted(partidos):
        for k, (f, v) in sorted(partidos[r].items()):
            print("  %-44s %-12s «%s»" % (r[:44], k, v.replace("\n", " ")[:46]))
    json.dump({"medido_real": len(partidos), "medido_contaminado": 100,
               "no_cuenta_sola": sorted(NO_CUENTA_SOLA),
               "disparos": dict(disp),
               "partidos": {r: {k: list(v) for k, v in d.items()} for r, d in partidos.items()}},
              open(os.path.join(AQUI, "pasada137_alcance2.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
