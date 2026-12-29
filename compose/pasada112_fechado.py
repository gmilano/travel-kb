#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`112-P4a` -- NOMINACION 4 de la 111: ¿cuantos de los 373 denominadores SIN ANCLA se pueden
fechar automaticamente con `git log -S<cifra> -- <fichero>`? CERO RED (solo historia local).

🔴 Obligacion 116: los 373 se RE-DERIVAN con el FILTRO (subconjunto de alta precision de la 111:
   unidades = celda/celdas/ficheros de contenido/fila/filas/pares/slug/slugs), no con el nombre.
🔴 CONTROL antes de cualquier cifra: `git log -S` tiene que (a) HALLAR una cadena que esta en el
   fichero y (b) NO HALLAR una que no esta. Una asercion negativa sola no es un control (`89-D2`).
🔴 `111-D1`: nada de `| head` sobre el productor.
"""
import json, os, re, subprocess, sys
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
d = json.load(open("compose/pasada111_denominadores.json", encoding="utf-8"))
UNID = set(d["alta_precision"]["unidades"])

filas = [f for f in d["filas"] if f["unidad"] in UNID]
sin_ancla = [f for f in filas if not (f["con_sha"] or f["con_fecha"])]
print(f"=== RE-DERIVADO: {len(filas)} denominadores de alta precision (sellado 395) · "
      f"sin ancla: {len(sin_ancla)} (sellado 373)")

def log_S(cifra, fichero):
    p = subprocess.run(["git","log","--format=%H %ad","--date=short","-S", cifra, "--", fichero],
                       capture_output=True, text=True, timeout=120)
    return [l for l in p.stdout.splitlines() if l.strip()]

print("\n=== CONTROLES de `git log -S`")
ctrl_pos = log_S("Serie de ruido #51", "agents/trending.md")
ctrl_neg = log_S("ZZZ-cadena-que-no-existe-en-esta-KB-9f3a", "agents/trending.md")
print(f"  {'OK ' if ctrl_pos else 'MAL'} POSITIVO  cadena presente -> {len(ctrl_pos)} commits"
      + (f" (mas reciente {ctrl_pos[0][:7]} {ctrl_pos[0][41:]})" if ctrl_pos else ""))
print(f"  {'OK ' if not ctrl_neg else 'MAL'} NEGATIVO  cadena ausente -> {len(ctrl_neg)} commits")
if not ctrl_pos or ctrl_neg: sys.exit("🔴 ABORTA: los controles de `git log -S` no pasan")
prof = int(subprocess.run(["git","rev-list","--count","HEAD"], capture_output=True, text=True).stdout)
print(f"  profundidad de la historia local: {prof} commits (si fuera 1, TODO saldria 'no fechable')")

fechados, no, ambiguos = [], [], []
for f in sin_ancla:
    # se busca la CIFRA tal como aparece en el texto, no el texto entero: es lo que pedia la nominacion
    commits = log_S(f["cifra"], f["fichero"])
    if not commits:
        no.append(f); continue
    fecha = commits[0][41:].strip(); sha = commits[0][:7]
    reg = {**f, "sha": sha, "fecha": fecha, "n_commits": len(commits)}
    (ambiguos if len(commits) > 3 else fechados).append(reg)

n_ok = len(fechados) + len(ambiguos)
tasa = n_ok / len(sin_ancla)
print(f"\n=== `112-P4a`: fechables {n_ok} de {len(sin_ancla)} = {tasa:.4f} (cota >= 0,50) => "
      f"{'ACIERTO' if tasa >= 0.50 else 'REFUTADA'}")
print(f"    de ellos, CON UN SOLO ORIGEN PLAUSIBLE (<= 3 commits): {len(fechados)} = "
      f"{len(fechados)/len(sin_ancla):.4f}")
print(f"    AMBIGUOS (> 3 commits tocan esa cifra en ese fichero): {len(ambiguos)}")
print(f"    NO fechables: {len(no)}")
print("\n    muestra de fechados inequivocos:")
for f in fechados[:8]:
    print(f"      {f['fichero']:<22} l.{f['linea']:<6} cifra={f['cifra']:<7} -> {f['sha']} {f['fecha']}"
          f"  ({f['n_commits']} commits)  «{f['texto'][:52]}»")
print("\n    muestra de NO fechables (la cifra no aparece en ningun diff de ese fichero):")
for f in no[:5]:
    print(f"      {f['fichero']:<22} l.{f['linea']:<6} cifra={f['cifra']:<7} «{f['texto'][:60]}»")

json.dump({"rederivado": {"alta_precision": len(filas), "sin_ancla": len(sin_ancla)},
 "controles": {"positivo_commits": len(ctrl_pos), "negativo_commits": len(ctrl_neg),
               "profundidad_historia": prof},
 "112-P4a": {"fechables": n_ok, "denominador": len(sin_ancla), "tasa": tasa, "cota": 0.50,
             "inequivocos": len(fechados), "ambiguos": len(ambiguos), "no_fechables": len(no),
             "veredicto": "ACIERTO" if tasa >= 0.50 else "REFUTADA"},
 "fechados": fechados, "ambiguos": ambiguos, "no_fechables": no},
 open("compose/pasada112_fechado.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n=== escrito compose/pasada112_fechado.json")
