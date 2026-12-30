#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pasada 128 (travel) -- `128-P1` / `128-P1b` / `128-P3`.

Nominacion 1: un CONTROL POSITIVO POR ESTILO, en la MISMA TABLA que las filas.
El censo (`128-M1`) dijo 3 de 4 estilos representados y E4 AUSENTE: el patron de
E4 de `lector_concesion_v3.py` nunca ha disparado sobre un dato real.

Los controles NO salen de un repo cualquiera: salen de `spdx/license-list-data`,
que es la publicacion canonica de los textos. Un control positivo tomado de un
repo arbitrario mide el repo; tomado de SPDX mide la LICENCIA.

`128-P3`: de las filas con mas de un verbo, cuantas deben el verbo extra a un
FALSO POSITIVO del patron de otra familia.
"""
import os, sys, json, re, csv

R = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, R)
import lector_concesion_v3 as L
import pasada128_estilos as E   # reutiliza cache_path/cuerpo/ESTILO_DE_VERBO

SPDX = "spdx/license-list-data"
CONTROLES = [
 ("E1_permiso_impersonal",     "MIT",          "text/MIT.txt"),
 ("E2_concesion_licenciante",  "Apache-2.0",   "text/Apache-2.0.txt"),
 ("E3_articulado_numerado",    "GPL-3.0-only", "text/GPL-3.0-only.txt"),
 ("E4_dedicacion",             "Unlicense",    "text/Unlicense.txt"),
 ("E4_dedicacion",             "CC0-1.0",      "text/CC0-1.0.txt"),
]

def main():
    print("=== `128-P1b` CONTROLES POSITIVOS, uno por estilo, desde SPDX ===")
    print("%-26s %-14s %-9s %-7s %s" % ("estilo", "licencia", "CONCEDE", "bytes", "verbos detectados"))
    print("-" * 118)
    res, fallan = [], []
    for estilo, lic, ruta in CONTROLES:
        txt, via = E.cuerpo(SPDX, "main", ruta)
        if txt is None:
            print("%-26s %-14s 🔴 HTTP %s" % (estilo, lic, via)); continue
        ok, v, q, g = L.concede(txt)
        es = sorted({E.ESTILO_DE_VERBO[n] for n in v if n in E.ESTILO_DE_VERBO})
        fila = {"estilo_esperado": estilo, "licencia": lic, "CONCEDE": ok,
                "bytes": len(txt.encode()), "verbos": v, "estilos_detectados": es,
                "ESTILO_ESPERADO_DETECTADO": estilo in es}
        res.append(fila)
        if not ok or estilo not in es:
            fallan.append(fila)
        print("%-26s %-14s %-9s %-7d %s" % (
            estilo, lic, "si" if ok else "🔴 NO", len(txt.encode()),
            " | ".join(v) or "—"))
        if ok and estilo not in es:
            print("%-26s %-14s %-9s %-7s 🔴 CONCEDE pero por el verbo de OTRO estilo: %s"
                  % ("", "", "", "", ", ".join(es)))
    print()
    print("controles que FALLAN (no conceden, o no por su propio estilo): %d de %d"
          % (len(fallan), len(res)))
    for f in fallan:
        print("   🔴 %s / %s -> CONCEDE=%s, estilos detectados=%s"
              % (f["licencia"], f["estilo_esperado"], f["CONCEDE"],
                 f["estilos_detectados"] or "ninguno"))

    # ---------------------------------------------------- 128-P3
    print()
    print("=== `128-P3` el verbo de mas: agregacion real o FALSO POSITIVO ===")
    cen = json.load(open(os.path.join(R, "pasada128_estilos.json"), encoding="utf-8"))
    multi = [f for f in cen["por_fila"] if f["n_verbos"] > 1]
    print("filas con mas de un verbo: %d" % len(multi))
    print()

    # el patron E3 de v3, alternativa por alternativa
    E3_PAT = dict(L.VERBO_OTORGA)["GPL/AGPL/LGPL: articulado operativo"]
    ALTS = E3_PAT.split("|")
    print("El patron E3 tiene %d alternativas:" % len(ALTS))
    for a in ALTS:
        print("   · %r" % a)
    print()

    # control: el Apache-2.0 CANONICO de SPDX, que NO es GPL
    ap, _ = E.cuerpo(SPDX, "main", "text/Apache-2.0.txt")
    disparan_en_apache = [a for a in ALTS if re.search(a, ap, re.M)]
    print("🔴 CONTROL -- alternativas de E3 que disparan sobre la Apache-2.0 CANONICA de SPDX: %d"
          % len(disparan_en_apache))
    for a in disparan_en_apache:
        m = re.search(a, ap, re.M)
        print("   · %r  ->  %r" % (a, m.group(0)[:70]))
    print()

    print("%-50s %-11s %-6s %s" % ("slug/ruta", "familia", "nverb", "veredicto del verbo extra"))
    print("-" * 118)
    falsos = 0
    detalle = []
    for f in multi:
        txt, _ = E.cuerpo(f["slug"], f["rama"], f["ruta"])
        _, v, _, _ = L.concede(txt)
        fam = f["familia_125"]
        # un verbo es FALSO POSITIVO si su estilo no corresponde a la familia publicada
        # y la alternativa que dispara es una que TAMBIEN dispara en el canonico de esa familia
        extra, causa = [], []
        for n in v:
            est = E.ESTILO_DE_VERBO.get(n)
            if est == "E3_articulado_numerado" and not re.match(r'^(A?GPL|LGPL)', fam):
                alt = [a for a in ALTS if re.search(a, txt, re.M)]
                extra.append(n); causa.append("E3 sobre %s por %r" % (fam, alt[0] if alt else "?"))
        es_falso = bool(extra)
        if es_falso: falsos += 1
        detalle.append({"slug": f["slug"], "ruta": f["ruta"], "familia": fam,
                        "verbos": v, "verbo_extra_FALSO": extra, "causa": causa})
        print("%-50s %-11s %-6d %s" % (
            ("%s/%s" % (f["slug"], f["ruta"]))[:50], fam, len(v),
            ("🔴 FALSO POSITIVO: " + "; ".join(causa)) if es_falso
            else "agregacion real / coherente"))
    print()
    print("`128-P3`: %d de %d filas multiverbo deben el verbo extra a un FALSO POSITIVO"
          % (falsos, len(multi)))

    json.dump({"controles": res, "controles_que_fallan": fallan,
               "n_controles_fallan": len(fallan),
               "E3_alternativas": ALTS,
               "E3_alternativas_que_disparan_en_Apache_canonica": disparan_en_apache,
               "multiverbo": detalle, "n_multiverbo": len(multi),
               "n_falso_positivo": falsos},
              open(os.path.join(R, "pasada128_controles.json"), "w"),
              indent=1, ensure_ascii=False)

main()
