#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 140 -- diagnostico de `140-P2`, que quedo REFUTADA en 3 de 8 contra 7 predicho.

🔴 `obligacion 145` / `Patron 280`: lo que sigue NO RE-PUNTUA la cota. `140-P2` conserva su
veredicto REFUTADA. Esto mide POR QUE fallo, que es lo unico que vale de una refutacion.

La hipotesis, escrita antes de probarla: **los cinco discrepantes no fallan por cinco causas;
fallan por TRES, y la que mas pesa es que estos ficheros son MARKDOWN y las reglas estan
escritas contra PROSA INGLESA LIMPIA.**

  H1  el enfasis `**` de markdown parte la frase por la mitad: «up to **100 active listings**»
      no casa `up\\s+to\\s+\\d` porque entre el espacio y el digito hay dos asteriscos.
  H2  concordancia de NUMERO: «commercial licences ARE available» (plural) no casa una regla
      escrita para «commercial license IS available» (singular).
  H3  el reparto por tipo de artefacto se publica en una TABLA, no en una frase, y una tabla
      no tiene verbo: `| Documentazione | CC BY-SA 4.0 | — |`.

Cada hipotesis se prueba POR SEPARADO y se dice cuantos repara CADA UNA.
"""
import os, re, sys, json, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
COMPOSE = os.path.abspath(os.path.join(AQUI, "..", ".."))
F = importlib.util.module_from_spec(
    importlib.util.spec_from_file_location("F", os.path.join(AQUI, "formas140.py")))
importlib.util.spec_from_file_location("F", os.path.join(AQUI, "formas140.py")).loader.exec_module(F)

D = os.path.join(COMPOSE, "pasada140_recortes")

# --- H1: quitar el enfasis markdown. NO toca nada mas del texto.
EMF = re.compile(r'(\*\*|__|\*|`)')
def sin_enfasis(t): return EMF.sub('', t)

# --- H2: plural. Se anade AL VOCABULARIO, no al texto.
RELIC_PLURAL = re.compile(r'\bcommercial\s+licen[cs]es?\s+(?:is|are)\s+available'
                          r'|\bseparate\s+commercial\s+licen[cs]e', re.I)
# --- H3: la tabla. Una fila `| parte | licencia | fichero |` con DOS familias distintas.
FILA = re.compile(r'^\s*\|(?P<c>[^|]+)\|(?P<l>[^|]+)\|', re.M)
FAMS = re.compile(r'(Apache-2\.0|MIT|CC[ -]BY(?:-SA)?[ -]?4\.0|AGPL-3\.0|GPL-3\.0|BSD-3-Clause'
                  r'|MPL-2\.0|ODbL|CC0|BUSL)', re.I)
ARTEF_TABLA = re.compile(r'\b(code|codice|source|sorgente|software|c[oó]digo|'
                         r'doc|docs|documentation|documentazione|documentaci[oó]n|'
                         r'data|dati|datos|dataset|content|contenut|contenido|'
                         r'schema|schemi|esquema|template|media)\w*', re.I)
def tabla_reparte(t):
    """¿Una tabla asigna DOS familias distintas a DOS tipos de artefacto distintos?"""
    vistos = {}
    for m in FILA.finditer(t):
        celda, lic = m.group('c'), m.group('l')
        fam = FAMS.search(lic)
        art = ARTEF_TABLA.search(celda)
        if fam and art:
            vistos.setdefault(fam.group(0).upper(), set()).add(art.group(0).lower())
    return (len(vistos) >= 2), vistos

ESPERADO = F.MANO

def corre(transform=None, extra=None, tabla=False):
    por_repo = {}
    for n in sorted(os.listdir(D)):
        txt = open(os.path.join(D, n), encoding="utf-8", errors="replace").read()
        slug = next((k for k in ESPERADO if k.replace("/", "_") == n.split("__")[0]), n)
        t = transform(txt) if transform else txt
        fm, _ = F.forma(t)
        if fm == "0_SIN_FORMA" and extra and extra.search(t) and F.COPYLEFT.search(t):
            fm = "2_RELICENCIA_dual_offer"
        if fm == "0_SIN_FORMA" and tabla and tabla_reparte(txt)[0]:
            fm = "6_PARTIDO_POR_TIPO_DE_ARTEFACTO"
        prev = por_repo.get(slug)
        if prev is None or (fm != "0_SIN_FORMA" and (prev == "0_SIN_FORMA" or fm < prev)):
            por_repo[slug] = fm
    return por_repo, sum(1 for k, v in por_repo.items() if v == ESPERADO[k])

def main():
    print("=== CONTROL: el texto SIN ENFASIS no debe cambiar un cuerpo que ya acertaba ===")
    base, n0 = corre()
    print("  linea base (la que puntuo `140-P2`): %d de 8" % n0)

    escenarios = [
        ("H1 solo: quitar el enfasis `**` de markdown", dict(transform=sin_enfasis)),
        ("H2 solo: anadir el plural al vocabulario", dict(extra=RELIC_PLURAL)),
        ("H3 solo: leer el reparto en la TABLA", dict(tabla=True)),
        ("H1+H2", dict(transform=sin_enfasis, extra=RELIC_PLURAL)),
        ("H1+H2+H3 (las tres)", dict(transform=sin_enfasis, extra=RELIC_PLURAL, tabla=True)),
    ]
    res = {"base": {"por_repo": base, "aciertos": n0}}
    print("\n=== CADA HIPOTESIS POR SEPARADO (y NINGUNA re-puntua `140-P2`) ===")
    for et, kw in escenarios:
        pr, n = corre(**kw)
        reparados = sorted(k for k in ESPERADO if pr[k] == ESPERADO[k] and base[k] != ESPERADO[k])
        print("  %-44s %d de 8   repara: %s" % (et, n, ", ".join(x.split("/")[1] for x in reparados) or "-"))
        res[et] = {"aciertos": n, "repara": reparados, "por_repo": pr}

    print("\n=== LO QUE QUEDA SIN REPARAR CON LAS TRES ===")
    pr, n = corre(transform=sin_enfasis, extra=RELIC_PLURAL, tabla=True)
    for k in sorted(ESPERADO):
        if pr[k] != ESPERADO[k]:
            print("  %-38s codigo=%-34s mano=%s" % (k, pr[k], ESPERADO[k]))

    print("\n=== PRUEBA DIRECTA DE H1: donde esta el `**` ===")
    casos = [("ivannikolovbg_repull-channel-manager__main__COMMERCIAL.md", r'up\s+to\s+\*{0,2}\d+'),
             ("MRJonam91_eu261-claim__main__COMMERCIAL-LICENSE.md", r'commercial licen[cs]e\*{0,2}\s+is'),
             ("alexgoldhoorn_legal-eta__main__COMMERCIAL-LICENSE.md", r'commercial licen[cs]e\w*\s+\w+\s+available')]
    for n, pat in casos:
        t = open(os.path.join(D, n), encoding="utf-8").read()
        m = re.search(pat, t, re.I)
        print("  %-54s %s" % (n.split("__")[0][:54], ("«%s»" % m.group(0)) if m else "(no casa)"))

    print("\n=== PRUEBA DIRECTA DE H3: que ve la tabla de OpenBureaucracy ===")
    t = open(os.path.join(D, "MRJonam91_OpenBureaucracy__main__LICENSING.md"), encoding="utf-8").read()
    ok, vistos = tabla_reparte(t)
    print("  reparte=%s  ->  %s" % (ok, {k: sorted(v) for k, v in vistos.items()}))

    json.dump(res, open(os.path.join(AQUI, "diagnostico140.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1, default=list)
    return 0

if __name__ == "__main__":
    sys.exit(main())
