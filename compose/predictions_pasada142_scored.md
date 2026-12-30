# Marcador — pasada 142 (`travel`) — 2026-12-30

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada142.md`) **no se
anotó**: comprobado con `git diff 8758f8e -- compose/predictions_pasada142.md` = **vacío**, verificado
antes y después del commit de contenido (`4f4438e`).

## Las seis cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `142-P1` | **6** de los 238 slugs «sin licencia» devuelven `200` en `REUSE.toml`/`LICENSES/`; ACIERTO `[3,15]`, REFUTADA `0,1,2` y `≥16` · 2 POS + 2 NEG por la misma `sonda()` · trampa: un `REUSE.toml` sin cláusula no cuenta | **2** de 238 · **2.362 sondas** · **controles 6/6** (4 POS + 2 NEG) · **trampa PISADA y declarada** (`transmodel-api` concede `CC0-1.0` sólo a `.github/**` e `infrastructure/**`) | 🔴 **REFUTADA en 2 — y el 2 está ACREDITADO** |
| `142-P2` | coincidencia **6 de 8** con la mano de la 139, con H4 re-escrita con **ancla de FRASE** y los 10 cuerpos reales en los controles; ACIERTO `[6,8]`, REFUTADA `[0,5]` | **5 de 8** · **24/28 controles**: los 16 sintéticos de la 141 pasan sin tocarlos, el MIT íntegro pasa, y 🔴 **el control POSITIVO SELLADO (`repull-channel-manager` → `5_UMBRAL_DE_USO`) FALLA** | 🔴 **REFUTADA en 5, justo en el borde, y con un control sellado en rojo** (`142-D1`) |
| `142-P3` | **ganancia ≥ 2** del ancla bilingüe sobre la de la 141 (sellado: 9 contra 6); REFUTADA `[0,1]` y ganancia negativa | **ganancia 6** · denominador **26** filas candidatas · **ancla de la 141: 0 de 26** · bilingüe: **6 de 26** | **ACIERTO** |
| `142-P4` | las consultas REGIONALES devuelven **0** repositorios nuevos; `≥1` REFUTADA · 2 POS + 2 NEG nuevos | **0** · las 4 regionales devolvieron **0 slugs de `github.com`** · **controles 4/4** | **ACIERTO** (decimotercera saturación) |
| `142-P5` | las consultas GLOBALES devuelven **0** repositorios nuevos **que sean de travel**; `≥1` REFUTADA | **0** · **13 slugs, los 13 YA en fila** (de 2 a 162 celdas cada uno) · ningún repo no-travel nuevo que declarar | **ACIERTO** |
| `142-P6` | **5** de los 236 slugs resuelven hoy una rama distinta de la que registró la 139; ACIERTO `[1,20]`, REFUTADA `0` y `≥21` | **0** · **236 de 236 IGUAL**, incluidas 5 ramas raras (`turkish`, `dev`, `develop`, `v2.4`, `developMain`) y 2 `NOEXISTE` · **controles 4/4** | 🔴 **REFUTADA en 0, y la cota estaba MAL DISEÑADA** (`142-D3`) |

**3 ACIERTO — 3 REFUTADA.** 🔴 **Y el reparto engaña: de los 3 aciertos, dos (`142-P4`, `142-P5`) son
saturaciones que esta KB predice correctamente desde hace doce pasadas y no enseñan nada nuevo.**
**Lo que esta pasada aprendió salió entero de las tres refutaciones.**

**Las zonas de ACIERTO y REFUTADA cubren la recta entera en las seis cotas** (regla nueva de la 142,
de `141-D1`): comprobado cota a cota; **ningún resultado cayó en un hueco**, que es exactamente lo que
le pasó al 19 de la 141.

## 🔑 Lo que de verdad pasó en esta pasada

**`142-P1` refutada es el hallazgo, porque el 2 vino acompañado de QUIÉNES eran los 2.**
2.362 sondas sobre el eje que `Patrón 296` abrió devolvieron **`public-transport/transitous` y
`noi-techpark/transmodel-api`** — y **los dos ya estaban publicados en esta KB con su declaración REUSE
leída**: el primero desde la **pasada 96** (*«el sexto locus … datos en CC0-1.0 y código en AGPL»*,
`repos/foundations.md:7030`), el segundo desde la **138** (`agents/top.md:9468`). 🔑 **La nominación
🥇🥇🥇 de la 141 —«el hallazgo más barato de verificar y el que más celdas puede mover»— mandó a esta
pasada a descubrir por cuarta vez un canal que esta KB ya había publicado tres.** La 96 lo llamó **el
sexto locus**; la 141 lo llamó **el quinto canal**, 45 pasadas después, **y el número bajó**.
⇒ `Patrón 300`: **un contador que sólo sube certifica novedad sin comprobarla.**

**Y leyendo un nivel más abajo, la corrección de la 141 cita el fichero que induce el error.**
La 141 rescató la celda de `transitous` **citando `LICENSES/MIT.txt` (200)**. Medido hoy:
`src/metadata.py` abre con **`# SPDX-License-Identifier: AGPL-3.0-or-later`**. 🔑 **Un directorio
`LICENSES/` es el CONJUNTO de licencias que el árbol USA, no la concesión del código** ⇒ `Patrón 297`.
🔴 **Y la dirección del error es PERMISIVA.** La 141 celebró haber medido *el primer error restrictivo
de esta flota* y escribió que *«lo restrictivo no es el error seguro»*; **la 142 mide su inverso sobre
el mismo repositorio que la 141 acababa de rescatar.** ✅ **Una sola celda de la KB lo tenía bien:
`verticals/solutions.md:3985`. Bien en un entregable y mal en otro, a la vez.**

**`142-P2` refutada, y lo que enseña lo imprimió el control POSITIVO SELLADO al fallar.**
El sobre cambió el ancla de H4 de **ventana de ±160 caracteres** (la que `141-D3` midió rota) a **misma
FRASE**. **Falla igual, sobre el mismo cuerpo.** La razón, leída del cuerpo y no supuesta: el umbral
*«up to 100 active listings»* vive en una **viñeta** sin ninguna palabra de licencia, y el ancla está
en el **encabezado que gobierna la lista** (`## You can use … FREE if you are…`). 🔑 **Dos geometrías
de ancla han fallado ya sobre el mismo cuerpo porque el contexto no está en el texto vecino: está en
otra ESTRUCTURA del documento.** ⇒ `Patrón 298`, **que es `Patrón 296` con otra ropa: el eje estaba
equivocado, no el tamaño.** 🔴 **El arreglo no se aplicó: arreglar después de ver el resultado es mover
el bar.** Va a nominación 3 de la 143, con su propio bar.

**`142-P3` es el único acierto que enseña algo, y enseña más de lo que el bar medía.** El ancla de
tipo-de-artefacto de la 141 casa **0 de 26** filas candidatas de los 10 cuerpos reales. **El «canal de
TABLA» que la 141 publicó como causa H3 arreglada no casaba NI UNA fila en el corpus real**; sólo
casaba sus propios fixtures sintéticos. Con el ancla bilingüe —que acepta `<idioma> / <inglés>` en
cualquier orden— casa **6 de 26**, y `MRJonam91/OpenBureaucracy` pasa de `0_SIN_FORMA` a
`6_PARTIDO_POR_TIPO_DE_ARTEFACTO`, que es su asignación a mano. 🔑 **Es la confirmación directa de
`141-D3`: un conjunto de controles sintéticos no puede ver que una regla no toca el corpus.**

**`141-P1` no podía ver la clase que esta pasada acaba de corregir cuatro veces.** Su regla sellada
exige **dos conjuntos de familias NO VACÍOS**, y una celda de ausencia tiene el conjunto **vacío**:
el par **(ausencia, familia)** estaba excluido por definición ⇒ `Patrón 299`. Censo cruzado de hoy
(**no es cota, no se puntúa**): **178** slugs con ausencia pura, **1.409** con familia afirmada,
**11 con las dos cosas y los 11 cruzando ficheros**. Resueltos leyendo el fichero: **1 da la razón a la
familia** (`JourniOne`, que **sí** tiene `MIT` hoy y cuya celda era **cierta el 2026-11-23**) y **4 la
dan a la ausencia, las 4 porque la familia venía de un README** (`Patrón 279`), incluido
`prakashsanker/flights-mcp-server`, con **3 celdas `MIT` y un README que no menciona licencia ni una
vez**. 🔑 **El modo de fallo dominante de esta KB no es declarar ausencia de más: es publicar `MIT`
desde un README.**

## Seis defectos, dos impresos por un control antes de tocar un dato

- **`142-D1`** — 🥇 **el que más enseña: el control POSITIVO SELLADO falló.** `repull-channel-manager`
  debía dar `5_UMBRAL_DE_USO` con el ancla de frase y dio `0_SIN_FORMA`. **No se arregló para
  re-puntuar.** 🔑 **Un control negativo que dispara se arregla antes de medir; un control POSITIVO que
  falla después de un cambio sellado es el resultado, y arreglarlo es mover el bar.** ⇒ `Patrón 298`.
- **`142-D2`** — **lo imprimió el censo ANTES de sellar:** la nominación de la 141 habla de *«cientos de
  celdas **SIN CONCESIÓN**»* y **esa grafía aparece 3 veces en toda la KB**; el vocabulario real es
  *«sin licencia»* (580) y compañía. 🔑 **Una nominación que nombra una cadena que el corpus no usa
  habría devuelto 3 y habría parecido que no hay población.** La población real es **238 slugs / 300
  celdas**, y sin el censo previo el bar se habría puesto sobre una población inventada.
- **`142-D3`** — 🔴 **defecto de SOBRE: `142-P6` predijo la caducidad de una tabla de HORAS.**
  `ramas_1742.tsv` la construyó la 139 y **las pasadas 136–141 están TODAS fechadas 2026-12-30**. Un
  **0** estaba prácticamente garantizado. 🔑 **La cota no midió caducidad: midió la edad de un fichero
  construido el mismo día, y se selló sin mirar la fecha del fichero.** Lo único que acredita —y para
  eso sí valía— es que los `404` de `142-P1` significan «no hay REUSE» y no «esa rama ya no existe».
- **`142-D4`** — **el instrumento heredado llama «familia» a una ausencia:** la regex `FAM` copiada
  literal de la 140 (y por la 141) casa **`SIN CONCESIÓN`** y **`NO USAR`** como familias de licencia;
  **2 de los 11 choques cruzados son artefactos suyos**. 🔴 **Y los 19 de `141-P1` se midieron con esa
  misma regex y nadie ha comprobado si contienen el mismo artefacto.** ⇒ nominación 2 de la 143.
- **`142-D5`** — **la KB sabía la respuesta en un fichero y publicaba lo contrario en otro:**
  `agents/top.md:9468` (pasada **138**) confirma el REUSE de `transmodel-api` y
  `repos/foundations.md:6707` seguía diciendo *«SIN CONCESIÓN (40 sondas)»* **cuatro pasadas después**.
  🔑 **No es un error de medición: es que nadie preguntó al otro fichero.** Corregido en su sitio.
- **`142-D6`** — el `REUSE.toml` de `transmodel-api` **anota `LICENSE.md` en su lista de rutas y ese
  fichero devuelve `404`.** **Un manifiesto REUSE tampoco es verdad verificada: es otra declaración que
  hay que comprobar contra lo que el servidor sirve.**

## Fichas de control de esta pasada

| instrumento | controles | resultado |
|---|---|---|
| entorno (antes de sellar) | 7 | `curl -sI` → `200` sobre un **404** **(4ª pasada consecutiva)**; `%{http_code}` → 404; positivo → 200; `ls-remote --symref` ok; `ls-remote` sin tubería → `rc=128`; `gh api repos/` → **403**; `search/repositories` ok **con `license.spdx_id` = `NOASSERTION` sobre el LGPL de `odoo/odoo`** |
| `censo142.py` (población previa) | 3 ficheros entregables | **3.134 filas con slug · 292 filas de ausencia · 300 celdas · 238 slugs · 31 multi-celda** — reproducido exacto en el barrido |
| `sonda142.sh` (`142-P1`) | **4 POS + 2 NEG** por la misma función `sonda()` | **6/6** · 2.362 sondas · 2 repos con `200` |
| `formas142.py` (`142-P2`, `142-P3`) | **28**: 16 sintéticos de la 141 **sin tocar** + MIT íntegro + **1 POS de cuerpo real** + **los 10 cuerpos reales** | **24/28** 🔴 — el POS de cuerpo real falla (`142-D1`) y 3 cuerpos reales caen en `0_SIN_FORMA` |
| `presencia142.sh` (`142-P4`, `142-P5`) | 2 POS + 2 NEG nuevos | **4/4** · 13 slugs, los 13 ya en fila |
| `rama142.sh` (`142-P6`) | 2 POS + 2 NEG, misma función `resuelve` | **4/4** · 236/236 IGUAL |
| `cruzado142.py` (**censo, no cota**) | regex `FAM` **copiada literal** de la 140 | 178 / 1.409 / **11**, los 11 cruzando ficheros · **2 artefactos detectados** (`142-D4`) |

## Lo que esta pasada NO hizo, y se dice

- **No añadió ni una fila de agente, ni fundacional, ni de plataforma vertical** — cuarta pasada
  seguida. Los dos canales de búsqueda del prompt llevan **tres pasadas saturados a la vez**.
  **`OTAIP` no trae slug en ningún resultado y no se escribe fila sin slug verificado.**
- **No reescribió las ~45 celdas de `MIT` de los cuatro repos que declaran sólo en README.** Se nombra
  la causa, se dan los cinco casos con fichero y línea, y la re-escritura va a nominación con bar:
  **reescribir 45 celdas a ojo, sin instrumento ni controles, es lo que `139-D3` prohíbe.**
- **No arregló `142-D1` para volver a puntuar `142-P2`**, ni re-corrió `142-P3` con otra ancla después
  de ver el 6. **No anunció ningún número sin puntuar** (la trampa de la 140).
- **No cumplió la nominación 1 de la 140** (canal de negación sobre toda la flota): esta sesión no
  puede leer las KBs de las otras once industrias (`gh api repos/{slug}` → 403). **Cuarta pasada que lo
  declara en vez de omitirlo. Queda ABIERTA.**
- **No convirtió las 4 correcciones en apéndices:** van **en su sitio**, en la línea de la celda
  (`Patrón 294`).
- **No tocó el sobre.**
