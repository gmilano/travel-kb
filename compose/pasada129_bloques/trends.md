
## Añadido 2026-12-30 (pasada 129) — la adopción dejó de ser la pregunta: en las cuatro regiones el cuello de botella ya es la EJECUCIÓN, y cada una tiene el suyo

### 14. El año en que la cifra de adopción dejó de significar algo

**52 % planifica y 2 % reserva** abría la tendencia 1 de esta KB. Un año después las cifras subieron
en todas partes —**33 %** de uso de IA generativa en EE. UU., **> 50 %** en EMEA, **64 %** en APAC,
**89 % de familiaridad** en LATAM— **y la brecha de reserva no se movió: sigue por debajo del 1-2 %
del volumen incluso en los mayores jugadores.**

🔑 **Luego la adopción ya no es el indicador: es el denominador.** Phocuswright lo formula como *«2026
es el año en que la IA agéntica pasa de herramienta útil a motor de diferenciación competitiva»* y a
la vez como *«la mayor parte del sector no está preparada»* — **las dos frases a la vez son la
tendencia.** Y la prensa sectorial registra el reverso: **jugadores que lanzan iniciativas agénticas
y luego las recortan.**

### 15. La confianza se rompió por donde se podía medir, y ya hay número

**55 % de los viajeros de ocio estadounidenses recibió al menos una mala recomendación de la IA y
27 % recibió precios, horarios o datos incorrectos** (Greetwell, 1.000 encuestados). 🔑 **Es la
primera vez que esta KB puede poner un número al fallo, y no al uso.** El dato cambia la forma del
entregable: **no hace falta otro planificador, hace falta trazabilidad de la recomendación** —qué
fuente sostiene cada propuesta y cuándo se leyó.

**Y encaja con lo que esta KB mide desde hace cuatro pasadas en su propio terreno:** una celda
`CC-BY` sobre los bytes de un CC0, un roundup que dice *«Apache 2.0»* sobre un fichero EPL-2.0, un
README que declara MIT sin fichero. 🔑 **El problema de verificación de la industria y el problema de
verificación de esta KB son el mismo problema, y la respuesta es la misma: leer el fichero.**

### 16. Quien abre el código en viaje ya no es el retador, sino el incumbente

**Medido esta pasada leyendo el fichero de concesión:** **`agoda-com/api-agent` (MIT, 1.079 B, 304★)**
y **`alibaba-flyai/flyai-skill` (MIT, 1.070 B, 1.322★, Alibaba/Fliggy)**. **Dos OTA grandes publicando
—una su forma de exponer API a un agente, otra su *skill* de reserva— en MIT.**

🔑 **El giro: hasta ahora el open source de viaje era infraestructura (ruteo, GTFS, geocoding) hecha
por proyectos y comunidades, y la capa de distribución era cerrada. Ahora el incumbente abre
precisamente la capa de distribución.** No es altruismo: **quien define cómo un agente consume su
API define el estándar por el que ese agente le enviará reservas.** **Para un estudio es la mejor
noticia del año: el punto de integración está documentado y es permisivo.**

### 17. La declaración de licencia se mudó al manifiesto, y las herramientas no la siguen

`public-transport/transitous` concede **CC0-1.0 sus datos y AGPL-3.0 su código**, declarado en
**`REUSE.toml` + `LICENSES/` + cabecera SPDX por fichero**. **El campo `license` de la API de GitHub
devuelve `null` para ese repositorio** y dos pasadas de esta KB lo publicaron como *«sin fichero
localizable»*.

🔑 **REUSE no es una rareza: es el estándar de la FSFE y es por donde va el dato público europeo,
porque es el único modo de declarar licencias distintas para datos y para código EN EL MISMO
REPOSITORIO** — que es exactamente la forma que tiene un proyecto de movilidad abierta.
🔴 **Toda herramienta que resuelva «la licencia» de un repositorio en un solo campo va a devolver
`null` o una sola de las dos, y las dos cosas son errores distintos.** ⇒ `Patrón 252`.

### 18. Seis huecos regulatorios regionales, escritos para que no parezcan cobertura

Las consultas regionales de esta pasada **no encontraron** marco de IA aplicado a viaje para
**Singapur, Japón ni Australia** (APAC) ni para **Brasil, México ni Chile** más allá del candado
constitucional mexicano (LATAM). **No se infiere que no exista.** 🔑 **Un hueco informado es
información; el silencio es indistinguible de la cobertura** — y es la tercera pasada consecutiva en
que LATAM sale sin norma propia localizada, lo que ya es un patrón y no un fallo de búsqueda puntual.

### 🔧 Siete defectos, y CINCO son de mi propio instrumental de esta pasada

**`129-D1`** 🔑 **El defecto de la NOMINACIÓN, y se vio antes de empezar.** La nominación 1 de la 128
decía *«se midió que 21 filas publicadas estaban mal leídas»* y ordenaba *«corregir las 21 celdas»*.
**El sujeto estaba cambiado:** lo que la 128 midió fueron **21 veredictos del LECTOR** (`v3` no
concedía, `v4` sí), un diferencial **del instrumento**. **Las celdas publicadas ya decían `CC0-1.0`
en 85 de 109 casos.** Censado en `129-M1` **antes del sello**, y por eso **no se gastó una cota en un
bar que habría puntuado una premisa falsa**.
**`129-D2`** **el censo contó una fila porque el slug aparecía en la PROSA de una celda**:
`repos/trending.md:1500` es de `unseen1980/awesome-travel` y se imputó a `ddoeppner/awesome-one-record`
por un *«mismo caso que…»*. **25 de las 109 filas censadas son de esta clase.** **Un `grep` de
subcadena no identifica al sujeto de una fila; el enlace sí.**
**`129-D2b`** **8 filas cubren DOS slugs** (`transitous` + `transitous-licenses`, los dos
`ehdsimaging`): **el veredicto por slug es indecidible** y v1 lo decidía igualmente.
**`129-D3`** 🔑 **la primera celda con un token de licencia NO es la celda de licencia.** En una
**tabla de auditoría** (`repo | celda ANTERIOR | concesión LEÍDA | fichero`) es el valor **viejo**,
citado a propósito. **v1 convirtió una corrección ya hecha en una contradicción viva.**
⇒ `Patrón 254`. **Familia directa de `retail/89-D7`.**
**`129-D4`** **el discriminante de concesión desplazada, aplicado a un README, cuenta 8 donde hay 0.**
De 9 positivos, **6 son `README.md` y 2 son `NOTICE`**. ⇒ `Patrón 253`.
**`129-D5`** **mío, y lo cacé mirando:** `grep -oiE 'hereby grants'` sobre el EPL-2.0 devolvió
**vacío** y estuve a punto de escribir que el texto no otorga. **El fichero dice `hereby   grants`,
con los espacios que deja el plegado de línea.** **Un `grep` exacto en blancos no es un test de
verbo.**
**`129-D6`** 🔴 **el lector de producción declara NO CONCEDE sobre el EPL-2.0 canónico**, cuya sección
**`2. GRANT OF RIGHTS`** dice *«each Contributor hereby grants Recipient a non-exclusive, worldwide,
royalty-free … license»*. **Es `128-P1b` en otra familia:** la 128 añadió el verbo del CC0 y dio el
lector por arreglado. **Queda MEDIDO Y SIN ARREGLAR, y se nomina.**
**`129-D7`** **`curl` devuelve `000` donde el proxy devuelve 403.** El código del cliente no es el
código de la transacción: **el motivo real (`connect_rejected`, host nombrado) sólo aparece en el
informe del proxy.** 🔑 **Publicar el `000` habría repetido el token prohibido de esta KB —*«no se
pudo»* sin código— con apariencia de medición.**

🔑 **`D2`, `D2b`, `D3`, `D4` y `D5` son la misma ley que `Patrón 244` dejó escrita en la 126: la
unidad —de fila, de columna, de clase de fichero, de blanco— decide el número. Quinta pasada
seguida.** **Y esta vez la ley se aplicó a mi propio instrumento ANTES de publicar su resultado, que
es la única diferencia que importa.**

### 🥇 NOMINACIONES PARA LA PASADA 130

1. 🥇🥇🥇 **ARREGLAR EL LECTOR PARA EPL-2.0 — `129-D6`, con el fichero y la sección en la mano.**
   `hcengineering/platform` (**28.413★**) devuelve `CONCEDE: false` sobre un texto cuya sección
   `2. GRANT OF RIGHTS` otorga explícitamente. *Pregunta acotada: ¿cuántas familias MÁS del listado
   `TITULO` de `v4` carecen de verbo, medido contra los textos canónicos de `spdx/license-list-data`?*
   🔴 **Séllese el bar DESPUÉS de contar cuántas familias tiene el listado, no antes** — y **cuéntese
   por familia, no por fichero del corpus**: el corpus no contiene lo que no contiene (`128-M1`).
   **Red mínima: sólo SPDX.**
2. 🥇🥇🥇 **BARRER LA KB ENTERA CON EL CANAL REUSE.** `129-P3` encontró la concesión de una base
   **recomendada** en `REUSE.toml`. *Pregunta: de los repositorios publicados por esta KB con celda
   «sin fichero» o `UNKNOWN`, ¿cuántos tienen `REUSE.toml` o `LICENSES/`?* **Es el mismo barrido para
   toda la KB y el canal ya está escrito en `pasada129_candidatos.py`.** 🔑 **La 128 encontró 21
   lecturas malas mirando UNA familia; ésta encontró una base entera mirando UN canal.**
3. 🥇🥇 **NORMALIZAR LAS CELDAS DE `7.047 B` A `7.048 B`** — `129-P2` dejó la convención resuelta y
   **19 celdas miden el cuerpo recortado**. *Bar: cuántas de las 19 se corrigen, y cuántas resultan
   ser de un cuerpo que de verdad no lleva salto final.* **Cero red** (los 16 cuerpos están
   cacheados). 🔴 **No es un error de licencia, es un error de unidad — y por eso es barato.**
4. 🥇 **`AGPL-3.0-only` vs `AGPL-3.0-or-later` EN `transitous`.** El directorio `LICENSES/` publica
   uno y las cabeceras SPDX de los fuentes dicen el otro. *Pregunta: ¿cuántos de los fuentes dicen
   `-or-later`, y qué dice el proyecto cuando se le pregunta?* **Afecta a qué versión de la AGPL
   hereda quien enlace ese código, y esta KB lo RECOMIENDA.**
5. ⬜ **LOS SEIS HUECOS REGULATORIOS** (Singapur, Japón, Australia · Brasil, México, Chile).
   **Tercera pasada consecutiva sin norma propia localizada para LATAM.** *Bar: o se cierra uno con un
   hecho citable y fechado, o se declara que la consulta calibrada país por país tampoco la encuentra.*
6. ✅ **CERRADO, NO RE-NOMINAR:** **nominación 1 de la 129** (corregir 21 celdas: **cerrada por
   REFUTACIÓN de la premisa — `129-D1`; eran 21 lecturas, no 21 celdas, y la única contradicción real
   de 109 filas queda corregida en sitio**) · **nominación 2** (concesión desplazada: **cerrada —
   0 casos nuevos de 59 ficheros de concesión; es un singleton, `Patrón 253`**) · **nominación 3**
   (`transitous` a 15 grafías: **hecha — concede por REUSE, `Patrón 252`, `Receta P129-1`**) ·
   **nominación 4** (`128-D6`, 7.047 vs 7.048: **RESUELTA — un cuerpo, dos convenciones, canónica
   7.048, `Patrón 255`**) · **nominación 5** (primario del `2026/1744`: **cerrada por tercera vía con
   cinco códigos; el bloqueo es la lista de permitidos de esta sesión y DOS de los cinco dominios no
   son de la UE**). **Ninguna se re-nomina sin un fichero y un número de línea.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **trigésima quinta
   pasada sin medir.** Declarado, no prometido. 🔑 **Y esta pasada le da una pista que no tenía:
   `transitous` demuestra que el campo `license` devuelve `null` en REUSE — parte de esos 236 pueden
   ser el mismo canal, no una ceguera genérica.**
8. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — QUINCUAGÉSIMA SÉPTIMA pasada.** Decenas de miles
   de filas bajo **ninguna concesión**. 🔑 **Y el filo que esta pasada le añade: acaba de publicar
   que `transitous` concede sus DATOS en CC0 por un manifiesto de tres líneas. Este repositorio
   republica datos derivados de CC0, de ODbL y ahora de un repositorio REUSE, y no declara nada — y
   ya sabe exactamente cuál es el fichero de tres líneas que lo resolvería.** **Bloqueo nombrado,
   decisión del dueño.**
