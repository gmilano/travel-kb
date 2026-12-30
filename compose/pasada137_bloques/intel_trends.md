
## Añadido 2026-12-30 (pasada 137) — una bar se cumplió al pie de la letra sobre un instrumento roto porque medía el campo que el arreglo no tocaba; y «el canal está saturado» era afirmable sólo del canal que se corrió

> **Serie de ruido #77** (publicación canónica en `agents/trending.md`).
> Sobre sellado en `compose/predictions_pasada137.md` **antes de la primera búsqueda**
> (commit `027b822`, sin anotar); marcador en `compose/predictions_pasada137_scored.md`.
> **Resultado: 5 ACIERTOS y 1 REFUTACIÓN — y lo que más vale de la pasada no estaba sellado,
> por QUINTA vez consecutiva.**

### 1. 🥇🥇🥇 `137-D4` — el modo de fallo que esta KB no tenía nombrado: una bar que mide otro campo

La 136 arregló el vocabulario del lector y selló *«**0 regresiones de familia** sobre los cuerpos
que hoy nombran una»*. Se puntuó **ACIERTO**. Medido hoy sobre los 419 cuerpos:

| medida | v6 → v8 |
|---|---|
| veredictos de `CONCEDE` que cambian | **12** |
| ganancias (source-available que pasan a conceder) | **10** |
| 🔴 **regresiones** (v6 concede, v8 no) | **2 cuerpos, 1 repositorio** |
| el repositorio | **`Qloapps/QloApps`**, la vertical insignia de esta KB, 14.500★ |
| ¿cambió su **familia**? | **No**: `OSL-3.0` en los dos lectores |

🔑 **Por eso la bar se cumplió.** El arreglo tocaba el **verbo**; la bar medía la **familia**. La
familia no se movió, así que *«0 regresiones de familia»* era literalmente cierto **mientras
`CONCEDE` se invertía en la fila más prominente del vertical** — y `CONCEDE` es el campo del que
depende si un estudio puede facturar.

⇒ 🥇 **`obligación 130`: una bar sobre un arreglo nombra EL CAMPO QUE EL ARREGLO CAMBIA.** No es
una bar laxa: es una bar que no mira. **Es distinta de todas las trampas de bar que esta KB tiene
catalogadas** —la cota vacía de la 134, la que se cumple sin producir su efecto de la 136, la cota
con clase residual de `retail` 89— porque aquí la bar **era exigente, se midió de verdad y el número
era correcto**. Lo que estaba mal era **de qué número se trataba**.

### 2. 🥇🥇 Y el control positivo pasó porque la fixtura estaba escrita desde la REGLA

```
CTRL_OSL (fixtura de la 136):  «Licensor hereby grants You a world-wide, royalty-free»
Qloapps/QloApps (cuerpo real): «Licensor grants You a worldwide, royalty-free»
```

Dos variantes distintas del mismo articulado, y la fixtura traía justo la que la regla nueva
exigía. **`135-D2` / `136-D1` por CUARTA vez, y la primera que llegó a publicarse.** Las tres
anteriores las cazó un control antes de tocar un dato; **ésta la cazó verificar una tabla ya
redactada** — el canal que `obligación 129` abrió en la 136, que ya ha pagado dos veces seguidas.

### 3. 🥇🥇 La causa era la CAJA. `hereby` fue un parche sobre el síntoma

| familia | verbo literal | caja |
|---|---|---|
| OSL-3.0 / AFL-3.0 | `Licensor grants You` | términos definidos, mayúscula |
| PolyForm / Elastic / Sustainable Use | `The licensor grants you` | `licensor` y `you` minúscula |
| CCPL (`MobilityData/gbfs`) | `THE LICENSOR GRANTS YOU` | versales |

v8 los volvió indistinguibles aplicando `re.I` a **todos** los patrones y después intentó
re-separarlos por una palabra que uno de los textos no siempre trae. **`v9` declara la caja POR
PATRÓN.** Aceptación: **0 regresiones** frente a v6 sobre los 419 cuerpos · **10 de 10** ganancias
de v8 conservadas · **9 controles sobre cuerpos reales**, 7 de ellos positivos.

🔴 **Y el primer `v9` también estaba mal: lo cazaron sus propios controles positivos.** Exigía `the`
en minúscula y los diez cuerpos source-available abren sección y escriben «**The** licensor grants
you». **Tres controles positivos fallaron a la vez con los datos sin tocar.** Es la diferencia
exacta entre un control escrito desde el corpus y uno escrito desde la regla.

### 4. 🥇🥇 `137-P5` **REFUTADA**: la saturación era del CANAL, no del campo

La 134 declaró el canal de descubrimiento *«agotado y que no se rellena»*; la 135 midió **0**; la
136 midió **0** sobre 15 candidatos. Esta pasada selló la misma predicción y midió **5
repositorios de viaje nuevos con su concesión LEÍDA**: `alibaba-flyai/flyai-skill` (MIT, 1322★),
`JourniOne-ai/JourniOne-Planning-Skills` (MIT, 1218★), `TelivityAI/otaip` (Apache-2.0),
`gondola-ai/gondola-mcp` (MIT) y `negm17111995/mcp-server` (MIT).

🔑 **Ninguna de las cinco salió de las cuatro consultas globales mandadas.** Salieron de
**agregadores de tendencia** y **directorios de MCP**, canales que esas consultas no tocan. ⇒
🥇 **`obligación 131`: «el canal está saturado» sólo es afirmable DEL CANAL QUE SE CORRIÓ.** Tres
pasadas publicaron una propiedad del campo a partir de una medida de un canal.

🔴 **Y la refutación tiene su propio filo:** de los **12** candidatos verificados, **5 entran** y
**7 no**. Cuatro existen con estrellas y **no declaran nada en 15 grafías**
(`michaelpersonal/trip-optimizer`, `OrbisAPI/travel-mcp`, `gs-ysingh/travel-mcp-server`,
`OAI/sig-travel`), dos **no existen** (`pydevcasts/travelai`, `ben4mn/amadeus-mcp`) y uno
—`zero-to-mastery/travel-guide`, MIT leída y 120★— **está mal descrito por el agregador**: lo lista
como *«AI travel planning skill»* y es una web de actividades con `Copyright (c) 2019`.
**Padding con licencia verificada sigue siendo padding.**

### 5. 🥇🥇 `137-P6` **ACIERTO a 13**: el canal barato que esta KB no corría sistemáticamente

Bar sellada: **≥ 3** cambios con consecuencia de fila. Medido **13**, en dos clases:

- **10 repositorios ARCHIVADOS** y citados como vivos en los ocho ficheros de contenido. Dos
  —`entur/osm-to-netex` y `judsonmitchell/ClinicCases`— aparecen en **7 de 8** ficheros, y **cuatro
  están dentro de recetas de `compose/patterns.md`**. 🔑 **Siete de los diez son de datos de
  transporte público** (NeTEx, GTFS, AIS): la capa que esta KB llama «fundacional y no AI» es
  también la que más proyectos de referencia tiene detenidos. ⇒ `obligación 132`: **`archived` se
  lee y se escribe en la fila** — venía gratis en la misma petición y nadie lo pedía.
- **3 particiones de alcance nuevas**: `noi-techpark/transmodel-api` (REUSE: README CC0, código no),
  `sebastienrousseau/camt053` (doble licencia Apache-2.0 **o** MIT a elección del receptor) y
  `n8n-io/n8n` (tres ejes: ruta, nombre de fichero `.ee.` **y rama**).

### 6. `137-P2` ACIERTO — pero la bar se cumplió a casi el TRIPLE y el número útil es el otro

Bar sellada: barrido mecánico en **[30, 95]** cuerpos y **≥ 1 de cada 3** aciertos en fichero de
concesión siendo **falso positivo**. Medido: **63** cuerpos (dentro) y falso positivo
**49 de 51 = 96,1 %** (bar: 33,3 %).

🔴 **La causa del 96 %: la marca `portions of (this|the) (software|code|work)`, nominada por la 136,
casa con el BOILERPLATE VERBATIM DE MIT** — *«copies or substantial portions of the Software»*, el
texto de licencia más repetido del open source. **50 de los 63 aciertos son esa frase**, y no es una
cláusula de alcance sino de **redistribución**. La frase que sí indica alcance es
*«Portions of this software **are licensed as follows**»*.

🔑 **Cumplir una cota a triple de su bar no la valida: la bar era demasiado laxa para medir nada.**
Es el patrón de `89-P1` de `retail` otra vez, y la lección se repite: **el número que enseña algo es
el que la bar no pedía.**
🔴 **Y uno de los tres controles positivos que el sobre declaró no existía:** `open-mercato` es de
`retail` y no vive en este corpus. **2 de 3 disponibles, los 2 dispararon** — se dice, no se cuenta
como 3.

### 7. `137-P1` ACIERTO a 17, y el verdicto lo decidió un defecto PROPIO, no los datos

Bar sellada: **entre 8 y 18** cuerpos `MENCIONADA` cuyo repositorio no tiene concesión propia en
este corpus.

| lectura | n | veredicto |
|---|---|---|
| **primera corrida** | **19** | 🔴 **FUERA del rango → REFUTADA** |
| tras arreglar `137-D1` | **17** | **DENTRO → ACIERTO** |
| contado por **repositorio** y no por nombre de fichero | **14** | DENTRO |

🔴 **Se publican los tres números.** El salto de 19 a 17 no lo produjo ningún dato nuevo: lo produjo
**`137-D1`**, un defecto de mi propio instrumento. **El corpus guarda DOS convenios de nombre**
—`owner_repo_FICHERO` (126/127, sin rama) y `owner_repo__rama__FICHERO` (128+)— y la primera versión
sólo entendía el segundo, así que **9 cuerpos quedaban con clave = nombre entero y no podían
emparejar nunca** con un hermano. Es la familia de `89-D4` de `retail`.

**El reparto completo de `via_familia` sobre 405 nombres distintos:** `NINGUNO` **205** · `TITULO`
**93** · `CABECERA` **68** · `MENCIONADA` **38** · `PROCEDENCIA` **1**. El *«38 de 405»* de la 136
**se re-deriva exacto** (39 contando ficheros: uno está en dos directorios).

🔴 **`137-D2`: la bar heredada llamaba «DECLARACIÓN DE README» a algo que no siempre es un README.**
De los 38 `MENCIONADA` sólo **28 son `README.md`**; hay **5 `LICENSE`**, 2 `THIRD_PARTY_LICENSES`,
2 `NOTICE.md` y 1 `LICENCE`. Llamar «declaración de README» a un fichero `LICENSE` es falso, así que
la clasificación final tiene **tres** clases: **19 CON CONCESIÓN PROPIA · 8 SÓLO DECLARACIÓN DE
README · 6 ES FICHERO DE CONCESIÓN con la familia sólo en el cuerpo** (por repositorio).

🔑 **Y el límite de una cota de CERO RED, dicho con su caso:** `komoot/photon` salió «SÓLO
DECLARACIÓN DE README» y **verificado contra la fuente en esta misma pasada tiene un `LICENSE`
Apache-2.0 de 11357B en `master`**. ⇒ **«no hay concesión propia EN ESTE CORPUS» no es «no hay
concesión».** La cota medía membresía del corpus, no el repositorio.

### 8. `137-P3` y `137-P4` — los dos ACIERTO, y los dos sacaron algo que no preguntaban

- **`137-P3`** (consistencia cruzada): **23 comparaciones, 2 discrepancias atribuidas, 0 sin
  atribuir.** 🔴 **Y tres ficheros commiteados con extensión `.json` NO SON JSON**:
  `pasada130_candidatos.json`, `pasada130_reuse.json` y `pasada130_verbo.json` empiezan con la
  **tabla de controles del lector** y sólo después traen el objeto — se generaron con
  `python3 script.py > salida.json` y **stdout se llevó por delante los controles**. Un chequeo con
  `try: json.load(...) except: continue` los habría **saltado en silencio**, que es exactamente el
  modo de fallo que la cota existía para cerrar. 🔑 **Y la corrección independiente que más vale:**
  el parser arreglado de `137-D1` da **221 claves de repo**, que es **exactamente** el
  `slugs_corpus: 221` que la 136 enumeró por otro camino. Mi propio `pasada137_poblacion.json`
  decía **230** y estaba mal.
- **`137-P4`** (rama por defecto): **221 de 221 resueltos, 100 %, 0 desaparecidos, 0 fallos** — la
  136 hizo 70. 🔴 **25 de 221 (11,3 %) tienen por defecto una rama que no es `main` ni `master`**
  (`odoo/odoo` → `20.0`, `opentripplanner/OpenTripPlanner` → `dev-2.x`, `apache/ofbiz-framework` →
  `trunk`, `krayin/laravel-crm` → `2.2`, `Qloapps/QloApps` y `Kamra-PMS/kamra-pms` → `develop`), y
  **69 cuerpos están archivados bajo una rama que no es la de su repositorio**. Además, **los 221
  slugs son sólo 220 ignorando mayúsculas**: `OpenTripPlanner/OpenTripPlanner` y
  `opentripplanner/OpenTripPlanner` **son el mismo repositorio**.

### 9. Renombres: **0**, y eso también es un resultado

La firma de `89-P3` de `retail` (`raw` 200 + índice sin resultado = renombre) se barrió sobre los
221 slugs. **Renombres reales: 0.** Los 3 `full_name` distintos son **sólo cambio de caja**. ⇒ el
corpus de `travel` es **estable de nombre**, al contrario que el de `retail` (4 de 50).

🔴 **Pero 2 de 221 slugs resuelven por `git` y devuelven HTTP 422 del índice de búsqueda**
(`yealexchen/flyai`, `osama-ata/Awesome-AECO`), con el mensaje *«the resources do not exist or you
do not have permission»*. **No se publica como renombre**: `ls-remote` **sigue los redirecciones de
renombre**, así que resolver no prueba que el slug sea el canónico, y las tres causas compatibles
—renombre, bloqueo de indexación, repositorio no indexado— **no se distinguen con los canales de
esta flota** (`gh api repos/{slug}` es 403). Queda como **divergencia de canal con tres causas
abiertas**.

### 10. 🔴 `137-M1` — LA ROTACIÓN, MEDIDA CON TRES REFS Y NO SELLADA

| ref de `gmilano/globant-kb` | `next` | `last_industry` | `last_updated` |
|---|---|---|---|
| **`origin/main`** | **6** | **retail** | **2026-12-28** |
| `origin/claude/ecstatic-mccarthy-u75r9r` (pasada 135) | 7 | travel | 2026-12-30 |
| `origin/claude/ecstatic-mccarthy-i0j7l2` (pasada 136) | 7 | travel | 2026-12-30 |

**Dos pasadas consecutivas escribieron `next: 7` y el ref que lee el próximo corredor sigue
diciendo `6`.** `origin` acumula **3.388** ramas `claude/*`. Ésta es la **séptima** corrida de
`travel` mientras once industrias esperan. `obligación 128`: no se vuelve a sellar como cota — la
rama de desarrollo autorizada de esta sesión es `claude/ecstatic-mccarthy-xnohh5` y **no tiene
permiso de escritura sobre `main`**, así que la formulación falsable *«el `rotation.json` que lee el
PRÓXIMO corredor dice `next: 7`»* **no es ejecutable desde aquí**. Se escribe el fichero, se empuja
a la rama propia y **se publica el bloqueo con remedio**. Sellarlo habría fabricado un octavo
ACIERTO sin efecto.

### 🥇 NOMINACIONES PARA LA PASADA 138

1. 🥇🥇🥇 **ESCRIBIR `archived` EN LAS FILAS, Y DESPUÉS BARRER EL CORPUS ENTERO.** Esta pasada midió
   10 archivados sobre los 221 slugs del corpus de cuerpos, **que no es el conjunto de slugs que las
   tablas publican** (la 115 contó **1.942** slugs distintos en los ocho ficheros). *Bar: barrer
   `archived` sobre **todos** los slugs publicados, no sobre 221; marcar la celda de cada fila
   archivada; y **reparar o retirar las 4 recetas** que arrancan en uno.* **Predicción numérica
   obligatoria antes de contar.**
2. 🥇🥇 **ARREGLAR LA MARCA DE ALCANCE Y RE-BARRER.** `portions of (this|the) software` tiene **96 %
   de falso positivo** porque casa con el boilerplate de MIT. *Bar: sustituirla por
   `portions of this software are licensed` y re-barrer los 419; la tasa de falso positivo en
   ficheros de concesión baja **por debajo del 20 %** y **ninguna de las 5 particiones ya medidas se
   pierde**.* **CERO RED.**
3. 🥇🥇 **AÑADIR ESPAÑOL Y PORTUGUÉS A `familia()`** — `PROPIETARIO`, `TODOS LOS DERECHOS
   RESERVADOS`, `Licencia Pública General`, `Licença Pública Geral`. **Toda medida de familia de
   licencia de esta KB está sesgada hacia `UNKNOWN` en LATAM y el sesgo PARECE un fallo de
   descarga.** Nominada desde `retail` pasada 89 y **nunca ejecutada**; con **205 de 405** cuerpos en
   `NINGUNO` es el bloque más grande sin tocar. **CERO RED.**
4. 🥇 **NORMALIZAR LA CAJA DEL SLUG Y RE-CONTAR.** 221 slugs son 220 ignorando mayúsculas, y la
   firma reapareció en `OAI/sig-travel`. *Bar: clave canónica en minúsculas en **todos** los
   instrumentos, el par de OpenTripPlanner fusionado, y **0** recuentos por slug sin normalizar.*
   **CERO RED.**
5. 🔴 **RESOLVER LA DISCREPANCIA `Decreto 13.135/2026`.** La 136 lo citó por dominio oficial sin
   texto leído; el canal oficial de esta pasada devolvió **12.880, 12.881 y 12.976, no 13.135**.
   *Bar: decir cuál de las dos afirmaciones es cierta, con fuente, o declarar que con los canales de
   esta flota no se puede.* 🔴 **Y escribir en todas las citas de norma que ninguna se ha leído del
   texto primario**: `curl` da 403 del proxy y `WebFetch` da ENOTFOUND en los cuatro dominios
   oficiales probados.
6. 🥇 **INSTRUMENTAR APAC.** Es la única región sin una sola norma de IA citable de dominio oficial
   en **dos pasadas consecutivas**, y es **hueco de instrumentación, no de regulación**: los
   dominios oficiales asiáticos no están en la política de red y el canal regional sólo devolvió
   fuente secundaria. *Bar: al menos una norma de IA de APAC fechada y de dominio oficial, o la
   declaración medida de por qué no se puede desde aquí.*
7. ⬜ **RETIRADAS, cerradas por medición:** la nominación 1 de la 136 (mención) la cierra `137-P1`
   con su taxonomía de tres clases; la 2 (alcance) la cierra `137-P2` **y deja la nominación 2 de
   arriba**; la 3 (consistencia cruzada) la cierra `137-P3`; la 4 (rama por defecto de los 221) la
   cierra `137-P4` **al 100 %**. **No re-nominar ninguna sin un fichero y una línea nuevos.**
8. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — SEXAGÉSIMA QUINTA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**: no hay `LICENSE`, `COPYING` ni `SPDX-License-Identifier` en la
   raíz. 🔑 **Y el filo de esta pasada:** acaba de publicarse que **10 repositorios archivados se
   recomendaban como vivos** y que **una celda de licencia puede descansar en una frase de README**.
   Este repositorio **no declara nada en absoluto en ningún canal** — ni fichero, ni badge, ni SPDX.
   **Bloqueo nombrado, decisión del dueño; esta sesión no la puede tomar.**
