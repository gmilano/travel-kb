#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Auditoria de la serie de ruido — pasada 84 (travel).

POR QUE EXISTE ESTE INSTRUMENTO.
La regla de flota dice: publicar desde max(noise_series_next, maximo local LEIDO
EN LOS FICHEROS) + 1, nunca desde el campo solo. Medida cuatro veces
(gaming -322, enterprise +30, media -568, retail -281).

Esa regla presupone UNA serie con UN rotulo. En `travel` hay VARIOS rotulos y
mas de uno se declara "LOCAL de travel" por escrito. Esto se mide, no se supone:
de la respuesta depende si esta pasada emite #24, #246 o #647.

DEFECTO PROPIO, DECLARADO (84-D1): la primera version de este fichero buscaba
exactamente `(Censo|Serie) de ruido #` y devolvio MAX #245. Un censo de rotulos
hecho DESPUES encontro 14 redacciones distintas, entre ellas
`Censo de ruido, #638-#646` (una COMA antes del #) y
`Ruido medido - serie local de travel #246-#252`. El maximo real es otro.
=> Un instrumento mas estrecho que su pregunta devuelve un numero y no un error.
   La version de abajo ancla a la PALABRA `ruido` y deja libre lo que sigue.

Obligacion 25 / 62-L3: se mide contra `git show HEAD:`, nunca el working tree.
Obligacion 6 / 127-R4: toda cabecera no-cero se LEE antes de contarla.
"""
import re, subprocess, collections

FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]

def blob(p):
    return subprocess.run(["git", "show", f"HEAD:{p}"], capture_output=True,
                          text=True, check=True).stdout

CORPUS = {p: blob(p) for p in FILES}

# `.*` y NO `[^\n]` -- 89-D6 de retail: en una expresion de corchetes POSIX
# `[^\n]` significa "ni barra ni la letra n", no "cualquier caracter menos salto".
# Ancla: la palabra `ruido`, luego hasta 40 caracteres que NO sean '#', luego el id.
RE_ID = re.compile(r'[Rr]uido[^#]{0,40}#(\d+)(?:\s*[-\u2013\u2014]\s*#(\d+))?')
RE_PASO = re.compile(r'pasada (\d+)')
# el rotulo = las palabras que preceden a 'ruido' en la misma linea
RE_ROT = re.compile(r'([A-Za-zÁÉÍÓÚáéíóúñ]+)\s+(?:de\s+)?[Rr]uido')

reg = []
for path, text in CORPUS.items():
    lines = text.splitlines()
    for i, line in enumerate(lines):
        for m in RE_ID.finditer(line):
            lo, hi = int(m.group(1)), m.group(2)
            # un rango invertido o absurdo no es un rango: se descarta el 2o extremo
            ids = list(range(lo, int(hi) + 1)) if hi and 0 < int(hi) - lo < 40 else [lo]
            rot = RE_ROT.search(line)
            rotulo = (rot.group(1).lower() if rot else "?")
            pas = None
            for j in range(i, -1, -1):
                if lines[j].startswith("## "):
                    mp = RE_PASO.search(lines[j])
                    if mp:
                        pas = int(mp.group(1))
                    break
            for n in ids:
                reg.append((rotulo, n, path, i + 1, pas))

print("=" * 78)
print("1. IDS DE RUIDO POR ROTULO (anclado a la palabra, no a la redaccion)")
print("=" * 78)
por = collections.defaultdict(set)
pas_por = collections.defaultdict(set)
for rotulo, n, path, ln, pas in reg:
    por[rotulo].add(n)
    if pas:
        pas_por[rotulo].add(pas)
for rotulo in sorted(por, key=lambda r: -max(por[r])):
    ns = sorted(por[rotulo])
    print(f"  '{rotulo} ... ruido': {len(ns):3d} ids  #{min(ns)}-#{max(ns)}"
          f"   pasadas={sorted(pas_por[rotulo]) if pas_por[rotulo] else '(sin atribuir)'}")

TODOS = sorted({n for _, n, _, _, _ in reg})
print(f"\n  UNION de todos los rotulos: {len(TODOS)} ids, MAXIMO #{max(TODOS)}")

# --- 2. las dos lineas vivas ------------------------------------------------
print()
print("=" * 78)
print("2. LA PREGUNTA QUE DECIDE EL ID DE ESTA PASADA")
print("=" * 78)
# ultima pasada que emitio cada id alto
ult = {}
for rotulo, n, path, ln, pas in reg:
    if pas and (n not in ult or pas > ult[n][0]):
        ult[n] = (pas, rotulo, path, ln)
recientes = sorted((p, n, r) for n, (p, r, _, _) in ult.items())[-12:]
print("  los 12 ids emitidos por las pasadas MAS RECIENTES:")
for p, n, r in recientes:
    print(f"    pasada {p:3d} -> #{n:<5d} (rotulo '{r}')")
alto = max(TODOS)
serie_baja = sorted(n for _, n, _, _, _ in reg if n < 100)
print(f"\n  linea BAJA (la que usan las pasadas 79-83): #{min(serie_baja)}-#{max(serie_baja)}")
print(f"  maximo ABSOLUTO del corpus bajo cualquier rotulo: #{alto}")
print(f"  ?colisiona #{max(serie_baja)+1} con algun id ya emitido? "
      f"{'SI' if max(serie_baja)+1 in set(TODOS) else 'NO'}")
print(f"  ?colisiona #{alto+1} con algun id ya emitido? "
      f"{'SI' if alto+1 in set(TODOS) else 'NO'}")

# --- 3. control de falso maximo --------------------------------------------
print()
print("=" * 78)
print("3. CONTROL DE FALSO MAXIMO (la trampa que la pasada 77 ya declaro)")
print("=" * 78)
hashes = set()
for path, text in CORPUS.items():
    for m in re.finditer(r'#(\d{1,5})\b', text):
        hashes.add(int(m.group(1)))
print(f"  '#N' distintos en el corpus   : {len(hashes)}, maximo #{max(hashes)}")
print(f"  maximo id de ruido VERIFICADO : #{alto}")
impost = sorted(x for x in hashes if x > alto)
print(f"  '#N' por encima del id maximo : {impost}")
print(f"  -> leer el maximo de '#N' a ciegas daria #{max(hashes)}, que NO es un id "
      "de ruido (es un recuento de estrellas).")

# --- 4. el mapa pasada -> bloque de ids, que es donde se ve el reinicio -----
print()
print("=" * 78)
print("4. MAPA pasada -> IDS EMITIDOS (aqui se ve que la serie NO es monotona)")
print("=" * 78)
bloques = collections.defaultdict(set)
rot_de = collections.defaultdict(set)
for rotulo, n, path, ln, pas in reg:
    if pas:
        bloques[pas].add(n)
        rot_de[pas].add(rotulo)
prev_max = None
for pas in sorted(bloques):
    ns = sorted(bloques[pas])
    marca = ""
    if prev_max is not None and min(ns) < prev_max:
        marca = f"  <== REINICIO/SALTO ATRAS de {prev_max - min(ns)}"
    print(f"  pasada {pas:3d}: #{min(ns)}-#{max(ns)}  "
          f"({len(ns)} ids, rotulo {sorted(rot_de[pas])}){marca}")
    prev_max = max(ns)

print()
print("  VEREDICTO DE LINEA VIVA:")
ultimas = sorted(bloques)[-4:]
print(f"    las 4 pasadas mas recientes con id son {ultimas}")
for p in ultimas:
    print(f"      pasada {p}: #{min(bloques[p])}-#{max(bloques[p])} {sorted(rot_de[p])}")
