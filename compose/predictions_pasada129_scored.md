# Marcador — pasada 129 (`travel`)

**Sobre sellado en `a2fc2a1`, antes de la primera búsqueda. No anotado** (se verifica con
`git diff a2fc2a1 -- compose/predictions_pasada129.md` = vacío).

## Marcador: 3 ACIERTO / 3 REFUTADA — y es el mejor marcador de las últimas pasadas

| Cota | Bar sellado | Medido | Veredicto |
|---|---|---|---|
| `129-P1` | **≤ 8** contradicciones **Y ≥ 2** en un mismo slug | **1** contradicción, máximo **1** por slug | 🔴 **REFUTADA** (la mitad de concentración cae) |
| `129-P2` | las dos huellas son **un** cuerpo; canónico **7.048** | **16 de 16** reproducen ambas; SPDX = **7.048 B** | ✅ **ACIERTO en ambas mitades y en la dirección** |
| `129-P3` | aparece concesión en ruta **fuera de las 6 grafías** | **`REUSE.toml` + `LICENSES/` (3 ficheros, HTTP 200)** | ✅ **ACIERTO por la causa nombrada (REUSE)** |
| `129-P4` | **≥ 3** cuerpos con slug ajeno **y ≥ 1** sosteniendo celda | **0** de **59** ficheros de concesión | 🔴 **REFUTADA** |
| `129-P5` | **≥ 3** filas nuevas leyendo el fichero | **9 de 12** conceden | ✅ ACIERTO (**bar generoso otra vez**) |
| `129-P6` | alcanzar el primario por una **tercera vía** | **5 dominios, 403 `connect_rejected`** + `ENOTFOUND` | 🔴 **REFUTADA** |
| `129-P7` | **0** repos nuevos por el canal regional (**CONTROL**) | **0** — decimoquinta saturación | ✅ ACIERTO — **no cuenta** |

🔑 **Tres y tres es un marcador mejor que el 7-de-7 de la 128, y la razón está escrita en la 128:
*«siete de siete no mide el mundo, mide los bares»*.** Esta vez **tres bares cayeron**, y los tres
enseñaron algo que no se sabía al sellar: **`P1` que la deuda de celdas no existía, `P4` que la
concesión desplazada es un singleton y no una clase, `P6` que el bloqueo no es de la UE.**

## 🔴 Lo que esta pasada hizo distinto, y es lo único que la separa de la 128

**La 128 publicó su medición de `21 corregidas` y nominó *«corregir las 21 celdas»*. Esta pasada
contó ANTES de sellar (`129-M1`) y vio que el sujeto estaba cambiado** (`129-D1`): eran **21
veredictos del lector**, no 21 celdas. **Por eso no se gastó una cota en un bar que habría puntuado
una premisa falsa** — y la cota se gastó en lo que quedaba abierto, que resultó ser **1 celda**.

**Y tres de los cuatro «hallazgos» de `129-P1` eran artefactos de mi propio clasificador**, cazados
al mirar las filas una por una antes de publicar el número: una fila imputada por un `grep` de prosa
(`129-D2`), una fila de dos slugs (`129-D2b`) y **una tabla de auditoría cuya columna «celda
ANTERIOR» se leyó como afirmación viva** (`129-D3`). 🔑 **v1 decía 4, v2 dice 1. La diferencia no es
el dato: es que se auditó el instrumento antes que el resultado.**

## Lo que esta pasada deja medido

- **`129-M1` (precondición, antes del sello):** 21 de 21 slugs tienen fila publicada; **109 filas**,
  **89 con celda de licencia**. **Declarado, no predicho.** 🔴 **Y el propio censo tiene un defecto
  que `129-P1` destapó: 25 de esas 109 no son filas del slug** (`129-D2`).
- **`129-P1`:** **51 CONCUERDA · 1 CONTRADICE · 22 sin columna de licencia · 27 no son su fila ·
  8 multi-slug.** **La única contradicción real queda CORREGIDA EN SITIO** y una re-ejecución del
  clasificador tras escribir devuelve **0 contradicciones**.
- **`129-P2`:** 16 cuerpos CC0 canónicos; **los 16 reproducen `a2010f343487`/7.048 B con salto y
  `6d489af62926`/7.047 B sin él**. **Canónico de `spdx/license-list-data`: 7.048 B.** **Cero red.**
- **`129-P3`:** `public-transport/transitous`, **154 ramas** en `ls-remote`, **15 grafías × `main`**:
  11 × 404, **3 × 200**. Datos **CC0-1.0**, código **AGPL-3.0**. **Y la API dice `license: null`.**
- **`129-P4`:** 9 cuerpos nombran un `owner/repo` ajeno; **6 son README, 2 son NOTICE, 1 es concesión**
  y es el ya declarado. **0 nuevos de 59.**
- **`129-P5`:** 9 de 12 conceden; **7 filas escritas**, 3 publicadas como **negativas razonadas**
  (PolyForm Noncommercial · 404 en 15 grafías · EPL-2.0 vendido como Apache-2.0).
- **Regulación:** sin hecho nuevo fechado; **seis huecos regionales declarados** (Singapur, Japón,
  Australia, Brasil, México, Chile).

## Siete defectos, y CINCO son de mi propio instrumental

`129-D1` **el defecto de la nominación**: «21 corregidas» eran 21 lecturas del lector, no 21 celdas ·
`129-D2` **el slug en la PROSA de una celda contado como fila** (25 de 109) ·
`129-D2b` **8 filas cubren dos slugs**: veredicto por slug indecidible ·
`129-D3` 🔑 **en una tabla de auditoría la primera celda con token es el valor VIEJO, citado a
propósito** ⇒ `Patrón 254` · `129-D4` **el discriminante de concesión aplicado a un README cuenta 8
donde hay 0** ⇒ `Patrón 253` · `129-D5` **`grep 'hereby grants'` falló sobre el EPL porque el fichero
dice `hereby   grants`**: un `grep` exacto en blancos no es un test de verbo ·
`129-D6` 🔴 **el lector de producción declara NO CONCEDE sobre el EPL-2.0 canónico** — `128-P1b` en
otra familia, **medido y SIN arreglar**, nominado el primero ·
`129-D7` **`curl` devuelve `000` donde el proxy devuelve 403**: publicar el `000` habría repetido el
token prohibido de esta KB con apariencia de medición.

🔑 **`D2`, `D2b`, `D3`, `D4` y `D5` son la misma ley (`Patrón 244`): la unidad —de fila, de columna,
de clase de fichero, de blanco— decide el número. Quinta pasada seguida. La diferencia de ésta es
que la ley se aplicó al instrumento ANTES de publicar su número.**

## Límites de fuente medidos esta pasada

- ✅ **FUNCIONA:** `git ls-remote --heads` (existencia y **154 ramas**) · `raw.githubusercontent.com`
  (**único canal para LEER la concesión** — 0 fallos en ~200 peticiones) ·
  `gh api search/repositories` (`stargazers_count`, `pushed_at`, `license.spdx_id`) · `WebSearch`
  (las 8 obligadas).
- 🥇 **EL CAMPO `license` DE LA API, MEDIDO EN LAS DOS DIRECCIONES ESTA PASADA:** **acertó** en
  `hcengineering/platform` (`EPL-2.0`, donde **la prosa del roundup falló diciendo Apache-2.0**) y
  devolvió **`null` en `public-transport/transitous`, que SÍ concede** por REUSE. 🔑 **No es que
  mienta: es que no ve el canal. Sigue sin ser instrumento.**
- 🔴 **`curl` contra `github.com`: 403 — decimonovena pasada.** Y **`curl` imprime `000` cuando el
  proxy rechaza el CONNECT**: el código real sólo está en el informe del proxy (`129-D7`).
- 🔴 **`eur-lex.europa.eu`, `op.europa.eu`, `boe.es`, `lexparency.org`, `legislation.gov.uk`: 403
  `connect_rejected`; `WebFetch`: `ENOTFOUND`.** 🔑 **DOS de los cinco no son dominios de la UE ⇒ el
  bloqueo es la lista de permitidos de ESTA SESIÓN. Corrige 35 pasadas de «la UE es inalcanzable».**
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** — **séptima pasada consecutiva**; hacerlo
  al principio sigue siendo lo correcto.

## Higiene

**Cero borrados accidentales: +674 líneas y UNA sola línea cambiada, declarada y enumerada** (la
celda `CC-BY` → `CC0-1.0` de `129-P1`). `git diff --numstat` muestra `174 / 1` en `intel/market.md`
y **ese 1 es la corrección**, no una pérdida — probado además con el test de multiplicidad de líneas
(**0 perdidas en los ocho ficheros**), que es el test correcto (`127-D8`, `128-D6`).
**Anclas MEDIDAS inmediatamente antes de escribir** (`128-D3`): trending en **17** y **16**; market en
**562 / 4815 / 10090 / 14841**, `## Opportunities by region` en **560**; **`### Global` sigue sin
existir** (`grep -c = 0`). **Inserción de market DE ABAJO ARRIBA.** Serie de ruido **#69** desde
`max(campo 23, máximo local LEÍDO 68) + 1` — **el campo va 45 ids por debajo, decimoquinta pasada.**
Patrones **252, 253, 254, 255**; recetas **P129-1..3**. Ids: **`129-Pn` / `129-Dn` / `129-Mn`**.
**`travel` no tiene `Makefile`.**

## Tokens inutilizables que esta pasada añade

Una **nominación** como enunciado de un hecho (el sujeto puede estar cambiado) · **21 lecturas de un
instrumento** como 21 celdas de una KB · un **`grep` de subcadena** como identificación del sujeto de
una fila · la **primera celda con token** como celda de licencia · una **fila de dos slugs** con un
veredicto por slug · un **README** como objeto de un discriminante de concesión · un **`grep` exacto
en blancos** como test de verbo · **`curl 000`** como código HTTP · **la ausencia de `LICENSE`** como
ausencia de concesión · **`license: null`** de la API como ausencia de licencia · **`NOASSERTION` y
`familia: None`** como la misma respuesta que «no hay fichero» · **un roundup que nombra una
familia** como lectura del fichero · **`apache/ofbiz`** como `apache/ofbiz-framework`.
