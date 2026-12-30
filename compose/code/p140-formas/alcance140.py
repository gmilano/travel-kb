#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 140 -- `140-P4` (nominacion 3). CERO RED.

`Patron 287` (139): *el alcance vive en el fichero de concesion o en el fichero que la
concesion NOMBRA; en la prosa de un README no vive nunca.*

🔴 EL BAR LO DICE LITERAL: *«el recuento re-publicado con el README excluido POR
CONSTRUCCION, no por descuento posterior»*. Descontar despues de leer el numero es
`obligacion 145` / `Patron 280`, y en esta KB ya costo una REFUTADA que se conservo
(`138-P4`). Por eso el README se excluye EN EL ENUMERADOR: `enumera()` nunca abre uno, y hay
un control que lo comprueba contando los ficheros que el enumerador NO devuelve.

DOS NUMEROS, Y SE PUNTUAN DISTINTO:
  (a) COMPROBACION ARITMETICA -- cuantos repos sobreviven. Se DERIVO de
      `pasada137_alcance2.json`, que se leyo ANTES de sellar: si cae en su bar confirma una
      RESTA, no una hipotesis, y asi se publica.
  (b) LA PREDICCION DE VERDAD -- de los que sobreviven, cuantos tienen la marca en el fichero
      de concesion O en un fichero que la concesion NOMBRA. Eso no lo ha medido nadie.
"""
import os, re, sys, json, collections, importlib.util
AQUI = os.path.dirname(os.path.abspath(__file__))
COMPOSE = os.path.abspath(os.path.join(AQUI, "..", ".."))
def _carga(ruta, alias):
    sp = importlib.util.spec_from_file_location(alias, ruta)
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
M1 = _carga(os.path.join(COMPOSE, "pasada137_mencion.py"), "M1")
A2 = _carga(os.path.join(COMPOSE, "pasada137_alcance2.py"), "A2")

README = re.compile(r'^README(\.\w+)?$', re.I)
CONCESION = re.compile(r'^(LICEN[CS]E|COPYING|COPYRIGHT|UNLICENSE|MIT-LICEN[CS]E)'
                       r'(\.(md|txt|rst|html|template))?$', re.I)

def enumera(idx, conocidos):
    """🔴 EL FILTRO VA AQUI. Este enumerador NO DEVUELVE UN SOLO README."""
    fuera = 0
    for nom, ruta in sorted(idx.items()):
        repo, fich = M1.clave_repo(nom, conocidos)
        if README.match(fich):
            fuera += 1
            continue
        yield repo, fich, ruta
    enumera.excluidos = fuera
enumera.excluidos = 0

# ¿La concesion NOMBRA ese fichero? Se busca el nombre literal dentro del cuerpo del LICENSE.
def concesion_nombra(cuerpos_del_repo, fich):
    base = os.path.basename(fich)
    raiz = re.escape(base.split(".")[0])
    pat = re.compile(r'\b%s(\.\w+)?\b' % raiz, re.I)
    for f2, ruta2 in cuerpos_del_repo.items():
        if not CONCESION.match(f2):
            continue
        txt = open(ruta2, encoding="utf-8", errors="replace").read()
        if pat.search(txt):
            return f2
    return None

NO_CUENTA_SOLA = {"excluding"}

def main():
    print("=== CONTROLES ===")
    # (1) los de A2 (incluyen el aviso MIT y la clausula NOTICE de Apache como NEGATIVOS)
    mal = A2.main.__globals__ and 0
    fix_ok = 0
    for et, txt, esp in [
        ("POS alcance por ruta real", "All code in the clients/ folder is under Apache-2.0.", {"ruta"}),
        ("NEG aviso MIT -> ninguna", "The above copyright notice and this permission notice shall "
         "be included in all copies or substantial portions of the Software.", set()),
        ("NEG clausula NOTICE de Apache -> ninguna",
         "all copyright, patent, trademark, and attribution notices from the Source form of the "
         "Work, excluding those notices that do not pertain to any part of the Derivative Works.",
         set()),
        ("POS dual real", "This crate is dual-licensed under MIT or Apache-2.0.", {"dual"}),
    ]:
        got = set(A2.marcas(txt))
        ok = got == esp
        fix_ok += ok
        print("  %-42s %-16s %s" % (et, ",".join(sorted(got)) or "(ninguna)", "OK" if ok else "FALLA"))
    if fix_ok != 4:
        print("  🔴 controles de marca FALLAN -> no se mide nada"); return 1

    idx = M1.indice(); conocidos = M1.repos_con_rama(idx)
    total = len(idx)

    # (2) CONTROL DE CONSTRUCCION: el enumerador tiene que DEJAR FUERA los README, y hay que
    #     verlo en un numero, no creerselo.
    vistos = list(enumera(idx, conocidos))
    n_readme = sum(1 for n in idx if README.match(M1.clave_repo(n, conocidos)[1]))
    print("  %-42s %d de %d cuerpos; README excluidos por el ENUMERADOR: %d (esperado %d) %s"
          % ("CONSTRUCCION: el enumerador no abre README", len(vistos), total,
             enumera.excluidos, n_readme, "OK" if enumera.excluidos == n_readme else "FALLA"))
    if enumera.excluidos != n_readme:
        return 1
    print("  %-42s %s" % ("CONSTRUCCION: ningun README entre los devueltos",
                          "OK" if not any(README.match(f) for _, f, _ in vistos) else "FALLA"))
    print()

    # ------------------------------------------------- (a) la RESTA
    por_repo = collections.defaultdict(dict)
    cuerpos = collections.defaultdict(dict)
    for repo, fich, ruta in vistos:
        cuerpos[repo][fich] = ruta
        txt = open(ruta, encoding="utf-8", errors="replace").read()
        for k, v in A2.marcas(txt).items():
            por_repo[repo].setdefault(k, (fich, v))
    partidos = {r: v for r, v in por_repo.items() if set(v) - NO_CUENTA_SOLA}
    ref = json.load(open(os.path.join(COMPOSE, "pasada137_alcance2.json"), encoding="utf-8"))
    print("=== (a) COMPROBACION ARITMETICA (DERIVADA, no predicha) ===")
    print("    la 137 midio, con README dentro : %d repositorios" % ref["medido_real"])
    print("    la 140 mide, README FUERA       : %d repositorios" % len(partidos))
    print("    prediccion sellada 8, bar [5,11]  -> %s"
          % ("DENTRO" if 5 <= len(partidos) <= 11 else "FUERA"))
    caidos = sorted(set(ref["partidos"]) - set(partidos))
    print("    repositorios que CAEN al excluir el README (%d): %s"
          % (len(caidos), ", ".join(x.split("_")[-1][:22] for x in caidos)))
    print()

    # ------------------------------------------------- (b) la PREDICCION
    print("=== (b) `140-P4`: la marca, ¿en la CONCESION o en un fichero que la CONCESION NOMBRA? ===")
    print("  %-42s %-11s %-22s %s" % ("repositorio", "marca", "fichero de la marca", "veredicto"))
    sanas = 0
    detalle = {}
    for r in sorted(partidos):
        for k, (f, v) in sorted(partidos[r].items()):
            if k in NO_CUENTA_SOLA:
                continue
            if CONCESION.match(f):
                ver, nom = "EN LA CONCESION", None
            else:
                nom = concesion_nombra(cuerpos[r], f)
                ver = ("NOMBRADO POR %s" % nom) if nom else "TERCER FICHERO -> cae"
            if ver != "TERCER FICHERO -> cae":
                sanas += 1
            detalle.setdefault(r, []).append({"marca": k, "fichero": f, "veredicto": ver,
                                              "evidencia": v})
            print("  %-42s %-11s %-22s %s" % (r[:42], k, f[:22], ver))
    print()
    print("  🎯 MARCAS SANAS (concesion o fichero nombrado por ella): %d" % sanas)
    print("     prediccion sellada 2, bar [1,4] ACIERTO / 0 REFUTADA / >=7 REFUTADA -> %s"
          % ("ACIERTO" if 1 <= sanas <= 4 else "REFUTADA"))

    json.dump({"total_cuerpos": total, "readme_excluidos": enumera.excluidos,
               "partidos_sin_readme": {r: {k: list(v) for k, v in d.items()}
                                       for r, d in partidos.items()},
               "n_partidos_sin_readme": len(partidos), "n_137_con_readme": ref["medido_real"],
               "caidos": caidos, "marcas_sanas": sanas, "detalle": detalle},
              open(os.path.join(AQUI, "alcance140.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    return 0

if __name__ == "__main__":
    sys.exit(main())
