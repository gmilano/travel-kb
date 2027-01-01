# Marcador — pasada 169 (`travel`) — 2027-01-01

**5 ACIERTO · 1 REFUTADA.** 🔑 **Y por tercera pasada seguida el número no es la noticia: la cota
REFUTADA (`169-P1`) es la que más enseña, porque falsó la hipótesis de la nominación MEJOR valorada
—la 🥇🥇🥇— y porque el camino hasta refutarla pasó por un recuento propio de 32 que se deshizo
entero al leerlo.** El sobre no se anotó: `git diff c97d67a HEAD -- compose/predictions_pasada169.md`
= vacío.

| Cota | Veredicto | Medición |
|---|---|---|
| `169-P1` — lector CABECERA-PRIMERO, alcance en 50 filas | 🔴 **REFUTADA** | **0 de 48** comparables cambian, vs cota ≥ 1. El catálogo de cabecera está **limpio** |
| `169-P2` — el tercer canal: el SUJETO | ✅ **ACIERTO** | El falso positivo (`NFCPassportReader`) **rechazado por dos marcadores independientes** y el *fixture* (`ilyankou`) **conservado**. ⚠️ Precisión **1 de 1** |
| `169-P3` — ¿están las dos filas de pasaportes? | ✅ **ACIERTO** | La tabla contiene **UNA**; la muerta sólo en prosa y **ya marcada**. `168-G4` era una **mala lectura** |
| `169-P4` — el inglés también envenenado | ✅ **ACIERTO** | **3 de 6** términos ≥ 20 % vs cota ≥ 2: `transit` **73,0 %**, `airline` **39,0 %**, `travel` **21,0 %**. Re-barrido hecho: 0,0–1,0 % |
| `169-P5` — cerrar el par 12/12 de renombres | ✅ **ACIERTO** | `checkout-auditor` **EXISTE** por `raw` (4/12 ficheros 200) **sin** `ls-remote` ni el HTTP de `github.com`. Par **12/12** |
| `169-P6` — descubrimiento con las cuatro condiciones | ✅ **ACIERTO** | **6 permisivos + 1 copyleft** vs cota ≥ 2 — **tres veces la cota**, y **todos del canal GLOBAL** con términos limpios |

## Lo que de verdad se aprendió

1. **🥇🥇🥇 `169-P1` SE REFUTÓ Y LA LECCIÓN ES LA INVERSA DE LA QUE PEDÍA LA NOMINACIÓN.**
   La nominación 1 daba por probada la clase (`pybada`: AGPL publicado donde el fichero dice EUPL-1.2)
   y pedía medir su **alcance**. Medido: **0 de 48**. **`pybada` era un caso, no una clase.**
   Y al construir el lector apareció lo contrario de lo nominado: **cabecera-primero es NECESARIO pero
   NO SUFICIENTE.** Falla exactamente en **la concesión SIN TÍTULO** —un MIT que empieza por
   `Copyright (c)` y nunca escribe *«MIT License»*— que son **5 de 48 (10,4 %)**, más **2 punteros** y
   **1 texto que incorpora código ajeno**: **8 de 48 (16,7 %) no se resuelven por cabecera.**
   ⇒ `Receta P169-1`, con el orden completo **puntero → cabecera → cláusula → normalizar → 24 grafías**.
2. **🥇🥇🥇 `169-D2` — MI PROPIO RECUENTO DE 32 SE DESHIZO ENTERO AL LEERLO, Y ES LA CUARTA VEZ QUE
   ESTA FLOTA PAGA ESTA LECCIÓN.** El lector v1 reportó **32 filas «CAMBIA»** sobre 50: habría sido
   titular de pasada (*«dos tercios del catálogo tienen la licencia mal»*). **`MIT (1.065 B)` y `MIT`
   son la misma concesión:** lo que cambiaba era el **comparador**, que no normalizaba paréntesis,
   negritas ni sufijos `-or-later`. Normalizado: **1 cambio aparente y 5 sin resolver**, y al abrir
   los 6 **ninguno era un error de la KB**. 🔑 **Exactamente `89-D4` de `retail` (un recuento de
   contenido duplicado leído como doble conteo, sobrestimado 17×) y `166` de esta misma KB (*«una
   celda no es una afirmación»*). Lo único que lo detectó fue ABRIR LOS SEIS FICHEROS.**
3. **🥇🥇 `169-P5` — `total_count: 0` BIEN FORMADO NO ES PRUEBA DE AUSENCIA.** La 168 construyó la
   guardia de tres estados para no confundir *«la API falló»* con *«la API dice cero»* y acertó, pero
   **dejó el cero bien formado funcionando como ausencia**. Medido: `manasshete/checkout-auditor`
   responde **4 de 12 ficheros con 200 en `raw`** y **cero en `search/repositories`**. **Existe.**
   ⇒ **Para escribir «no existe» hacen falta dos canales DE ACUERDO; uno solo, aunque responda bien,
   sólo puede escribir «no indexado».** Misma clase: `yealexchen/flyai`.
4. **🥇🥇 `169-P4` — EL INGLÉS ESTABA PEOR QUE EL ESPAÑOL Y EL MECANISMO ES LÉXICO.**
   `transit` → **73,0 %** de contaminación, **el peor término del vocabulario de esta KB en cualquier
   idioma**, por encima de `voyage` (65 %) y `turismo` (52 %). **Y la causa es de SUBCADENA, no de
   sentido: `transition` CONTIENE `transit`.** Es la familia de `eol` → `Seoul` (`168-D5`) **en el
   canal de CONSULTA**, que es justo donde cinco pasadas de arreglar el *matcher* no podían verla.
   🟢 **Y un resultado limpio que también vale: `hospitality` es el primer término de una palabra al
   que esta KB no le encuentra otro dominio que declarar.**
5. **🥇 `169-P6` SE CUMPLIÓ AL TRIPLE Y DESMINTIÓ A LOS *ROUNDUPS*.** **7 altas** con las cuatro
   condiciones, **todas del canal global con términos limpios**. Y en paralelo: **los tres agentes
   MIT que los *roundups* de *«top open source AI agents travel»* nombran por su slug llevan 16, 23 y
   30 meses sin push**, y el cuarto (`flyai`) **no tiene concesión legible en 24 grafías** pese a que
   el artículo lo declara MIT. 🔑 **La licencia es lo que esta KB venía comprobando; la FECHA es lo
   que descarta a la mayoría.** A diferencia de la 168 —donde los términos limpios dieron **cero**
   altas— aquí **el canal global NO está saturado**.

## Defectos

- **`169-D1`** 🔧 **`tr '/' '__'` NO PRODUCE UN DOBLE GUIÓN BAJO.** `tr` es un **mapa de carácter a
  carácter**: el segundo `_` se ignora. La sonda escribió `owner_repo` y el lector buscó
  `owner__repo` ⇒ `FileNotFoundError` en el primer slug. 🔑 **Y es la causa exacta de las DOS
  convenciones de nombre rivales que `retail` documentó en su corpus (`owner__repo__file` y
  `owner_repo__file`): no eran dos decisiones, era este bug.** Falló ruidosamente, que es la única
  razón por la que salió barato.
- **`169-D2`** 🥇🥇🥇 Ver arriba. **Un recuento cuyo numerador no se ha abierto no es un hallazgo.**
- **`169-D3`** 🔴 **UNA ADVERTENCIA SOBRE LA CADUCIDAD AJENA CADUCA ELLA MISMA.**
  `repos/foundations.md` sostenía que la única fuente abierta de requisitos de visado llevaba **nueve
  meses sin actualizar**. Medido hoy: `imorte/passport-index-data` tiene push **2026-12-23** y su
  README declara *«Last updated: 23 December 2026»*, con **39.402 pares**. **La frase era cierta al
  escribirse y es falsa hoy, y nada en el fichero obligaba a volver a mirarla porque no llevaba fecha
  de re-medición.** ⇒ Nominación 3.
- **`169-D4`** 🔴 **EL ENVENENAMIENTO TAMBIÉN ENTRA POR EL SLUG.** `anmolitor/travelm-agency` —un
  compilador de i18n para **Elm**— entra por `travel agency` porque **el slug contiene
  `travelm-agency`**, no porque lo diga la descripción. Y `LoicViennois/ksp-deltav-planner` entra por
  `travel planner` vía ***interplanetary travel***. **Al medir contaminación hay que leer
  `full_name` + `description`.**
- **`169-D5`** 🔴 **SONDA DE 13 GRAFÍAS, OTRA VEZ.** `itskovacs/trip` (**1.988★**, el alta más grande
  de la pasada) guarda su MIT en **`license.txt` TODO EN MINÚSCULAS** y la sonda de 13 grafías lo dio
  por **SIN_CONCESION**; la de 24 lo encontró. **Esta KB ha barrido 12, 15, 26, 41 y 45 grafías en
  pasadas anteriores y esta pasada volvió a empezar por 13, porque 13 es rápido.** Además:
  **19 de 49 concesiones viven en `master`** ⇒ **sondar sólo `main` pierde el 38,8 %**.
- **`169-D6`** 🔴 **`archived` DE LA API NO ES EL ESTADO DEL PROYECTO.**
  `ilyankou/passport-index-dataset` responde **`archived: false`** mientras su README dice *«this repo
  … is now archived»*. **El campo es el ajuste administrativo de GitHub; el README es la intención del
  autor.** ⇒ Nominación 4.
- **`169-D7`** 🔴 **LA 168 ESCRIBIÓ UN SLUG QUE NO EXISTE EN SU PROPIO MARCADOR.** Citó el sucesor del
  dataset de pasaportes como `imorte/passport-index-dataset` (**con `set`**); el real, el que la KB ya
  traía, es `imorte/passport-index-data`. **0 de 12 ficheros y sin índice.** 🔑 **Un slug copiado de la
  prosa de un README no es un slug verificado, ni siquiera cuando lo escribe el marcador de la pasada
  anterior.**

## Huecos

- **`169-G1`** 🔴🔴🔴 **ROTACIÓN ATASCADA, 14.ª PASADA CONSECUTIVA.** `main` de `gmilano/globant-kb`
  sigue en **`8f251eb`** —**el mismo hash que midieron la 167 y la 168**—, con **3.427 cabezas /
  3.425 `claude/ecstatic-mccarthy-*`** (+1 en un día), y `rotation.json` en `main` dice
  **`{"next": 6}`** con `last_updated` **2026-12-28**. **La 170 volverá a hacer `travel`.**
  **11 industrias llevan ≥ 14 pasadas sin actualización.** Decisión del dueño: fusionar a `main` o dar
  permiso de empuje. **La deuda más cara de esta KB, con diferencia.**
- **`169-G2`** 🔴 [`Esri/public-transit-tools`](https://github.com/Esri/public-transit-tools) — 199★,
  push 2026-09-16, **del dominio** (herramientas GTFS para ArcGIS) y la API dice **Apache-2.0**, pero
  **sin fichero de concesión en 24 grafías** sobre `master`. **El campo `license` de la API es una
  afirmación de terceros**, así que no entra. Es una pieza que tres recetas querrían.
- **`169-G3`** 🔧 **El denominador de `169-P2` es 1.** La cota se cumplió (falso positivo rechazado,
  *fixture* conservado) pero **una precisión del 100 % sobre un solo disparo no es una estimación**.
  ⇒ Nominación 5: 200 filas, ≥ 3 coincidencias. **Dicho aquí para que no se cite como «100 % de
  precisión» en la 170.**
- **`169-G4`** 🔴 **El vertical de travel no tiene un segundo Odoo, y van tres pasadas midiéndolo.**
  `Qloapps/QloApps` (OSL-3.0 core + AFL-3.0 módulos) sigue siendo la única plataforma de clase
  plataforma, y **sigue sin ser permisiva**. **No re-nominar como búsqueda**: nominarlo como decisión
  de encargo (aceptar la recíproca y extender por módulo, o construir).
- **`169-G5`** 🔴 **Licencia de `gmilano/travel-kb` — 27.ª pasada.** ~2.143 slugs y ~23.000 filas bajo
  **ninguna concesión**. Decisión del dueño.

## Límites de fuente medidos en esta pasada

**FUNCIONA:** `gh api search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`,
`archived`, `default_branch`, `full_name` canónico), `raw.githubusercontent.com` (200),
`git ls-remote` (usado sólo para medir `169-G1`, **no** como canal de existencia), `WebSearch`
(las **8** consultas obligatorias: 4 globales + 4 regionales, **las 8 devolvieron material**).
**NO FUNCIONA:** `curl -sI` → **403, 18.ª pasada** (usar `-o /dev/null -w '%{http_code}'`);
`gh api repos/{slug}` → **403**; **cualquier host ajeno a GitHub** → **403 por política de red**
(`168-G2`, cerrado: **no se re-midió y no se re-nomina**). Por eso los cuatro productos verticales que
devolvió la consulta de plataformas (iCaro, Travilo, `travelcrm`, PHPTravels — SourceForge y PyPI)
**no se pudieron leer**. `column` no está instalado en este entorno.
🔴 **El campo `license` de la API volvió a fallar en los dos sentidos: `NOASSERTION` sobre licencias
legibles, y `Apache-2.0`/`MIT` sobre repositorios SIN fichero de concesión (`Esri/public-transit-tools`,
`itskovacs/trip` antes de encontrar `license.txt`).**

## Serie de ruido

Cabeza real leída **en los ficheros** con el marcador literal (`serie de ruido #NNN`, **no** un barrido
de `#NNN` a secas, que devuelve números de *issue*, bytes y estrellas): **`#278`** (la 168 consumió
`#271`–`#278`). El campo `noise_series_by_industry.travel` de `rotation.json` lee **`23`** ⇒ **255 ids
por debajo**: **sexta caída en la trampa** tras `gaming`, `enterprise`, `media`, `retail` y la propia
168. **Publicado `#279`–`#286`**, uno por fichero de contenido, en orden de fichero. Colisión: **0
apariciones** de cada uno antes de escribir; positivos `#278`→1, `#271`→1, `#268`→1, `#253`→3;
negativo **nuevo** `#49021` → **0**. `#632`–`#646` sigue siendo la excursión repudiada, y por eso el
máximo **bruto** del barrido (`#638`) **no** es la cabeza de la serie.

---
*Medido después del sobre. Sobre en `compose/predictions_pasada169.md`, sin anotar.*
