---
industry: travel
region: Global
updated: 2027-01-01
---

# 🔒 Sobre sellado — pasada 164 (travel)

**Sellado el 2027-01-01, ANTES de la primera `WebSearch` y ANTES de la primera edición de celda.**
Commit propio, anterior al de contenido. **Este sobre no se anota después.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, NO se puntúa como ciego)

**Sin `WebSearch` y sin editar ninguna celda.**

1. **Convenciones medidas en los ficheros de `travel`, no copiadas de `retail`.** Idioma **ESPAÑOL**.
   Unidad **`pasada NN`**, cerrada en **163**. **Seis ficheros APENDIZAN AL FINAL** (`agents/top.md`,
   `repos/foundations.md`, `verticals/solutions.md`, `intel/market.md`, `intel/trends.md`,
   `compose/patterns.md`); **los dos `trending.md` ANTEPONEN** — `agents/trending.md` en la **línea 17**,
   `repos/trending.md` en la **línea 16**. `intel/market.md` lleva `## Tamaño de mercado — pasada NN
   addendum: …` y `## Oportunidades por región — pasada NN (fecha): titular` con **CUATRO** `###`
   (North America, EMEA, APAC, LATAM), **sin `### Global`**, y cierra con `### 🔧 Higiene de esta pasada`.
   `intel/trends.md` lleva `## Añadido FECHA (pasada NN) — titular` y `## Nominaciones para la pasada NN+1`
   al final. `compose/patterns.md` lleva `## Patrón NNN` (**secuencia GLOBAL**, máximo medido hoy **400**)
   y `## Receta PNNN-n` (**ámbito de pasada**). Ids: `NN-Gn`, `NN-Dn`, `NN-Pn`; **no existen `NN-Fn` ni
   `NN-Rn` en travel**. 🔴 **`travel` NO tiene `Makefile`**: cualquier `make <algo>` aquí es un control
   fabricado.

2. **SERIE DE RUIDO: `travel` consume `#104`.** Correspondencia `pasada NN → #(NN−60)`, re-verificada:
   máximo local dentro del rótulo vivo `Serie de ruido #N` = **#103** (pasada 163). El campo
   `noise_series_by_industry.travel` lee **23** y `noise_series_next` **515**. 🔴 **La regla de flota
   `max(campo, máximo local) + 1` da aquí `#104` POR COINCIDENCIA, no por ser correcta**: si el campo
   hubiese leído 600 habría emitido `#601` y abandonado una serie densa que avanza de uno en uno.
   **En `travel` la serie se deriva del número de pasada, no del campo.**

3. **Canales discriminantes, con control POSITIVO Y NEGATIVO corridos en esta sesión antes del sello.**
   - `git ls-remote <url> HEAD` → **exit 0** (`graphhopper/graphhopper`, `894fdb32…`) /
     **exit 128** (`gmilano/no-existe-este-repo-164`). **DISCRIMINA.** Sin tubería: `163-D0` advierte que
     `… | head -2; echo $?` devuelve el código de `head` y da `0` siempre.
   - `gh api -X GET search/repositories -f q='repo:OWNER/NAME'` → **`total_count` 1** (`MobilityData/gtfs`,
     con `archived`, `fork`, `stargazers_count`, `pushed_at`, `license.spdx_id`) / **HTTP 422** para
     inexistente. **DISCRIMINA.**
   - `raw.githubusercontent.com` vía `curl -s -o /dev/null -w '%{http_code}'` → **200** (`LICENSE` de
     `MobilityData/gtfs`) / **404** (ruta inventada). **DISCRIMINA.**
   - 🔴 **`164-D0`, impreso por un control ANTES de tocar un dato: `curl -sI https://github.com` devuelve
     `HTTP/1.1 200 Connection Established`** — que es la respuesta del **proxy al CONNECT**, no el estado
     del recurso. El `curl -sI` que el prompt de ingesta manda para «verificar cada URL» **devuelve 200
     para cualquier cosa, incluido un 404**. Se usa `-o /dev/null -w '%{http_code}'` en toda la pasada.
     (En `retail` p89 este mismo canal daba 403; **ha cambiado de síntoma y el nuevo es PEOR, porque
     200 parece éxito.**)

4. **🔴 `164-G0` — LA ROTACIÓN ESTÁ ATASCADA Y ESTA PASADA NO PUEDE DESATASCARLA. Medido con `git`, cero
   red de análisis, ANTES del sello.** `rotation.json` en `main` de `gmilano/globant-kb` lee
   `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}`. `main` está en `8f251eb` y
   **la rama de esta sesión está en el MISMO commit**. El último commit de rotación en `main` es
   `9e0ee1d "rotation: processed retail (pass 89), next is travel"`. **`origin` tiene 3.421 ramas
   `claude/ecstatic-mccarthy-*`**, y cada pasada empuja su `rotation.json` a la SUYA, que nadie fusiona.
   **Consecuencia medida: `travel` es el índice 6 desde el 2026-12-28 y las pasadas 156–163 (ocho) se
   corrieron TODAS contra `travel`, siete de ellas el 2026-12-31.** La 163 cerró a las **00:06 UTC del
   2027-01-01**, 26 minutos antes de que disparase esta. **Esto es `156-D1`/`157` un nivel más abajo y
   sigue abierto: el arreglo no es otra pasada de ingesta, es fusionar la rama o dar permiso de empuje a
   `main`.** Se declara aquí para que NO se puntúe como hallazgo ciego de la 164.

## Cotas selladas (se puntúan; cada una con su falsador escrito)

### `164-P1` — 🥇🥇🥇 Nominación 1: un canal que VEA los cambios de nombre
Los 9 `VIVO_SIN_CANDIDATO` de `compose/code/p163-nocanon/canon163.tsv` se barren comparando su **HEAD**
contra el HEAD de **todos** los repositorios del mismo dueño (`user:<dueño>`, incluido `fork:true`) y, donde
el dueño no basta, contra candidatos por `<nombre> in:name`.
**COTA: ≥ 4 de los 9 reciben destino PROBADO por identidad de HEAD, de los cuales ≥ 3 NO son
`google/transit`.**
**FALSADOR: ≤ 3 con destino probado, o ≥ 2 de los 4 apoyados sólo en `google/transit`.**
⚠️ **Declarado: `google/transit` → `MobilityData/gtfs` (ambos HEAD `68a4380eff479acf29f8feaa48eb002706f1868c`)
ya quedó probado por el control positivo corrido ANTES de este sello. Por eso la cota exige 3 más.**

### `164-P2` — 🥇🥇 Nominación 2: probar el NOMBRE y probar la SALUD son dos preguntas (CERO RED)
Sobre las **15** filas `RENOMBRE_PROBADO` de `canon163.tsv`, leyendo las columnas `archived` y `pushed_at`
que la propia 163 ya había traído y **no usó en ninguna celda**.
**COTA: ≥ 4 de los 15 destinos están `archived=true` o con `pushed_at` anterior al 2026-01-01
(> 12 meses), y la 163 publicó al menos uno de ellos como «la corrección» sin marca.**
**FALSADOR: ≤ 3 cumplen, o ninguno fue publicado sin marca.**

### `164-P3` — 🔴 Nominación 4: la cota de la 163 manda REESCRIBIR una historia APPEND-ONLY (CERO RED)
La nominación 4 ordena «REESCRIBIR o BORRAR las 85» ocurrencias de «más estrellado» que no nombran conjunto.
Antes de obedecerla se mide **dónde viven** las 229.
**COTA: ≥ 100 de las 229 ocurrencias están dentro de los dos ficheros `trending.md`, que son
APPEND-ONLY — es decir, la cota de la nominación 4 pide, para la mayoría del problema, exactamente lo que
la convención de estos ficheros PROHÍBE.**
**FALSADOR: < 100 en los dos `trending.md`** (entonces la nominación es ejecutable como está escrita).

### `164-P4` — 🔴 Nominación 5: trazabilidad de las cifras de adopción (CERO RED)
**COTA: ≥ 4 de las cifras de adopción publicadas en `intel/market.md` desde la pasada 155 NO llevan, en su
propia prosa, QUÉ se preguntó y A QUIÉN.**
**FALSADOR: ≤ 3 sin pregunta ni población pegadas.**

### `164-P5` — Las 4 consultas REGIONALES mandadas siguen saturadas
**COTA: las 4 consultas por región (North America, EMEA, APAC, LATAM) devuelven CERO repositorios de
travel nuevos y verificables** (no presentes en los 2.046 slugs de `compose/code/p163-censo/censo163.tsv`,
con concesión leída de fichero). Sería la **séptima** saturación regional consecutiva.
**FALSADOR: ≥ 1 repositorio nuevo, de dominio travel, con concesión leída, desde una consulta regional.**

### `164-P6` — Las 4 consultas GLOBALES no están agotadas
**COTA: las 4 consultas globales devuelven ≥ 1 repositorio de DOMINIO TRAVEL, ausente del censo de 2.046
slugs, con concesión permisiva LEÍDA DEL FICHERO.**
**FALSADOR: 0 repositorios que cumplan las cuatro condiciones a la vez.**
🔴 **Regla sellada contra mí mismo: un repositorio con licencia verificada que NO es de travel (la 163
recibió 8 así) NO cuenta para esta cota y NO se escribe en `agents/top.md`. Rellenar con una concesión
verificada pegada sigue siendo rellenar.**

## Lo que esta pasada NO promete

- No promete tocar las 8 nominaciones. Las 3, 6 y 7 se ejecutan si queda presupuesto y se reportan como
  trabajo, **no como cota**.
- No promete licencia para `gmilano/travel-kb` (`162-G4`) ni los 8 dominios de regulador (`162-G2`):
  **son decisión del dueño, 20.ª pasada que se nombran.**
