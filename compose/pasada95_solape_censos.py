#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Solape de los DOS censos -- pasada 95 (travel). Resuelve `95-P4` y `95-P3`.

Obligacion 105: dos censos de duenyos distintos. `95-P4` sella que el solape es
< 90 % del censo MENOR, por mecanismo nombrado (criterios de inclusion distintos,
licencias OPUESTAS: Apache-2.0 frente a AGPL-3.0).
🔴 `89-D7` de `retail`: una forma PARECIDA no es una clave. Si no comparten un
identificador comparable, la prediccion es INPUNTUABLE y el hueco se declara --
NO se fabrica una comparacion por nombre aproximado.
Obligacion 111: `95-P3` audita la frase heredada de la 94 ("el denominador listo
para usar") contra el CONTENIDO del repositorio, no contra su descripcion.
"""
import csv, json, sys, re, collections
A = sys.argv[1]

print("=" * 96)
print("`95-P3` -- AUDITORIA DE LA FRASE HEREDADA DE LA 94 (obligacion 111)")
print("=" * 96)
print('  La 94 escribio, literal: "`gtfs-world-expiry` ya enumera feeds ACTIVOS del')
print('  catalogo mundial: ES EL DENOMINADOR LISTO PARA USAR, SIN CONSTRUIRLO".')
print('  Falsador sellado: el repositorio contiene un fichero versionado con >= 100')
print('  URLs DE FEED DESCARGABLES.')
print()
rows = list(csv.DictReader(open(f"{A}/gtfs-world-expiry/world/2026-10-29/feeds.csv",
                                encoding="utf-8-sig")))
print(f"  (a) world/2026-10-29/feeds.csv: {len(rows)} filas, {len(rows[0])} columnas")
print(f"      columnas: {', '.join(rows[0].keys())}")
URL = re.compile(r'https?://\S+')
porcol = {c: sum(1 for r in rows if r.get(c) and URL.search(r[c])) for c in rows[0]}
vivas = {k: v for k, v in porcol.items() if v}
print(f"      columnas que contienen 'http': {vivas}")
# De las que contienen http: son URLs DE FEED o prosa?
descargables = 0
ejemplos = []
for r in rows:
    for c in vivas:
        m = URL.search(r.get(c) or "")
        if m:
            u = m.group(0).rstrip(').,')
            if len(ejemplos) < 4: ejemplos.append((c, u))
            if u.lower().endswith(".zip"): descargables += 1
print(f"      URLs que terminan en .zip (descargables): {descargables}")
for c, u in ejemplos:
    print(f"        ejemplo en columna `{c}`: {u[:88]}")
srcs = list(csv.DictReader(open(f"{A}/gtfs-world-expiry/source/2026-10-30/sources.csv",
                                encoding="utf-8-sig")))
print(f"  (a) source/2026-10-30/sources.csv: {len(srcs)} filas")
print(f"      columnas: {', '.join(srcs[0].keys())}")
print(f"      `producer_host` es un HOST, no una URL. ejemplo: "
      f"{srcs[0].get('producer_host')!r}")
veredicto_p3a = "ACIERTO" if descargables < 100 else "REFUTADA"
print(f"\n  => `95-P3(a)`: {veredicto_p3a}. URLs de feed descargables en el repo: "
      f"{descargables} (< 100 sellado)")

b = json.load(open(f"{A}/gtfs-zone-feed-list/data/feeds.json", encoding="utf-8"))
feeds_b = b["feeds"]
con_url = [f for f in feeds_b if ((f.get("urls") or {}).get("scheduled") or [])]
print(f"\n  (b) gtfs-zone-feed-list/data/feeds.json: {len(feeds_b)} feeds, "
      f"{len(con_url)} con URL descargable en `urls.scheduled`")
veredicto_p3b = "ACIERTO" if len(con_url) >= 100 else "REFUTADA"
print(f"  => `95-P3(b)`: {veredicto_p3b} ({len(con_url)} >= 100 sellado)")
print(f"\n  🔑 LAS DOS SE SELLARON EN DIRECCIONES OPUESTAS Y LAS DOS ACIERTAN"
      if veredicto_p3a == veredicto_p3b == "ACIERTO" else "\n  (direcciones no confirmadas)")

print()
print("=" * 96)
print("`95-P4` -- SOLAPE. PRIMERO: EXISTE UN IDENTIFICADOR COMPARABLE? (`89-D7`)")
print("=" * 96)
ids_a = {r["id"] for r in rows if r.get("id")}
print(f"  (a) ids: {len(ids_a)}. ejemplos: {sorted(ids_a)[:3]}")
# (b) expone `members` con prefijo de catalogo
pref = collections.Counter()
miembros_b = collections.defaultdict(set)
for f in feaux if (feaux := None) else feeds_b:
    for m in (f.get("members") or []):
        p = m.split(":", 1)[0]
        pref[p] += 1
        miembros_b[p].add(m)
print(f"  (b) prefijos de `members`: {dict(pref)}")
for p in list(pref)[:6]:
    print(f"      ejemplo `{p}`: {sorted(miembros_b[p])[:2]}")

# El unico candidato a clave comun: (a) usa ids de ESTILO transitous; (b) los
# lleva bajo el prefijo correspondiente. Se normaliza QUITANDO prefijo y sufijo.
def norm_b(m):
    cuerpo = m.split(":", 1)[1] if ":" in m else m
    return cuerpo.rsplit(":", 1)[0] if cuerpo.count(":") else cuerpo

cand = {}
for p in pref:
    cand[p] = {norm_b(m) for m in miembros_b[p]}
print()
print("  interseccion de los ids de (a) con cada espacio de nombres de (b):")
mejor, mejor_n = None, 0
for p, s in sorted(cand.items()):
    inter = ids_a & s
    print(f"    (a) ∩ (b)[{p}] = {len(inter):>5}   | (b)[{p}] tiene {len(s)} ids")
    if len(inter) > mejor_n: mejor, mejor_n = p, len(inter)
print()
if mejor_n == 0:
    print("  🔴 `95-P4` INPUNTUABLE: los dos censos NO comparten identificador")
    print("     comparable. `89-D7` aplicado: NO se fabrica una clave por parecido.")
else:
    menor = min(len(ids_a), len(cand[mejor]))
    pct = 100.0 * mejor_n / menor
    print(f"  clave comun encontrada: espacio `{mejor}`")
    print(f"  (a) = {len(ids_a)} ids · (b)[{mejor}] = {len(cand[mejor])} ids · "
          f"censo MENOR = {menor}")
    print(f"  solape = {mejor_n}/{menor} = {pct:.2f} % del censo menor")
    print(f"  => `95-P4`: {'ACIERTO' if pct < 90 else 'REFUTADA'} (sellado < 90 %)")
    solo_a = len(ids_a - cand[mejor]); solo_b = len(cand[mejor] - ids_a)
    print(f"     solo en (a): {solo_a}   solo en (b)[{mejor}]: {solo_b}")

print()
print("=" * 96)
print("`95-P7(a)` -- TRAE ALGUN CENSO UN CAMPO DE REGION PROPIO? (obligacion 59)")
print("=" * 96)
claves_a = set(rows[0].keys())
claves_b = set()
for f in feeds_b: claves_b |= set(f.keys())
REGIONALES = {"region", "continent", "macroregion", "zone", "area_region"}
print(f"  (a) claves: {sorted(claves_a)}")
print(f"      ∩ vocabulario regional {sorted(REGIONALES)} -> {sorted(claves_a & REGIONALES)}")
print(f"  (b) claves: {sorted(claves_b)}")
print(f"      ∩ vocabulario regional -> {sorted(claves_b & REGIONALES)}")
geo_a = sorted(claves_a & {"country", "subdivision", "provider"})
geo_b = sorted(claves_b & {"country", "country_code", "subdivision", "municipality"})
print(f"\n  lo que SI traen: (a) {geo_a} · (b) {geo_b}")
print(f"  => `95-P7(a)`: "
      f"{'ACIERTO' if not (claves_a | claves_b) & REGIONALES else 'REFUTADA'} "
      f"-- ningun censo trae REGION; los dos traen PAIS.")
print("  📌 Matiz que se publica porque cambia el coste: `country_code` hace el mapeo")
print("     a region MECANICO (tabla de 249 codigos), no inferido. La 94 tuvo que")
print("     sacar el pais del NOMBRE DE FICHERO; aqui es un campo. Mejor punto de")
print("     partida, misma obligacion: la region se DERIVA y se dice que se derivo.")
