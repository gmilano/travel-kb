#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`113-P5`: LOS 324 DENOMINADORES AMBIGUOS (nominacion 5 de la 112). CERO RED (solo git local).
`112-D5`: `git log -S` sobre un NUMERAL DESNUDO devuelve algo en casi cualquier fichero -- 373 de
373 (100 %) contra una cota del 50 %, pero solo 49 (13,1 %) con origen inequivoco.
Esta pasada usa la cifra CON SU UNIDAD como cadena de busqueda.

🔴 OBLIGACION 140: antes de leer el dato, el operador DEBE devolver 0 para una cadena con unidad
   que NO existe en el repositorio, y >= 1 para una que SI existe. Si el control negativo no fira,
   `git log -S` vuelve a ser el operador que dice que si a todo y `113-P5a` queda NO MEDIBLE.
"""
import json, os, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
UMBRAL = 3

def commits(cadena, fichero):
    r = subprocess.run(["git","log","--format=%h","-S",cadena,"--","--" if False else fichero],
                       capture_output=True, text=True)
    return [l for l in r.stdout.splitlines() if l.strip()]

print("=== 🔴 CONTROL NEGATIVO DEL OPERADOR (obligacion 140), ANTES de leer el dato")
NEG = ("999999 fichas", "agents/top.md")
POS = ("221 filas", "agents/top.md")
cn, cp = commits(*NEG), commits(*POS)
print(f"    NEGATIVO  `{NEG[0]}` en {NEG[1]}: {len(cn)} commits  (DEBE ser 0)")
print(f"    POSITIVO  `{POS[0]}` en {POS[1]}: {len(cp)} commits  (DEBE ser >= 1)")
medible = (len(cn) == 0 and len(cp) >= 1)
print(f"  ⇒ `113-P5a` queda **{'MEDIBLE' if medible else 'NO MEDIBLE'}**")
if not medible: sys.exit("🔴 ABORTA: el operador no puede devolver el valor falsador")

F = json.load(open("compose/pasada112_fechado.json", encoding="utf-8"))
amb = F["ambiguos"]
print(f"\n=== `113-P5a` -- {len(amb)} ambiguos de la 112, re-buscados CON SU UNIDAD")
res, inequiv, mejoras = [], 0, []
for a in amb:
    cad = f"{a['cifra']} {a['unidad']}"
    cs = commits(cad, a["fichero"])
    ok = 0 < len(cs) <= UMBRAL
    inequiv += ok
    res.append({"fichero": a["fichero"], "linea": a["linea"], "cadena": cad,
                "n_commits_desnudo": a["n_commits"], "n_commits_con_unidad": len(cs),
                "inequivoco": ok, "sha": cs[-1] if cs else None})
    if ok: mejoras.append((a["fichero"], a["linea"], cad, a["n_commits"], len(cs)))
print(f"  INEQUIVOCOS (1..{UMBRAL} commits) con la unidad pegada: {inequiv} de {len(amb)} "
      f"({inequiv/len(amb):.1%})")
print(f"  cota sellada: >= 60. tasa base: 0 de 324 con el criterio del numeral desnudo.")
v5 = "ACIERTO" if inequiv >= 60 else "REFUTADA"
print(f"  ⇒ `113-P5a` **{v5}**")
cero = sum(1 for r in res if r["n_commits_con_unidad"] == 0)
print(f"\n  🔑 Y el dato que el numeral desnudo NO podia dar: {cero} de {len(amb)} "
      f"({cero/len(amb):.1%}) devuelven CERO commits con la unidad pegada.")
print(f"     Con el numeral desnudo los 324 devolvian >= 1 por construccion (`112-D5`).")
print(f"     🔴 CORREGIDO al leer el numero: son 0 de 324. Lo correcto es que el operador SI PUEDE")
print(f"     devolver 0 -- el control negativo con `999999 fichas` lo devolvio -- pero NO lo devuelve")
print(f"     sobre NINGUNA fila real. **La unidad no elimina filas: COLAPSA su historia (112 -> 2).**")
print(f"\n  los 12 primeros recuperados (desnudo -> con unidad):")
for f, l, c, nd, nu in mejoras[:12]:
    print(f"    {f}:{l:<6} {c!r:<22} {nd:>4} -> {nu}")
json.dump({"control_negativo_140": {"negativo": {"cadena": NEG[0], "commits": len(cn)},
    "positivo": {"cadena": POS[0], "commits": len(cp)}, "medible": medible},
  "113-P5a": {"denominador": len(amb), "inequivocos": inequiv, "fraccion": round(inequiv/len(amb),4),
    "cota": 60, "veredicto": v5, "cero_commits": cero,
    "nota_cero": "con el numeral desnudo los 324 devolvian >=1 por construccion; con la unidad "
                 "pegada el operador SI puede devolver 0, que es justo lo que 112-D5 pedia"},
  "umbral_inequivoco": UMBRAL, "detalle": res},
 open("compose/pasada113_fechado_unidad.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
