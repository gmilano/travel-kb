#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`143-P1` -- nominacion 2 de la 142 / `142-D4`. CERO RED.

La regla del veredicto se copia LITERAL de `compose/code/p141-contradiccion/contradice141.py`.
Lo UNICO que cambia es el VOCABULARIO de `FAM`: se retiran los tokens que no son familias de
licencia sino veredictos de AUSENCIA o de NO-LECTURA.

  veredicto(celda) = conjunto de familias que casa FAM sobre esa fila
  contradicen(a,b) = a y b NO VACIOS  Y  a interseccion b = vacio

El bar esta sellado en `compose/predictions_pasada143.md` y NO se toca tras ver el numero.
"""
import re, json, collections, sys

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]

# --------- vocabulario COMPLETO, copiado literal de la 141 (= el de la 140) ----------
V_141 = (r'AGPL-3\.0|GPL-3\.0|LGPL-3\.0|Apache-2\.0|MIT|MPL-2\.0|BSD-3-Clause|'
         r'BSD-2-Clause|OSL-3\.0|AFL-3\.0|BUSL-1\.1|BUSL|Elastic-2\.0|EPL-2\.0|'
         r'ODbL-1\.0|ISC|CC-BY-SA|EULA|propietari[ao]|sin concesi[oó]n|NO USAR|'
         r'OTRA|no le[ií]do')
# --------- los cuatro tokens que NO son familias de licencia ----------
NO_FAMILIA_2 = ['sin concesi[o\u00f3]n', 'NO USAR']            # los DOS que nombra la nominacion
NO_FAMILIA_4 = NO_FAMILIA_2 + ['OTRA', 'no le[i\u00ed]do']     # + los dos que midio `142-D4`

def quita(vocab, tokens):
    partes = vocab.split('|')
    fuera = []
    for t in tokens:
        antes = len(partes)
        partes = [p for p in partes if p != t]
        assert len(partes) == antes - 1, f"token no encontrado en el vocabulario: {t!r}"
        fuera.append(t)
    return '|'.join(partes), fuera

V_P1, f2 = quita(V_141, NO_FAMILIA_2)      # la cota sellada
V_4,  f4 = quita(V_141, NO_FAMILIA_4)      # la medida de al lado, NO puntuada

SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+)')

def norm(fams):
    return frozenset(f.upper().replace("PROPIETARIA", "PROPIETARIO") for f in fams)

def celdas_con(vocab):
    FAM = re.compile(r'\b(' + vocab + r')\b', re.I)
    celdas = collections.defaultdict(list)
    for f in DELIV:
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            if not line.lstrip().startswith("|"):
                continue
            for m in SLUG.finditer(line):
                s = m.group(1).rstrip('.').removesuffix('.git')
                fams = norm(set(x.group(0) for x in FAM.finditer(line)))
                celdas[s].append({"ref": f"{f}:{i}", "fam": fams, "fila": line.strip()[:260]})
    return celdas

def contradicen(celdas, solo=None):
    """Misma regla que la 141. Devuelve {slug: [(a,b), ...]}."""
    multi = {k: v for k, v in celdas.items() if len(v) > 1}
    out = {}
    for s, cs in multi.items():
        if solo is not None and s not in solo:
            continue
        pares = []
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                a, b = cs[i]["fam"], cs[j]["fam"]
                if a and b and not (a & b):
                    pares.append((cs[i], cs[j]))
        if pares:
            out[s] = pares
    return out, multi

def main():
    LOS19 = json.load(open("compose/code/p141-contradiccion/contradice141.json"))
    pob = sorted(set(LOS19["slugs_contradiccion"]) | set(LOS19["slugs_asimetria"]))
    assert len(pob) == 19, f"la poblacion no son 19 sino {len(pob)}"

    print("=== VOCABULARIO ===")
    print(f"retirados para la COTA  ({len(f2)}): {f2}")
    print(f"retirados para el EXTRA ({len(f4)}): {f4}")
    print("🔴 `EULA` SE QUEDA (trampa declarada en el sobre): un EULA reparte derechos.\n")

    c141 = celdas_con(V_141)
    cP1  = celdas_con(V_P1)
    c4   = celdas_con(V_4)

    # ---------- CONTROLES, por la MISMA ruta de codigo, ANTES de cualquier veredicto ----------
    print("=== CONTROLES DE 143-P1 (misma ruta de codigo que la medicion) ===")
    base_141, _ = contradicen(c141, solo=set(pob))
    base_P1,  _ = contradicen(cP1,  solo=set(pob))
    ok = 0
    for pos in ["odoo/odoo", "public-transport/transitous"]:
        viva = pos in base_P1
        print(f"POS  {pos:34s} sobrevive={viva}   (esperado True)")
        ok += int(viva)
    neg = "michaelpersonal/trip-optimizer"
    muere = (neg in base_141) and (neg not in base_P1)
    print(f"NEG  {neg:34s} muere={muere}   (esperado True: `agents/top.md:8932` lo publica como «404 en las 15 grafias»)")
    ok += int(muere)
    inv = "gmilano/no-existe-143-xyz"
    cero = len(cP1.get(inv, []))
    print(f"NEG  {inv:34s} celdas={cero}   (esperado 0)")
    ok += int(cero == 0)
    print(f"CONTROLES: {ok}/4")
    if ok != 4:
        print("🔴 CONTROLES NO PASAN -- no se publica numero")
    print()

    # ---------- LA COTA ----------
    print("=== `143-P1` MEDIDO ===")
    print(f"   (sellado: 13 de 19 · ACIERTO [10,16] · REFUTADA [0,9] y [17,19])")
    print(f"los 19 bajo el vocabulario de la 141 : {len(base_141)}  (control de reproduccion: debe ser 19)")
    print(f"los 19 con los DOS tokens retirados  : {len(base_P1)}   <-- LA COTA")
    base_4, _ = contradicen(c4, solo=set(pob))
    print(f"los 19 con los CUATRO retirados      : {len(base_4)}   (NO se puntua: la nominacion nombra dos)")
    print()

    muertos_2 = sorted(set(base_141) - set(base_P1))
    muertos_4 = sorted(set(base_P1) - set(base_4))
    print(f"=== MUEREN al retirar los DOS ({len(muertos_2)}) ===")
    for s in muertos_2:
        fams = sorted(set().union(*[c["fam"] for c in c141[s]])) if c141[s] else []
        print(f"  - {s}   familias bajo la 141: {fams}")
        for (a, b) in base_141[s][:1]:
            print(f"      A {a['ref']} -> {sorted(a['fam'])}")
            print(f"      B {b['ref']} -> {sorted(b['fam'])}")
    print(f"\n=== MUEREN ADEMAS al retirar los otros DOS ({len(muertos_4)}) ===")
    for s in muertos_4:
        print(f"  - {s}")
        for (a, b) in base_P1[s][:1]:
            print(f"      A {a['ref']} -> {sorted(a['fam'])}")
            print(f"      B {b['ref']} -> {sorted(b['fam'])}")

    sobreviven = sorted(base_P1)
    print(f"\n=== SOBREVIVEN la cota ({len(sobreviven)}) ===")
    for s in sobreviven:
        fams = sorted(set().union(*[c["fam"] for c in cP1[s]]))
        print(f"  - {s:46s} {fams}")

    json.dump({"poblacion": pob, "bajo_141": sorted(base_141),
               "sobreviven_2_retirados": sobreviven,
               "sobreviven_4_retirados": sorted(base_4),
               "mueren_2": muertos_2, "mueren_4_adicionales": muertos_4,
               "controles": f"{ok}/4"},
              open("compose/code/p143-caducidad/fam143.json", "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
