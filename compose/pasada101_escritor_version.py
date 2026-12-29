#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Escritor de version -- pasada 101 (travel). `101-P1`. CERO RED.

Escribe la VERSION en las celdas de familia desnuda. UNIDAD: CELDAS (obligacion 119).

OBLIGACION 113: TODA EDICION SE ANCLA CON UN CONTEO DE COINCIDENCIAS.
  Aqui el ancla es DOBLE y se declara:
    (a) la LINEA debe seguir nombrando el slug y publicando la familia desnuda;
    (b) el token de familia desnuda debe aparecer EXACTAMENTE UNA VEZ en la linea.
  Si (b) da != 1 la celda SE DEJA SIN TOCAR. Es la direccion de fallo declarada en
  el sobre: colision de anclaje, no falta de dato. **Una edicion ciega es peor que
  una celda sin version.**

OBLIGACION 120 (nueva de esta pasada): NO se usa el numero de linea heredado de la
  100. Se re-deriva vivo con `pasada101_desnudas_vivas.py` y, aun asi, cada linea se
  RE-VERIFICA por contenido inmediatamente antes de escribir.

🔴 `101-P1c`: ni una celda fuera de la lista puede cambiar de valor declarado. Se
  comprueba DIFIENDO EL CENSO COMPLETO de valores antes/despues, con el mismo
  instrumento de la 99, no con el mio.
"""
import json, re, collections, importlib.util, sys

def carga(p, n):
    s = importlib.util.spec_from_file_location(n, p)
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
FAM = carga("compose/pasada99_familias_publicadas.py", "famW")

def censo():
    """censo completo de valores declarados: {valor: n}, con el instrumento de la 99"""
    celdas, _ = FAM.celdas_de_columna_licencia()
    c = collections.Counter()
    for cel, f, i in celdas:
        v = FAM.valor_declarado(cel)
        if v and len(v) <= 60: c[v] += 1
    return c

ANTES = censo()
print(f"censo ANTES: {len(ANTES)} valores distintos · {sum(ANTES.values())} celdas")

D = json.load(open("compose/pasada101_desnudas_vivas.json", encoding="utf-8"))
ed = D["editables"]
print(f"celdas candidatas: {len(ed)}\n")

# agrupar por fichero, y escribir de ABAJO hacia ARRIBA para no mover anclas
porf = collections.defaultdict(list)
for e in ed: porf[e["fichero"]].append(e)

escritas, saltadas, detalle = 0, [], []
for f, items in porf.items():
    lineas = open(f, encoding="utf-8").read().split("\n")
    n_f = 0
    for e in sorted(items, key=lambda x: -x["linea"]):
        i, fam, ver, slug = e["linea"], e["familia"], e["version"], e["slug"]
        if not (0 < i <= len(lineas)):
            saltadas.append((f, i, fam, slug, "linea fuera de rango")); continue
        L = lineas[i-1]
        short = slug.split("/")[-1]
        # ancla (a): la linea sigue nombrando el repositorio
        if slug not in L and short not in L:
            saltadas.append((f, i, fam, slug, "la linea ya no nombra el repo")); continue
        # ancla (b): el token desnudo aparece EXACTAMENTE una vez
        rx = re.compile(rf'(?<![\w-]){re.escape(fam)}(?![\w./-]*\d)')
        n = len(rx.findall(L))
        if n != 1:
            saltadas.append((f, i, fam, slug, f"colision de anclaje: {n} coincidencias"))
            continue
        lineas[i-1] = rx.sub(ver, L, count=1)
        escritas += 1; n_f += 1
        detalle.append({"fichero": f, "linea": i, "de": fam, "a": ver,
                        "repo": slug, "coincidencias": n})
    open(f, "w", encoding="utf-8").write("\n".join(lineas))
    print(f"  {f:<28} {n_f:>3} celdas escritas")

print(f"\n{'='*78}")
print(f"  🥇 `101-P1a` CELDAS ESCRITAS: {escritas} de {len(ed)}  (bar sellado: >= 70)")
print(f"     veredicto: {'ACIERTO' if escritas >= 70 else 'REFUTADA'}")
print(f"{'='*78}")
print(f"  celdas saltadas: {len(saltadas)}  (suma {escritas}+{len(saltadas)}={escritas+len(saltadas)})")
mot = collections.Counter(s[4].split(':')[0] for s in saltadas)
for m, n in mot.most_common(): print(f"     {m}: {n}")
for s in saltadas[:10]: print(f"       - {s[0]}:{s[1]} `{s[2]}` {s[3]} -> {s[4]}")

porver = collections.Counter(d["a"] for d in detalle)
print(f"\n  por version destino, con su suma (obligacion 118):")
for v, n in porver.most_common(): print(f"     {v:<16} {n:>3}")
print(f"     {'SUMA':<16} {sum(porver.values()):>3}")

# --- `101-P1c`: nada fuera de la lista cambia -----------------------------
DESPUES = censo()
print(f"\ncenso DESPUES: {len(DESPUES)} valores distintos · {sum(DESPUES.values())} celdas")
esperado_baja = collections.Counter(e["valor"] for e in ed
                                    if any(d["linea"]==e["linea"] and d["fichero"]==e["fichero"]
                                           for d in detalle))
inesperados = []
for v in set(ANTES) | set(DESPUES):
    d = DESPUES.get(v,0) - ANTES.get(v,0)
    if d == 0: continue
    fam_v, _ = None, None
    # una bajada esperada es la de un valor de la lista; una subida esperada es
    # la de una version destino
    if d < 0 and v in esperado_baja: continue
    if d > 0 and v in set(porver): continue
    inesperados.append((v, ANTES.get(v,0), DESPUES.get(v,0), d))
print(f"\n  🔴 `101-P1c` VALORES QUE CAMBIAN SIN ESTAR EN LA LISTA: {len(inesperados)}")
for v, a, b, d in inesperados[:15]:
    print(f"     {v!r:<30} {a} -> {b} ({d:+d})")
print(f"     veredicto: {'ACIERTO' if not inesperados else 'REFUTADA'}")

json.dump({"escritas": escritas, "detalle": detalle,
           "saltadas": [list(s) for s in saltadas],
           "por_version": dict(porver),
           "p1c_inesperados": inesperados},
          open("compose/pasada101_escritor_resultado.json","w"), indent=1, ensure_ascii=False)
print("\n  escrito compose/pasada101_escritor_resultado.json")
