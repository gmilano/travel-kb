# Marcador — pasada 137 (`travel`)

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada137.md`) no se anotó:
`git diff 027b822 -- compose/predictions_pasada137.md` = **vacío**.

## Las seis cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `137-P1` | `MENCIONADA` nombrados todos y clasificados · **entre 8 y 18** sin concesión propia · se re-deriva el «38 de 405» | **17** sin concesión propia (**19** antes de arreglar `137-D1`, **14** contando por repositorio) · 38 **re-derivado exacto** · 38 de 38 nombrados · 3 clases en vez de 2 (`137-D2`) | **ACIERTO** |
| `137-P2` | barrido mecánico en **[30, 95]** · tasa de falso positivo en ficheros de concesión **≥ 1/3** · **0** aciertos de concesión sin leer | **63** cuerpos (dentro) · falso positivo **49 de 51 = 96,1 %** · **0** sin leer · **5 repos** con licencia por partes, **3 nuevos** | **ACIERTO** (a casi el triple de su bar) |
| `137-P3` | cada discrepancia atribuida con fichero y causa · **0** sin explicar · fallo ruidoso ante cualquier JSON ilegible | **23** comparaciones · **2** discrepancias atribuidas · **0** sin atribuir · **3** `.json` que no son JSON, reparados al leer y contados aparte | **ACIERTO** |
| `137-P4` | slugs enumerados **verificando** el convenio · **≥ 95 %** de los resolubles · mal archivados **nombrados uno a uno** | **221 de 221 = 100 %** · **0** desaparecidos · **0** fallos de transporte · **69** cuerpos mal archivados, nombrados | **ACIERTO** |
| `137-P5` | predicción de **SATURACIÓN**: **0** repositorios de viaje nuevos con concesión **LEÍDA** | **5** — `alibaba-flyai/flyai-skill`, `JourniOne-ai/JourniOne-Planning-Skills`, `TelivityAI/otaip`, `gondola-ai/gondola-mcp`, `negm17111995/mcp-server` | 🔴 **REFUTADA** |
| `137-P6` | **≥ 3** cambios con consecuencia de fila, cada uno con su medida | **13** — **10 repositorios archivados** citados como vivos + **3 particiones de alcance** nuevas | **ACIERTO** |

**5 ACIERTOS y 1 REFUTACIÓN.**

## 🔴 Y por quinta pasada consecutiva, lo que más vale NO estaba sellado

**Ninguna cota preguntaba por `137-D4`**, que es con diferencia el hallazgo de la pasada: el arreglo
que la 136 puntuó ACIERTO con *«0 regresiones»* dejó **`Qloapps/QloApps`** —la plataforma vertical
insignia de esta KB, 14.500★— declarada **sin conceder** por el lector de producción.

🔑 **Por qué la bar de la 136 no pudo verlo, que es la lección y no el bug.** `136-P1` selló
*«0 regresiones **de familia** sobre los cuerpos que hoy nombran una»*. El arreglo no tocaba la
familia: tocaba el **verbo**. La familia siguió siendo `OSL-3.0` en los dos lectores ⇒ la bar era
**literalmente cierta** mientras `CONCEDE` —el campo del que depende si un estudio puede facturar—
se invertía.

⇒ `obligación 130`: **una bar sobre un arreglo nombra EL CAMPO QUE EL ARREGLO CAMBIA.**
🔴 **Es un modo de fallo NUEVO en el catálogo de esta KB.** No es la cota vacía de la 134, ni la que
se cumple sin producir su efecto de la 136, ni la cota con clase residual de `retail` 89: aquí la
bar **era exigente, se midió de verdad y el número era correcto**. Lo que estaba mal era **de qué
número se trataba**.

**Y el segundo hallazgo tampoco estaba sellado:** los **10 repositorios archivados**. `137-P6` sí
preguntaba por «archivado», pero como una de cinco clases posibles y sin predecir nada de ella; que
**7 de los 10 sean de datos de transporte público** y que **4 estén dentro de recetas** no lo
preguntaba ninguna cota.

## Lo que esta pasada decidió NO sellar

**La rotación** (`137-M1`), medida con **tres refs** antes de sellar:

| ref de `gmilano/globant-kb` | `next` | `last_industry` | `last_updated` |
|---|---|---|---|
| **`origin/main`** | **6** | **retail** | **2026-12-28** |
| `origin/claude/ecstatic-mccarthy-u75r9r` (135) | 7 | travel | 2026-12-30 |
| `origin/claude/ecstatic-mccarthy-i0j7l2` (136) | 7 | travel | 2026-12-30 |

`obligación 128`: la formulación falsable —*«el `rotation.json` que lee el PRÓXIMO corredor dice
`next: 7`»*— **no es ejecutable desde aquí**: la rama autorizada de esta sesión es
`claude/ecstatic-mccarthy-xnohh5` y **no tiene permiso sobre `main`**. Séptima corrida de `travel`
mientras once industrias esperan; **3.388** ramas `claude/*` en `origin`. **Se publica el bloqueo
con remedio en vez de fabricar un octavo ACIERTO sin efecto.**

## Los cuatro defectos de esta pasada

| id | qué | cómo se cazó |
|----|-----|--------------|
| **`137-D1`** | el corpus guarda **DOS convenios de nombre** (`owner_repo_FICHERO` sin rama, 9 cuerpos; `owner_repo__rama__FICHERO`, 410) y la primera versión del instrumento sólo entendía el segundo ⇒ **9 cuerpos con clave = nombre entero, incapaces de emparejar**. Familia de `89-D4` de `retail` | 🔴 **el veredicto de `137-P1` cambió de REFUTADA (19) a ACIERTO (17) al arreglarlo.** Lo decidió un defecto propio, no los datos, y por eso se publican los dos números |
| **`137-D2`** | la bar heredada de la nominación 1 decía *«marcar la celda como `DECLARACIÓN DE README`»*. **De los 38 `MENCIONADA` sólo 28 son `README.md`**: hay 5 `LICENSE`, 2 `THIRD_PARTY_LICENSES`, 2 `NOTICE.md`, 1 `LICENCE`. Llamar «declaración de README» a un `LICENSE` es **falso** | imprimir el tipo de fichero de cada uno antes de aceptar la etiqueta de la bar |
| **`137-D3`** | **tres ficheros commiteados con extensión `.json` NO son JSON**: `pasada130_candidatos/reuse/verbo.json` empiezan con la **tabla de controles del lector** (`python3 script.py > salida.json` se llevó stdout por delante) | el chequeo cruzado de `137-P3`, escrito para **fallar ruidosamente**. 🔑 Un `try/except: continue` los habría **saltado en silencio** — el modo de fallo exacto que la cota existía para cerrar |
| **`137-D4`** | 🥇🥇🥇 el verbo de OSL/AFL estrechado a exigir `hereby` ⇒ **`CONCEDE=False` para `Qloapps/QloApps`**. 2 cuerpos, 1 repositorio, sobre 12 veredictos que cambian entre v6 y v8 | **verificar una tabla ya redactada** contra la fuente (`obligación 129`, segunda vez consecutiva que paga) |

**Y un quinto defecto que fue mío y lo cazó un control, no los datos:** el primer `v9` exigía `the`
en minúscula y **los diez cuerpos source-available escriben «The licensor grants you»** con `The`
mayúscula por inicio de frase. **Tres controles positivos fallaron a la vez, con el corpus sin
tocar.** Los discriminantes son `licensor` y `you`, no `the`.

## Correcciones a lo publicado por pasadas anteriores

1. **Las ganancias de v8 son 10, no 9.** La 136 publicó nueve cuerpos source-available rescatados;
   el décimo es `cgarza880615/erp-agencia-viajes` (`PolyForm-Noncommercial-1.0.0`). Reparto real:
   **6 PolyForm-Noncommercial · 3 Elastic-2.0 · 1 Sustainable-Use**.
2. **El límite de fuente de la 136 era de la CLASE, no de un dominio.** La 136 escribió que
   *«`www.planalto.gov.br` no resuelve»*. Medido hoy: `www.planalto.gov.br`, `www.gov.br`,
   `digital-strategy.ec.europa.eu` y `www.gob.pe` dan **403 del proxy** con `curl`, y
   **ENOTFOUND** con `WebFetch`. ⇒ **Ninguna cita de norma de esta KB se ha leído del texto
   primario**, ni las 14 de la 136 ni las 9 de ésta.
3. **`valhalla/valhalla`: el puntero de `LICENSE.md` son 44 bytes, no 45.**
4. **Mi propio `pasada137_poblacion.json` decía 230 slugs y estaba mal**: con el parser corregido de
   `137-D1` son **221**, que es **exactamente** el `slugs_corpus: 221` que la 136 enumeró por otro
   camino. Dos instrumentos independientes coinciden; el tercero, que era mío y previo al arreglo,
   no. **Se publica la corrección, no se reescribe el sobre.**
5. **`komoot/photon` sí tiene `LICENSE` Apache-2.0** (11357B, `master`). `137-P1` lo clasificó «SÓLO
   DECLARACIÓN DE README» porque el **corpus** no guarda su concesión. ⇒ **«no hay concesión propia
   EN ESTE CORPUS» no es «no hay concesión»**, y así queda escrito en el veredicto.
6. **La firma de renombre de `retail` (`89-P3`) no aparece en este corpus: 0 renombres reales** de
   221 slugs. Los 3 `full_name` distintos son **sólo cambio de caja**.

## Límites de fuente, re-medidos

- `curl -sI` → **403** (decimonovena pasada). Se mide con `curl -s -o /dev/null -w '%{http_code}'`.
- `gh api repos/{slug}` → **403**. `curl https://github.com/{slug}` → **403**.
- 🔴 **Los cuatro dominios oficiales probados son inalcanzables** por `curl` (403 del proxy) y por
  `WebFetch` (ENOTFOUND). El canal de dominio oficial **sólo funciona vía `WebSearch` con
  `allowed_domains`**, que devuelve el resumen del índice, no el texto.
- 🔴 **`gh api search/repositories` devuelve HTTP 422 para 2 de 221 slugs** (`yealexchen/flyai`,
  `osama-ata/Awesome-AECO`) que `ls-remote` **sí** resuelve. Tres causas compatibles y ninguna
  distinguible con los canales de esta flota.
- **Funcionan**: `gh api search/repositories` (219 de 221), `raw.githubusercontent.com`,
  `git ls-remote --symref` (**221 de 221, 0 fallos**), `WebSearch` (8 mandadas + 2 oficiales).
- **`gmilano/travel-kb` necesitó `add_repo(access: push)`** antes del primer `clone`, otra vez.
- `search/repositories` son **30 peticiones/minuto**: el barrido de 221 slugs tarda ~8 minutos.

## Rendimiento de los dos canales de regulación

| canal | consultas | afirmaciones regulatorias fechadas y de dominio oficial |
|---|---|---|
| las 4 consultas regionales mandadas | 4 | **1**, y **de fuente secundaria** |
| dominio oficial (`europa.eu`, `gob.pe`) | 2 | **9** |

El patrón de la 136 se confirma con **la mitad de consultas**. Corrección de grado: el canal
regional no dio exactamente 0 esta vez, dio **1 sin fuente oficial**.

## Serie de ruido

Publicada **#77**, desde `max(campo 23, máximo local LEÍDO 76) + 1`. El campo `travel` de
`origin/main` va **53 ids por debajo** — **vigésima tercera** pasada consecutiva. Comprobado
**antes** de publicar: `grep -o 'ruido #[0-9]*'` ingenuo devuelve **241** (`Censo de ruido`, otra
serie con la misma forma) y habría saltado la serie viva **164 ids**. La serie viva se aísla con
`grep -o 'Serie de ruido #[0-9]*'`. `obligación 124`, **cuarta medición y tercera vez antes del
daño**.

## Higiene

- **CERO BORRADOS** en los ocho ficheros de contenido: `+1019` líneas, `-0`, verificado con
  `git diff --numstat` por `compose/pasada137_insercion.py`.
- **Las 45 URLs de repositorio escritas esta pasada verificadas una a una** con `ls-remote`: 45 OK.
- **Ninguna fila de cabecera ni de ejemplo publicada como dato**; tablas comprobadas con un
  verificador de barras cabecera/separador: 0 mal formadas.
- Todos los instrumentos viven en **`compose/`**, no en el scratchpad (`134-M1`).
- `V8.autotest()` y los **9 controles de `v9` sobre cuerpos reales** pasan antes de cada medida.
