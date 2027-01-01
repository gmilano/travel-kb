---
industry: travel
region: Global
updated: 2027-01-01
---

# 🧮 Marcador — pasada 165 (travel)

**Sobre sellado en `3f1de2f`, ANTES de la primera `WebSearch`. Contenido en `0752128`.
Este marcador es commit aparte y posterior a la medición. El sobre NO fue anotado**
(`git diff 3f1de2f -- compose/predictions_pasada165.md` = vacío, verificado).

## Resultado: 2 ACIERTO · 4 REFUTADA — y el pase lo pagan las refutadas

| Cota | Veredicto | Medido | Cota sellada |
|---|---|---|---|
| `165-P1` canal regional de código | ❌ **REFUTADA** | **1 de 4 regiones** (sólo APAC) | ≥ 2 regiones |
| `165-P2` globales no agotadas *con piso* | ❌ **REFUTADA** | **0** repos ≥ 50★ y push ≤ 12 m ausentes del censo | ≥ 2 |
| `165-P3` salud de lo que la KB recomienda | ❌ **REFUTADA** | **0 de 20** fallan el piso | ≥ 6 fallan |
| `165-P4` nombres viejos en filas editables | ✅ **ACIERTO** | **27 de 27** (405 líneas editables / 172 en trending) | ≥ 15 |
| `165-P5` salud de los destinos canónicos | ✅ **ACIERTO** | **8 de 27** archivados o parados > 24 m | ≥ 3 |
| `165-P6` corpus LATAM en es/pt | ❌ **REFUTADA** | **0** repos es/pt, **0** concesiones en es/pt | ≥ 5 y ≥ 1 |

🔑 **2 de 6 y es el mejor pase de los últimos cinco. Conviene decir por qué.**

- **`165-P3` es la refutación que más corrige a esta KB.** Se selló esperando que ≥ 6 de 20
  recomendaciones de cabecera fallaran el piso de salud. **Fallaron 0.** Todas ≥ 96★, todas con
  push en los últimos cuatro meses. **El relato pesimista que las pasadas 160-164 construyeron
  —demos de 0★, superlativos caducados, nombres muertos— describe la cola histórica y los ficheros
  de instrumento, NO lo que este repositorio recomienda primero.** `Patrón 405` no se aplica hacia
  atrás a las tablas de cabecera, y haberlo supuesto era injusto con el catálogo.
- **`165-P2` refutada cierra una pregunta abierta desde la 164.** `164-P6` dio **6** repos con la
  misma pregunta **sin piso de salud**; con piso da **0**. Las dos medidas son compatibles y sólo
  una es accionable: **el canal global produce repositorios, no produce repositorios
  recomendables.** Se publica el cero.
- **`165-P1` refutada, pero el falsador pedía concluir de más.** El sobre decía que 0-1 regiones
  ⇒ *«el canal regional de CÓDIGO no existe»*. **Eso sería un error**: la región que acertó (APAC)
  lo hizo con la consulta en **chino/japonés**, y ocho pasadas de consulta regional **en inglés** no
  habían encontrado nunca `TuniuCorp/AIGC-Agents`. **Veredicto corregido y declarado: muerto el
  canal regional en inglés; sin medir el canal en idioma local salvo en APAC, donde acertó a la
  primera.** 🔑 **Un falsador sellado también puede estar mal redactado, y decirlo es parte del
  marcador — no se reescribe el sobre, se anota aquí.**
- **Los dos ACIERTOS se cumplieron a 1,8× y 2,7× su cota y discriminaron poco**, que es la lección
  que `retail` p89 y travel 164 ya compraron. `165-P4` (27 de 27) estaba puesta donde casi no podía
  fallar. **Lo valioso de `165-P5` no fue cumplir la cota sino lo que la medición impidió hacer:
  aplicar la nominación 1 a secas.**
- **Y lo más caro del pase no es ninguna cota:** la **escisión de `apache/ofbiz`** salió de mirar
  *por qué* el buscador recomendaba un ERP que no cuadraba, no de ninguna de las seis preguntas.

## Defectos de esta pasada (4), tres impresos por un control antes de publicar nada

- **`165-D1` (el que más habría ensuciado).** La primera medición de pertenencia al censo contó
  **mis propios ficheros de instrumento**: `compose/code/p165-canal/cand165.txt` y compañía ya
  contenían los slugs, así que *«¿está este repo en la KB?»* devolvió **2 citas para repos
  ausentes**. **Es `164-D3` exacto, en su tercera encarnación: preguntar al corpus que es la SALIDA
  del propio proceso.** Corregido con `--exclude-dir=p165-canal` y re-medido; **los tres ausentes
  reales dan 0, no 2.**
- **`165-D2`.** El detector de «cabecera usada como dato» marcó **3 de 651** filas como defecto.
  **Las tres son legítimas**: son tablas **transpuestas** donde `| Licencia | valor | valor |` es
  una fila de atributo, no una cabecera. 🔑 **El detector no distingue una tabla transpuesta de una
  cabecera huérfana, y publicar su salida como «3 defectos» habría inventado tres defectos.** Se
  publican como **falsos positivos declarados**, no como hallazgo.
- **`165-D3`.** La cuenta de `apache/ofbiz` (421) **incluye las de `apache/ofbiz-framework` (153)
  por ser superstring.** Detectado al leer la salida, no al escribirla. **Se publica la proporción
  como hallazgo y la cifra exacta como no fiable**, en vez de publicar «421 citas independientes».
  Familia de `89-D4`: una cuenta en lenguaje confiado que mide otra cosa.
- **`165-D4`.** `git ls-remote` da **exit 0 sobre `Boosted-Chat/LFG`, `manasshete/checkout-auditor`
  y `anthonyrodrigues443/checkout-auditor`**, que son **nombres muertos**: GitHub redirige y
  `ls-remote` sigue la redirección **sin decirlo**. 🔴 **El canal que esta KB usa como prueba de
  existencia no distingue «existe» de «redirige desde un nombre muerto».** Es correcto para
  existencia e **inservible para canonicidad**; lo segundo exige el canal `hash:`.

## Límites de fuente, re-verificados hoy con control positivo y negativo

| Canal | Estado | Control |
|---|---|---|
| `git ls-remote <url> HEAD` | ✅ **Existencia** · 🔴 **NO canonicidad** (`165-D4`) | exit 0 `graphhopper` / exit ≠ 0 repo inventado |
| `gh api search/commits q=hash:<sha>` | ✅ **DISCRIMINA** | `a566952b…` → `LetsFG/LetsFG` (1); cadena resuelta en 3 saltos |
| `gh api search/repositories q=repo:` | ✅ Estrellas, `pushed_at`, **`archived`** · ⚠️ 422 ≠ ausencia | 422 en `Boosted-Chat/LFG` y `manasshete/…`, **los dos vivos** |
| API `license.spdx_id` | 🔴 **ASERCIÓN DE TERCERO, falló hoy** | `NOASSERTION` sobre la **MIT literal** de `LetsFG/LetsFG` |
| `raw.githubusercontent.com` + `-w '%{http_code}'` | ✅ **DISCRIMINA** | `graphhopper` → Apache-2.0 11.359 B / inventado → 0 de 16 grafías × 2 ramas |
| `curl -sI` | 🔴 **INSERVIBLE** (no usado) | Devuelve el 200 del CONNECT del proxy (`164-D0`) |
| `gh api repos/{slug}` | 🔴 **403** | «sessions are bound to their configured repositories» |
| `WebSearch` | ✅ | **13 consultas**: las 8 obligadas + 5 variantes de canal de código |
| `column` (binario) | 🔴 **no instalado** | — |

🔴 **Y `gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)` antes de poder empujar:
presupuestar ese paso.**

## Tokens inservibles que esta pasada añadiría si no se marcan

Un **renombre aplicado sin medir la salud del destino**; un **mapa de renombres leído como tabla y
no como instantánea fechada**; `ls-remote` **exit 0 como prueba de que el nombre es el canónico**;
el campo `license` de la API **como concesión**; una cuenta por `grep -o` **sin comprobar
superstrings**; la salida de un detector **publicada sin leer sus falsos positivos**; un **corpus
que incluye la propia salida del proceso** (tercera vez); y **`make <algo>` en un repositorio que
no tiene `Makefile`**.
