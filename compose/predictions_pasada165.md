---
industry: travel
region: Global
updated: 2027-01-01
---

# 🔒 Sobre sellado — pasada 165 (travel)

**Sellado ANTES de la primera `WebSearch` de esta pasada.** Commit propio, anterior al de
contenido. **Este sobre no se anota**: las correcciones van al marcador
`compose/predictions_pasada165_scored.md`, que es commit aparte y posterior.

Lo leído antes de sellar es **sólo local y sin red**: `rotation.json`, los ocho ficheros de
contenido, el marcador de la 164 y los instrumentos `compose/code/p164-renombre/*.tsv`.
**Ninguna consulta de red corrió antes de este commit.**

## Contexto que el sobre asume (medido, no supuesto)

- **Serie de ruido:** el campo `travel` de `rotation.json` lee **23**; el máximo local leído en
  los ficheros es **#104**. Esta pasada publica **#105–#112**, uno por fichero de contenido.
  *(Regla de la flota, 4.ª vez que se aplica: `max(campo, máximo local LEÍDO) + 1`.)*
- **`164-G0` verificado hoy con `git` contra `origin`:** `main` de `gmilano/globant-kb` lee
  `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}` y `origin` tiene
  **3.421 ramas `claude/ecstatic-mccarthy-*`** sobre **3.423 cabezas totales**. **Esta es la
  10.ª pasada consecutiva de `travel` y las otras once industrias llevan cinco días sin tocarse.**
- **Mapa de renombres de la 164:** 27 pares probados por HEAD idéntico; **6 nombres viejos se
  citan SIN que el canónico aparezca en ningún sitio** (`IBM/cap` 16 citas, `craveup-oss/opensource-loyalty` 15,
  `jakehadar/gbfs-client` 11, `caiofelipe04/Roteiro-de-Viagem` 8, `travelswitch/farelens` 8,
  `aleccaputo/ski-lift` 3).

## Cotas

Cada cota lleva **falsador explícito**. `Patrón 405` (comprado por la 164 al séxtuplo): **toda
cota sobre «repositorios nuevos» lleva piso de ★ y ventana de `pushed_at`, o no se sella.**

| Id | Pregunta | Cota | Falsador |
|---|---|---|---|
| `165-P1` | ¿Existe un canal REGIONAL de código, o la redacción mandada es el problema? (nominación 6) | La variante que nombra el canal de código (`site:github.com`, `in:readme`, idioma local) devuelve **≥ 1 repositorio de travel ausente del censo, con ≥ 10 ★ y concesión leída del fichero, en ≥ 2 de las 4 regiones** | **0 ó 1 región.** Entonces se declara que **el canal regional de CÓDIGO no existe** y se deja de gastar 4 consultas por pasada en él |
| `165-P2` | ¿Las consultas GLOBALES siguen sin agotarse cuando se les pone piso de salud? | **≥ 2 repositorios** de travel ausentes del censo con **≥ 50 ★ Y `pushed_at` dentro de 12 meses** y concesión **leída del fichero** | **≤ 1.** Entonces la 164-P6 (6 repos, 0–26 ★) era un artefacto del piso ausente y el canal global también está agotado *para lo recomendable* |
| `165-P3` | ¿Qué parte de lo que esta KB YA recomienda pasaría su propio piso de salud? | De **20 repos muestreados** de `agents/top.md` y `repos/foundations.md`, **≥ 6 FALLAN** el piso (< 50 ★ ó parados > 12 meses ó archivados) | **≤ 5 fallan.** Entonces el catálogo está más sano de lo que la 164 sugiere y `Patrón 405` no aplica hacia atrás |
| `165-P4` | ¿Es ejecutable la nominación 1 sobre filas que RECOMIENDAN? (cero red) | **≥ 15 de los 27** nombres viejos aparecen en **≥ 1 fila editable que los recomienda** (fuera de los dos `trending.md`) | **≤ 14.** Entonces el grueso de las 617 citas vive en prosa histórica y la nominación 1 es más pequeña de lo que dice |
| `165-P5` | ¿Los DESTINOS canónicos están sanos, o esta KB arreglaría un nombre para apuntar a otro muerto? (cero red + `search/repositories`) | **≥ 3 de los 27 destinos** están **archivados ó parados > 24 meses** | **≤ 2.** Entonces renombrar es seguro por defecto y basta con el nombre |
| `165-P6` | ¿Existe corpus LATAM en volumen para medir el diccionario es/pt? (nominación 7 de la 163, disparó 0 de 12) | Una consulta de canal de código en español/portugués devuelve **≥ 5 repos de travel con README en es/pt**, y **≥ 1** declara concesión **en español o portugués** | **≤ 4 repos, ó 0 concesiones en es/pt.** Entonces el diccionario `verifica164.sh` no es medible con este corpus y se archiva |

## Lo que este sobre NO promete

- **No promete filas nuevas.** Si el piso de salud de `165-P2` deja el resultado en cero filas
  publicables, **se publica el cero y se dice por qué**. Rellenar con demos de 0 ★ con concesión
  verificada **sigue siendo relleno** (lección de `retail` p89 y de la 164).
- **No promete arreglar las 617 citas.** Promete medir (`165-P4`) si son arreglables **en filas
  que recomiendan**, y arreglar las **6** que no tienen el canónico en ningún sitio.
- **No toca los dos `trending.md` salvo para PREPONER** la sección fechada de la 165.

## Canales que esta pasada da por rotos antes de empezar (heredado, con control)

`curl -sI` (devuelve el 200 del CONNECT del proxy, `164-D0`) · `gh api repos/{slug}` (403) ·
`github.com` HTML (403 para todo) · un `422` de `q=repo:` como prueba de ausencia (`164-D1`) ·
una clase POSIX `[aá]` como «a o á» (`164-D2`) · `make <algo>` en un repositorio **sin `Makefile`**.
