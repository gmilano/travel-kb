#!/usr/bin/env python3
"""138-D6 / Patron 283 -- LA MARCA `ruta` DISPARA SOBRE SINTAXIS MARKDOWN.
`138-P4` quedo REFUTADA en 14 contra la bar [9,13]. La causa NO es que haya 14 repos con
alcance partido: la marca `ruta` exige un token con forma de ruta cerca de palabras como
«code» o «files», y `](https://github.com/owner/repo` ES un token con forma de ruta.
«Code of Conduct](https://github.com/novuhq/novu...» casa entero.

La 137 descarto el ARTICULADO de licencia como senal. Dejo en pie la SINTAXIS DE ENLACE.
Es la MISMA familia (`Patron 277`), un piso mas abajo.

🔴 `obligacion 145`: este numero se publica SIN PUNTUAR. `138-P4` conserva REFUTADA, porque
este instrumento se escribio DESPUES de leer el 14.
"""
import collections, importlib.util, json, os, re, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
def _carga(n, a):
    sp = importlib.util.spec_from_file_location(a, os.path.join(AQUI, n))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
A2 = _carga("pasada137_alcance2.py", "A2"); M1 = _carga("pasada137_mencion.py", "M1")
NO_CUENTA_SOLA = {"excluding"}

ENLACE_MD = re.compile(r'\]\(\s*https?://', re.I)      # «texto](https://...»
CODIGO_MD = re.compile(r'`[^`\n]*`')                    # `src/`, `testdata/...`

def marcas_limpias(txt):
    """Las marcas de A2, descontando ademas la SINTAXIS MARKDOWN."""
    out = dict(A2.marcas(txt))
    if "ruta" in out:
        ev = out["ruta"]
        # busca la ocurrencia literal y mira si el token de ruta venia de un enlace Markdown
        i = txt.find(ev[:40])
        ventana = txt[max(0, i - 30): i + len(ev) + 30] if i >= 0 else ev
        if ENLACE_MD.search(ventana):
            del out["ruta"]
    return out

def main():
    print("=== CONTROLES: los 4 POSITIVOS de la 137 SIGUEN pasando, + 2 negativos nuevos ===")
    ctrl = [("ruta real",   "All code in the clients/ folder is under Apache-2.0.", {"ruta"}, True),
            ("ruta real ee","Files ending in .ee.ts are not licensed under the SUL.",
             {"ruta", "excluding"}, True),
            ("solo codigo", "MIT License (code only)", {"solo_codigo"}, True),
            ("dual",        "This crate is dual-licensed under MIT or Apache-2.0.", {"dual"}, True),
            ("NEG enlace md", "See our [Code of Conduct](https://github.com/acme/repo/blob/main/CODE_OF_CONDUCT.md) first.",
             set(), False),
            ("NEG enlace md 2", "Read the [source code](https://github.com/acme/repo/tree/main/src) under docs.",
             set(), False)]
    mal = 0
    for et, txt, esp, pos in ctrl:
        got = set(marcas_limpias(txt)); ok = got == esp
        if not ok: mal += 1
        print("  %-16s %-22s %-10s %s" % (et, ",".join(sorted(got)) or "(ninguna)",
                                          "positivo" if pos else "negativo",
                                          "OK" if ok else "🔴 FALLA esperaba %s" % (esp or "{}")))
    npos = sum(1 for *_, p in ctrl if p)
    print("  %d controles: %d POSITIVOS + %d negativos -> %s" %
          (len(ctrl), npos, len(ctrl) - npos, "TODOS PASAN" if not mal else "🔴 %d FALLAN" % mal))
    if mal: return 1

    idx = M1.indice(); conocidos = M1.repos_con_rama(idx)
    por_repo = collections.defaultdict(dict)
    for nom in sorted(idx):
        txt = open(idx[nom], encoding="utf-8", errors="replace").read()
        repo, fich = M1.clave_repo(nom, conocidos)
        for k, v in marcas_limpias(txt).items():
            por_repo[repo].setdefault(k, (fich, v))
    partidos = {r: v for r, v in por_repo.items() if set(v) - NO_CUENTA_SOLA}
    disp = collections.Counter(k for v in partidos.values() for k in v)
    print()
    print("=== RECUENTO con la sintaxis Markdown descontada: %d repositorios ===" % len(partidos))
    for k in ("portions", "excluding", "excepto", "ruta", "solo_codigo", "dual"):
        print("  %-12s %3d" % (k, disp[k]))
    print()
    for r in sorted(partidos):
        for k, (f, v) in sorted(partidos[r].items()):
            print("  %-46s %-12s [%s] «%s»" % (r[:46], k, f[:22], v.replace("\n", " ")[:40]))
    retirados = sorted(set(json.load(open(os.path.join(AQUI, "pasada138_alcance.json")))["partidos"]) - set(partidos))
    print()
    print("=== RETIRADOS por ser sintaxis Markdown, no alcance (%d) ===" % len(retirados))
    for r in retirados: print("  -", r)
    json.dump({"recuento_sin_puntuar": len(partidos), "recuento_de_138P4": 14,
               "retirados_por_enlace_markdown": retirados, "disparos": dict(disp),
               "partidos": {r: {k: list(v) for k, v in d.items()} for r, d in partidos.items()},
               "nota_obligacion_145": "numero publicado SIN PUNTUAR; 138-P4 conserva REFUTADA"},
              open(os.path.join(AQUI, "pasada138_alcance2.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

sys.exit(main())
