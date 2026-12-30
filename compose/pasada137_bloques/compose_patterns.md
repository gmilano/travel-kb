
## Receta P137-1 — Lector de concesión cuya CAJA se declara por patrón, no globalmente

**Problema que resuelve, medido:** aplicar `re.I` a todos los verbos de concesión a la vez borra la
única señal que separa una licencia aprobada por la OSI de una que prohíbe facturar. La pasada 136
lo hizo y después intentó re-separarlas exigiendo la palabra `hereby`; el resultado fue
**`CONCEDE=False` para `Qloapps/QloApps`**, la vertical insignia de esta KB (`137-D4`).

**Las tres cajas, medidas sobre cuerpos reales del corpus:**

| familia | verbo literal | caja |
|---|---|---|
| OSL-3.0 / AFL-3.0 | `Licensor grants You` | términos definidos, mayúscula |
| PolyForm / Elastic / Sustainable Use | `The licensor grants you` | `licensor` y `you` en minúscula |
| CCPL | `THE LICENSOR GRANTS YOU` | versales |

**Cómo se cablea:**

```python
# compose/lector_concesion_v9.py
VERBOS = [  # (nombre, patron, SENSIBLE_A_LA_CAJA)
  ("OSL/AFL: «Licensor (hereby) grants You»", r'Licensor\s+(?:hereby\s+)?grants\s+You', True),
  ("source-available: «The licensor grants you»", r'\b[Tt]he\s+licensor\s+grants\s+you\b', True),
  ("CCPL en versales", r'THE\s+LICENSOR\s+GRANTS\s+YOU', True),
  # ... el resto sigue con re.I
]
for nombre, patron, con_caja in VERBOS:
    banderas = re.M | re.S | (0 if con_caja else re.I)
    if re.search(patron, texto, banderas): ...
```

🔴 **El criterio de aceptación es la mitad de la receta**, y es el que faltó en la 136:

1. **0 regresiones de `CONCEDE`** frente al lector anterior, sobre **todo** el corpus — no sobre una
   muestra, y **sobre el campo que el arreglo cambia**, no sobre otro.
2. **las ganancias del arreglo anterior se conservan íntegras** (aquí: 10 de 10).
3. **los controles nombran CUERPOS REALES del corpus**, con ruta y nombre de fichero, nunca una
   fixtura escrita a mano. `CTRL_OSL` de la 136 traía la variante con `hereby` del articulado y por
   eso pasó sobre un instrumento roto — **cuarta vez en esta KB**.
4. **al menos un control positivo pasa** junto a los negativos (`89-D2`).

Instrumentos: `compose/lector_concesion_v9.py` (9 controles, 7 positivos) y
`compose/pasada137_v9_regresion.py` (v6 vs v8 vs v9 sobre los 419 cuerpos).

## Receta P137-2 — Resolver la rama por defecto ANTES de buscar el fichero de licencia

**Problema que resuelve, medido:** **25 de 221 (11,3 %)** de los repositorios de este corpus tienen
por defecto una rama que **no es `main` ni `master`** — `odoo/odoo` va por **`20.0`**,
`opentripplanner/OpenTripPlanner` por **`dev-2.x`**, `apache/ofbiz-framework` por **`trunk`**,
`krayin/laravel-crm` por **`2.2`**, `Qloapps/QloApps` y `Kamra-PMS/kamra-pms` por **`develop`**.
Una sonda que pruebe «`main` y luego `master`» lee el fichero equivocado o declara sin licencia un
repositorio que la tiene.

**Cómo se cablea, en este orden:**

```bash
# 1. UNA sonda resuelve la rama. No se asume, no se prueban dos.
rama=$(git ls-remote --symref "https://github.com/$slug.git" HEAD \
       | sed -n 's|^ref: refs/heads/\(.*\)\tHEAD$|\1|p')

# 2. El fichero se busca en 15 grafias SOBRE ESA RAMA.
#    `curl -sI` es 403 en esta flota: se mide con el codigo de estado.
for g in LICENSE LICENSE.md LICENSE.txt LICENSE.TXT license license.md license.txt \
         LICENCE LICENCE.md LICENSE-MIT LICENSE-APACHE COPYING COPYING.txt COPYRIGHT NOTICE; do
  code=$(curl -s -o /dev/null -w '%{http_code}' \
         "https://raw.githubusercontent.com/$slug/$rama/$g")
  [ "$code" = 200 ] && echo "$g"
done
```

**Por qué 15 y no 4:** en este mismo corpus viven `LICENCE` (grafía británica), `COPYING` y
`license.txt` en minúscula. `89-D9` de `retail` midió que una sonda de 4 grafías casi publica dos
Apache-2.0 como repositorios sin licencia.

**Y el paso 3, que es el que decide:** la familia sale de **leer el cuerpo** con
`lector_concesion_v9`. 🔴 **Nunca del campo `license` de la API**: la 136 lo midió `NOASSERTION` en
**11 de 11** licencias no estándar, que es **cero sistemático justo en la clase que determina si se
puede facturar**. Instrumento completo: `compose/pasada137_verificador.py`.

## Receta P137-3 — Puerta de admisión de dependencias que lee `archived` y el ALCANCE, no sólo la licencia

**Problema que resuelve, medido:** esta KB recomendaba **10 repositorios archivados** —de sólo
lectura— sin que ninguna tabla lo dijera, y **4 de ellos estaban dentro de recetas**. Siete de los
diez son de datos de transporte público (NeTEx, GTFS, AIS). En paralelo, **5 repositorios reparten
licencia por partes** y una celda que diga «AGPL-3.0» del repositorio entero es falsa para ellos.

**La puerta, con los cuatro controles en el orden en que se abaratan:**

```python
# 1. ARCHIVADO — campo que ya venia en la misma peticion y nadie pedia. Coste cero.
#    gh api -X GET search/repositories -f q=repo:$slug --jq '.items[0].archived'
if archived: rechazar("archivado: sin issues, sin PRs, sin commits")

# 2. ALCANCE — la frase que importa es «portions of this software ARE LICENSED AS FOLLOWS»,
#    no «portions of the Software» a secas (ver P137-4).
if re.search(r'[Pp]ortions of (this|the) software are licensed', cuerpo): marcar("ALCANCE")
if re.search(r'SPDX-FileCopyrightText|LICENSES/|\bREUSE\b', cuerpo): marcar("REUSE: por fichero")
if re.search(r'dual[\s-]licen[cs]ed', cuerpo): marcar("DOBLE LICENCIA: elige el receptor")

# 3. EJE POR RAMA — unico caso medido, y ningun instrumento de licencia lo mira:
#    n8n dice «el contenido de ramas distintas de master NO esta licenciado».
# 4. FAMILIA — leida del cuerpo con v9, nunca del badge ni del campo `license`.
```

**Casos reales para probar la puerta:**

| repo | qué debe disparar |
|---|---|
| [entur/osm-to-netex](https://github.com/entur/osm-to-netex) · [judsonmitchell/ClinicCases](https://github.com/judsonmitchell/ClinicCases) | **control 1** — archivados y citados en 7 de 8 ficheros de esta KB |
| [n8n-io/n8n](https://github.com/n8n-io/n8n) | **controles 2 y 3** — alcance por ruta, por nombre de fichero (`.ee.`) **y por rama** |
| [noi-techpark/transmodel-api](https://github.com/noi-techpark/transmodel-api) | **control 2** — REUSE: el README es CC0-1.0, el código no |
| [sebastienrousseau/camt053](https://github.com/sebastienrousseau/camt053) | **control 2** — doble licencia Apache-2.0 **o** MIT a elección: la condición más permisiva del corpus |
| [hcengineering/platform](https://github.com/hcengineering/platform) | **control 4** — la búsqueda dice Apache-2.0; el fichero dice **EPL-2.0** |

## Receta P137-4 — Agente de reserva con las TRES piezas regionales separadas desde el primer día

**Problema que resuelve, medido en `intel/market.md` de esta pasada:** las cuatro regiones obligan a
cosas distintas y **ninguna pieza sirve en más de una**. Un piloto «global» que se localice después
paga las tres tarde.

| región | pieza obligatoria HOY | norma, con fecha |
|---|---|---|
| **EMEA** | *banner* de **divulgación** «esto es una IA» + marcado legible por máquina de la salida generativa | art. 50 del Reglamento de IA, **en vigor desde 2-ago-2026**; marcado, **2-dic-2026**. El alto riesgo (Anexo III) **aplazado a 2-dic-2027** por el Reglamento (UE) **2026/1744** |
| **LATAM** | **puerta de verificación de edad** antes de conversar + **sin patrones manipulativos** y supervisión humana en decisiones de alto riesgo | `Decreto 12.880/2026` (Brasil, ECA Digital); `DS 115-2025-PCM` (Perú, reglamento de la Ley 31814) |
| **North America** | **traza de precio auditable**: por qué este precio, a este usuario, en este momento | sin deber federal de divulgación; exigible la norma general de precio algorítmico y discriminación |
| **APAC** | ninguna pieza de IA medida; **sí** evaluación de **riesgo de contraparte** antes de integrar | sanción antimonopolio de la SAMR a Trip.com Group (**fuente secundaria, no verificada por dominio oficial**) |

**Cómo se cablea, con repos reales:**

```
  [ MCP de busqueda ]            [ orquestacion ]              [ reserva ]
  gondola-ai/gondola-mcp   -->   TelivityAI/otaip        -->   negm17111995/mcp-server
  (MIT, efectivo-vs-millas)      (Apache-2.0, NDC/GDS)         (MIT, ENLACE de checkout)
  JourniOne-Planning-Skills      TelivityAI/haip               ← el agente NO cobra
  (MIT, itinerario + mapa)       (Apache-2.0, PMS)
  alibaba-flyai/flyai-skill
  (MIT, distribucion APAC)
             |                            |                           |
             +----------------------------+---------------------------+
                                          |
                        [ middleware regional, 3 piezas SEPARADAS ]
                        EMEA: divulgacion art.50 + marcado
                        LATAM: puerta de edad + anti-patron oscuro
                        NA:   traza de precio explicable
```

🔑 **Por qué `negm17111995/mcp-server` es la pieza de reserva y no otra:** entrega un **enlace de
checkout** al cliente en vez de pedir medio de pago al agente. Es exactamente el «corte en el pago»
que esta KB recomienda en cada receta desde la tercera pasada, y ahora tiene **código MIT detrás**
en vez de una recomendación en prosa.

🔴 **Lo que NO se pone en el centro:** `n8n-io/n8n`. Es el orquestador obvio y **prohíbe
facturar** (Sustainable Use License), además de no licenciar el contenido de ninguna rama distinta
de `master`. Si hace falta orquestador de flujo, el centro va en `otaip` (Apache-2.0).
