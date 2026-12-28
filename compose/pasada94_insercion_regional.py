#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insercion regional -- pasada 94 (travel).

Escribe UNA subseccion `### Anyadido pasada 94 (2026-12-28) -- <Region>:` AL FINAL
de cada uno de los CUATRO bloques `### <Region>` que viven DENTRO del bloque unico
`## Opportunities by region` de `intel/market.md`.

OBLIGACION 85 (`88-D4`) HECHA CODIGO: LA FRONTERA DE UN BLOQUE SE MIDE DENTRO DEL
INSERTADOR, EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR. El puntero de la 93 se usa
SOLO para comparar y declarar el desfase. (Septima pasada consecutiva esperada con
desfase cero en las cuatro, tercera tambien en `## Posicionamiento Globant`.)

Se inserta DE ABAJO HACIA ARRIBA para que una insercion no desplace las fronteras
de las que quedan por hacer.

Obligacion  59: vocabulario CERRADO, las cuatro regiones y ninguna mas. Esta pasada
  lo paga: la region se toma del CODIGO DE PAIS del nombre de fichero de la fuente,
  nunca inferida, y las 15 fuentes sin codigo se declaran NO ATRIBUIBLES.
Obligacion 104: toda proporcion de este texto lleva su denominador PEGADO.
Obligacion 106: APAC cae en INPUNTUABLE otra vez (3 fuentes < n_min = 100).
Obligacion 110 (NUEVA de la 93): donde este texto publica una CLASE de permiso,
  nombra la DIRECCION de la restriccion, no solo su existencia.
Obligacion 112 (NUEVA de la 93): 45 licencias DEFINIDAS y 232 fuentes que las
  REFERENCIAN son denominadores de COSAS DISTINTAS y este texto no los mezcla.
Las mecanicas (medida de fronteras, guarda de idempotencia e insercion) se heredan
AL BYTE de `compose/pasada93_insercion_regional.py`, spliceadas por codigo.
"""
import re, sys

P = "intel/market.md"
REGIONES = ["North America", "EMEA", "APAC", "LATAM"]
DECLARADO_POR_LA_93 = {"North America": 562, "EMEA": 3821, "APAC": 7888,
                       "LATAM": 11541, "## Posicionamiento Globant": 15474}

TEXTO = {
"North America": """
### Añadido pasada 94 (2026-12-28) — North America:

🥇🥇🥇 **UN TERCIO DE LA REGIÓN NO TIENE LICENCIA — Y LA 93 LO CONTÓ COMO «PROPIETARIA».** La 93 cerró con el
titular *«77/78 = 98,72 % de sus feeds bajo acuerdo de desarrollador PROPIETARIO NOMBRADO»*. Esta pasada abrió
las entradas que esos acuerdos referencian y midió **qué son**, con **cero red**:

| clase de la entrada referenciada | fuentes de North America | qué significa para un encargo |
|---|---:|---|
| `NO_LICENCIA_DECLARADA` (el identificador dice literalmente que no hay licencia) | **16** | 🔴 **no hay nada que leer: no es permisiva ni restrictiva, es AUSENCIA DEL OBJETO** |
| `NORMA_NO_LICENCIA` (una LEY, no una concesión) | **9** | 🔴 **un estatuto no concede: describe un régimen de acceso público** |
| **suma que NO es una concesión** | **25 de 78 = 32,05 %** | 🥇 **un tercio de la región** |

🔑 **`no-license-odot` lo referencian 15 fuentes y `MTA Open Data Law (A1442-B/S4625-A)` otras 9.** La primera
es una entrada de un registro de licencias cuyo identificador **declara que no hay licencia**; la segunda
apunta a **un proyecto de ley del Senado de Nueva York** (`nysenate.gov/legislation/bills/2021/S4625`).
🔴 **`UNKNOWN` y `PROPIETARIO` son respuestas OPUESTAS para un estudio, y la 93 las archivó en el mismo
cajón.** 📌 **Es exactamente el hallazgo que `retail` compró caro en su pasada 89 —21 de 38 cuerpos que no
eran concesiones— y `travel` lo acaba de encontrar POR SU CUENTA y en otro artefacto. Dos industrias
independientes, el mismo defecto de método: contar el continente por la etiqueta del contenido.**
📌 **Y el `no-license-amtrak` de la región apunta a un PDF de respuesta a una solicitud de información
pública (`FOI`), alojado en `user-attachments` de GitHub. Eso no es una licencia por ningún predicado.**
⚠️ **Lo que esto NO dice:** que el dato no se pueda usar. Dice que **el permiso no está concedido por escrito
donde el catálogo dice que está**, y que la diligencia de la región **no es leer 77 acuerdos: es descubrir que
25 de 78 no tienen acuerdo que leer.** **Eso ABARATA la diligencia y ENCARECE el riesgo, a la vez.**
""",
"EMEA": """
### Añadido pasada 94 (2026-12-28) — EMEA:

🥇 **LA REGIÓN SIGUE SIENDO LA DEL ARREGLO BARATO, Y AHORA SE SABE POR QUÉ: SUS ENTRADAS SÍ SON CONCESIONES.**
Medido sobre el mismo artefacto y con el mismo predicado que North America:

| medida | EMEA | North America |
|---|---:|---:|
| fuentes atribuidas por código de país | **136** | **78** |
| con `custom_license` (licencia propietaria nombrada) | **119/136 = 87,50 %** | **77/78** |
| **que NO son una concesión** (`no-license` + norma) | **8 de 136 = 5,88 %** | 🔴 **25 de 78 = 32,05 %** |

🔑 **Cinco veces menos agujero que North America, medido y no supuesto.** Las dos entradas EMEA que no son
concesión son **`Ustawa o dostępie do informacji publicznej`** (la ley polaca de acceso a la información
pública, 7 fuentes) y **`no-license-dft`** (1 de las 2 del Reino Unido).
🔴 **PERO `G93-3` SE CONFIRMA Y SE CORRIGE: EMEA ESTÁ INFRACONTADA Y AHORA SE SABE POR CUÁNTO.** De las **15
fuentes sin código de país** (la 93 dijo 16: **se re-midió y son 15**), **siete son austríacas**
(`PTA-Vorarlberg-2025`, `PTA-Tyrol-2025`, `PTA-Upper-Austria-2025`, `PTA-Carinthia-2025`, `PTA-Salzburg-2025`,
`PTA-Styria-2025`, `PTA-Eastern-Region-2025`) y otras cinco son claramente europeas (`great-britain`,
`northern-ireland`, `rejseplanen`, `ovapi`, `opentransportdataswiss25`, `Linz-AG-2025`).
📌 **No se reparten a ojo (obligación 59): se declara que el 136 es un SUELO y que el techo plausible está en
torno a 148.** **Ésa es la diferencia entre declarar un hueco y rellenarlo con una impresión.**
🔑 **Y una duplicación que nadie había visto: `opentransportdataSwiss` y `ODPCH` son DOS entradas con LA MISMA
URL** (`opentransportdata.swiss/de/terms-of-use/`) — **dos identificadores para una sola concesión, en la
región que mejor declara.**
""",
"APAC": """
### Añadido pasada 94 (2026-12-28) — APAC:

🔴 **INPUNTUABLE POR SEGUNDA PASADA CONSECUTIVA, Y EL UMBRAL LO CAZÓ SOLO OTRA VEZ.** La región tiene
**3 fuentes** en esta capa (`au`, `nz`, `kr`), una sola con licencia propietaria nombrada
(`ktdb-copyright-policy`, Corea). Con `n_min = 100` sellado en el sobre **antes** de mirar, la función
`extremo_de_serie()` devuelve literalmente **`INPUNTUABLE (1/3: denominador < n_min=100 sellado en el
sobre)`** y **NO** el `33,33 %` que un lector tomaría por una medida regional.
🔑 **Ése es el valor de la obligación 106 y van dos pasadas cobrándolo: sin ella, el titular de esta sección
sería «un tercio de APAC es propietaria» sobre TRES ficheros.**
✅ **Lo que SÍ se puede decir de la región, con denominador propio:** **Australia 131/131 = 100,00 %** de
declaración en el catálogo mundial (medido por la 93 y no re-abierto) convive con **3 fuentes en la capa que
resuelve el permiso al 100 %**. ⇒ **APAC declara bien donde el catálogo se lo pide y está casi ausente donde
el permiso se resuelve de verdad. Las dos cosas a la vez, y no se promedian.**
⚠️ **Hueco regional declarado y re-buscado esta pasada (`G93-6`, heredado de `G91-1`…`G91-5`): las cuatro
consultas regionales devolvieron prensa sectorial y NINGUNA norma APAC propia que obligue a conceder.**
**Se midió, dio cero y se escribe el cero** — Booking.com declara **64 %** de viajeros APAC usando IA y
Expedia **79 %** de empresas, **[sin verificar]** las dos por no publicar base muestral reproducible.
""",
"LATAM": """
### Añadido pasada 94 (2026-12-28) — LATAM:

🔴🔴 **HUECO LITERAL CONFIRMADO POR CUARTA PASADA: CERO FUENTES, Y AHORA CON LA ATRIBUCIÓN HECHA EN CÓDIGO.**
El clasificador regional de esta pasada **declara la clase `LATAM` explícitamente** (prefijos `br`, `ar`,
`mx`, `cl`, `co`, `pe`, `uy`, `py`, `bo`, `ec`, `ve`, `cr`, `pa`, `gt`) **y su autotest la ejercita con un
caso positivo inventado (`br_SP.gtfs.zip` → `LATAM`), precisamente para que el cero NO pueda confundirse con
«el instrumento no sabe reconocer LATAM»** (`89-D2` de `retail`, importada).
⇒ **El resultado es `HUECO (0 fichas: sin denominador no hay proporcion)`, no `0,00 %`.** **La función se
niega a dividir por cero y a publicar un porcentaje donde no hay denominador, y eso es un estado DISTINTO.**

🥇 **Y sigue siendo la región con el entregable más concreto de toda la KB, ahora con DOS puertas en vez de
una:**
1. **La puerta de la 93, que sigue abierta:** aportar fuentes LATAM a `Traewelling/transitous-licenses`, un
   artefacto **CC0-1.0** (concesión leída al cuerpo, **7.048 B**) que acepta PRs por plantilla, **sin negociar
   con ningún regulador**.
2. 🆕 **La puerta que abre esta pasada, y es mejor: `licenses.txt` YA ES PARTE DE LA ESPECIFICACIÓN GTFS.**
   Un operador LATAM **no necesita que nadie acepte un PR**: puede **publicar el permiso dentro de su propio
   feed**, con `license_spdx_id` o `custom_license_url`, y queda declarado para todo el mundo a la vez.
🔑 **Es la primera vez en cuatro pasadas que la recomendación para LATAM no depende de un tercero.**
⚠️ **Y el hueco regulatorio sigue: las cuatro consultas regionales devolvieron CERO normas LATAM propias sobre
IA en viajes.** Lo que hay es **adopción declarada líder del mundo (89 % de familiaridad, Booking.com,
[sin verificar])** y **un caso público real: Perú (MINCETUR/PROMPERÚ) integró un asistente conversacional en
`peru.travel`.** 📌 **Alta adopción, cero norma y cero dato concedido: ésa es la forma exacta del hueco.**
""",
}
txt = open(P, encoding="utf-8").read()
lines = txt.split("\n")

# --- obligacion 85: medir las fronteras EN EL FICHERO VIVO -------------------
ini = {}
for i, l in enumerate(lines):
    m = re.match(r'^### (North America|EMEA|APAC|LATAM)\s*$', l)
    if m and m.group(1) not in ini:
        ini[m.group(1)] = i
glob = next((i for i, l in enumerate(lines)
             if l.startswith("## Posicionamiento Globant")), None)

print("=" * 92)
print("OBLIGACION 85 -- FRONTERAS MEDIDAS EN EL FICHERO VIVO, JUSTO ANTES DE ESCRIBIR")
print("=" * 92)
print(f"  {'frontera':<34}{'declarado por la 93':>21}{'medido ahora':>15}{'desfase':>10}")
desf = 0
for r in REGIONES:
    d = DECLARADO_POR_LA_93[r]; v = ini[r] + 1
    desf += abs(v - d)
    print(f"  ### {r:<30}{d:>21}{v:>15}{v-d:>+10}")
d = DECLARADO_POR_LA_93["## Posicionamiento Globant"]; v = glob + 1
desf += abs(v - d)
print(f"  {'## Posicionamiento Globant':<34}{d:>21}{v:>15}{v-d:>+10}")
print(f"  TOTAL de lineas del fichero vivo: {len(lines):,}")
if desf == 0:
    print("  ✅ DESFASE CERO EN LAS CINCO. Las fronteras se heredan; el TOTAL no se hereda (§694).")
else:
    print(f"  🔴 DESFASE ACUMULADO: {desf} lineas. Se usa LO MEDIDO, nunca lo declarado.")

# fin de cada bloque = inicio del siguiente, o la siguiente cabecera de nivel 2
orden = sorted(ini.items(), key=lambda kv: kv[1])
fin = {}
for k, (reg, st) in enumerate(orden):
    if k + 1 < len(orden):
        fin[reg] = orden[k + 1][1]
    else:
        e = len(lines)
        for j in range(st + 1, len(lines)):
            if re.match(r'^## ', lines[j]):
                e = j; break
        fin[reg] = e

# --- guarda de idempotencia (obligacion 12): la cabecera QUE SE ESCRIBE ------
for reg in REGIONES:
    cab = f"### Añadido pasada 94 (2026-12-28) — {reg}:"
    n = sum(1 for l in lines if cab in l)
    if n:
        print(f"  🔴 YA EXISTE la cabecera de la 94 para {reg} ({n} vez/veces). NO se escribe nada.")
        sys.exit(1)

# --- insercion DE ABAJO HACIA ARRIBA ----------------------------------------
print()
print("=" * 92)
print("INSERCION DE ABAJO HACIA ARRIBA (para no desplazar las fronteras pendientes)")
print("=" * 92)
for reg, st in sorted(orden, key=lambda kv: -kv[1]):
    e = fin[reg]
    bloque = TEXTO[reg].rstrip("\n").split("\n")
    lines[e:e] = bloque + [""]
    print(f"  {reg:<16} bloque {st+1:>6}..{e:>6}  insertadas {len(bloque)+1:>3} lineas en la {e+1}")

open(P, "w", encoding="utf-8").write("\n".join(lines))
print(f"\n  {P} escrito. Lineas ahora: {len(lines):,}")
