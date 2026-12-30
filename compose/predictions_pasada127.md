# Sobre sellado — pasada 127 (`travel`)

**Commiteado ANTES de la primera búsqueda y de la primera lectura de red.** No se anota después
(se verifica con `git diff <este commit> -- compose/predictions_pasada127.md` = vacío).

## Convenciones MEDIDAS EN CÓDIGO esta pasada (no heredadas de `retail`)

Medidas sobre el árbol, no copiadas: idioma **castellano**; unidad **`pasada NN`** (la 126 cerró
en `b895077`). **CINCO ficheros APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); **los DOS `trending.md`
PREPEND** en la línea de la primera cabecera `## 2026-`; **`intel/market.md` lleva un bloque tras
CADA UNA de las cuatro cabeceras `### <Región>`** bajo `## Opportunities by region` **MÁS un
bloque al EOF** — y **no hay `### Global`**. Ids: **`127-Pn`** (cotas), **`127-Dn`** (defectos),
**`127-Mn`** (mediciones). 🔴 **En `travel` NO existen `NN-Gn` ni `NN-Fn` ni `NN-Rn`** (son de
`retail` y de `media`). `Patrón` es **secuencia GLOBAL** (la 126 cerró en **245** ⇒ esta abre en
**246**); las recetas son **`Receta P127-n`, por pasada**. **`travel` NO tiene `Makefile`:
`make gate` / `make accuse` serían un control FABRICADO.** Serie de ruido: **#67**, desde
`max(campo 23, máximo local LEÍDO 66) + 1` — **el campo de flota va 43 ids POR DEBAJO**.

## Composición contada ANTES de poner el bar (cero red, `127-M1`)

La nominación 1 ordena *«séllese el bar tras contar la distribución de bytes y de verbos»*. Hecho
en `compose/pasada127_composicion.py` sobre los **5 cuerpos guardados** en
`compose/pasada126_cuerpos/`, **sin clasificar ninguno**:

- Bytes: **433 / 1.074 / 1.590 / 2.425 / 6.876** (mediana 1.590).
- **Con verbo de otorgamiento: 1 de 5** (`LICENSE.template` de `TaskarCenterAtUW`, *«Permission is
  hereby granted»*).
- **Sólo puntero: 2 de 5** (`NOTICE` de `mustangproject`, *«You may obtain a copy… except in
  compliance»*; `NOTICE.md` de `openrouteservice`, *«is licensed under the…»*).
- **Ni verbo ni puntero: 2 de 5** (`NOTICE.md` de `TREK` = atribuciones de DATOS;
  `COPYRIGHT` de `odoo` = aviso de copyright desnudo).

🔑 **Esto NO se predice, se declara: ya está contado.** El bar de `127-P1` se pone por tanto
**sólo sobre las 29 filas `CONCESION`**, cuyos cuerpos todavía no se han leído. **Poner un bar
sobre los 5 sería puntuar un número que ya conozco** — que es exactamente el error que
`126-P3` cometió en la dirección contraria.

## Las cotas

| Cota | Bar sellado | Falsador |
|---|---|---|
| `127-P1` | de las **29** filas `CONCESION` de `pasada125_cardinalidad.tsv`, con la regla del VERBO DE OTORGAMIENTO **≥ 2 DEJAN de conceder** | 0 ó 1 |
| `127-P2` | parchear `familia()` a insensible a caja cambia **0 de 29** familias, **porque ya es insensible** (`re.I`) | ≥ 1 cambia |
| `127-P2b` | el riesgo real vive en matchers *ad hoc*: **≥ 3 instrumentos** de `compose/` comparan familias con un matcher SENSIBLE a caja | ≤ 2 |
| `127-P3` | **≥ 2 filas NUEVAS** (además de `liketrek/TREK`) traen obligaciones de ATRIBUCIÓN DE DATOS que ninguna celda de licencia recoge | ≤ 1 |
| `127-P4` | barriendo **≥ 30** filas publicadas, en **≥ 1** el mismo fichero de licencia existe en OTRA rama con LÍNEA DE TÍTULO DISTINTA (`Patrón 234`) | 0 |
| `127-P5` | las consultas regionales GENÉRICAS obligadas devuelven **0** repos nuevos (**13ª saturación**) | ≥ 1 |
| `127-P6` | las consultas PAÍS POR PAÍS (la pregunta CAMBIADA que ordena la nominación 5) cierran **≥ 2 de los 4** huecos regionales declarados con fuente institucional citable | ≤ 1 |
| `127-P7` | las consultas globales devuelven **≥ 1** repo de viaje nuevo y verificado (la 126 midió 0) | 0 |

## Mi predicción, escrita antes de medir

`127-P1` **ACIERTO** — `THIRD_PARTY_LICENSES` de `TelivityAI/haip` ya está marcado `DESCONOCIDA`
y un fichero de terceros agrega, no otorga. `127-P2` **ACIERTO** — leído el código, `por_titulo` y
`por_cuerpo` usan `re.I`; **la frase «hoy la caja de una letra es lo único que lo impide» describe
a `pasada126_caja.sh`, que compara con `case` de bash, NO al lector de producción.**
`127-P2b` **ACIERTO**. `127-P3` **REFUTADA** — sospecho que la atribución de datos es rara fuera de
los repos que empaquetan cartografía. `127-P4` **ACIERTO**. `127-P5` **ACIERTO** (y por eso no
mide). `127-P6` **REFUTADA** — tres pasadas declarando los mismos huecos sugiere que la fuente no
está en el canal, no que la consulta estuviera mal formulada. `127-P7` **REFUTADA**.

## 🔴 Cláusula de puerta

**`127-P5` es un control, no un hallazgo.** Si sale ACIERTO **no se cuenta como pasada productiva**:
la saturación regional genérica está medida doce veces y un bar que no puede fallar no mide nada.
**La pasada se juzga por `127-P1`, `127-P3`, `127-P4` y `127-P6`.**

## Límites de fuente que esta pasada DA POR MEDIDOS (no se re-prueban como hallazgo)

`curl` contra `github.com` es **403** (HEAD y GET) — **17ª pasada**; la existencia se confirma con
`gh api search/repositories` y el cuerpo con `raw.githubusercontent.com`. **Un 403 NO es un 404.**
`gh api repos/{slug}` es **403**. **`gmilano/travel-kb` necesita `add_repo(access:push)` antes del
push** — ya hecho al principio de esta pasada, 5ª consecutiva.
