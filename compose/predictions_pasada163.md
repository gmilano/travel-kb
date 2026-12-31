---
industry: travel
region: Global
updated: 2026-12-31
---

# 🔒 Sobre sellado — pasada 163 (travel)

**Sellado el 2026-12-31, ANTES de la primera `WebSearch` y ANTES de la primera edición de celda.**
Commit propio, anterior al de contenido. **Este sobre no se anota después.**

## ⚠️ Lo que YA estaba medido antes de sellar (declarado, no se puntúa como ciego)

**Sin `WebSearch` y sin editar ninguna celda.**

1. **Convenciones medidas en los ficheros de `travel`, no copiadas de `retail`.** Idioma **ESPAÑOL**.
   Unidad **`pasada NN`**, cerrada en **162**. **Seis ficheros APENDIZAN AL FINAL** (`agents/top.md`,
   `repos/foundations.md`, `verticals/solutions.md`, `intel/market.md`, `intel/trends.md`,
   `compose/patterns.md`); **los dos `trending.md` ANTEPONEN** — `agents/trending.md` en la **línea 17**,
   `repos/trending.md` en la **línea 16**. `intel/market.md` lleva
   `## Oportunidades por región — pasada NN (fecha): titular` con **CUATRO** `###` (North America, EMEA,
   APAC, LATAM), **sin `### Global`**, y cierra con `### 🔧 Higiene de esta pasada`. `intel/trends.md`
   lleva `## Añadido FECHA (pasada NN) — titular` y `## Nominaciones para la pasada NN+1` al final.
   `compose/patterns.md` lleva `## Patrón NNN` (**secuencia GLOBAL**, máximo **396**) y
   `## Receta PNNN-n` (**ámbito de pasada**). Ids: `NN-Gn`, `NN-Dn`, `NN-Pn`; **no existen `NN-Fn` ni
   `NN-Rn` en travel**. 🔴 **`travel` NO tiene `Makefile`**: cualquier `make <algo>` aquí es un control
   fabricado.

2. **SERIE DE RUIDO: `travel` consume `#103`.** Correspondencia medida y re-verificada hoy:
   `pasada NN → #(NN−60)`; máximo local DENTRO del rótulo vivo `Serie de ruido #N` = **#102** (pasada
   162), **un id POR PASADA repetido en los ocho entregables**. El campo
   `noise_series_by_industry.travel` lee **23** y `noise_series_next` **515**: 🔴 **los dos son
   inservibles aquí, y la regla de flota `max(campo, máximo local) + 1` sigue siendo ACTIVAMENTE DAÑINA
   en este corpus** (emitiría `#516` y abandonaría una serie densa que avanza de uno en uno).

3. **Los canales discriminantes, re-verificados en esta sesión con control positivo Y negativo.**
   - `git ls-remote` → **exit 0** (`graphhopper/graphhopper`) / **exit 128** (`gmilano/no-existe-este-repo-163`). **DISCRIMINA.**
     🔴 **`163-D0`, impreso por un control antes de tocar un dato: `git ls-remote ... | head -2; echo $?`
     devuelve el código de `head`, no el de git — es decir `0` SIEMPRE, también para un repo inexistente.**
     La primera corrida de este control dio `exit=0` para un repositorio que no existe. Se repitió sin
     tubería y dio 128. **Un control con tubería no es un control.**
   - `raw.githubusercontent.com` → **200** / **404**. **DISCRIMINA.**
   - `gh api search/repositories` → devuelve `archived`, `fork`, `stargazers_count`, `pushed_at`,
     `license.spdx_id`, `default_branch`. **`Patrón 394` reproducido**: sobre
     `Aadya2007/AI-Airport-Gate-Optimization-Simulator`, `total_count` es **0** sin `fork:true` y **1**
     con él.
   - 🔴 **`161-D1` se mantiene (18.ª pasada): `curl -s -o /dev/null -w '%{http_code}'` sobre
     `github.com` devuelve 403 para todo y NO discrimina.** Un 403 de este entorno no es ausencia.

4. 🔑 **EL HECHO NUEVO QUE HABILITA `163-P1`, medido antes de sellar y declarado:
   `gh api rate_limit` dice que `search` tiene un techo de `"limit":30` por minuto.**
   `compose/code/p162-renombre/resuelve_invisibles.sh` espera **`sleep 1`** entre consultas, es decir
   apunta a **~60/min, el DOBLE del techo medido**. Esto es una propiedad del entorno, no de los 24
   slugs: **no se puntúa**. Lo que se sella ciego es **qué le pasó a la clasificación** por esa causa.

## Las seis cotas

### `163-P1` 🥇🥇🥇 — LOS 24 `NO_CANON` NO SON RENOMBRES (nominación 2). **CIEGO.**

La 162 clasificó **24 slugs** como `NO_CANON` = *«resuelve por redirección; el nombre canónico NO es
legible»*. Entre ellos están **`All-Hands-AI/OpenHands`, `facebook/prophet`, `google/transit`,
`IBM/cap`, `webkul/hotelcommerce` y `amadeus4dev/amadeus-ruby`** — repositorios grandes, vivos y, hasta
donde cualquiera sabe, con el nombre que siempre tuvieron. **Una clase que contiene a `facebook/prophet`
como «nombre no canónico» está describiendo su propio instrumento, no el mundo.**

Taxonomía **SIN CAJÓN DE SASTRE**, cinco clases exhaustivas y excluyentes, cada una con su tamaño
publicado: `CANON` (está en el índice con ESE nombre) · `FORK` · `RENOMBRE_PROBADO` (identidad de HEAD,
`Patrón 395`) · `AUSENTE` (`ls-remote` 128) · `ERROR_API`.
🔴 **`ERROR_API` NO se excluye del denominador: cuenta como FALLO de la cota.** Ésa es la lección de
`retail` p89 y de `162-P6`, aplicada por adelantado en la construcción y no en la prosa.

- **(a)** Re-sondeados **de uno en uno, con espaciado ≥ 2,5 s** (≤ 24/min, bajo el techo de 30 medido) y
  **guarda de error explícita**, **≥ 15 de los 24** resultan **`CANON`** — vivos, con el nombre correcto,
  presentes en el índice de búsqueda. **No renombrados. La clase era un artefacto de cadencia.**
- **(b) La mitad que sello CONTRA MÍ MISMO:** **la clase no queda vacía**: **≥ 1 de los 24** es
  `RENOMBRE_PROBADO` o `AUSENTE` de verdad. Si los 24 vuelven `CANON`, (b) falla y lo que esta pasada
  descubre es peor de lo que predigo: **la 162 no midió nada de nada sobre esos 24.**

**Falsador:** < 15 `CANON`, **o** 24 `CANON`.

### `163-P2` 🥇🥇 — EL CENSO CON `fork:true` (nominación 1). **CIEGO.**

Cota heredada verbatim de la nominación 1 de la 162: el censo re-corrido con `fork:true` sobre el
catálogo entero **sube el total resuelto por encima de 1.980** (la 161 resolvió **1.940 de 1.992**) **y
aparecen ≥ 3 archivados que ninguna pasada ha visto.**

🔴 **Control obligatorio ANTES de leer el veredicto, porque el `fork:true` va dentro de un lote de 8
`repo:`**: se verifica en una consulta aparte que `fork:true` **sigue funcionando agrupado** (un lote
que contenga el fork conocido debe devolverlo). Si no funciona agrupado, la cota **no se puntúa** y se
dice que el instrumento no existía, en vez de publicar un número.

**Falsador:** ≤ 1.980 resueltos, **o** < 3 archivados nuevos.

### `163-P3` — Saturación regional, **20.ª**

Las **4 consultas regionales mandadas** (North America, EMEA, APAC, LATAM) devolverán **0 slugs de
`github.com` que no estén ya en los entregables**. **Declarada SEMI-VACUA**: 19 pasadas seguidas con el
mismo resultado la hacen propiedad del canal, no descubrimiento. Se corre entera igual, **con control
positivo y control negativo en la misma corrida**, porque el día que cambie hay que poder verlo.

### `163-P4` — El canal global, **6.ª consecutiva a cero**, con cláusula anti-padding

Las **4 consultas globales mandadas** devolverán **0 slugs de agente de viaje nuevos** y verificables.

**Cláusula anti-padding, sellada otra vez:** si aparece un repositorio **fuera del vertical** con
licencia verificada (`OpenHands`, `browser-use`, `langchain`, `strix` y familia), **NO se escribe fila
en `agents/top.md`**. **Rellenar con una licencia verificada al lado sigue siendo rellenar.**

**Falsador:** aparece ≥ 1 repositorio **del dominio de viaje**, vivo y con concesión leída de los bytes.

### `163-P5` — «EL MÁS ESTRELLADO» ES FALSO HOY (nominación 5). **CERO RED NUEVA. CIEGO.**

La 162 contó **77 ocurrencias de «el más estrellado»** y las dejó sin fechar. No son una cuestión de
formato: **son una afirmación comparativa que el propio censo de esta KB puede refutar.**

**Cota:** tomadas las ocurrencias que nombran un repositorio concreto dentro de un conjunto que esta KB
enumera, **≥ 50 % resultan FALSAS HOY o INDECIDIBLES con los datos de la propia KB** — el repositorio al
que llaman «el más estrellado» **no es el de más estrellas de su propio conjunto**, o el conjunto no
está definido en ninguna parte.

🔴 **Se publican POR SEPARADO** el recuento bruto (77), el recuento de afirmaciones comparativas con
conjunto nombrable, y cada clase descartada **con su tamaño**. **Sin clase residual: lo que no se puede
clasificar se nombra y se cuenta, no se mete en «otros».**

**Falsador:** < 50 % falsas o indecidibles.

### `163-P6` — `163-P1` ES UNA COMPUERTA SOBRE LA NOMINACIÓN 3, Y LA 162 LO PUSO AL REVÉS. **CIEGO.**

La nominación 3 de la 162 pide **escribir 192 celdas** (153 citas de `yealexchen/flyai` + 39 de
`google/transit`) con un sucesor, *«el destino está probado; falta escribirlo en las celdas»*. Pero
**ambos slugs están en la lista de los 24 `NO_CANON`**, y la nominación 2 — la que debía comprobar esa
lista — está **por debajo** de la 3 en prioridad.

**Cota:** **al menos uno de esos dos** repositorios resulta `CANON` o vivo bajo su propio nombre, es
decir **la nominación 3 pedía escribir en celdas un «sucesor» para un repositorio que no necesita
ninguno**. 🔑 **Una pasada que hubiera obedecido el orden de prioridades habría metido 192 errores
nuevos en 7 ficheros.**

**Falsador:** los dos están de verdad renombrados o muertos, y los dos repuntes eran correctos.

## Lo que esta pasada NO va a poder decidir (dicho antes, no después)

- **Los 8 dominios de regulador de 6 jurisdicciones** (`162-G2`). **18 pasadas sin fuente primaria. Es
  configuración de red, no investigación.**
- **La licencia del propio `gmilano/travel-kb`** (`162-G4`), que no publica concesión de ningún tipo.
  **Decisión del dueño**, enésima pasada.
- **Si las 4 consultas regionales mandadas deben sustituirse.** Lleva **19** pasadas a cero; la
  evidencia está, pero **cambiar el canal mandado es decisión del dueño, no mía.**
- **La tasa de archivado del catálogo entero** si `fork:true` no funciona agrupado: en ese caso se
  publica el fallo del instrumento, no un número.

## Compromiso, no predicción: `159-G1`

El sobre de la 162 declaró que si la fuente **`11.041 B / 6fd8d5f09ee1`** no se resolvía en la 162, **la
163 retira las 25 celdas o nombra la fuente, y no cabe una quinta nominación.** La 162 no la resolvió.
**Esta pasada ejecuta esa cláusula.** No se puntúa: es una deuda que vence, no una apuesta.
