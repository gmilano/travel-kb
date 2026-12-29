#!/usr/bin/env python3 -I
"""Continuación de la inserción de market.md: falta el bloque de North America (el primer
intento falló por el NOMBRE DEL FICHERO de origen, `market_NA.md`, no por la posición: los
otros tres bloques ya están insertados y NO se vuelven a insertar) + el puntero POR
CONSTRUCCIÓN (112-M1). CERO RED."""
import json, os, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = "/tmp/claude-0/-home-user-globant-kb/8d51ceac-2a35-5857-8d54-6b9fe2d33f57/scratchpad/p115"
M = "intel/market.md"
REG = ["North America", "EMEA", "APAC", "LATAM"]
L = lambda p: open(p, encoding="utf-8").read()
W = lambda p, t: open(p, "w", encoding="utf-8").write(t)

def fronteras():
    ls = L(M).splitlines(); f = {}
    for i, l in enumerate(ls, 1):
        for r in REG:
            if l.strip() == f"### {r}" and r not in f: f[r] = i
        if l.startswith("## Posicionamiento Globant") and "FIN" not in f: f["FIN"] = i
    return f, len(ls)

# idempotencia: las tres ya puestas se cuentan ANTES de tocar nada (obligación 141)
ya = L(M).count("#### Añadido pasada 115")
print(f"  bloques `#### Añadido pasada 115` ya presentes: {ya}")
assert ya == 3, f"esperaba 3 bloques ya insertados, hay {ya}"

fr, n0 = fronteras()
print(f"  fronteras ANTES = {[fr[r] for r in REG]} · FIN={fr['FIN']} · {n0} líneas")
ls = L(M).splitlines(keepends=True)
corte = fr["EMEA"] - 1                    # final de North America = justo antes de `### EMEA`
blo = L(f"{S}/market_NA.md")
assert blo.lstrip().startswith("#### Añadido pasada 115")
W(M, "".join(ls[:corte]) + blo + "\n" + "".join(ls[corte:]))
print(f"    insertado bloque de North America antes de la línea {fr['EMEA']}")
assert L(M).count("#### Añadido pasada 115") == 4, "no quedaron cuatro bloques"

# --- EOF + puntero por construcción ---
t = L(M); W(M, t + ("" if t.endswith("\n") else "\n") + L(f"{S}/market_eof.md"))
n_con = len(L(M).splitlines())
fr1, _ = fronteras(); puntero = [fr1[r] for r in REG] + [fr1["FIN"]]
print(f"\n  puntero MEDIDO tras el append con marcador : {puntero}")
linea = ("**Puntero regional para la pasada 116** (`### North America` · `### EMEA` · `### APAC` · "
         "`### LATAM` · `## Posicionamiento Globant`), **medido DESPUÉS de este append y sustituido "
         "sin cambiar el recuento de líneas** (`112-M1`): **" + " · ".join(map(str, puntero)) +
         "** — comprobado volviendo a medir, en `pasada115_insercion_market_eof.json`.")
texto = L(M)
assert texto.count("PUNTERO_PLACEHOLDER_115") == 1, "el marcador no es único"
W(M, texto.replace("PUNTERO_PLACEHOLDER_115", linea))
n_tras = len(L(M).splitlines())
fr2, _ = fronteras(); puntero2 = [fr2[r] for r in REG] + [fr2["FIN"]]
print(f"  puntero RE-MEDIDO tras sustituir           : {puntero2}")
print(f"  líneas antes={n_con} después={n_tras}")
if puntero != puntero2 or n_con != n_tras:
    sys.exit("🔴 ABORTA: el marcador de una línea no se sustituyó por una línea, o el puntero se movió")

heredado = [562, 4390, 9136, 13382, 18076]
desfase = [a - b for a, b in zip([fr[r] for r in REG] + [fr["FIN"]], heredado)]
json.dump({"medido_tras_append_con_marcador": puntero, "re_medido_tras_sustituir": puntero2,
           "coinciden": True, "lineas_antes_de_sustituir": n_con, "lineas_despues": n_tras,
           "puntero_116": puntero2, "puntero_que_la_114_publico_para_la_115": heredado,
           "desfase_del_puntero_heredado": desfase,
           "racha_honesta_de_desfase_cero": 15 if not any(desfase) else 0,
           "115-D6": ("el primer instrumento de inserción abortó por el NOMBRE del fichero de "
                      "origen (`market_NA.md` contra `market_North_America.md`) DESPUÉS de insertar "
                      "tres de los cuatro bloques. 🔑 Lo que lo hizo reparable sin daño fue que los "
                      "bloques se insertan de ABAJO ARRIBA y cada frontera se RE-MIDE sobre el "
                      "fichero releído: la posición de los tres ya puestos siguió siendo correcta y "
                      "la continuación sólo tuvo que contar cuántos había (3) antes de tocar nada."),
           "arreglo_112-M1": "marcador de una línea -> append -> medir -> sustituir con IGUAL recuento -> volver a medir; aborta si no coinciden",
           "medido_como": "regex sobre el fichero RELEÍDO (103-D10), nunca sumando líneas"},
          open("compose/pasada115_insercion_market_eof.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"  desfase del puntero HEREDADO de la 114: {desfase} ⇒ racha de desfase cero = "
      f"{15 if not any(desfase) else 0}")
print("\n=== INSERCIÓN DE market.md COMPLETA")
