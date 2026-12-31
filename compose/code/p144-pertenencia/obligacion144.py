#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`144-P4` (nominacion 4 de la 143) y `144-P5` (nominacion 5). CERO RED.

P4: cuantas filas entregables citan hoy un repo cuya familia impone OBLIGACION DE PRODUCTO
    (atribuir en la interfaz, o compartir la base derivada). La lista de familias se sello
    en el sobre y NO se amplia aqui.
P5: `SIN CONCESION` y `PROPIETARIO`, ¿sinonimos u opuestos? Cuantas veces aparece el par
    en la MISMA fila, y si alguna vez cambia la decision del estudio.
"""
import re, sys, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+)')

# ---- familias CON obligacion de producto, selladas en el sobre ----
OBLIG = re.compile(r'\b(CC[- ]?BY(?:[- ]?SA|[- ]?NC)?(?:[- ]?[34]\.0)?|ODbL(?:-1\.0)?|'
                   r'ODC-?BY|GFDL|OpenStreetMap)\b', re.I)
# ---- las que NO entran, declaradas en el sobre: control negativo ----
NO_OBLIG = re.compile(r'\b(CC0(?:-1\.0)?|PDDL|MIT-0)\b', re.I)

# ---- el texto que NOMBRA la obligacion (lo que la KB deberia decir y no dice) ----
DICE_OBLIG = re.compile(r'atribu(ir|ci[oó]n)\s+en\s+(la\s+)?(UI|interfaz|producto)|'
                        r'compartir\s+la\s+base\s+(de\s+datos\s+)?derivada|'
                        r'share[- ]alike\s+de\s+datos|obligaci[oó]n\s+de\s+producto', re.I)

AUSENCIA = re.compile(r'sin concesi[oó]n(?!\s+del\s+autor\s+\(modo)|SIN LICENCIA\b(?!\s+comercial)|'
                      r'Sin licencia\b(?!\s+comercial)|sin\s+(archivo|fichero)\s+de\s+licencia|'
                      r'FICHERO SIN CONCESI[OÓ]N', re.I)
PROPIO = re.compile(r'propietari[ao]|all rights reserved|todos los derechos reservados', re.I)
REGION = re.compile(r'\b(North America|EMEA|APAC|LATAM)\b')

def filas():
    out = []
    for f in DELIV:
        for i, ln in enumerate(open(f, encoding="utf-8"), 1):
            if ln.lstrip().startswith("|") and SLUG.search(ln):
                out.append({"f": f, "i": i, "linea": ln.rstrip(),
                            "slugs": sorted(set(SLUG.findall(ln)))})
    return out

def main():
    F = filas()
    print(f"=== POBLACION: {len(F)} filas entregables con slug ===\n")

    # ================= 144-P4 =================
    print("=== CONTROLES DE `144-P4` (misma ruta de codigo) ===")
    ok = 0
    t1 = "| x | https://github.com/a/b | **CC-BY-4.0** |"
    c1 = bool(OBLIG.search(t1)); print(f"POS  CC-BY-4.0 cuenta                 = {c1}  (esperado True)"); ok += int(c1)
    t2 = "| x | https://github.com/a/b | **CC0-1.0** dominio publico |"
    c2 = (not OBLIG.search(t2)) and bool(NO_OBLIG.search(t2))
    print(f"NEG  CC0-1.0 NO cuenta                = {c2}  (esperado True)"); ok += int(c2)
    t3 = "| x | https://github.com/a/b | **MIT-0** sin atribucion |"
    c3 = not OBLIG.search(t3); print(f"NEG  MIT-0 NO cuenta                  = {c3}  (esperado True)"); ok += int(c3)
    t4 = "| x | https://github.com/a/b | datos **ODbL-1.0** |"
    c4 = bool(OBLIG.search(t4)); print(f"POS  ODbL-1.0 cuenta                  = {c4}  (esperado True)"); ok += int(c4)
    print(f"CONTROLES: {ok}/4")
    if ok != 4:
        print("🔴 CONTROLES NO PASAN"); sys.exit(1)
    print()

    con_obl = [r for r in F if OBLIG.search(r["linea"])]
    print("=== `144-P4` MEDIDO ===")
    print("   (sellado: 114 filas · ACIERTO [80,150] · REFUTADA [0,79] y [151,inf))")
    print(f"   filas entregables que citan un repo con OBLIGACION DE PRODUCTO : {len(con_obl)}   <-- LA COTA")
    dicen = [r for r in con_obl if DICE_OBLIG.search(r["linea"])]
    print(f"   de esas, filas que NOMBRAN la obligacion en su texto           : {len(dicen)}   (el sobre esperaba 0, NO puntuado)")
    print()
    print("   reparto por familia:")
    fam = collections.Counter()
    for r in con_obl:
        for m in OBLIG.finditer(r["linea"]):
            fam[m.group(0).upper().replace(" ", "-")] += 1
    for k, v in fam.most_common(10):
        print(f"      {k:16s} {v:4d}")
    print()
    print("   reparto por REGION (columna de region cuando la fila la trae):")
    reg = collections.Counter()
    for r in con_obl:
        ms = set(REGION.findall(r["linea"]))
        if ms:
            for m in ms:
                reg[m] += 1
        else:
            reg["(la fila no trae columna de region)"] += 1
    for k, v in reg.most_common():
        print(f"      {k:42s} {v:4d}")
    print()
    print("   reparto por fichero:")
    for k, v in collections.Counter(r["f"] for r in con_obl).most_common():
        print(f"      {k:28s} {v:4d}")
    print()
    print("=== 8 FILAS CON OBLIGACION, CITADAS ===")
    for r in con_obl[:8]:
        print(f"   {r['f']}:{r['i']}  {r['linea'].strip()[:160]}")
    print()

    # ================= 144-P5 =================
    print("=== `144-P5` MEDIDO ===")
    print("   (sellado: 23 filas · ACIERTO [8,45] · REFUTADA [0,7] y [46,inf))")
    par = [r for r in F if AUSENCIA.search(r["linea"]) and PROPIO.search(r["linea"])]
    print(f"   filas en que AUSENCIA y PROPIETARIO aparecen JUNTAS : {len(par)}   <-- LA COTA")
    solo_aus = [r for r in F if AUSENCIA.search(r["linea"]) and not PROPIO.search(r["linea"])]
    solo_pro = [r for r in F if PROPIO.search(r["linea"]) and not AUSENCIA.search(r["linea"])]
    print(f"   filas con SOLO ausencia                             : {len(solo_aus)}")
    print(f"   filas con SOLO propietario                          : {len(solo_pro)}")
    print()
    print("=== LAS FILAS DEL PAR, TODAS, PARA LEER SI CAMBIA LA DECISION ===")
    for r in par:
        print(f"   {r['f']}:{r['i']}")
        print(f"      {r['linea'].strip()[:230]}")
    print()

    json.dump({"poblacion_filas": len(F),
               "cota_144_P4": len(con_obl), "nombran_obligacion": len(dicen),
               "por_familia": dict(fam), "por_region": dict(reg),
               "por_fichero_P4": dict(collections.Counter(r["f"] for r in con_obl)),
               "cota_144_P5": len(par), "solo_ausencia": len(solo_aus),
               "solo_propietario": len(solo_pro),
               "filas_par": [f"{r['f']}:{r['i']}" for r in par],
               "filas_obligacion": [f"{r['f']}:{r['i']}" for r in con_obl],
               "controles_P4": f"{ok}/4"},
              open("compose/code/p144-pertenencia/obligacion144.json", "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
