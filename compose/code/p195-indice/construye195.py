#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""`195-P1`: construye compose/INDICE.md mapeando CAPACIDAD -> fichero:linea.
Se construye ENUMERANDO EL ARBOL, no la lista de los 10 candidatos de la 194.
Para cada capacidad se emite la implementacion MAS ANTIGUA (canonica) y la MAS RECIENTE.
CERO RED.  184-D1: toda ruta emitida se comprueba con open()+readlines.
"""
import os, re, subprocess, collections, json
os.chdir(subprocess.run(['git','rev-parse','--show-toplevel'],capture_output=True,text=True).stdout.strip())

# Vocabulario de CADA capacidad = el del CODIGO (token que el fichero contiene), mas las
# frases con que lo buscaria quien NO conoce ese token (columna "se busca como").
CAPS = [
 ("clasificar por CLAUSULA (concesion sin linea de titulo)", "clasificador de licencia",
  r'CLAUSULA|clausula operativa',
  "clasificar por el cuerpo y no por el titulo; licencia sin cabecera; MIT sin titulo"),
 ("clasificar por CABECERA / linea de titulo", "clasificador de licencia",
  r'CABECERA|linea de titulo|primera linea',
  "leer la familia de la primera linea; titulo de la licencia"),
 ("resolver PUNTERO (el fichero remite a otro)", "clasificador de licencia",
  r'PUNTERO',
  "el LICENSE apunta a otro fichero; licencia por referencia"),
 ("detectar NEGACION / anti-concesion (propietario)", "clasificador de licencia",
  r'ANTI_?CONCESION|antidominio|PROPRIETARY|All Rights Reserved',
  "proprietary; todos los derechos reservados; no concede"),
 ("separar AUSENCIA de NO-CONCESION (SIN DATO)", "clasificador de licencia",
  r'sin_dato|SIN DATO',
  "una ausencia no es un valor; no hay fichero de licencia; UNKNOWN"),
 ("barrido de GRAFIAS del fichero de concesion", "clasificador de licencia",
  r'GRAFIAS=|grafias',
  "LICENSE LICENCE COPYING minuscula; cuantos nombres de fichero probar"),
 ("clasificar por MANIFIESTO (pyproject/Cargo)", "clasificador de licencia",
  r'pyproject|Cargo\.toml|MANIFIESTO',
  "licencia declarada en el manifiesto del paquete"),
 ("PERTENENCIA al corpus (que NO es una concesion)", "clasificador de licencia",
  r'PARAMETROS_PLANTILLA|404_ALMACENADO|pertenencia',
  "fichero de parametros de plantilla; NOTICE; 404 guardado como licencia"),
 ("existencia de un repositorio ajeno", "canal de red",
  r'ls-remote',
  "saber si un repo existe; comprobar un slug; HEAD de un repositorio"),
 ("codigo HTTP de una URL cruda", "canal de red",
  r"http_code",
  "comprobar si una URL da 404; verificar un enlace; curl -sI NO sirve"),
 ("estrellas / pushed_at / archived / licencia del API", "canal de red",
  r'search/repositories',
  "cuantas estrellas tiene; cuando fue el ultimo push; esta archivado"),
 ("descargar el CUERPO de un fichero de concesion", "canal de red",
  r'raw\.githubusercontent\.com',
  "bajar el LICENSE; leer el fichero de licencia de verdad"),
 ("leer FILAS de tabla Markdown de la KB", "lector de tabla",
  r"startswith\(['\"]\|['\"]\)|\^\\\|",
  "contar filas de catalogo; recorrer las tablas de agents/top.md"),
 ("contar MENCIONES en prosa (con frontera derecha)", "lector de tabla",
  r'frontera derecha|\(\?!\[A-Za-z0-9',
  "cuantas veces se cita un slug; menciones de un repo en el texto"),
 ("recuperar el SLUG de una fila o de un nombre de cuerpo", "lector de tabla",
  r'def repo\(|owner_repo|__master__',
  "sacar owner/repo de un nombre de fichero; des-duplicar cuerpos"),
 ("detectar MARCAS de estado en una fila (archivado/dormido)", "lector de tabla",
  r'archivad|Dormida',
  "ya esta marcado como archivado; buscar la marca en la fila"),
 ("serie de ruido: maximo local por ETIQUETA", "lector de tabla",
  r'Serie de ruido|serie_ruido',
  "que id de ruido toca; maximo local publicado"),
]

insts = []
for root, _, fs in os.walk('compose'):
    for f in fs:
        if f.endswith(('.py', '.sh')):
            insts.append(os.path.join(root, f))
insts.sort()
def pase(p):
    m = re.search(r'/p(\d+)-', p) or re.search(r'pasada(\d+)', p)
    return int(m.group(1)) if m else 0

idx = collections.OrderedDict()
for cap, fam, patron, busca in CAPS:
    rx = re.compile(patron, re.I)
    hits = []
    for p in insts:
        if p.startswith('compose/code/p195-'):      # no se indexa a si misma
            continue
        try: lineas = open(p, encoding='utf-8', errors='replace').read().splitlines()
        except Exception: continue
        for i, ln in enumerate(lineas, 1):
            if rx.search(ln):
                hits.append((pase(p), p, i, ln.strip()[:100])); break
    hits.sort()
    idx[cap] = {'familia': fam, 'se_busca_como': busca, 'n': len(hits),
                'canonica': hits[0] if hits else None,
                'reciente': hits[-1] if hits else None}

# 184-D1: toda ruta emitida EXISTE y la linea citada existe
for cap, d in idx.items():
    for k in ('canonica', 'reciente'):
        if d[k]:
            _, p, i, _ = d[k]
            assert os.path.isfile(p), f"RUTA INEXISTENTE: {p}"
            assert len(open(p, encoding='utf-8', errors='replace').read().splitlines()) >= i, \
                   f"LINEA INEXISTENTE: {p}:{i}"
print(f"instrumentos enumerados: {len(insts)}")
print(f"capacidades indexadas  : {len(idx)}  (todas con al menos un hit: "
      f"{all(d['n'] for d in idx.values())})")
for cap, d in idx.items():
    c = d['canonica']
    print(f"  {d['n']:4d} ficheros | {cap[:52]:52s} -> {c[1]}:{c[2]}" if c else f"  SIN HIT | {cap}")
json.dump({k: v for k, v in idx.items()}, open('compose/code/p195-indice/indice195.json','w'),
          indent=1, ensure_ascii=False)
