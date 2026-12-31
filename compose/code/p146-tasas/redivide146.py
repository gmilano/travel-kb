#!/usr/bin/env python3
"""Pasada 146 - el PRODUCTO de la nominacion 1: re-dividir por 286 SOLO lo que es conmensurable.
La naturaleza se toma de la IDENTIDAD DEL DENOMINADOR (`144-P1`: 161 = SLUGS, 200 = CELDAS;
238 = SLUGS, 300 = CELDAS), no de la prosa (`146-D1`).
"""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
os.chdir(ROOT)
D = "compose/code/p146-tasas"
t = json.load(open(D + "/tasas146.json"))["P1_detalle"]

UNIDAD = {"238": "SLUG", "161": "SLUG", "300": "CELDA", "300.": "CELDA", "200": "CELDA"}
NUEVO = 286  # clase_A_ausencia, CELDAS

filas, slug_den = [], []
for x in t:
    den = x["den"]; u = UNIDAD.get(den, "?")
    try:
        num = float(x["num"].replace(".", ""))
        d = float(den.replace(".", "").rstrip("."))
    except ValueError:
        continue
    if d == 0:
        continue
    viejo = 100.0 * num / d
    if u == "CELDA":
        nuevo = 100.0 * num / NUEVO
        cambia = abs(nuevo - viejo) >= 0.05
        cruza50 = (viejo >= 50) != (nuevo >= 50)
        filas.append({"ref": x["ref"], "num": x["num"], "den": den, "pct_viejo": round(viejo, 1),
                      "pct_nuevo_sobre_286": round(nuevo, 1), "cambia_valor": cambia,
                      "cambia_signo_en_50": cruza50, "texto": x["texto"][:150]})
    else:
        slug_den.append({"ref": x["ref"], "num": x["num"], "den": den, "unidad": u,
                         "texto": x["texto"][:150]})

cv = sum(1 for f in filas if f["cambia_valor"])
cs = sum(1 for f in filas if f["cambia_signo_en_50"])
out = {"denominador_nuevo": NUEVO, "conmensurables_CELDA": len(filas),
       "no_conmensurables_SLUG": len(slug_den), "cambian_valor": cv,
       "cambian_signo_cruzando_50": cs, "tabla": filas, "excluidas_por_unidad": slug_den}
json.dump(out, open(D + "/redivide146.json", "w"), ensure_ascii=False, indent=1)

print(f"=== Re-division sobre {NUEVO} CELDAS (nominacion 1 de la 145) ===")
print(f"  conmensurables (denominador en CELDAS) : {len(filas)}")
print(f"  EXCLUIDAS (denominador en SLUGS)       : {len(slug_den)}  <- re-dividirlas seria error de categoria")
print(f"  de las conmensurables, cambian valor   : {cv}")
print(f"  cambian de SIGNO cruzando el 50 %      : {cs}")
print()
for f in filas:
    m = "  🔴SIGNO" if f["cambia_signo_en_50"] else ("  valor" if f["cambia_valor"] else "  =    ")
    print(f"{m} {f['ref']:28} {f['num']}/{f['den']} = {f['pct_viejo']:5.1f}%  ->  /286 = {f['pct_nuevo_sobre_286']:5.1f}%")
print("\n  EXCLUIDAS por unidad (numerador de SLUGS, 286 cuenta CELDAS):")
for f in slug_den:
    print(f"    {f['ref']:28} {f['num']}/{f['den']}")
