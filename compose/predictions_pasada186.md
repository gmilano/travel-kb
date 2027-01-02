# Sobre sellado — pasada 186 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada186.md` = vacío.
> **Serie de ruido #415.**

Regla de sellado heredada (nominación 9 de la 185): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **patrón de oro adjudicado a mano** (`182-D2`), **el comando
al lado de toda convención «re-medida»** (`183-D6`), **enumerar clases y tachar las casi-universales
por construcción** (`184-D6`), **auditar todo extremo 100 %/0 % ANTES del titular** (`184-D3`),
**comprobar con `ls` toda ruta que el sobre declare medida** (`184-D1`), **y las tres cláusulas que
compró la 185:**
- **`185-D3`:** **declarar en el sobre CON QUÉ MÉTRICA se puntúa cada cota**, y comprobar que esta KB
  no la haya **jubilado** ya.
- **`185-D1`:** antes de contar una población de instrumentos, **comprobar que la columna que vas a
  comparar SIGNIFICA lo mismo en todos** — una etiqueta no es una cita.
- **`185-D2`:** toda cifra de un control de fidelidad **se LEE corriendo el instrumento viejo**, no se
  recuerda.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo escribió `retail`, **en inglés, unidad `pass NN`, ids
   `NN-Gn/NN-Dn/NN-Pn`**. **No se hereda ninguna.**

   | Convención | Comando que la midió | Resultado |
   |---|---|---|
   | Unidad e idioma | `ls compose/predictions_pasada*.md \| sed 's/.*pasada//' \| sort -n \| uniq \| tail -3` | sobre más alto **185** y `compose/predictions_pasada185_scored.md` **existe** (`ls`) ⇒ ésta es la **186**. Idioma **español**, unidad **`pasada NN`** |
   | Los dos `trending.md` **ANTEPONEN** | `sed -n '1,24p' <f>` | `agents/trending.md`: frontmatter 1-5, título 7, cita 9-13, el `## ` de la 185 en la **17** ⇒ inserción en **17**. `repos/trending.md`: cita 9-12, el `## ` de la 185 en la **16** ⇒ inserción en **16** |
   | Los otros **seis APILAN AL FINAL** | `grep -n '^## ' <f> \| tail -4` sobre los seis | el último encabezado de cada uno es el de la **185** ⇒ se apila detrás |
   | `## Patrón NNN` es **GLOBAL** | `grep -hoE '^## Patrón [0-9]+' compose/patterns.md \| grep -oE '[0-9]+' \| sort -n \| tail -1` | cerrada en **465** (**438** encabezados) ⇒ los nuevos arrancan en **466** |
   | `## Receta P186-n` es **por pasada** | `grep -cE '^## Receta P185-' compose/patterns.md` | **3** en la 185 (`P185-1..3`) ⇒ secuencia por pasada, no global |
   | `intel/market.md` **sin `### Global`** | `grep -cE '^### Global' intel/market.md` | **0** ⇒ cuatro `###` regionales y sólo cuatro. 🔴 **Ojo `185-D4`: `grep -c` imprime `0` y sale con código 1; no encadenar con `&&`** |
   | `intel/trends.md` cierra con nominaciones | `grep -n '^## Nominaciones' intel/trends.md \| tail -1` | `## Nominaciones para la pasada 186` (línea 35603) ⇒ esta pasada escribe la de la **187** |
   | 🔴 **`travel` NO tiene `Makefile`** | `ls Makefile` | `No such file or directory` ⇒ `make gate`/`make accuse` aquí sería un **control fabricado**. Son de `media` |

2. **LA SERIE DE RUIDO: la cabeza viva es `#414`** (medido con
   `grep -rIohE 'Serie de ruido #[0-9]+' . --include=*.md | grep -oE '[0-9]+' | sort -n | tail -1`
   ⇒ **414**, sobre **457** apariciones). Esta pasada consume **`#415`–`#422`**, uno por fichero en
   orden de fichero; el sobre declara **`#415`**.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** Lee **515**,
   escrito por `retail` el 2026-12-28. El campo `travel` lee **23**, **391 ids por debajo** de la
   cabeza viva ⇒ leerlo solo habría re-emitido 391 ids ya en uso. **Undécima industria-pasada que
   encuentra la trampa.**

3. 🔴🔴🔴 **`186-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 32.ª pasada.** Medido **antes** de
   sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`. **Sin cambio desde la 177** (nueve pasadas).
   - Último commit sobre `rotation.json` en `main`: **`9e0ee1d`** *«rotation: processed retail
     (pass 89), next is travel»*. Último commit de `main` en general: **`8f251eb`, 2026-12-31**, de
     **otra rutina programada** (*research: rss/reddit/news/github feeds*) ⇒ **esa rutina sí escribe
     en `main`; ésta no.**
   - `git ls-remote --heads origin`: **3.447** cabezas, **3.445** bajo `refs/heads/claude/`.
     La 185 midió **3.446 / 3.444** ⇒ **+1 / +1**. 🔑 **Cuentavueltas confirmado por UNDÉCIMA vez.**
   - **Causa, nombrada sin ambigüedad:** esta sesión sólo puede publicar en
     `claude/ecstatic-mccarthy-yhw5aj` (`git rev-parse --abbrev-ref HEAD`). `rotation.json` se
     escribe ahí y **nunca llega a `main`**, así que la rotación vuelve a leer `next: 6` y **vuelve a
     caer en `travel`**. **Días sin pasada de las otras once: 5.**

4. **CONTROL DE FIDELIDAD, LEÍDO CORRIENDO EL INSTRUMENTO VIEJO** (`185-D2`, aplicado; **ninguna de
   estas cifras se recuerda**):
   - `python3 -I compose/code/p185-versiones/puntua185.py` ⇒ brazo **E = 71** exactos, brazo
     **F = 63** exactos, **8** aciertos exactos rotos, **0** degradaciones restantes, jerárquicos
     **77 = 77**, y `refina(F, oro) = True` en los 8. **Coincide con el cuaderno de la 185.**
   - `python3 -I compose/code/p184-celdas/censo_cc184.py` (corrido fuera del repo para no pisar su
     TSV) ⇒ **172** celdas CC, **15** formas, **79** sin versión. **Coincide con la 185.**

5. 🔴 **CLASES CASI-UNIVERSALES, TACHADAS ANTES DE SELLAR** (`184-D6`):
   - En el censo CC, **`ND ausente` = 172 de 172 (100,0 %)** y `SA`/`NC` ausentes al 93,0 % / 91,9 %.
     **Ninguna cota de esta pasada se apoya en ellas.** El propio `censo_cc184.py` ya las marca
     `NO COMPARABLE`, y `184-D3` obliga a auditar el 100 % antes de titular: **aquí el 100 % es
     correcto y trivial** (casi ninguna licencia CC lleva `ND`), y por eso **no es titular**.
   - En las 79 celdas sin versión, **`CC0` son 50 (63,3 %) y `CC0` ha tenido UNA sola versión en su
     historia** ⇒ *«`CC0` sin versión»* no es ambigüedad. **Ninguna cota de esta pasada cuenta
     sobre el 79**; `186-P4` cuenta sobre la POBLACIÓN del censo, no sobre la ausencia de versión.

6. **RUTAS COMPROBADAS CON `ls`, NO DE MEMORIA** (`184-D1`). Los **8 cuerpos** que la nominación 1
   necesita **existen los 8** en `compose/code/p183-oro/cuerpos/` (**88** ficheros, patrón
   `owner_repo__LICENSE`); dos slugs tienen **2** coincidencias por nombre (`sfomuseum/go-bcbp` casa
   también con `go-bcbp-wasm`, y `ledger/ledger` con dos) ⇒ **la adjudicación a mano debe casar por
   nombre EXACTO, no por `grep`**. 🔑 **Su CONTENIDO no se ha abierto: es lo que se sella.**

---

## 🔒 Las cotas de la pasada 186 (ciegas)

### `186-P1` — Nominación 1: **refinar el ORO en las 8 celdas donde el cuerpo es más específico que la adjudicación**
**Población, medida antes de sellar:** las **8** celdas impresas por `puntua185.py`
(`entur/osm-to-netex` oro=`EUPL`; `odoo/odoo` y `TadaSoftware/PyNFe` oro=`LGPL`; `sfomuseum/go-bcbp`,
`go-bcbp-wasm`, `aixm/browser`, `aixm/symbols`, `ledger/ledger` oro=`BSD`), sobre un oro de **88**
cuerpos, con línea base **E = 71 / F = 63** exactos **leída hoy**, no recordada.
**MÉTRICA DECLARADA (`185-D3`): IGUALDAD EXACTA de `brazo_F` contra un `oro186.tsv` adjudicado A MANO.**
🔑 **Y se declara por qué no está jubilada:** `Patrón 456` / `Patrón 465` jubilaron la igualdad exacta
**para comparar E contra F con el oro FIJO** — castigaba al brazo que refina. Aquí **lo que cambia es
el oro**, y la métrica jerárquica **no puede puntuar esta cota** porque ya da **77 = 77** (medido
arriba): es insensible por construcción. **La igualdad exacta es la única métrica que distingue
«el oro estaba grueso» de «el oro tenía razón».**
**COTA: ACIERTO si, leyendo los 8 cuerpos a mano y casando por nombre EXACTO, ≥ 7 de los 8 traen
versión (o recuento de cláusulas) legible en el cuerpo Y el brazo F sube de 63 a ≥ 70 aciertos
EXACTOS contra `oro186.tsv` SIN tocar `clasifica185f.py`.**
🔴 **Perdible:** puede que algún cuerpo **no traiga versión legible** (p. ej. un `COPYING` que sólo
dice «GNU Lesser General Public License» sin número) y entonces **el oro tiene razón al quedarse
grueso**. `185-P2` ya demostró que `normaliza()` colapsa `BSD-N-Clause` → `BSD` en los dos lados, así
que **las 5 celdas `BSD` podrían no poder puntuar en absoluto** — y son 5 de 8.
**Cero red.**

### `186-P2` — Nominación 2: **reparar el guion bajo y re-derivar**
`LIMPIA = re.compile(r'[`*_]')` en `extrae178.py:14`, `extrae178_cadena.py:11` y
`extrae178_defA.py:10` (medido con `grep -n 'LIMPIA'`) **borra el `_` de todo slug que registra**,
mientras el propio `TOK`/`IZQ` del mismo fichero declara `_`… **no legal**: el carácter ausente de
`[A-Za-z0-9._-]` es precisamente `_`. **Ésa es la contradicción.**
**Población, medida antes de sellar:** `flechas_crudas178_defA.tsv` = **317** filas de datos,
**0 con `_`** (`awk 'NR>1' … | grep -c '_'`); `flechas_crudas178.tsv` = **98**;
`pares_unicos178.tsv` = **46** pares. **Cota superior del recobro: 204 de 2.578 líneas con flecha
contienen un `_` en algún sitio de la línea.** Sobre el corpus de 9 ficheros, **564 slugs distintos
existen sólo bajo la `LIMPIA` reparada**; sobre `censo_total.txt` (**2.157** slugs, `wc -l`) la 185
midió **119**.
**MÉTRICA DECLARADA: recuento de filas de la re-extracción cuyo `izq` o `der` contiene `_` y NO
aparece en el corpus extraído con la `LIMPIA` vieja.**
**COTA: ACIERTO si ≥ 10 filas recuperan un slug con `_` que hoy no existe en el corpus Y se publica
cuántas filas de `pares_unicos178.tsv` cambian.**
🔴 **Perdible, y por DOS vías opuestas, que es lo que la hace interesante:** (a) los 204 `_` pueden
estar **fuera de los slugs** —en prosa, en `snake_case` de nombres de fichero, en `p185-versiones`—
y el recobro ser < 10; (b) **`_` es también énfasis markdown**, que es exactamente por lo que
`LIMPIA` lo borra, así que la reparación puede **FABRICAR** slugs donde había `_texto_`. **Si (b)
domina, la nominación 2 de esta KB está equivocada y el borrado era correcto.**
**Cero red.**

### `186-P3` — Nominación 3: **un detector de MODO GRAMATICAL para el canal README** (`Patrón 463`)
Hoy hay **un** caso medido (`travel-bot`, README: *«Suggested `LICENSE`: MIT»*).
**Desviación declarada respecto de la nominación, y por qué:** la nominación pedía barrer *«≥ 100
slugs del censo SIN fichero de concesión»*, lo que exige **una sonda de concesión por slug antes de
empezar** (la 185 gastó 22 sondas en UN slug). Se invierte el orden: **se barre el README de ≥ 120
slugs del censo y sólo se sondea la concesión de los que salgan PROPOSITIVOS.** Misma pregunta,
orden de magnitud menos red.
**Población: `censo_total.txt`, 2.157 slugs (`wc -l`).**
**MÉTRICA DECLARADA: recuento de slugs DISTINTOS cuyo README menciona una licencia en modo
PROPOSITIVO (`suggested`, `recommended`, `choose a license`, `add a license`, `TODO`) frente a
DECLARATIVO (`licensed under`, `released under`, `This project is licensed`).**
**COTA: ACIERTO si se barren ≥ 120 READMEs Y ≥ 3 slugs DISTINTOS salen PROPOSITIVOS.**
🔴 **Perdible:** la tasa puede ser ~0 y `travel-bot` una rareza — y entonces `Patrón 463` describe
**un caso**, no un canal. 🔴 **Y `184-D3` queda armado de antemano: si el barrido devuelve 0 % o
100 % de READMEs alcanzables, se audita el barrido ANTES de escribir el titular.**
**Red: ~120–300 peticiones a `raw.githubusercontent.com`.**

### `186-P4` — ¿Es **174** la población verdadera de celdas CC, o el ensanchado sigue encontrando más?
La 185 midió **172** con el patrón de la 184 y publicó que la población verdadera **es 174**, porque
el patrón no casa `CC BY` (con espacio). **Eso es un punto estimado, no una medición del ensanchado.**
**Población, leída corriendo el instrumento viejo (`185-D2`): 172 celdas, 15 formas.** Las 9 grafías
rotas que publicó `185-P3` están en `compose/code/p185-versiones/grafias185.tsv` (`ls` verificado).
**MÉTRICA DECLARADA: recuento de celdas de `censo_cc186.tsv` con el patrón ensanchado (espacio,
minúsculas, y las 9 grafías publicadas).**
**COTA: ACIERTO si el censo ensanchado devuelve EXACTAMENTE 174 celdas** ⇒ la estimación de la 185
era correcta y la población queda **cerrada**; **y las 4 celdas `CCBY` quedan escritas con su
`fichero:linea` corregido.**
🔴 **Perdible, y es la hipótesis que me creo al revés:** si devuelve **> 174**, la estimación de la
185 tenía **su propio punto ciego** — el mismo error anidado por tercera vez (la 184 lo tuvo con el
censo, la 185 con `CC BY`) — y arreglar el censo con el número 174 publicaría otra corrección
incompleta.
**Cero red.**

### `186-P5` — 🥇 **LA COMPARATIVA: el agotamiento del canal GLOBAL de descubrimiento, ¿es de la CONSULTA o del CAMPO?**
`185-P5` hizo este movimiento en el canal **regulatorio** y ganó: el cero era de la consulta.
**Se repite el movimiento en el canal de DESCUBRIMIENTO**, que lleva 14 pasadas dando casi-cero
(`185-P4`: **24 de 26 ya en censo, 92,3 %**).
- **canal A** = las **4 consultas globales mandadas**, literales;
- **canal B** = las mismas 4 intenciones preguntadas por **ARTEFACTO CURADO** (listas `awesome`,
  catálogos de servidores MCP, `topics` de GitHub), no por superlativo.

**MÉTRICA DECLARADA: slugs NUEVOS para `censo_total.txt` (2.157) más todo slug citado en el corpus.**
**COTA: ACIERTO si el canal B nombra ≥ 2 repositorios NUEVOS para el censo que el canal A NO
devuelve.**
🔴 **Perdible, y es el punto:** si B devuelve **los mismos roundups ya censados**, entonces **el
CAMPO está agotado para esta KB** y catorce pasadas culpando a la consulta están equivocadas. **Ése
es el resultado más valioso de los dos, y el que no quiero.**
**Red: 4 consultas globales mandadas + ~4–6 del canal B.**

### `186-P6` — El canal **REGIONAL de repos**, 32.ª saturación, sellada como **UMBRAL y no como cero**
Nominación 6 de la 185, aplicada al pie de la letra: *«la cota de saturación al 100 % ya se perdió
dos veces y debería sellarse como umbral, no como cero»*.
**MÉTRICA DECLARADA: idéntica a `186-P5` (slugs nuevos para el censo de 2.157 + corpus).**
**COTA: ACIERTO si ≤ 1 slug nuevo para el censo sale de las 4 consultas regionales mandadas.**
🔴 **Perdible:** `185-P4` perdió su equivalente global con **2 de 26**. Un solo hallazgo regional de
más y esta cota cae.
**Red: las 4 consultas regionales mandadas.**

---

**Resumen del sobre:** **6 cotas, 6 perdibles declaradas (una de ellas perdible por DOS vías
opuestas, `186-P2`), 1 comparativa (`186-P5`), 3 con red.**
**MÉTRICA DECLARADA EN LAS 6** (`185-D3`), y en `186-P1` se declara además **por qué la métrica
jubilada es aquí la correcta y por qué la vigente es insensible**.
**Población medida antes de sellar en las 6**, con el comando al lado.
**Control de fidelidad LEÍDO corriendo los dos instrumentos viejos** (`185-D2`), **8 rutas
comprobadas con `ls`** (`184-D1`), **dos clases casi-universales tachadas** (`ND` al 100 %, `CC0` al
63,3 %) antes de que ninguna cota se apoyara en ellas (`184-D6`).
