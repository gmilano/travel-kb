# Sobre sellado — pasada 187 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada187.md` = vacío.
> **Serie de ruido #423.**

Regla de sellado heredada (nominación 10 de la 186): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **oro adjudicado a mano** (`182-D2`), **el comando al lado de
toda convención re-medida** (`183-D6`), **tachar las clases casi-universales** (`184-D6`), **auditar
todo extremo antes del titular** (`184-D3`), **comprobar con `ls` toda ruta declarada** (`184-D1`),
**declarar la métrica y comprobar que no esté jubilada** (`185-D3`), **comprobar que la columna
significa lo mismo** (`185-D1`), **leer toda cifra de control corriendo el instrumento viejo**
(`185-D2`), **y las tres cláusulas que compró la 186:**
- **`186-D1`:** antes de declarar que un componente **LIMITA** una cota, comprobar que la cota **PASA
  POR ÉL**.
- **`186-D3`:** todo instrumento que cite `fichero:linea` **se RE-CORRE**; leer su TSV commiteado es
  leer números de línea caducos. **Si una resta no cierra, la resta tiene razón.**
- **`186-D6`:** al ensanchar un patrón, **publicar el conjunto de prueba** que demuestra que no abrió
  otro punto ciego.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo escribió **`retail`**, en **inglés**, unidad **`pass NN`**, ids
   `NN-Gn/NN-Dn/NN-Pn`, con `make gate`/`make accuse`. **No se hereda ninguna.**

   | Convención | Comando que la midió | Resultado |
   |---|---|---|
   | Unidad e idioma | `ls compose/ \| grep -oE 'predictions_pasada[0-9]+' \| grep -oE '[0-9]+' \| sort -n \| tail -1` | sobre más alto **186** y `predictions_pasada186_scored.md` **existe** ⇒ ésta es la **187**. Idioma **español**, unidad **`pasada NN`** |
   | Los dos `trending.md` **ANTEPONEN** | `grep -nE '^## 20[0-9]{2}-' <f> \| head -1` | `agents/trending.md` → la 186 en la **17** ⇒ inserción en **17**; `repos/trending.md` → la 186 en la **16** ⇒ inserción en **16** |
   | Los otros **seis APILAN AL FINAL** | `grep -nE '^## ' <f> \| tail -3` sobre los seis | el último encabezado de cada uno es el de la **186** ⇒ se apila detrás |
   | `## Patrón NNN` es **GLOBAL** | `grep -rhoE 'Patrón [0-9]+' --include=*.md . \| grep -oE '[0-9]+' \| sort -n \| tail -1` | cerrada en **468** ⇒ los nuevos arrancan en **469** |
   | `## Receta P187-n` es **por pasada** | `grep -cE '^## Receta P186-' compose/patterns.md` | **3** en la 186 (`P186-1..3`) ⇒ secuencia por pasada, no global |
   | `intel/market.md` **sin `### Global`** | `grep -c '^### Global' intel/market.md` | **0**, frente a **232** `###` regionales ⇒ cuatro `###` y sólo cuatro. 🔴 **`185-D4`: `grep -c` imprime `0` y sale con código 1; no encadenar con `&&`** |
   | `intel/trends.md` cierra con nominaciones | `grep -n '^## Nominaciones' intel/trends.md \| tail -1` | `## Nominaciones para la pasada 187` (línea 35741) ⇒ esta pasada escribe la de la **188** |
   | 🔴 **`travel` NO tiene `Makefile`** | `ls Makefile` | `No such file or directory` ⇒ `make gate`/`make accuse` aquí sería un **control fabricado**. Son de `media` |

2. **LA SERIE DE RUIDO: la cabeza viva es `#422`** (medido con
   `grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md . | grep -oE '[0-9]+' | sort -n | tail -1`
   ⇒ **422**, sobre **466** apariciones). Esta pasada consume **`#423`–`#430`**, uno por fichero en
   orden de fichero; el sobre declara **`#423`**.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** Lee **515**,
   escrito por `retail`. El campo `travel` lee **23**, **399 ids por debajo** de la cabeza viva ⇒
   leerlo solo habría re-emitido 399 ids ya en uso. **Duodécima industria-pasada que encuentra la
   trampa.**
   🔴 **Y `186` dejó dicho que el `grep` de cabeza viva SÓLO VE LA FORMA LITERAL**: dos de sus ocho
   ids no estaban escritos como `Serie de ruido #NNN`. **Esta pasada escribe los ocho en forma
   literal y lo verifica con el mismo `grep` antes de cerrar.**

3. 🔴🔴🔴 **`187-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 33.ª pasada.** Medido **antes** de sellar
   ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`. **Sin cambio desde la 177** (diez pasadas).
   - Último commit sobre `rotation.json` en `main`: **`9e0ee1d`** *«rotation: processed retail
     (pass 89), next is travel»*. Último commit de `main`: **`8f251eb`, 2026-12-31**, de **otra
     rutina programada** (*research: rss/reddit/news/github feeds*) ⇒ **esa rutina sí escribe en
     `main`; ésta no.**
   - `git ls-remote --heads origin`: **3.448** cabezas, **3.446** bajo `refs/heads/claude/`.
     La 186 midió **3.447 / 3.445** ⇒ **+1 / +1. Cuentavueltas confirmado por DUODÉCIMA vez.**
   - 🔑 **EVIDENCIA NUEVA Y DIRECTA DE LA CAUSA, no sólo del síntoma:** la rama de esta sesión es
     **`claude/ecstatic-mccarthy-jswgqx`** (`git rev-parse --abbrev-ref HEAD`), y la de la 186 fue
     **`claude/ecstatic-mccarthy-yhw5aj`**. **Son ramas DISTINTAS: cada pasada recibe una rama nueva,
     escribe `rotation.json` en ella y muere.** Por eso `main` lee `next: 6` doce veces seguidas.
     **No resoluble desde dentro.** **Días sin pasada de las otras once: 5.**

4. **CONTROL DE FIDELIDAD, LEÍDO CORRIENDO EL INSTRUMENTO VIEJO** (`185-D2`; **ninguna cifra se
   recuerda**):
   - `python3 -I compose/code/p186-oro/puntua186.py` ⇒ brazo **E = 71** / **F = 63** exactos contra
     `oro185`, y **F = 71 / E = 63** contra `oro186`, **8** corregidas, **0** sin cuerpo legible,
     `refina(F,oro)=True` en los 8. **Coincide con el cuaderno de la 186.**
   - `python3 -I compose/code/p184-celdas/censo_cc184.py` ⇒ **172** celdas CC, **15** formas, **79**
     sin versión. **Coincide.**
   - `python3 -I compose/code/p186-censo/censo_cc186.py` ⇒ **198** celdas, **32** formas, **105** sin
     versión. **Coincide con la 186.**
   - `python3 -I compose/code/p184-celdas/celdas184c.py` ⇒ **100** celdas con columna de licencia e
     identificador extraible, **34** sin identificador, **IGUAL 68 / E_MAS_PRECISO 2 /
     E_MAS_BASTO 24 / FAMILIA_DISTINTA 6**. **Coincide con la 184.**

5. 🔑 **LA POBLACIÓN QUE DESARMA LA NOMINACIÓN 1, MEDIDA ANTES DE SELLARLA** (`celdas187f.py`, que es
   `celdas184c.py` con **UNA** variable cambiada: brazo **E → F** y oro **184 → 186**):

   | | con brazo E (la 184) | con brazo F + `oro186` |
   |---|---:|---:|
   | celdas con columna de licencia e identificador | 100 | **100** |
   | `IGUAL` | 68 | **91** |
   | `*_MAS_PRECISO` | 2 | **3** |
   | `*_MAS_BASTO` (degradación) | 24 | **0** |
   | `FAMILIA_DISTINTA` | 6 | **6** |

   🔴 **La cota que pedía la nominación 1 («≥ 68 celdas con identificador completo SIN degradar
   ninguna») se cumple HOY, con CERO escrituras: 91 ≥ 68 y 0 degradaciones.** Las **28 de 29** celdas
   que la 184 contó como degradación **ya llevan el identificador completo en la tabla**
   (`LGPL-3.0`, `EUPL-1.2`), así que escribir el brazo F en ellas **no cambia un solo carácter**.
   ⇒ **sellar la nominación 1 tal cual la escribió la 186 sería repetir `89-P1` de `retail`: una cota
   cumplida al doble que no mide nada.** Por eso `187-P1` **no** es la nominación 1: es su autopsia.
   **Sólo 9 de las 100 celdas cambiarían, y 6 de las 9 son `FAMILIA_DISTINTA`.**

6. **RUTAS COMPROBADAS CON `ls`, NO DE MEMORIA** (`184-D1`):
   `compose/code/p186-oro/oro186.tsv` (**9** líneas), `puntua186.py`, `p186-censo/censo_cc186.py`,
   `p184-celdas/celdas184c.py`, `p171-descubre/censo_total.txt` (**2.157** slugs, `wc -l`),
   `p186-modo/modo186.tsv`. **Los seis existen.**

7. **CANALES PROBADOS ANTES DE SELLAR** (para que ninguna cota se apoye en uno muerto):
   `raw.githubusercontent.com` **200**; `gh api search/repositories -f q='repo:odoo/odoo'` ⇒
   `total_count` **1**; `git ls-remote` **resuelve**; `raw.githubusercontent.com/wiki/odoo/odoo/Home.md`
   **200** y el de `Kamra-PMS/kamra-pms` **404** ⇒ **el canal wiki existe y discrimina.**
   🔴 **`curl -sI` sigue siendo 403 — 19.ª pasada**; se usa `curl -s -o /dev/null -w '%{http_code}'`.
   **CONTROL POSITIVO DE LA FIRMA DE RENOMBRADO, corrido antes de sellar:**
   `CUTR-at-USF/awesome-transit` ⇒ **raw 200 + search HTTP 422** (*«the resources do not exist»*);
   su sucesor `MobilityData/awesome-transit` ⇒ **raw 200 + search 1**; `odoo/odoo` ⇒ **200 + 1**.
   **La firma discrimina sobre el único caso probado al nivel del commit.**

8. 🔴 **CLASES CASI-UNIVERSALES, TACHADAS ANTES DE SELLAR** (`184-D6`): en el censo CC de la 186,
   **`ND` ausente = 198 de 198 (100,0 %)** y `SA`/`NC` ausentes al 93,9 % / 89,4 %. **Ninguna cota de
   esta pasada se apoya en ellas**; `187-P4` cuenta la **POBLACIÓN** del censo, no la ausencia de
   elementos.

9. ⚠️ **DEFECTO DE LA NOMINACIÓN 4, HALLADO AL PREPARAR SU CONJUNTO DE PRUEBA:** la nominación pide
   verificar «contra las **8** celdas de prosa nombradas en `186-D6`», pero **`186-D6` sólo nombra
   3** (*«CC0-1.0 en sushi-config.yaml»*, *«CC BY-NC-SA 4.0 con el EMISOR…»*, *«CC0-1.0 7.048 B
   a2010f343487»*). **El conjunto de prueba que la cota cita NO EXISTE COMPLETO**, y por eso
   `187-P4` **declara cómo lo reconstruye**: por diferencia `198 − 172 = 26` celdas nuevas,
   adjudicadas a mano una a una. **Esto es exactamente lo que `186-D6` mandaba publicar y la
   nominación no dejó escrito.**

---

## 🔒 Las cotas de la pasada 187 (ciegas)

### `187-P1` — **La autopsia de la nominación 1: ¿escribir el brazo F en las tablas MEJORA o DESTRUYE?**
**Población (§ 5, declarada):** **100** celdas, **91 `IGUAL`**, **0** degradaciones, y **9** celdas
que cambiarían: **3 `F_MAS_PRECISO`** y **6 `FAMILIA_DISTINTA`**.
**MÉTRICA DECLARADA (`185-D3`): adjudicación A MANO de las 9 celdas discrepantes, leyendo EL CUERPO
de la licencia y la celda publicada entera, clasificando cada una en `ESCRIBIR` (el brazo F aporta
información que la celda no tiene) o `NO ESCRIBIR` (la celda publicada es estrictamente más
informativa que el token del brazo).** **Y se declara por qué no está jubilada:** la igualdad exacta
y la métrica jerárquica puntúan **brazo contra oro**; aquí se puntúa **brazo contra CELDA PUBLICADA**,
que es una comparación que esta KB no ha hecho nunca con adjudicación manual.
**COTA: ACIERTO si ≥ 5 de las 9 salen `NO ESCRIBIR`** ⇒ la escritura que la nominación 1 prescribe
**perdería información en la mayoría de las celdas que toca**, y la nominación queda **cerrada por
refutación de su propio encargo**, no por vacuidad.
🔴 **Perdible, y por la vía que me la creo al revés:** las 6 `FAMILIA_DISTINTA` pueden ser celdas
**equivocadas** (`pub=MIT` donde el cuerpo dice `DOS-LICENCIAS`) y no celdas **ricas**; si ≥ 5 salen
`ESCRIBIR`, **la nominación 1 tenía razón y las tablas deben reescribirse**. 🔴 **Segundo modo de
pérdida:** `186-D1` — si la adjudicación no **PASA POR** el cuerpo (p. ej. si algún cuerpo no es
legible), la celda no puede puntuar y la cota se queda sin población.
**Cero red.**

### `187-P2` — Nominación 2: **el canal B como PROCEDIMIENTO, y la comparativa contra el canal mandado**
`186-P5` midió canal A (4 consultas mandadas, literales) **0 de 26 nuevos** contra canal B (4
consultas de artefacto curado) **9 de 21 = 42,9 %**.
**MÉTRICA DECLARADA: repositorios DISTINTOS devueltos por ≥ 8 consultas de artefacto curado que NO
aparecen en `censo_total.txt` (2.157 slugs), con la concesión LEÍDA DEL CUERPO en todo publicado.**
**COTA: ACIERTO si se corren ≥ 8 consultas de artefacto curado Y el rendimiento de nuevos se mantiene
≥ 25 %.**
🔴 **Perdible, y es LA pregunta de la pasada:** las 4 primeras consultas pueden haber **agotado** el
artefacto curado igual que el superlativo agotó el canal mandado, y entonces **el canal B es un pozo,
no una fuente** — y esta KB habría ascendido a procedimiento un hallazgo de una sola pasada.
🔴 **Y `184-D3` queda armado: si el rendimiento sale 0 % o 100 %, se audita candidato a candidato
ANTES de escribir el titular.**
**Red: ≥ 8 consultas + sondas de concesión.**

### `187-P3` — Nominación 3: **la firma de renombrado sobre ≥ 300 slugs del censo**
Hoy hay **1 caso probado al nivel del commit** (`186-D5`) y la firma **discrimina sobre él** (§ 7).
**Población: `censo_total.txt`, 2.157 slugs (`wc -l`).**
**MÉTRICA DECLARADA: slugs con `raw` = 200 Y `search/repositories` con `repo:<slug>` = HTTP 422 o
`total_count` 0; y, de ésos, de cuántos se puede NOMBRAR el sucesor por IDENTIDAD DE HEAD
(`git ls-remote <slug> HEAD` == `git ls-remote <sucesor> HEAD`).**
**COTA: ACIERTO si se barren ≥ 300 slugs Y se publica el recuento de los que disparan la firma Y de
cuántos se nombra el sucesor.**
🔴 **Perdible:** la firma puede **disparar sobre repos simplemente ausentes del índice** —privados,
borrados, o nunca indexados— **sin renombrado alguno**, y entonces **no es una firma de renombrado
sino un detector de ausencia del índice**, que es otra cosa y mucho menos útil.
**Red: ~600–900 peticiones.**

### `187-P4` — Nominación 4: **limpiar el patrón del censo CC, con el conjunto de prueba RECONSTRUIDO**
La 184 midió **172**, la 185 estimó **174**, la 186 midió **198** en bruto y declaró **190** limpias.
**Población, leída corriendo los dos instrumentos viejos (§ 4): 172 y 198** ⇒ **26 celdas nuevas**,
que son el universo de la adjudicación.
**MÉTRICA DECLARADA: recuento de celdas de `censo_cc187.tsv` con un patrón que admite `CC BY` con
espacio Y rechaza prosa, contra el conjunto de prueba de las 26 celdas nuevas adjudicadas A MANO
(§ 9: `186-D6` sólo nombra 3 de las 8, así que el conjunto se RECONSTRUYE y se PUBLICA entero).**
**COTA: ACIERTO si `censo_cc187.py` devuelve EXACTAMENTE 190 celdas Y las 8 adjudicadas prosa son
exactamente las 8 que el patrón rechaza.**
🔴 **Perdible por DOS vías opuestas, que es lo que la hace valer:** (a) si la adjudicación a mano de
las 26 da un número de prosa **distinto de 8**, entonces **190 era tan estimado como 174** y el error
se ha anidado por CUARTA vez; (b) si da 8 pero **no las mismas 8** que el patrón rechaza, el patrón
acierta el total por **compensación de errores** — y `186-D6` obliga a publicar el conjunto de prueba
precisamente para que eso no pase por medición.
**Cero red.**

### `187-P5` — Nominación 6: **el canal WIKI, que esta KB no ha barrido nunca**
`Kamra-PMS/kamra-pms` no tiene fichero de concesión tras **32** sondas y su wiki declara `AGPL-3.0`.
**MÉTRICA DECLARADA: slugs DISTINTOS cuyo wiki (`raw.githubusercontent.com/wiki/<slug>/Home.md` y las
grafías `Home.mediawiki`, `Home.rst`, `Home.textile`) contiene una declaración de licencia, entre
slugs SIN fichero de concesión.**
**COTA: ACIERTO si se barren los wikis de ≥ 60 slugs Y se publica cuántos declaran una licencia sólo
ahí.**
🔴 **Perdible:** la mayoría de repos **no tiene wiki** (el propio `Kamra-PMS/kamra-pms` da **404** en
`Home.md`, § 7), y el canal puede ser **de un solo caso**, como `Patrón 463`, que la 186 cerró en
**0 de 129**. 🔴 **Y una grafía sola no es el canal: `89-D9` se pagó TRES veces en esta KB** — se
barren **4 grafías**, no una.
**Red: ~240 peticiones.**

### `187-P6` — **El canal mandado como UMBRAL, no como cero** (nominación 7)
`186-P6` ganó sellando **≤ 1** en vez de **= 0**, que es como `185-P4` se perdió.
**Población: las 8 consultas mandadas por la rutina (4 globales + 4 regionales), contra
`censo_total.txt`.**
**MÉTRICA DECLARADA: repositorios DISTINTOS con URL `github.com` devueltos por las 8 consultas
mandadas que NO están en `censo_total.txt`.**
**COTA: ACIERTO si el canal mandado completo devuelve ≤ 1 repositorio nuevo** ⇒ **33.ª saturación**.
🔴 **Perdible:** `185-P4` se perdió exactamente aquí cuando el canal devolvió 2; **un solo repo
nuevo de más y la cota cae.**
**Red: 8 consultas (las mandadas por la rutina; se corren igual).**

---

## Lo que esta pasada NO va a hacer, declarado

- **No re-barre el modo gramatical del README** (`Patrón 463`): **CERRADO en 0 de 129** por la 186.
- **No re-sella «cero norma regulatoria»** por región sin correr antes el canal B (nominación 7).
- **No toca `clasifica185f.py`** ni `normaliza()`: `187-P1` compara contra la **celda publicada**, no
  contra el oro, y el clasificador entra como está.
- **No invoca `make`**: `travel` no tiene `Makefile` (§ 1).
- **No escribe la licencia de `gmilano/travel-kb`** (nominación 8, **46.ª pasada**): no es resoluble
  desde aquí; se vuelve a nombrar como **decisión del dueño**.
