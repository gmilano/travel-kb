#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lector de concesion v9 -- pasada 137 (`travel`). Arregla `137-D4`.

QUE ARREGLA Y POR QUE
---------------------
v8 (pasada 136) encendio `re.I` en `concede()` para que nueve licencias source-available
dejasen de salir como «sin concesion localizable». Con `re.I` a secas, las nueve
acreditaban el verbo de **OSL/AFL** -- una licencia aprobada por la OSI, sin restriccion
comercial -- asi que v8 **estrecho** el verbo de OSL/AFL a exigir `hereby`:

    v3/v4/v6:  r'Licensor (hereby )?grants You'
    v8:        r'Licensor\\s+hereby\\s+grants\\s+You'

🔴 El articulado REAL de OSL-3.0 que guarda este corpus dice **«Licensor grants You a
worldwide, royalty-free»**, SIN `hereby`. Resultado medido por `137-D4`: el lector de
produccion devuelve **CONCEDE=False para `Qloapps/QloApps`**, la plataforma vertical
insignia de esta KB (14.500 estrellas, el «Odoo del hotel»).

🔑 LA CAUSA NO ERA EL VOCABULARIO: ERA LA CAJA, Y `hereby` FUE UN PARCHE SOBRE EL SINTOMA.
    OSL/AFL dicen  «**L**icensor grants **Y**ou»   (mayusculas, son terminos definidos)
    PolyForm/Elastic/SUL dicen  «the **l**icensor grants **y**ou»   (minusculas)
Los dos verbos se distinguen por la CAJA. v8 los hizo indistinguibles al aplicar `re.I`
a TODOS los patrones y despues intento re-separarlos por una palabra que uno de los dos
textos no siempre trae.

v9: **la caja se declara POR PATRON**, no globalmente. Los verbos cuyos sujetos son
terminos definidos con mayuscula se comparan con caja; el resto sigue con `re.I`.
Asi los 10 cuerpos que v8 gano se conservan Y `Qloapps/QloApps` vuelve a conceder.

CONTROLES: los de v9 se corren contra **CUERPOS REALES DEL CORPUS**, no contra fixturas
(`135-D2` / `136-D1` / `137-D4`: cuatro veces ya que una fixtura escrita desde la REGLA
en vez de desde el CORPUS hace pasar un control sobre un instrumento roto).
"""
import os, re, sys, glob

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import lector_concesion_v6 as V6
import lector_concesion_v8 as V8

# ------------------------------------------------------- verbos CON CAJA DECLARADA
# (nombre, patron, sensible_a_la_caja)
def _verbos_v9():
    out = []
    for nom, pat in V6.VERBO_OTORGA:
        if nom.startswith("OSL/AFL"):
            # vuelve el `hereby` OPCIONAL (como v3/v4/v6) y se exige la CAJA:
            # «Licensor» y «You» son terminos DEFINIDOS en OSL-3.0 y AFL-3.0.
            out.append(("OSL/AFL: «Licensor (hereby) grants You» [CON CAJA]",
                        r'Licensor\s+(?:hereby\s+)?grants\s+You', True))
        else:
            out.append((nom, pat, False))
    # El verbo de la familia source-available. 🔴 Medido sobre los 10 cuerpos reales:
    # PolyForm / Elastic / Sustainable Use abren una seccion «## Copyright License» y
    # siguen con «**The** licensor grants you» -- `The` va en MAYUSCULA por ser inicio de
    # frase, y los discriminantes son `licensor` y `you` en MINUSCULA. Exigir `the` en
    # minuscula (primer intento de v9) deja fuera los 10: lo cazo el control positivo.
    out.append(("source-available: «The licensor grants you» [CON CAJA]",
                r'\b[Tt]he\s+licensor\s+grants\s+you\b', True))
    # La variante en VERSALES del articulado CCPL (`MobilityData/gbfs`).
    out.append(("CCPL en versales: «THE LICENSOR GRANTS YOU»",
                r'THE\s+LICENSOR\s+GRANTS\s+YOU', True))
    return out

VERBO_OTORGA_V9 = _verbos_v9()

def concede_v9(txt):
    v = []
    for nom, pat, con_caja in VERBO_OTORGA_V9:
        banderas = re.M | re.S | (0 if con_caja else re.I)
        if re.search(pat, txt, banderas):
            v.append(nom)
    q = [n for n, p in V6.PUNTERO if re.search(p, txt, re.M | re.I)]
    g = V8.niega_v8(txt)
    return bool(v), v, q, g

def analiza(txt):
    """Identico a v8 salvo el canal del verbo."""
    fam, via = V8.familia_v8(txt)
    ok, v, q, g = concede_v9(txt)
    sp = V8.spdx(txt)
    return {"familia_NOMBRADA": fam, "via_familia": via, "CONCEDE": ok,
            "verbos": v, "punteros": q, "niegan": g, "SPDX": sp,
            "NO_FACTURABLE": fam in V8.NO_FACTURABLES if fam else None,
            "bytes": len(txt.encode()),
            "titulo": " \u00b7 ".join([l.strip() for l in txt.splitlines()
                                       if l.strip()][:2])[:120]}

# ============================================================ CONTROLES SOBRE CORPUS
def _cuerpo(nombre):
    for d in sorted(glob.glob(os.path.join(AQUI, "pasada*_cuerpos"))):
        p = os.path.join(d, nombre)
        if os.path.isfile(p):
            return open(p, encoding="utf-8", errors="replace").read()
    return None

# Cada control nombra un CUERPO REAL del corpus y lo que debe salir.
CONTROLES = [
  # (fichero del corpus, CONCEDE esperado, por que, es_positivo)
  ("Qloapps_QloApps__develop__LICENSE.md", True,
   "OSL-3.0 real, SIN `hereby`: el caso que `137-D4` midio roto en v8", True),
  ("n8n-io_n8n__master__LICENSE.md", True,
   "Sustainable Use License: «the licensor grants you», minusculas", True),
  ("CarregaErvilhas_nap-dashboard__main__LICENSE", True,
   "PolyForm-Noncommercial: «the licensor grants you», minusculas", True),
  ("SauloCruz_TipPool__main__LICENSE", True, "Elastic License 2.0", True),
  ("odoo_odoo__master__LICENSE", True, "LGPL-3.0 por aviso de la FSF", True),
  ("valhalla_valhalla__master__LICENSE.md", False,
   "NEGATIVO: puntero de 44 bytes a `COPYING`, no concede nada por si mismo", False),
  ("ZUGFeRD_mustangproject_NOTICE", False,
   "NEGATIVO: un `NOTICE` de Apache no es una concesion", False),
  ("MobilityData_gbfs__master__LICENSE", True,
   "CCPL en VERSALES: «THE LICENSOR GRANTS YOU THE RIGHTS»", True),
  ("tbsalling_aismessages__master__LICENSE", True,
   "CC: «and the Licensor grants You such rights» -- caja de OSL/AFL, concesion real", True),
]

def autotest(verboso=True):
    assert V8.autotest(verboso=False), "el autotest de v8 no pasa"
    ok_todo, positivos_ok = True, 0
    if verboso:
        print("%-46s %-9s %-9s %s" % ("cuerpo REAL del corpus", "esperado", "medido", ""))
    for nombre, esperado, porque, es_pos in CONTROLES:
        txt = _cuerpo(nombre)
        if txt is None:
            print("  🔴 CONTROL IMPOSIBLE: %s no esta en el corpus" % nombre)
            ok_todo = False
            continue
        got = analiza(txt)["CONCEDE"]
        bien = (got == esperado)
        ok_todo &= bien
        if bien and es_pos:
            positivos_ok += 1
        if verboso:
            print("%-46s %-9s %-9s %s   %s" % (nombre[:46], esperado, got,
                                               "OK" if bien else "🔴 FALLA", porque[:46]))
    # `89-D2`: una asercion negativa sola no es un control.
    if positivos_ok == 0:
        print("🔴 NINGUN CONTROL POSITIVO PASA: los negativos no valen solos (`89-D2`)")
        ok_todo = False
    if verboso:
        print("\nCONTROLES v9 SOBRE CUERPOS REALES: %s (%d positivos pasando)"
              % ("PASAN" if ok_todo else "FALLAN", positivos_ok))
    return ok_todo

if __name__ == "__main__":
    autotest()
