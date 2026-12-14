#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
P59 -- Clasificador de ESTRATO por ARBOL y lector de PROPAGACION DE ATRIBUCION.
Pasada 59 de `travel`.  Plano: contenido de OpenStreetMap bajo ODbL-1.0.

Hereda `pasada58_lector_licencias.py` y responde a la nominacion de la 58:
  *dos poblaciones que entregan el MISMO contenido a una persona -- VERBATIM y
  TRANSFORMADO por un modelo -- y censar cuantas propagan autoria y licencia
  HASTA LA SALIDA.*

DOS FASES, Y EL ORDEN ES PARTE DEL METODO (rama (c) pre-declarada en el sobre):
  FASE 1  clasificar por ARBOL  (`git ls-tree`) y por MANIFIESTO.  Nunca por
          descripcion: `R58-3` dice que el autor describe el SUJETO, no el
          ENTREGABLE, y a la 58 le movio 5 filas de 10.
  FASE 2  medir propagacion.  Solo DESPUES de congelar la clasificacion.

Politica invariante de la flota: NO SE EJECUTA CODIGO DE TERCEROS.  Solo se leen
bytes con `git ls-tree` / `git cat-file` sobre clones `--depth 1 --no-checkout`.

Los controles se asertan ANTES de tocar el corpus (leccion de `P56` de `retail`,
y la 58 le debe a esto haber cazado su propio fallo de sonda).
"""

import os
import re
import subprocess
import sys

# ---------------------------------------------------------------- FASE 1 ----
# v2.  DEFECTO QUE ENCONTRE EN MI PROPIA SONDA, leyendo el listado crudo al lado
# del contador (obligacion 2, heredada de la 57 y de la 58):
#   (a) la superficie se medía SOLO sobre rutas del arbol mientras el modelo se
#       medía sobre arbol + MANIFIESTO  ==> asimetria;  una app de `streamlit`
#       declarada en `requirements.txt` no tenía superficie y caía a 'X'.
#   (b) un `.css` o un `.html` DE DOCUMENTACION contaba como superficie de
#       usuario  ==> servidores MCP (`ni-c/osm-mcp`, `wiseman/osm-mcp`,
#       `orofarne/scenic-routing-mcp`) se clasificaban como V o como T.
# ==> La superficie se decide por DEPENDENCIA DE INTERFAZ o por fichero de app
#     FUERA de `docs/`, `assets/`, `examples/` y `.github/`.
APP_RE = re.compile(
    r'(\.vue$|\.svelte$|\.tsx$|\.jsx$|\.dart$|\.swift$|\.kt$|'
    r'^index\.html$|^public/|^templates/|^static/|^app/|^web/|^client/|'
    r'^frontend/|^android/|^ios/|^www/|^src/components?/|^src/pages?/|'
    r'^src/views?/|\.ipynb$)', re.I)
NO_ES_APP_RE = re.compile(r'(^docs?/|^assets?/|^examples?/|^\.github/|'
                          r'^tests?/|^vendor/|^screenshots?/)', re.I)
# Dependencias que SOLO existen para pintar una interfaz a una persona.
INTERFAZ_DEP_RE = re.compile(
    r'("react"|"react-dom"|"vue"|"svelte"|"next"|"nuxt"|"@angular|'
    r'streamlit|gradio|flask|django|fastapi\[all\]|flutter|jinja2|'
    r'"vite"|"@vitejs|electron|tkinter|pyside|pyqt)', re.I)

# Modelo de lenguaje o resumen automatico EN LA TUBERIA.
MODELO_RE = re.compile(
    r'(openai|anthropic|claude|gemini|google[-_]?genai|langchain|langgraph|'
    r'crewai|ollama|llama|groq|mistral|huggingface|transformers|autogen|'
    r'vercel[-_]?ai|ai[-_]?sdk)', re.I)

# Destinatario = OTRO PROGRAMA.  `mcp` solo cuenta aqui, nunca como modelo.
SERVIDOR_RE = re.compile(r'(mcp|model[-_]?context[-_]?protocol)', re.I)

MANIFIESTOS = ('package.json', 'requirements.txt', 'pyproject.toml', 'go.mod',
               'Cargo.toml', 'pubspec.yaml', 'composer.json', 'build.gradle')

# ---------------------------------------------------------------- FASE 2 ----
# «Propaga» = el permiso o la autoria aparecen EN LA SALIDA que ve el usuario.
# NO cuenta el README, ni el badge, ni el fichero LICENSE: eso lo midio la 58 y
# aqui es otra pregunta.
# v4.  CUARTO defecto de sonda, y el mejor de los cuatro porque es LEXICO y
# ocurre en un fichero de codigo GENUINO, no en ruido binario:
#   (e) `odbl` insensible a mayusculas es SUBCADENA de `DynamoDBLimit`.
#       `NERVsystems/osmmcp` trae `vendor/go.opentelemetry.io/.../
#       attribute_group.go` con `AWSDynamoDBLimitKey` ==> `...moDBLimit...`
#       contiene `oDBL`.  La licencia de una base de datos y un limite de
#       DynamoDB comparten cuatro letras.
#   ==> `ODbL` va con FRONTERAS DE PALABRA.  Y `vendor/` y `node_modules/` no
#       son salida de ESTE artefacto.
ATRIBUCION_RE = re.compile(
    r'(\xa9\s*openstreetmap|&copy;\s*openstreetmap|\(c\)\s*openstreetmap|'
    r'openstreetmap\s+contributors|\bodbl\b)', re.I)

# Ficheros que NO son salida: la prosa del repositorio y su licencia.
NO_ES_SALIDA_RE = re.compile(
    r'(^readme|/readme|^licen[cs]e|/licen[cs]e|^copying|^contributing|'
    r'^changelog|/docs?/|\.md$|^\.github/|^vendor/|/vendor/|'
    r'node_modules/)', re.I)

# v3.  TERCER defecto de sonda de esta pasada, y lo caza otra vez el listado
# crudo al lado del contador:
#   (c) `odbl`, insensible a mayusculas, son CUATRO LETRAS y aparecen por azar
#       dentro de un PNG comprimido.  `alexboia/WP-Trip-Summary` dio `oDbl` y
#       `meleknurb/agentic-trip-planner` dio ` odbL`, los dos DENTRO DE UNA
#       CAPTURA DE PANTALLA.  ==> hay que excluir BINARIOS, y la regla general
#       es que cuanto mas corto el token, mas lo imita el ruido.
#   (d) una atribucion dentro de un fichero de DATOS CACHEADO es el aviso que
#       mando AGUAS ARRIBA (la respuesta de Overpass lo trae), no una decision
#       del artefacto.  ==> hay que distinguir el LOCUS: salida contra dato.
BINARIO_RE = re.compile(
    r'\.(png|jpe?g|gif|webp|ico|svgz|pdf|zip|gz|tgz|bz2|xz|7z|jar|war|'
    r'woff2?|ttf|eot|otf|mp[34g]|mov|avi|webm|wasm|so|dll|dylib|exe|'
    r'bin|dat|db|sqlite3?|pbf|mbtiles|o|a|pyc|class)$', re.I)

# Locus DATO: el aviso viaja DENTRO de un volcado, no de la interfaz.
LOCUS_DATO_RE = re.compile(
    r'(^data/|/data/|^datasets?/|/cache/|^cache/|fixtures?/|\.geojson$|'
    r'\.csv$|\.tsv$|\.gpx$|\.osm$|\.xml$|snapshots?/)', re.I)

# Capa de mapa: si la atribucion viene de aqui, la pone un VALOR POR DEFECTO de
# una biblioteca de terceros, no una decision del equipo.  Es `59-P2`.
CAPA_MAPA_RE = re.compile(r'(leaflet|maplibre|mapbox|ol/|openlayers|'
                          r'react-map|deck\.gl|folium|tile)', re.I)


def git(repo, *args, binario=False):
    try:
        p = subprocess.run(('git', '-C', repo) + args, capture_output=True,
                           timeout=60)
        return p.stdout if binario else p.stdout.decode('utf-8', 'replace')
    except Exception:
        return b'' if binario else ''


def superficie_de_usuario(arbol, manifiesto_txt):
    """v2: fichero de app FUERA de docs/assets/tests, o dependencia de interfaz."""
    if INTERFAZ_DEP_RE.search(manifiesto_txt):
        return True
    return any(APP_RE.search(p) and not NO_ES_APP_RE.search(p) for p in arbol)


def clasificar(arbol, manifiesto_txt):
    """FASE 1.  Devuelve 'V', 'T' o 'S'.  Solo mira arbol y manifiesto."""
    superficie = superficie_de_usuario(arbol, manifiesto_txt)
    corpus = '\n'.join(arbol) + '\n' + manifiesto_txt
    modelo = bool(MODELO_RE.search(corpus))
    servidor = bool(SERVIDOR_RE.search(corpus))
    # El SERVIDOR domina cuando no hay interfaz propia: su destinatario es un
    # programa aunque el repositorio publique una pagina de documentacion.
    if servidor and not superficie:
        return 'S'
    if superficie and modelo:
        return 'T'
    if superficie:
        return 'V'
    return 'S' if servidor else 'X'      # 'X' = fuera del censo, se publica


def propaga(repo, arbol):
    """FASE 2.  Lee BYTES de los ficheros de salida.  Devuelve (bool, donde)."""
    salida, dato = [], []
    for ruta in arbol:
        if NO_ES_SALIDA_RE.search(ruta) or BINARIO_RE.search(ruta):
            continue
        if len(ruta) > 300:
            continue
        blob = git(repo, 'cat-file', '-p', 'HEAD:' + ruta, binario=True)
        if not blob or len(blob) > 2_000_000:
            continue
        if b'\x00' in blob[:8192]:          # binario sin extension delatora
            continue
        txt = blob.decode('utf-8', 'replace')
        if ATRIBUCION_RE.search(txt):
            (dato if LOCUS_DATO_RE.search(ruta) else salida).append(ruta)
    return (salida, dato)


# ------------------------------------------------------- CONTROLES, ANTES ----
def _controles():
    # positivos de clasificacion
    assert clasificar(['index.html', 'src/app.tsx'], '{"leaflet":"1"}') == 'V'
    assert clasificar(['index.html'], '{"langchain":"0.1"}') == 'T'
    assert clasificar(['src/server.py'], 'mcp>=1.0') == 'S'
    assert clasificar(['src/mcp_server.ts', 'public/index.html'],
                      '{"openai":"4"}') == 'T', 'superficie gana a servidor'
    # negativos de clasificacion
    assert clasificar(['data/x.csv'], '') == 'X', 'sin superficie ni servidor'
    # `mcp` NUNCA cuenta como modelo (defecto que habria inflado el brazo T)
    assert clasificar(['index.html'], 'mcp>=1.0') == 'V', 'mcp no es modelo'
    # --- los DOS defectos v1, asertados como controles de regresion ---
    # (b) un .css/.html de DOCUMENTACION no es superficie de usuario
    assert clasificar(['docs/index.html', 'docs/style.css', 'src/server.go'],
                      'mcp') == 'S', 'defecto v1(b): docs no es superficie'
    # (a) una app declarada solo en el manifiesto SI es superficie
    assert clasificar(['main.py'], 'streamlit==1.3') == 'V', \
        'defecto v1(a): manifiesto cuenta'
    assert clasificar(['main.py'], 'streamlit==1.3\nlangchain') == 'T'
    # positivos de atribucion
    for s in ('\xa9 OpenStreetMap contributors', '&copy; OpenStreetMap',
              'ODbL 1.0', 'openstreetmap contributors'):
        assert ATRIBUCION_RE.search(s), s
    # negativos de atribucion: el nombre del proyecto NO es una atribucion
    for s in ('import openstreetmap', 'openstreetmap-mcp-server', 'osm data',
              'AWSDynamoDBLimitKey', 'dynamoDBLimit', 'NoDBLookup'):
        assert not ATRIBUCION_RE.search(s), s   # <-- control v4, lexico
    assert ATRIBUCION_RE.search('under the ODbL.'), 'ODbL con puntuacion'
    # el README y la licencia NO son salida
    for s in ('vendor/x/y.go', 'web/node_modules/leaflet/dist/leaflet.js'):
        assert NO_ES_SALIDA_RE.search(s), s     # <-- control v4, no es mio
    for s in ('README.md', 'docs/guide.md', 'LICENSE', '.github/workflows/x.yml'):
        assert NO_ES_SALIDA_RE.search(s), s
    for s in ('src/index.ts', 'templates/map.html', 'lib/main.dart'):
        assert not NO_ES_SALIDA_RE.search(s), s
    # --- controles v3: binarios fuera, y locus DATO separado de SALIDA ---
    for s in ('assets/shot.png', 'a/b/photo.JPEG', 'x.woff2', 'tiles/z.mbtiles'):
        assert BINARIO_RE.search(s), s
    for s in ('src/map.ts', 'templates/a.html', 'main.py'):
        assert not BINARIO_RE.search(s), s
    for s in ('data/original/cities_Albania.json', 'tests/fixtures/x.json',
              'export.geojson', 'out.csv'):
        assert LOCUS_DATO_RE.search(s), s
    for s in ('src/components/Map.tsx', 'templates/index.html',
              'client/src/credits.ts'):
        assert not LOCUS_DATO_RE.search(s), s
    print('CONTROLES v3: 9 clasif (+2 de regresion v1) + 4/3 atrib + '
          '9 locus-prosa + 4/3 binario + 4/3 locus-dato + 4 lexicos v4 = 43 asertos, '
          'TODOS ANTES DEL CORPUS = OK', file=sys.stderr)


if __name__ == '__main__':
    _controles()                      # <-- ANTES del corpus, siempre
    base = sys.argv[1]
    for d in sorted(os.listdir(base)):
        repo = os.path.join(base, d)
        if not os.path.isdir(os.path.join(repo, '.git')):
            continue
        arbol = [x for x in git(repo, 'ls-tree', '-r', '--name-only',
                                'HEAD').split('\n') if x]
        man = ''
        for m in MANIFIESTOS:
            for ruta in arbol:
                if ruta.split('/')[-1] == m:
                    man += git(repo, 'cat-file', '-p', 'HEAD:' + ruta)
        estrato = clasificar(arbol, man)
        salida, dato = propaga(repo, arbol)
        mapa = any(CAPA_MAPA_RE.search(x) for x in salida)
        print('%s\t%s\t%s\t%s\t%s\t%s' % (
            d, estrato,
            'SI' if salida else 'NO',
            'MAPA' if (salida and mapa) else ('PROPIA' if salida else '-'),
            'DATO' if dato else '-',
            ';'.join((salida or dato)[:10])))
