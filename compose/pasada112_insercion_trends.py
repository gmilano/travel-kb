#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appendea al EOF de `intel/trends.md` el bloque de la pasada 112. CERO RED.
Convencion MEDIDA: `## Added YYYY-MM-DD (pasada NN) -- titular` con subsecciones `###` numeradas
y, AL FINAL DEL TODO, las nominaciones para la pasada siguiente."""
RUTA = "intel/trends.md"
antes = open(RUTA, encoding="utf-8").read()

BLOQUE = r"""
## Added 2026-12-29 (pasada 112) — un término del vocabulario FILTRA y no TRAE: el contenedor del documento de viaje llevaba seis pasadas dentro del filtro y entero sin ver

> **Serie de ruido #52** — publicación canónica en `agents/trending.md` (aquí va como referencia cruzada,
> nunca como segunda publicación: `111-D6a` cayó justo ahí).
> Agujas de esta pasada: `availability` `inventory distribution` `credential` `wallet` `ledger` `refund`
> `tile` `spatial` (8 palabras) + `bcbp` `pkpass` `emrtd` (3 formatos). **330 fichas etiquetadas a mano.**

### 1. 🥇🥇🥇 **El vocabulario de admisión no descubre nada: filtra lo ya traído** — 2026-12-29, pasada 112

El término `pkpass` está en el vocabulario de `capa_de()` (capa `documento`) **desde la pasada 106** y en seis
pasadas produjo **cero** filas. Sondeado como **aguja** devolvió **27 positivos de dominio de 30 fichas
(90,0 %), y los 27 nuevos**: el contenedor `.pkpass` —donde el viajero lleva encima la tarjeta de embarque o
el billete— **nunca se había mirado**.

🔑 **Un término del vocabulario decide si una ficha YA TRAÍDA entra; no trae ninguna. Sólo una aguja trae.**
Esta KB llevaba 112 pasadas afinando el filtro y tratándolo como si fuera también el descubridor. Mantener el
vocabulario y **enumerar los artefactos del vertical** son dos tareas distintas, y sólo la segunda produce
filas. ⇒ `Patrón 180`.

### 2. 🥇🥇🥇 **La hipótesis de la longitud, refutada en la dirección contraria: 240 fichas y cero de viaje** — 2026-12-29, pasada 112

La nominación 3 de la 111 escribió **antes de sondear**: *«la precisión correlaciona con la LONGITUD del
término, no con la capa»*. Medido sobre 8 términos-palabra, 30 fichas cada uno:

| Tipo de término | Fichas | Positivos de dominio | Precisión |
|---|---|---|---|
| Nombre del **OBJETO/FORMATO** (`mrz` `visa` `bcbp` `pkpass` `emrtd`) | 150 | **112** | **74,7 %** |
| Nombre de una **FUNCIÓN** (`availability` `inventory distribution` `credential` `wallet` `ledger` `refund` `tile` `spatial`) | 240 | **0** | **0,0 %** |

**`112-P3a` REFUTADA**: la cota era *≤ 2 de 8 con precisión < 10 %* y son **8 de 8, todas en 0,0 %** —
**peores que las siglas** (8 de 14), siendo más largas. **`112-P3c` REFUTADA**: ninguna aportó un repositorio
nuevo. **`112-P3b` ACIERTO**: la capa no explica nada — la capa `documento` contiene `mrz` (96,3 %) y
`credential` (0,0 %) a la vez.
🔑 **No es el largo: es que la función la posee el software general.** `wallet` devuelve carteras de
criptomoneda; `availability` devuelve alta disponibilidad de bases de datos; `tile` devuelve **gestores de
ventanas en mosaico**; `inventory distribution` devuelve **28 cuadros de mando de Blinkit**.

### 3. 🥇🥇 **La poda ejecutada: el 3 % perdido incluye al organismo de esquemas del propio vertical** — 2026-12-29, pasada 112

`Patrón 177` se ejecuta en el fichero y no en un contrafactual: **242 → 114** admisiones sobre las 420, con
**coste 0** en recuperación (**`112-P1a` ACIERTO**), y **3,18 %** de pérdida sobre las 897 filas de
`repos/foundations.md` (**`112-P1c` ACIERTO**). 🔴 **Pero 6 de las 7 filas perdidas llevan la sigla en su
acepción del vertical:** `ota` = **OpenTravel Alliance**, `otp` = **OpenTripPlanner**, `gds` = **Global
Distribution System** (una fila de 3.510★), `crs` = **código de estación de National Rail**.
⇒ `Patrón 181`: **la precisión es propiedad del término Y DEL CORPUS**, así que el vocabulario necesita
alcance por USO: **podado para ADMITIR, completo para RETENER.**

### 4. 🥇 **Mi propia hipótesis muerta, y dos de tres validaciones contaminadas por mi propio sobre** — 2026-12-29, pasada 112

`112-P2c` proponía **partir `Patrón 171`**: que una receta sí generaliza *dentro* de su estrato. Medido sobre
la **única** aguja tercera limpia (`pkpass`, cuyo nombre NO está en los 6 términos sellados): **FN 1,0000 — no
recupera ni uno de los 27 positivos.** 🔴 **`bcbp` (FN 0,0952) y `emrtd` (FN 0,1538) parecían confirmar la
hipótesis y están contaminadas por construcción**: sellé sus nombres DENTRO de la receta y además las nombré
como agujas terceras candidatas. **Lo imprimió una comprobación escrita en código antes de leer cifra alguna,
no una relectura posterior.** ⇒ **`Patrón 171` queda REFORZADO**, y la receta queda descrita con precisión:
**no es un clasificador, es un ÍNDICE** — recupera exactamente los objetos cuyo nombre alguien ya escribió, y
su FN sobre cualquier artefacto nuevo es ≈ 1,0 hasta que se añade el nombre.

### 5. 🥇🥇🥇 **El puntero regional se refuta a la treceava medida, y lo caza una predicción que esta pasada renunció a cobrarse** — 2026-12-29, pasada 112

La 111 publicó `puntero_112` con la quinta frontera en **17619** y escribió, dentro de `intel/market.md`, que
*«los valores de arriba son post-append»* y que *«esta pasada lo COMPRUEBA en vez de advertirlo»*. Medido hoy
sobre el fichero tal como quedó commiteado: **17625**. Desfase **`0 · 0 · 0 · 0 · 6`**, y **las seis líneas
son el párrafo que anuncia la comprobación.** 🔑 **El texto que afirma que el número es post-append es
exactamente lo que lo volvió pre-append.** La racha honesta de desfase cero es **12, no 13**.
📌 **`112-P4b` estaba sellada NO PUNTUABLE** por la obligación 139 (margen 0 tras doce pasadas en cero) —
**de las cuatro mitades que esta pasada renunció a cobrarse, una produjo el hallazgo.** Arreglo aplicado en
el insertador: marcador de una línea → medir → sustituir sin cambiar el recuento → volver a medir.

### 6. **La adopción declarada depende del VERBO, y ya hay un caso con el encuestador fijo** — 2026-12-29, pasada 112

**Phocuswright, 2026, EE. UU.: 19 %** («ha usado gen-AI para planificar al menos un viaje») **y «más de la
mitad»** («planificar, reservar **o navegar**»). **Mismo instituto, mismo año, mismo país.** Con eso, el rango
16 %–91 % que esta KB arrastra entre regiones queda explicado sin apelar a diferencias culturales: **mide
preguntas, no mercados.** La cifra nueva del techo es **Klook (91 %, 11.000 encuestados)** y **su propia
muestra la descalifica como medida de población**: sale de la base de clientes de Klook, mayoría
millennials/Gen Z. Lo único comparable entre países es **Phocuswright Europe** (misma pregunta: Francia 30 %,
RU 19 %, EE. UU. 19 %, Alemania 16 %) y lo único que mide dinero sigue siendo **Skift: < 1–2 % del volumen**,
quinta pasada sin moverse. ⚠️ **`www.phocuswright.com` NO RESUELVE desde este entorno**: todas las cifras de
Phocuswright son secundarias y se marcan (obligación 82).

### 7. **Dos trampas de nombre de fichero, y una concesión que es una DISYUNCIÓN** — 2026-12-29, pasada 112

`ThatDesert/bcbp` publica **`LICENCE`** (ortografía británica) y `pablo-s/passes` publica **`COPYING`**: un
barrido corto habría publicado las dos como *sin concesión* (`111-D9`, segunda pasada que lo cobra).
Y [`wearekesk/identity-crates`](https://github.com/wearekesk/identity-crates) publica **`LICENSE-MIT` y
`LICENSE-APACHE` con HTTP 200 las dos**: mi lector dijo `MIT` (para en el primer acierto), la API dijo
`Apache-2.0`, **y la verdad —MIT *O* Apache-2.0 a elección— es más permisiva que lo que informaron ambos.**
⇒ `Patrón 182`, el inverso de `Patrón 175`. **1 de 40 repositorios leídos.**

### 8. 🔧 **Cinco defectos, los cinco míos** — 2026-12-29, pasada 112

- **`112-D1`** la 111 publicó **el mismo denominador dos veces desde dos caminos de código**: `capa_admite`
  = **243** y `contrafactual.admite_antes` = **242**. Re-derivado: **242 filas, 241 slugs distintos, 1 slug
  duplicado** (`friendlyarm/h3_lichee`), y la fila de más es `trilomix/GDS3D`, que el camino flojo admite y
  `capa_de()` **rechaza** (la frontera de palabra corta en `gds3d`). **Tres números para un denominador.**
- **`112-D2`** 🥇 **la frontera de palabra que `102-D1` introdujo para matar la subcadena también mata el
  PLURAL**: `passport` **no** casa `passports`. Por eso `konstantint/PassportEye` es el **único** falso
  negativo de vocabulario de los 38 (los otros 10 son `visa`, término que no sellé). Medido: **13 de 420** y
  **6 de 897** filas casan **sólo en plural**, entre ellas `jllarraz/AndroidPassportReader` y
  `alsenet-labs/mrz-scanner`. 🔴 **Todos los controles del clasificador son en singular, así que el agujero
  es invisible por construcción.**
- **`112-D3`** el lector de concesiones **para en el primer fichero que da 200** y por eso publica **media
  disyunción**; cuál de las dos mitades sale depende del **orden de la lista de nombres**. ⇒ `Patrón 182`.
- **`112-D4`** 🥇 **mi propio sobre contaminó 2 de 3 agujas terceras**: sellé `bcbp` y `emrtd` dentro de los 6
  términos de la receta **y** los nombré como candidatos a aguja de validación. **La obligación 138 exige que
  la aguja sea OTRA; no exige que su NOMBRE no esté en la receta.** Sin la comprobación escrita en código se
  habría publicado *«FN 0,0952: la receta generaliza dentro del estrato»*, que es falso.
- **`112-D5`** 🥇 **`112-P4a` acertó con un criterio que casi no podía fallar.** `git log -S` sobre un numeral
  desnudo (`7`, `221`) devuelve algo en casi cualquier fichero: **373 de 373 (100 %)** contra una cota del
  50 %, pero **sólo 49 (13,1 %)** tienen un origen inequívoco (≤ 3 commits). 🔑 **La obligación 139 que esta
  pasada estrena NO basta: el margen era enorme y el OPERADOR seguía siendo incapaz de devolver el valor que
  falsa.** La cifra publicable es **13,1 %**, no 100 %.

### 🥇 NOMINACIONES PARA LA PASADA 113

1. 🥇🥇🥇 **OBLIGACIÓN 140, QUE LA 112 SE GANÓ DOS VECES: TODA COTA EXIGE UN CONTROL DE QUE SU OPERADOR PUEDE
   DEVOLVER EL VALOR QUE LA FALSA.** La 139 pide el margen; `112-D5` demuestra que un margen enorme convive
   con un operador que no puede fallar (373/373), y `112-D4` que una validación puede estar contaminada aunque
   la aguja sea *otra*. *Forma propuesta: junto a cada cota, un **control negativo del OPERADOR** —un caso
   construido donde el operador DEBE devolver el valor falsador— ejecutado y mostrado antes de leer el dato.*
   **Y su mitad barata: antes de sellar, comprobar EN CÓDIGO que el nombre de la aguja de validación no está
   en el vocabulario de la receta.** **Cero red.**
2. 🥇🥇🥇 **ENUMERAR LOS ARTEFACTOS DEL VERTICAL Y SONDEARLOS UNO A UNO, QUE ES LO QUE SÍ TRAE FILAS.**
   `Patrón 180` deja la receta: el nombre del objeto capta (74,7 %), el de la función no (0,0 %). *Pregunta
   falsable: de una lista de formatos y normas con nombre propio sondeada como aguja —`NDC`, `OSDM`, `NeTEx`,
   `GBFS`, `TransXChange`, `VDS`, `CIN`, `EDIFACT`, `OTA 2017B`, `PADIS`, `SSIM`, `ASM`/`SSM`— ¿cuántas
   superan el 50 % de precisión sobre 30 fichas, y cuántas filas nuevas aportan?* 📌 **Hipótesis escrita
   antes: superan el 50 % las que son un FORMATO DE FICHERO y no las que son un PROGRAMA DE NORMA.**
   **Una petición por aguja.**
3. 🥇🥇 **ARREGLAR EL PLURAL Y MEDIR LO QUE RECUPERA** (`112-D2`). *Pregunta: añadiendo `s?` al patrón de
   frontera (o lematizando), ¿cuántas de las 13 filas de 420 y las 6 de 897 se recuperan **sin** subir el FP
   sobre los negativos difíciles ya etiquetados?* 🔴 **Y la otra dirección, obligatoria: `visas` recupera
   `PassportEye` pero `otas` podría recuperar firmware.** **Cero red, y el fixture ya está escrito.**
4. 🥇 **DAR ALCANCE POR USO AL VOCABULARIO** (`Patrón 181`). *Pregunta: separando `CAPAS_ADMITIR` (120
   términos) de `CAPAS_RETENER` (128), ¿se mantiene 114 admisiones sobre las 420 **y** se recuperan las 7
   filas de `foundations.md` que la poda global perdió?* **Es mecánico y cero red.**
5. 🔴 **LOS 324 DENOMINADORES AMBIGUOS** (`112-D5`). De los 373, sólo 49 tienen origen inequívoco con
   `git log -S`. *Pregunta: usando la cifra **con su unidad** (`«242 fichas»`, no `242`) como cadena de
   búsqueda, ¿cuántos de los 324 pasan a inequívocos?* **Cero red.**
6. 🔴 **LA CONCESIÓN DOBLE, BARRIDA ENTERA** (`Patrón 182`). Esta pasada la halló en 1 de 40 **parando en el
   primer acierto**. *Pregunta: barriendo los 44 nombres completos sin parar, sobre los ~1.000 slugs del
   corpus, ¿cuántos publican dos familias?* **Es la corrección más barata con efecto legal directo.**
7. 🔴 **SIN CONCESIÓN, Y OTRA VEZ EL EMISOR DE LA NORMA** (`Patrón 173`): `ICAO-TRIP-ISO-WG3/39794-5-AP` (el
   perfil de aplicación de la ISO/IEC 39794-5 del grupo de trabajo de la **propia OACI**) y `ueman/passkit`.
   **Declarado, no prometido: falta que el emisor conceda.**
8. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **decimoquinta pasada sin
   medir.** Declarado, no prometido.
9. 🔴 **BLOQUEO DE ENTORNO, NO DE CÓDIGO:** `*.europa.eu` (novena pasada), `camara.leg.br`, `senado.leg.br` y
   **ahora también `www.phocuswright.com`**, que es la fuente de cuatro de las nueve cifras de adopción de
   `intel/market.md`. **Decisión del dueño.**
10. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — CUADRAGÉSIMA pasada.** Decenas de miles de filas bajo
    **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
11. ✅ **CERRADO, NO RE-NOMINAR:** la nominación 1 de la 111 (poda ejecutada y medida en dos corpus) · la 2
    (validación en el estrato de documento: hipótesis refutada con número) · la 3 (los 8 términos-palabra:
    0 de 240) · la 4 (fechado de denominadores: 373/373 con criterio flojo, **49 inequívocos**) ·
    **el puntero regional como "comprobación que siempre pasa": se refutó, y ahora se publica por
    construcción.** **No re-nominar sin un fichero y un número de línea.**
"""
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
desp = open(RUTA, encoding="utf-8").read()
print(f"=== intel/trends.md {len(antes.splitlines())} -> {len(desp.splitlines())} lineas")
assert desp.startswith("---\nindustry: travel\n"), "ABORTA: frontmatter tocado"
assert desp.count("Serie de ruido #52") == 1 and "referencia cruzada" in desp
print("=== control: #52 aparece aqui UNA vez y declarado como referencia cruzada")
