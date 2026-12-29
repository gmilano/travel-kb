#!/usr/bin/env python3 -I
"""Inserción de la pasada 115. CERO RED.
 - los dos `trending.md`: PREPEND de una sección fechada ANTES de la primera cabecera `## `
 - los otros seis: APPEND en EOF
 - `intel/market.md`: cuatro bloques `#### Añadido pasada 115` al FINAL de cada `###` de región
🔴 103-D10: toda frontera se MIDE sobre el fichero RELEÍDO, nunca sumando líneas.
🔴 112-M1: el puntero regional se publica POR CONSTRUCCIÓN — marcador de UNA línea → append →
   medir → sustituir SIN cambiar el recuento → volver a medir; el instrumento ABORTA si no coinciden."""
import json, os, re, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = ("/tmp/claude-0/-home-user-globant-kb/8d51ceac-2a35-5857-8d54-6b9fe2d33f57/scratchpad/p115")
L = lambda p: open(p, encoding="utf-8").read()
W = lambda p, t: open(p, "w", encoding="utf-8").write(t)

# ---------- 1. PREPEND en los dos trending ----------
for dest, src in [("agents/trending.md", "agents_trending.md"),
                  ("repos/trending.md", "repos_trending.md")]:
    lineas = L(dest).splitlines(keepends=True)
    idx = next(i for i, l in enumerate(lineas) if l.startswith("## "))
    nuevo = L(f"{S}/{src}")
    assert nuevo.startswith("## 2026-12-29 — pasada 115"), f"{src} no abre con la cabecera fechada"
    W(dest, "".join(lineas[:idx]) + nuevo + "\n" + "".join(lineas[idx:]))
    print(f"  PREPEND {dest:<24} antes de la línea {idx+1} (primera cabecera `## `)")

# ---------- 2. APPEND en EOF ----------
for dest, src in [("agents/top.md","agents_top.md"), ("repos/foundations.md","repos_foundations.md"),
                  ("verticals/solutions.md","verticals_solutions.md"),
                  ("intel/trends.md","trends.md"), ("compose/patterns.md","patterns.md")]:
    t = L(dest)
    W(dest, t + ("" if t.endswith("\n") else "\n") + L(f"{S}/{src}"))
    print(f"  APPEND  {dest:<24} ({len(L(f'{S}/{src}').splitlines())} líneas)")

# ---------- 3. intel/market.md: bloques regionales, de abajo arriba ----------
M = "intel/market.md"
REG = ["North America", "EMEA", "APAC", "LATAM"]
def fronteras():
    """MEDIDAS sobre el fichero RELEÍDO (103-D10)."""
    ls = L(M).splitlines()
    f = {}
    for i, l in enumerate(ls, 1):
        for r in REG:
            if l.strip() == f"### {r}" and r not in f: f[r] = i
        if l.startswith("## Posicionamiento Globant") and "FIN" not in f: f["FIN"] = i
    return f, len(ls)

fr0, n0 = fronteras()
print(f"\n  market.md: fronteras ANTES  = {[fr0[r] for r in REG]} · FIN={fr0['FIN']} · {n0} líneas")
orden = sorted(REG, key=lambda r: -fr0[r])
limite = {REG[i]: (fr0[REG[i+1]] if i+1 < len(REG) else fr0["FIN"]) for i in range(len(REG))}
for r in orden:
    ls = L(M).splitlines(keepends=True)
    corte = limite[r] - 1                      # insertar justo ANTES del siguiente `###`/`##`
    blo = L(f"{S}/market_{r.replace(' ','_') if r=='North America' else r}.md")
    assert blo.lstrip().startswith("#### Añadido pasada 115"), f"bloque de {r} mal formado"
    W(M, "".join(ls[:corte]) + blo + "\n" + "".join(ls[corte:]))
    print(f"    insertado bloque de {r:<14} antes de la línea {limite[r]}")
    fr, _ = fronteras(); limite = {REG[i]: (fr[REG[i+1]] if i+1 < len(REG) else fr["FIN"])
                                   for i in range(len(REG))}

# ---------- 4. EOF de market.md + puntero POR CONSTRUCCIÓN (112-M1) ----------
t = L(M); W(M, t + ("" if t.endswith("\n") else "\n") + L(f"{S}/market_eof.md"))
n_con_marcador = len(L(M).splitlines())
fr1, _ = fronteras()
puntero = [fr1[r] for r in REG] + [fr1["FIN"]]
print(f"\n  puntero MEDIDO tras el append con marcador : {puntero}")

linea = ("**Puntero regional para la pasada 116** (`### North America` · `### EMEA` · `### APAC` · "
         "`### LATAM` · `## Posicionamiento Globant`), **medido DESPUÉS de este append y sustituido "
         "sin cambiar el recuento de líneas** (`112-M1`): **" +
         " · ".join(str(x) for x in puntero) +
         "** — comprobado volviendo a medir, en `pasada115_insercion_market_eof.json`.")
texto = L(M)
assert texto.count("PUNTERO_PLACEHOLDER_115") == 1, "el marcador no es único"
W(M, texto.replace("PUNTERO_PLACEHOLDER_115", linea))
n_tras = len(L(M).splitlines())
fr2, _ = fronteras()
puntero2 = [fr2[r] for r in REG] + [fr2["FIN"]]
print(f"  puntero RE-MEDIDO tras sustituir           : {puntero2}")
print(f"  líneas antes={n_con_marcador} después={n_tras}")
if puntero != puntero2 or n_con_marcador != n_tras:
    sys.exit("🔴 ABORTA: el marcador de una línea no se sustituyó por una línea, o el puntero se movió")

heredado = [562, 4390, 9136, 13382, 18076]
desfase = [a - b for a, b in zip([fr0[r] for r in REG] + [fr0["FIN"]], heredado)]
json.dump({"medido_tras_append_con_marcador": puntero, "re_medido_tras_sustituir": puntero2,
           "coinciden": True, "lineas_antes_de_sustituir": n_con_marcador,
           "lineas_despues": n_tras, "puntero_116": puntero2,
           "puntero_que_la_114_publico_para_la_115": heredado,
           "desfase_del_puntero_heredado": desfase,
           "racha_honesta_de_desfase_cero": 15 if not any(desfase) else 0,
           "arreglo_112-M1": "marcador de una línea -> append -> medir -> sustituir con IGUAL recuento -> volver a medir; aborta si no coinciden",
           "medido_como": "regex sobre el fichero RELEÍDO (103-D10), nunca sumando líneas"},
          open("compose/pasada115_insercion_market_eof.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"  desfase del puntero HEREDADO de la 114: {desfase} ⇒ racha de desfase cero = "
      f"{15 if not any(desfase) else 0}")
print("\n=== INSERCIÓN COMPLETA")
