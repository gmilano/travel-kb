# Marcador — pasada 111 (`travel`)

**Puntuado DESPUÉS del commit de contenido `bcfe15f` y en commit propio, como las 110 anteriores.**
El sobre es `compose/predictions_pasada111.md`, sellado en `e9335fd` **antes de la primera búsqueda web, de la
primera llamada a la API de GitHub, del primer byte de `raw.githubusercontent.com` y del `git fetch --depth`**.
✅ **El sello NO se anotó** (verificable con `git diff e9335fd -- compose/predictions_pasada111.md` = vacío).

## Marcador

| id | Predicción (forma sellada) | Medido | Veredicto |
|---|---|---|---|
| `111-P1a` | FN de la lista LIMPIA sobre los 16 de afinado **< 0,20** | **0,5000** (8/16); base 0,8125 | 🔴 **REFUTADA** |
| `111-P1b` | FP de la CONTAMINADA sobre los 26 negativos de `TRIAS` **≥ 10** | **11** (y **11 más** sobre los 18 de `OJP`) | ✅ ACIERTO |
| `111-P1c` | FP de la LIMPIA sobre `SIRI-29` **≤ el de `pertenece_v2(11)`** | **0 ≤ 0** | ⚠️ **ACIERTO FLOJO** |
| `111-P1d` | 🥇 **validación (ob. 138):** FN en una aguja TERCERA **>** FN de afinado | **1,0000 > 0,5000**, en las DOS | ✅ **ACIERTO, y es el dato** |
| `111-P2a` | **≥ 4 de 14** agujas con **≥ 10** negativos DIFÍCILES | **11 de 14** | ✅ ACIERTO |
| `111-P2b` | **`visa`** entre ellas | **10 difíciles**, sí | ✅ ACIERTO |
| `111-P2c` | **≥ 2 de 14** agujas aportan ≥ 1 positivo NUEVO | **2** (`mrz`, `visa`) → **32 nuevos** | ✅ ACIERTO |
| `111-P3a` | con la capa `normas_planificacion`, `DOMINIO_sí` sobre los 16 **sube** | **9/16 → 16/16** | ✅ ACIERTO |
| `111-P3b` | sacar `trias`: FP **→ 0** con **coste 0** en los 16 | FP 11 → 0 **pero TP 9 → 5** | 🔴 **REFUTADA** |
| `111-P4a` | **> la mitad** de los denominadores de corpus sin SHA ni fecha | **373/395 = 94,4 %** | ✅ ACIERTO |
| `111-P4b` | puntero regional con **desfase 0** en las cinco fronteras | **0 · 0 · 0 · 0 · 0** (12.ª pasada) | ✅ ACIERTO |
| `111-P5a` | **≥ 1** de la 103/106 aparece con sello localizable | **las DOS**, en inglés (`seal:`) | ✅ ACIERTO |
| `111-P5b` | el patrón ensanchado halla **≥ 9** sellos | **31** (el estrecho, re-ejecutado: **1**) | ✅ ACIERTO |
| `111-P6a` | las 4 consultas **regionales**: 0 repositorios | **0** (12.ª consecutiva) | ✅ ACIERTO |
| `111-P6b` | las 4 **globales**: 0 repositorios NUEVOS | **0** de 7 candidatos vivos | ✅ ACIERTO |
| `111-P6c` | y **sí** hechos de mercado publicables en las CUATRO regiones | **4 de 4** | ✅ ACIERTO |
| `111-P7` | publicar **#51** desde el ARTEFACTO, no desde el campo | **#51**; campo `travel` = 23 | ✅ ACIERTO |

**14 ACIERTO (uno flojo) · 2 REFUTADAS · 1 acierto que es el hallazgo.**
🔑 **Y el 14-de-16 NO es la medida de la pasada.** Las dos refutaciones son `111-P1a` —**mi propio arreglo no
llegó a su barra**— y `111-P3b` —**el «coste cero» que la 110 publicó no se reproduce**—, y las dos valen más
que ocho de los aciertos. **De los aciertos, tres eran casi gratis** (`P4b`, 12.ª pasada con desfase 0;
`P6a`/`P6b`, 12.ª y 5.ª saturación) y **uno tenía margen cero** (`P1c`).

## ⚠️ El acierto que se declara flojo en vez de cobrarse entero — `111-P1c`

Se selló *«FP de la LIMPIA sobre `SIRI-29` ≤ el de `pertenece_v2(11)`»*. **La tasa base era 0**, así que el
único resultado que lo refutaba era FP > 0. **El falsador podía disparar** —añadir cuatro términos puede
añadir falsos positivos— **pero el margen era cero y el resultado era el más probable a priori.** Se cobra como
acierto y se etiqueta **flojo**, igual que la 110 hizo con su `110-P1c`. 🔴 **Una cota contra una tasa base de 0
no distingue un filtro bueno de uno que no cambió nada.**

## 🥇🥇🥇 `111-M1` — Lo que NO se selló y resultó ser el hallazgo de la pasada

**Nada en el sobre predecía esto, así que no se cobra en el marcador y se publica como medida.**

Al leer `CAPAS` para montar `111-P3` apareció que **13 de las 14 agujas que `111-P2` iba a sondear SON términos
del vocabulario de `capa_de()`**. La nominación 2 de la 110 pedía *«sondear las siglas de ≤ 5 caracteres que
quedan señaladas y sin medir»* — **y esas siglas son el vocabulario.** Así que el experimento no midió el
dominio: **midió el filtro**, y el resultado es el peor que esta KB se ha medido a sí misma:

| | admite de 420 | positivos reales | precisión |
|---|---|---|---|
| `capa_de()` (rama `OR` de la receta publicada) | **243 (57,9 %)** | 40 (9,5 %) | **≈ 20 %** |
| `pertenece_v2(11)` (la rama afinada once pasadas) | **1 (0,24 %)** | ídem | — |

🔑 **Las dos mitades fallan en direcciones opuestas y la publicada es su `OR`, así que hereda entero el
57,9 %.** Y la trampa que lo mantuvo invisible: **un filtro que admite el 58 % de cualquier cosa tiene FN bajo
por construcción** — el `FN 0,0370` que el compuesto saca en validación **no mide calidad, mide permisividad**.
Es la familia de `110-P1a`: *una cota que no podía fallar*.

📌 **Lo accionable, y sale gratis:** quitar los **8 términos con precisión < 10 %** (`ota`, `otp`, `gds`, `rms`,
`bsp`, `sca`, `dtc`, `crs`) baja las admisiones de **242 → 114** sobre las 420 (**128 falsas admisiones
menos**) **con coste 0 en recuperación** (38 → 38) y **sin mover `DOMINIO_sí` sobre los 16** (9 → 9).
⇒ `Patrón 177`, y es la nominación 1 de la 112.

## 🥇🥇 `111-M2` — La nominación 5 buscaba 2 pasadas no auditables y hay 28, y no son las dos que nombraba

La 110 preguntó si la 103 y la 106 *«se sellaron»*. **Sí, en inglés (`seal:`), como la 95.** El patrón
ensanchado de esta pasada halló **31 sellos** donde el estrecho de la 110, re-ejecutado aquí, halla **1** —
**y seguía fallando en la 96**, cuyo mensaje lleva el sustantivo en medio (`pasada 96: SELLO -- ...`).

🔑 **La pregunta correcta no es por el MENSAJE sino por el COMMIT que introdujo el fichero**, y ésa responde
**60 de 60**. Al hacerla aparece lo que la nominación no buscaba: **28 de los 60 sobres viajaron EN EL MISMO
COMMIT que los ocho ficheros de contenido que predicen** (pasadas 52–80, salvo la 77). **Un sello que no
precede no es un sello.** La disciplina del commit propio **empieza en la 77** y es continua desde la 81.
⇒ `Patrón 178`. **No se puede arreglar hacia atrás: corresponde que CONSTE.**

## Ocho defectos, los ocho míos, cuatro impresos por un control antes de que nada se publicara

- **`111-D1`** 🥇 **`| head -N` mata al productor con SIGPIPE y el artefacto nunca se escribe.** La sonda de las
  14 agujas corrió entera, imprimió 260 líneas **válidas** y no dejó fichero. 🔑 **El fallo se parecía a un
  éxito**: lo que yo leía era correcto. ✅ Redirigir a fichero y leer el fichero.
- **`111-D2`** 🥇🥇 **el más caro: el CUERPO de una licencia MENCIONA otras licencias.** El apéndice de la
  **GPL-2.0** dice *«use the GNU Lesser General Public License instead»* ⇒ la filé **LGPL**; la sección 13 de la
  **GPL-3.0** dice *«Use with the GNU Affero General Public License»* ⇒ la filé **AGPL-3.0**. **2 de 33 filas
  mal filadas y la API acertó en las dos.** 🔴 **GPL-2.0 → LGPL es dirección PERMISIVA.** ✅ La familia se
  resuelve en la **región de título**.
- **`111-D3`** 🔑 **el arreglo de `111-D2` falló a la primera y lo imprimió un FIXTURE antes de tocar dato
  alguno:** con región de título de **3 líneas**, la sección 13 de la GPL-3.0 **cae dentro del título** y la
  GPL-3.0 volvía a salir AGPL-3.0. ✅ Dos líneas. **Se habría publicado.**
- **`111-D4`** el detector de denominadores **admite no-denominadores** (`NFTC 203 tabla`, código coreano de
  incendios). ✅ Acotado con un subconjunto de alta precisión: **373/395 = 94,4 %**, **la misma tasa**, así que
  la conclusión aguanta — **pero se publica la acotada.**
- **`111-D5`** el sobre escribió *«VEINTIOCHO ids por debajo»* y son **VEINTISIETE** (50 − 23). **Aritmética
  del propio sello.** No afecta al id publicado.
- **`111-D6`** 🥇 **la PUERTA cerró el commit y acertó en dos de tres.** (a) Escribí la publicación canónica
  del ruido como `**Serie de ruido #51.**` —**punto dentro de la negrita**— y cayó en `intel/trends.md` en vez
  de `agents/trending.md`: **exactamente lo que la puerta de la 110 existía para impedir.** (b) 🔴 **Cité
  `bacen/pix-api` en la ficha de LATAM sin leer su concesión.** Leída después: **no concede nada en 44 rutas**
  — el Banco Central do Brasil publica la especificación del rail **sin licencia**. 🔑 **La puerta no sólo
  evitó un error: convirtió una frase floja en un dato, y además extendió `Patrón 173` del emisor de turismo
  al emisor del pago.**
- **`111-D7`** y la tercera acusación de la puerta era **un falso positivo mío**: el detector de filas de
  ejemplo suponía tablas por COLUMNAS y marcaba las **transpuestas** (`| Licencia | **ninguna** | **MIT** |`).
  **5 falsos positivos, los 5 preexistentes.** ✅ Regla: es fila de ejemplo **sólo si TODAS sus celdas** son
  nombre de campo. 📌 **Una puerta con falsos positivos enseña a ignorarla, que es como muere una puerta.**
- **`111-D8`** **`Patrón 174` sobre el propio mensaje de commit.** La primera versión del mensaje publicó
  **+724 líneas**, que era la medida de la puerta **tomada antes de los dos últimos arreglos**; la cifra real
  es **+742**. Re-medido con `git diff --numstat` sobre el commit ya hecho y **el mensaje corregido antes de
  empujar**. 🔑 **El denominador de corpus caduca también cuando vive en el mensaje de commit, y lo publiqué
  mal 24 horas después de escribir el patrón que lo dice.**

## Lo que se publicó, con su verificación

**32 filas nuevas** repartidas entre `repos/foundations.md` (estrato de documento y de visado) y
`agents/top.md` (4 agentes de trámite), **todas con la concesión LEÍDA DEL FICHERO** (22 nombres × 2 ramas =
**44 rutas por repo**), existencia y estrellas por `gh api search/repositories`:
**19 MIT · 2 Apache-2.0 · 1 GPL-2.0 · 1 GPL-3.0 · 1 AGPL-3.0 · 1 PolyForm Noncommercial · 1 aviso de copyright
que no concede · 7 sin concesión en 44 rutas.**
🔴 **Los 8 que no son base utilizable se publican FUERA de toda tabla usable, con el motivo escrito**, incluidos
los dos más estrellados de sus estratos: `AwesomeVisa/awesome-immigration` (1.508★, nada) y
`jeangnc/us-visa-bot` (295★, **no comercial**).
🔴 **Una fila CORREGIDA:** `Significant-Gravitas/AutoGPT` pasa de *«MIT (insignia)»* a **DOBLE POR DIRECTORIO**
(MIT fuera de `autogpt_platform`, **Polyform Shield** dentro) ⇒ `Patrón 175`.
📌 **El campo `license` de la API coincidió con el fichero en las 33 filas tras arreglar `111-D2`** — se dice
igual que se dicen los desacuerdos (`Patrón 166`).
📌 **+742 líneas y CERO borrados** en los ocho ficheros de contenido (`git diff --numstat`, re-verificado).

## Límites de fuente de esta pasada

**FUNCIONA:** `gh api search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`) ·
`raw.githubusercontent.com` (200) · `WebSearch` (las 8 consultas obligadas) · `git fetch --depth=400`.
🔴 **NO FUNCIONA:** `gh api repos/{slug}` (403) · `curl -sI` (403, **20.ª pasada** — úsese
`curl -s -o /dev/null -w '%{http_code}'`) · `curl https://github.com/<slug>` (403 universal) ·
**`*.europa.eu` (8.ª pasada)** · `camara.leg.br` y `senado.leg.br`.
🔴 **`repo:<slug-inexistente>` devuelve HTTP 422, no cero resultados** (`110-D7`): re-ejecutado como control,
y **`pydevcasts/travelai` cayó justo ahí** — se registró como **ERROR DE LA API, no como «no vive»**.
🔴 **El clon llega SHALLOW (`--depth 1`)**: sin `git fetch --depth=400` las 165 pasadas de historia que
`111-P5` necesita **parecen no existir**. **Presupuéstese el paso.**
**`gmilano/travel-kb` hubo que atarlo con `add_repo(access:push)` antes de poder empujar.**

## Nota de procedimiento sobre la identidad de los commits

Los commits de esta pasada usan **la identidad git del clon** (`Claude <noreply@anthropic.com>`) pasada en
línea con `-c`, en vez de una dirección personal: el guardia de privacidad del entorno rechaza una orden que
lleve correo personal incrustado. **Se declara, como hicieron la 109 y la 110.**
