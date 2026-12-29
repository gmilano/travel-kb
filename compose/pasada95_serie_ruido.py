#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Serie de ruido #35 -- pasada 95 (travel). Resuelve `95-P5`.

ID EMITIDO: #35, desde max(campo `rotation.json` = 23, maximo local LEIDO EN LOS
FICHEROS = 34) + 1. El campo dice 23: ONCE por debajo del maximo real. `travel` ya
piso esta trampa en la 94 y el campo NO se ha corregido desde entonces.

QUE SE SELLO. La ley medida cinco veces en esta KB -- "la longitud del acronimo
predice su limpieza" -- NO es la variable correcta para un token que es una PALABRA
INGLESA COMUN. Para `feed` domina la COMPOSICION:
    `gtfs feed` >= 7 de 10 pertenecientes  Y  `feed` solo <= 2 de 10.
Falsador: `feed` solo >= 3 de 10, O `gtfs feed` <= 6 de 10. LAS DOS MITADES SE
PUNTUAN POR SEPARADO (`85-P5` cayo entera por llevarlas pegadas).

Obligacion 10: se publica la PRECISION DE PAGINA, nunca el ratio de `total_count`.
Obligacion 72 (86/Patron 103): se LEEN las 10 primeras filas ordenadas por
            estrellas ANTES de usar el total.
Obligacion 73 (`86-D3`): una misma cadena se comprueba de UNA SOLA MANERA.
Obligacion 11 (`retail` `89-D1`): nunca `grep -c ... || echo 0`.
Obligacion  6/70/83: autotest DENTRO, en la funcion que sostiene la conclusion.
"""
import json, subprocess, sys, collections

def api(q, sort="stars", n=10):
    cmd = ["gh", "api", "-X", "GET", "search/repositories", "-f", f"q={q}",
           "-f", f"per_page={n}"]
    if sort:
        cmd += ["-f", f"sort={sort}", "-f", "order=desc"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        return None, [], (r.stderr or "")[:160]
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        return None, [], "respuesta no es JSON"
    if not isinstance(d, dict) or "items" not in d:
        return None, [], f"forma inesperada: {type(d).__name__}"
    return d.get("total_count"), d.get("items", []), ""

# Vocabulario de PERTENENCIA al dominio del transporte publico / viaje.
# Se aplica al par nombre+descripcion, de UNA SOLA MANERA (obligacion 73).
PERT = ["gtfs", "transit", "transport", "bus", "train", "rail", "metro", "subway",
        "tram", "ferry", "timetable", "schedule", "itinerar", "journey", "travel",
        "viaje", "trasporto", "mobility", "movilidad", "mobilidade", "netex",
        "siri", "otp", "trip planner", "public-transport", "public transport",
        "tren", "autobus", "onibus", "horario", "stop_times", "flixbus",
        "passenger", "commut", "fahrplan", "openstreetmap", "osm routing"]

def pertenece(it):
    t = f"{it.get('full_name','')} {it.get('description') or ''}".lower()
    return any(p in t for p in PERT)

def autotest():
    fallos = []
    print("=" * 96)
    print("OBLIGACION 6/70/83 -- AUTOTEST DE `pertenece()`, QUE SOSTIENE LA CONCLUSION")
    print("=" * 96)
    casos = [
        ("un lector de GTFS pertenece",
         {"full_name": "MobilityData/gtfs-validator", "description": "Validator for GTFS"}, True),
        ("un agregador de RSS NO pertenece (el homografo que se mide)",
         {"full_name": "miniflux/v2", "description": "Minimalist feed reader"}, False),
        ("un 'feed' de red social NO pertenece",
         {"full_name": "x/newsfeed", "description": "Social media timeline feed"}, False),
        ("pienso para animales NO pertenece",
         {"full_name": "farm/feed-calc", "description": "Livestock feed ration calculator"}, True
         if False else False),
        ("un planificador de viaje pertenece aunque no diga gtfs",
         {"full_name": "opentripplanner/OpenTripPlanner", "description": "Multimodal trip planner"}, True),
        ("descripcion VACIA no revienta y NO pertenece por defecto",
         {"full_name": "someone/feedthing", "description": None}, False),
        ("el nombre basta si el token esta en el slug",
         {"full_name": "org/transit-feed-tools", "description": None}, True),
        ("mayusculas no impiden la deteccion",
         {"full_name": "Org/GTFS-Kit", "description": "GTFS TOOLKIT"}, True),
        ("un ORM generico NO pertenece",
         {"full_name": "prisma/prisma", "description": "Next-generation ORM"}, False),
    ]
    for fam, it, esp in casos:
        got = pertenece(it); ok = got == esp
        print(f"  {'OK ' if ok else 'FALLO'}  {fam:<62} -> {got}")
        if not ok: fallos.append(fam)
    if fallos:
        for f in fallos: print("    FALLO:", f)
        print("*** la sonda NO esta verificada ***"); sys.exit(1)
    print(f"  => {len(casos)} familias verdes.")
    print()

autotest()

print("=" * 96)
print("SERIE DE RUIDO #35 -- LA COMPOSICION CONTRA LA LONGITUD DEL ACRONIMO")
print("=" * 96)
print("  Obligacion 10: PRECISION DE PAGINA sobre las 10 primeras POR ESTRELLAS.")
print("  Nunca el ratio de `total_count`. El total se imprime como CONTEXTO.")
print()

CONSULTAS = [("feed",      "token suelto: PALABRA INGLESA COMUN"),
             ("gtfs feed", "COMPUESTO: la hipotesis sellada"),
             ("gtfs",      "control: el acronimo solo (medido en #29, cuatro vias)")]
resultados = {}
for q, nota in CONSULTAS:
    total, items, err = api(q)
    if total is None:
        print(f"  🔴 `{q}` -> ERROR DE CANAL: {err}")
        resultados[q] = None
        continue
    pert = [it for it in items if pertenece(it)]
    resultados[q] = (total, items, pert)
    print(f"  `{q}` -- {nota}")
    print(f"    total_count (CONTEXTO, no se usa como medida): {total:,}")
    print(f"    PRECISION DE PAGINA: {len(pert)} de {len(items)} pertenecen al dominio")
    for it in items:
        marca = "✅" if pertenece(it) else "❌"
        desc = (it.get("description") or "")[:66]
        print(f"      {marca} {it['stargazers_count']:>7}★  {it['full_name']:<42} {desc}")
    print()

print("=" * 96)
print("VEREDICTO DE `95-P5`, LAS DOS MITADES POR SEPARADO")
print("=" * 96)
if resultados.get("feed") and resultados.get("gtfs feed"):
    n_feed = len(resultados["feed"][2]); n_comp = len(resultados["gtfs feed"][2])
    a = n_feed <= 2
    b = n_comp >= 7
    print(f"  mitad (a): `feed` solo <= 2 de 10  -> midio {n_feed} de 10  => "
          f"{'ACIERTO' if a else 'REFUTADA'}")
    print(f"  mitad (b): `gtfs feed` >= 7 de 10  -> midio {n_comp} de 10  => "
          f"{'ACIERTO' if b else 'REFUTADA'}")
    print(f"  conjunta: {'LAS DOS ACIERTAN' if a and b else 'NO ACIERTAN LAS DOS'}")
    print(f"  inflacion por composicion: {n_comp - n_feed:+d} filas pertenecientes de 10")
else:
    print("  🔴 INPUNTUABLE: el canal fallo en al menos una de las dos consultas.")
if resultados.get("gtfs"):
    print(f"\n  contexto `gtfs` solo: {len(resultados['gtfs'][2])} de 10 "
          f"(la #29 lo midio como colision de CUATRO VIAS)")
