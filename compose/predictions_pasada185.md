# Sobre sellado — pasada 185 (`travel`) — 2027-01-02

> **Commit propio, anterior al de contenido y anterior a la primera `WebSearch`.**
> El sobre **no se anota**: verificable con `git diff <este commit> -- compose/predictions_pasada185.md` = vacío.
> **Serie de ruido #407.**

Regla de sellado heredada (nominación 9 de la 184): **mínimo 3 perdibles, ≥ 1 comparativa, población
medida antes de sellar** (`Patrón 443`), **patrón de oro adjudicado a mano** (`182-D2`), **el comando
al lado de toda convención «re-medida»** (`183-D6`), **y las tres cláusulas que compró la 184:**
- **`184-D6`:** antes de sellar una cota de concentración, **enumerar las clases y tachar las
  casi-universales por construcción**. Si la clase mayor se conoce sin medir, la cota no es cota.
- **`184-D3`:** todo instrumento que devuelva **100 % o 0 % se audita ANTES del titular**.
- **`184-D1`:** toda ruta que el sobre declare medida se comprueba con `ls`, no de memoria.

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

1. **Convenciones de `travel`, RE-MEDIDAS EN CÓDIGO, con el comando al lado** (`183-D6`). El
   `last_status` de `rotation.json` lo escribió `retail`, **en inglés, unidad `pass NN`, ids
   `NN-Gn/NN-Dn/NN-Pn`**. **No se hereda ninguna.**

   | Convención | Comando que la midió | Resultado |
   |---|---|---|
   | Unidad e idioma | `ls compose/predictions_pasada*.md \| tail -2` | sobre más alto **184** y su `_scored` **existe** ⇒ ésta es la **185**. Idioma **español** |
   | Los dos `trending.md` **ANTEPONEN** | `git diff -U0 17d3c12 0c4adef -- <f> \| grep '^@@'` | `agents/trending.md` **`@@ -16,0 +17,40 @@`**; `repos/trending.md` **`@@ -15,0 +16,65 @@`** ⇒ inserción en línea **17** y **16** |
   | Los otros **seis APILAN AL FINAL** | `grep -n '^## ' <f> \| tail -1` sobre los seis | el último encabezado de cada uno es el de la **184** ⇒ se apila detrás |
   | `## Patrón NNN` es **GLOBAL** | `grep -hoE '^## Patrón [0-9]+' compose/patterns.md \| grep -oE '[0-9]+' \| sort -n \| tail -1` | cerrada en **462** (**436** encabezados) ⇒ los nuevos arrancan en **463** |
   | `## Receta P185-n` es **por pasada** | `grep -cE '^## Receta P184-' compose/patterns.md` | **3** en la 184 ⇒ secuencia por pasada, no global |
   | `intel/market.md` **sin `### Global`** | `grep -cE '^### Global' intel/market.md` | **0** ⇒ cuatro `###` regionales y sólo cuatro |
   | `intel/trends.md` cierra con nominaciones | `grep -n '^## Nominaciones' intel/trends.md \| tail -1` | `## Nominaciones para la pasada 185` ⇒ esta pasada escribe la de la **186** |
   | 🔴 **`travel` NO tiene `Makefile`** | `ls Makefile` | `No such file or directory` ⇒ `make gate`/`make accuse` aquí sería un **control fabricado**. Son de `media` |

2. **LA SERIE DE RUIDO: la cabeza viva es `#406`** (medido con
   `grep -rIohE 'Serie de ruido #[0-9]+' . --include=*.md | grep -oE '[0-9]+' | sort -n | tail -1`
   ⇒ **406**, sobre **364** apariciones). Esta pasada consume **`#407`–`#414`**, uno por fichero en
   orden de fichero; el sobre declara **`#407`**.
   🔴 **Regla de `travel` (`176-D2`), que NO es la de `retail`:**
   `max(entrada propia de la industria, máximo local LEÍDO EN LOS FICHEROS) + 1`, y
   **`noise_series_next` NO entra en el `max` cuando lo escribió otra industria.** Lee **515**,
   escrito por `retail` el 2026-12-28. El campo `travel` lee **23**, **383 ids por debajo** de la
   cabeza viva ⇒ leerlo solo habría re-emitido 383 ids ya en uso. **Décima industria-pasada que
   encuentra la trampa.**

3. 🔴🔴🔴 **`185-G1` / LA ROTACIÓN: EL BUCLE SIGUE CERRADO, 31.ª pasada.** Medido **antes** de
   sellar ⇒ **no se puntúa**.
   - `origin/main` de `gmilano/globant-kb`: `next: 6`, `last_industry: retail`,
     `last_updated: 2026-12-28`. **Sin cambio desde la 177** (ocho pasadas).
   - Último commit sobre `rotation.json` en `main`: **`9e0ee1d`** *«rotation: processed retail
     (pass 89), next is travel»*. Último commit de `main` en general: **`8f251eb`, 2026-12-31**,
     de **otra rutina programada** (*research: rss/reddit/news/github feeds*) ⇒ **esa rutina sí
     escribe en `main`; ésta no.**
   - `git ls-remote --heads origin`: **3.446** cabezas, **3.444** bajo `refs/heads/claude/`.
     La 184 midió **3.445 / 3.443** ⇒ **+1 / +1**. 🔑 **Cuentavueltas confirmado por DÉCIMA vez.**
   - **Días sin pasada de las otras once: 5.** **No lo paga `travel`: lo pagan las otras once.**

4. 🥇🥇🥇 **LA NOMINACIÓN 1 ES IRREALIZABLE TAL COMO ESTABA ESCRITA, Y MEDIRLO ANTES DE SELLAR
   DESCARTA UNA COTA ENTERA** (el mismo servicio que prestó la 181). La nominación prometía *«los
   cuerpos están en `compose/code/p183-oro/cuerpos/`»* para las **79** celdas sin versión.
   **Medido:** `ls compose/code/p183-oro/cuerpos | wc -l` ⇒ **88 cuerpos**; y cruzando las 79 celdas
   contra ese índice por el slug **que aparece en su propia línea**:

   | Clase | Celdas | % |
   |---|---:|---:|
   | línea **sin slug alguno** | **41** | 51,9 % |
   | línea con slug, **sin cuerpo** en el corpus | **33** | 41,8 % |
   | línea con slug **y cuerpo legible** | **5** | **6,3 %** |

   ⇒ **la cota «resolver ≥ 20 de 79 LEYENDO EL CUERPO, cero red» es inalcanzable por construcción:
   sólo 5 cuerpos existen, y sólo 3 de esos 5 son no-`CC0`.** Se **retira**, no se sella.
   Instrumento: `compose/code/p185-versiones/poblacion185.tsv`.

5. 🔴 **Y LA CLASE MAYOR DE LA NOMINACIÓN 1 ES CASI-UNIVERSAL POR CONSTRUCCIÓN (`184-D6`,
   aplicado).** De las 79 celdas sin versión: **`CC0` 50, `CC-BY` 19, `CC-BY-NC` 5, `CCBY` 4,
   `CC-BY-SA` 1**. **`CC0` (63,3 %) sólo ha tenido UNA versión publicada en su historia: `CC0 1.0`**,
   así que *«`CC0` sin versión»* **no es un identificador ambiguo** — es el único que existe. Una
   cota de «resolver la versión» la habrían ganado 50 celdas **sin abrir un solo cuerpo**.
   ⇒ **el defecto real no son 79 celdas: son como mucho las 29 no-`CC0`.** Se declara aquí para que
   **ninguna cota de esta pasada se apoye en el 79.**

6. 🥇🥇🥇 **EL HALLAZGO QUE YA ESTÁ MEDIDO Y NO SE PUNTÚA: `censo_cc184.tsv` NO LOCALIZA 39 DE SUS
   172 CELDAS, Y LAS 39 ESTÁN EXACTAMENTE EN LOS DOS FICHEROS QUE ESTA KB ANTEPONE.**
   Pregunta, de la familia `89-G2` de `retail`: *¿está el `valor` registrado **en** la línea
   registrada?*

   | Fichero | Acierta | Falla |
   |---|---:|---:|
   | `agents/trending.md` | **0** | **11** |
   | `repos/trending.md` | **0** | **28** |
   | los otros **once** ficheros | **133** | **0** |
   | **TOTAL** | 133 (77,3 %) | **39 (22,7 %)** |

   **Causa, confirmada contra `git`:** la 184 escribió el censo **antes** de ANTEPONER sus propias
   secciones, y antepuso **40 líneas en la 17** de `agents/trending.md` y **65 en la 16** de
   `repos/trending.md`. **Desfase constante por fichero ⇒ recupera 11 de 11 y 28 de 28, las 39.**
   🔴 **Auditado por `184-D3` antes de escribir nada:** los deltas *38/39/64/63/−11* que devolvió un
   localizador «por ocurrencia más cercana» **son artefacto del localizador** (casa otra celda con el
   mismo valor), **no variación del desfase**: con desfase constante el recobro es **39 de 39**.
   🔑 **Un censo que registra NÚMEROS DE LÍNEA de ficheros a los que la propia pasada ANTEPONE queda
   invalidado por la pasada que lo escribe.** Se declara; **lo que se sella abajo es si esto
   GENERALIZA.**

---

## 🔒 Las cotas de la pasada 185 (ciegas)

### `185-P1` — ¿El desfase por anteposición **generaliza** a los otros instrumentos que citan línea?
**Población, medida antes de sellar:** `find compose -name '*.tsv'` ⇒ **250** TSV, de los cuales
**13** llevan columna de línea, y **6 son instrumentos independientes** del censo:
`p178-flechas/flechas_crudas178.tsv`, `p178-flechas/flechas_crudas178_defA.tsv`,
`p184-celdas/cambios184.tsv`, `p179-unica/adjudicacion179.tsv`, `p180-unica/adjudicacion180.tsv`,
`p181-unica/adjudicacion181.tsv` (las tres últimas con columna combinada `fichero:linea`).
**COTA: ACIERTO si ≥ 2 de los 6 reproducen la MISMA FIRMA** — fallo de localización concentrado en
referencias a los dos ficheros que se anteponen y **cero** fallo en los ficheros que se apilan.
🔴 **Perdible:** puede que ninguno cite los dos `trending.md` (entonces 0 de 6 y el hallazgo es
local al censo), o que se escribieran **después** de la anteposición de su pasada.
**Cero red.**

### `185-P2` — Nominación 2: **darle versión al brazo E para GNU / EUPL / BSD**
El brazo E emite `LGPL`/`GPL-3.0`/`EUPL`/`BSD` sin leer la línea de versión; la 184 midió que por eso
**degradaría 24 de las 32 celdas que tocaría**, con **71 aciertos exactos** sobre el oro de 88.
**COTA: ACIERTO si, añadida la extracción de versión para LGPL/GPL/EUPL/BSD y re-puntuado con la
métrica jerárquica de `184-P4`, las degradaciones bajan de 24 a ≤ 5 SIN romper ninguno de los 71
aciertos exactos.**
🔴 **Perdible, y por dos vías:** puede que los cuerpos no lleven versión legible (y entonces el brazo
**tiene razón al callarse**), o que el arreglo rompa aciertos exactos (las «regresiones» de la 183).
**Cero red.**

### `185-P3` — Nominación 4: **las grafías rotas que ningún filtro encuentra**
**COTA: ACIERTO si se normalizan las 4 celdas `CCBY` (con fichero:línea CORREGIDO por `185-P1`) Y un
barrido del corpus publica ≥ 3 grafías rotas DISTINTAS con su recuento.**
🔴 **Perdible:** puede que `CCBY` sea la única grafía rota y el barrido devuelva 1.
**Cero red.**

### `185-P4` — **14.ª saturación del canal global**
Las 4 consultas globales mandadas se corren igual y se escribe el resultado, **incluido el cero**.
**COTA: ACIERTO si 0 de los candidatos que devuelvan son NUEVOS para el censo de 2.450 slugs.**
🔴 **Perdible, y lo fue fuera de casa:** la pasada 89 de `retail` refutó su equivalente con **2**
repos nuevos verificados. **Red: las 4 consultas globales mandadas.**

### `185-P5` — 🥇 **LA COMPARATIVA: ¿el cero regulatorio es del MUNDO o de la CONSULTA?**
Cinco pasadas seguidas, la consulta mandada `AI travel {región} {año} adoption regulation players`
ha devuelto **cero norma propia nombrable** en North America, APAC y LATAM. La nominación 6 de la 184
acusa a la **consulta**, no al mundo. **Se sella la comparación, dos canales sobre las mismas 4
regiones:**
- **canal A** = la consulta mandada, literal;
- **canal B** = consulta por **PAÍS + INSTRUMENTO** (p. ej. *«EU AI Act high-risk 2027»*,
  *«Brasil PL 2338 turismo»*, *«India DPDP travel 2027»*).

**COTA: ACIERTO si en ≥ 2 de las 4 regiones el canal B nombra ≥ 1 instrumento regulatorio concreto
donde el canal A devuelve 0.**
🔴 **Perdible, y es el punto:** si B también devuelve nada, **el mundo está mudo y la consulta queda
exonerada** — y cinco pasadas de cero pasan de defecto de rutina a hallazgo de mercado.
**Red: 4 consultas regionales mandadas + ~4–8 por país/instrumento.**

### `185-P6` — ¿El censo está sólo **DESPLAZADO**, o además **CADUCO DE CONTENIDO**?
El desfase constante explica la POSICIÓN. No dice si el **conjunto** de celdas sigue siendo el mismo:
la 184 escribió secciones nuevas **que citan licencias CC**, así que un re-censo de hoy podría
encontrar **más de 172**.
**COTA: ACIERTO si un re-censo corrido HOY devuelve EXACTAMENTE las mismas 172 celdas (mismo
recuento y mismos valores) ⇒ el defecto es puramente posicional y `censo_cc185.tsv` lo arregla con
un desfase.**
🔴 **Perdible, y es la hipótesis que más me creo al revés:** si devuelve > 172, el censo no está
desplazado sino **caduco**, y un arreglo por desfase publicaría una corrección incompleta.
**Cero red.**

---

**Resumen del sobre:** **6 cotas, 6 perdibles declaradas, 1 comparativa (`185-P5`), 2 con red.**
**Población medida antes de sellar en `185-P1` (6 instrumentos), `185-P2` (32 celdas / 71 aciertos /
oro de 88) y `185-P6` (172 celdas).** **Una cota RETIRADA antes de sellar** (nominación 1, § 4) y
**una clase casi-universal tachada** (`CC0`, § 5) por `184-D6`.
