#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pasada 145 — correccion de `145-P5` por `145-D4`. CERO RED.

🔴 `145-D4`: la lista `OBLIG` sellada por la 144 mete `OpenStreetMap` entre las FAMILIAS DE
LICENCIA. No lo es: es una FUENTE DE DATOS. Las 7 filas que casan SOLO ese token llevan
licencia propia Apache-2.0, MIT, GPL-3.0 o EUPL-1.2 —ninguna ODbL— y una de ellas
(`repos/foundations.md:752`) ni siquiera es un repositorio, es el historial de licencia del
wiki de OSM. Anotarlas como si su concesion obligase en el producto es FALSO.

La obligacion de OSM es REAL, pero recae sobre el DATO (ODbL: atribuir la fuente y compartir
la base derivada), no sobre el codigo que lo lee. Esa distincion es justo la que el entregable
necesita y la que la regex colapsaba. Se re-escribe con rama propia para ese caso.

Primero DESHACE la anotacion de la corrida anterior y luego la re-aplica.
"""
import re, sys, json, collections

DELIV = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md"]
SLUG = re.compile(r'github\.com/([A-Za-z0-9][\w.-]*/[\w.-]+)')
OBLIG = re.compile(r'\b(CC[- ]?BY(?:[- ]?SA|[- ]?NC)?(?:[- ]?[34]\.0)?|ODbL(?:-1\.0)?|'
                   r'ODC-?BY|GFDL|OpenStreetMap)\b', re.I)
MARCA = "⚖️ Obligación de producto:"
MARCA_DATO = "⚖️ Obligación sobre el DATO (no sobre esta licencia):"
# para deshacer: desde cualquiera de las dos marcas hasta el final de la celda
UNDO = re.compile(r'\s*(?:' + re.escape(MARCA) + r'|' + re.escape(MARCA_DATO) + r').*?(?=\s*\|\s*$)')

def deber(linea):
    fams = {m.group(0).upper().replace(" ", "-") for m in OBLIG.finditer(linea)}
    solo_osm = fams == {"OPENSTREETMAP"}
    nc = any("NC" in f for f in fams)
    sa = any("SA" in f for f in fams) or any("ODBL" in f for f in fams)
    gfdl = any("GFDL" in f for f in fams)
    if solo_osm:
        return (f"{MARCA_DATO} consume datos de **OpenStreetMap**, cuya **ODbL** obliga a "
                "**atribuir la fuente en el producto** y a **publicar la base derivada** si se "
                "redistribuye. **La licencia de este repositorio es otra y está en su propia "
                "celda: el deber viaja con el DATO, no con el código.**")
    partes = []
    if nc:
        partes.append("🔴 **uso NO COMERCIAL** — para un entregable de cliente esto es un **VETO**, "
                      "no un deber que se pueda cumplir")
    if sa:
        partes.append("**atribuir en la interfaz del producto Y publicar la base derivada bajo la "
                      "misma licencia** (*share-alike* de datos: alcanza al DATO, no al código que "
                      "lo lee)")
    elif gfdl:
        partes.append("**atribuir y redistribuir la documentación derivada bajo la misma licencia**")
    elif not nc:
        partes.append("**atribuir en la interfaz del producto del cliente** — el deber viaja al "
                      "entregable, no se queda en el repositorio")
    return f"{MARCA} " + "; ".join(partes) + "."

print("=== CONTROLES de la correccion (antes de tocar nada) ===")
ok, pos_ok = 0, True
t_osm = "| [r](https://github.com/a/b) | Apache-2.0 | ruteo sobre OpenStreetMap |"
t_by  = "| [r](https://github.com/a/b) | CC-BY-4.0 |"
t_sa  = "| [r](https://github.com/a/b) | CC-BY-SA-4.0 |"
t_nc  = "| [r](https://github.com/a/b) | CC-BY-NC-4.0 |"
c1 = MARCA_DATO in deber(t_osm) and "está en su propia" in deber(t_osm)
print(f"POS  OSM-solo -> obligacion sobre el DATO, no la licencia = {c1}  (esperado True)"); ok+=int(c1); pos_ok&=c1
c2 = MARCA in deber(t_by) and MARCA_DATO not in deber(t_by)
print(f"POS  CC-BY -> obligacion de PRODUCTO                      = {c2}  (esperado True)"); ok+=int(c2); pos_ok&=c2
c3 = "share-alike" in deber(t_sa)
print(f"POS  CC-BY-SA -> share-alike                              = {c3}  (esperado True)"); ok+=int(c3); pos_ok&=c3
c4 = "VETO" in deber(t_nc)
print(f"POS  CC-BY-NC -> VETO                                     = {c4}  (esperado True)"); ok+=int(c4); pos_ok&=c4
# control del DESHACER: aplicar y deshacer devuelve la linea original
orig = "| a | b | c |"
anotada = orig[:-1].rstrip() + " " + deber(t_by) + " |"
vuelta = UNDO.sub("", anotada)
c5 = (vuelta == orig)
print(f"NEG  deshacer(anotar(x)) == x                             = {c5}  (esperado True)")
print(f"        orig='{orig}'  vuelta='{vuelta}'")
ok+=int(c5); pos_ok&=c5
print(f"CONTROLES: {ok}/5")
if not pos_ok:
    print("🔴 UN CONTROL NO PASA — no se escribe nada"); sys.exit(1)
print()

deshechas, escritas, por_clase = 0, [], collections.Counter()
for f in DELIV:
    L = open(f, encoding="utf-8").read().split("\n")
    antes = len(L)
    for n, ln in enumerate(L):
        if MARCA not in ln and MARCA_DATO not in ln:
            continue
        p0 = ln.count("|")
        limpia = UNDO.sub("", ln)
        if limpia.count("|") != p0:
            print(f"🔴 {f}:{n+1} el deshacer cambia columnas — se deja como esta"); continue
        deshechas += 1
        txt = deber(limpia)
        nueva = limpia.rstrip()[:-1].rstrip() + " " + txt + " |"
        if nueva.count("|") != p0:
            print(f"🔴 {f}:{n+1} la re-anotacion cambia columnas — se deja limpia"); L[n] = limpia; continue
        L[n] = nueva
        escritas.append(f"{f}:{n+1}")
        por_clase["DATO (OSM)" if MARCA_DATO in txt else "PRODUCTO"] += 1
    despues = len(L)
    print(f"   {f}: {antes} -> {despues} lineas  {'OK' if antes == despues else '🔴'}")
    if antes != despues:
        sys.exit(1)
    open(f, "w", encoding="utf-8").write("\n".join(L))

print()
print(f"=== CORRECCION `145-D4` APLICADA: {deshechas} anotaciones deshechas y re-escritas ===")
for k, v in por_clase.most_common():
    print(f"   {k:16s} {v:4d}")
json.dump({"controles": f"{ok}/5", "deshechas": deshechas, "reescritas": len(escritas),
           "por_clase": dict(por_clase), "refs": escritas},
          open("compose/code/p145-denominador/obligacion145b.json", "w"), indent=1, ensure_ascii=False)
