---
industry: travel
region: Global
updated: 2027-01-01
---

# 🔒 Sobre sellado — pasada 166 (travel)

**Sellado ANTES de la primera `WebSearch` y antes de la primera consulta a
`search/repositories` o `search/commits` de esta pasada.** Commit propio, anterior al de
contenido. **Este sobre no se anota**: las correcciones van al marcador
`compose/predictions_pasada166_scored.md`, que es commit aparte y posterior.

**Red que SÍ corrió antes de este commit, declarada en lugar de omitida:** dos operaciones
`git` contra `origin` (`ls-remote --heads` sobre `gmilano/globant-kb` y un `fetch --depth=1`
de `main` para leer `rotation.json`), necesarias para re-verificar `165-G0`. **Cero
`WebSearch`, cero `search/repositories`, cero `search/commits`, cero `raw.githubusercontent`.**
Todo lo demás leído antes de sellar es local: los ocho ficheros de contenido, el sobre y el
marcador de la 165, y los instrumentos `compose/code/p164-renombre/*` y `compose/code/p165-canal/*`.

## Contexto que el sobre asume (medido hoy, no supuesto)

- **Convenciones de `travel` medidas en código, no heredadas de `retail`:** idioma **español**;
  unidad **`pasada NN`**, cerrada en **165** ⇒ ésta es la **166**. Los dos `trending.md`
  **ANTEPONEN** (`## YYYY-MM-DD — pasada NN: ...`) en la línea **17** (`agents`) y **16**
  (`repos`). Los otros seis ficheros **APILAN AL FINAL**: `agents/top.md`,
  `repos/foundations.md` y `verticals/solutions.md` como
  `## Añadido YYYY-MM-DD (pasada NN) — ...`; `compose/patterns.md` como
  `## Receta P{NN}-{n}`; `intel/trends.md` como `## Añadido ...` y cierra con
  `## Nominaciones para la pasada NN+1`; `intel/market.md` como
  `## Tamaño de mercado — pasada NN addendum: ...` + `## Oportunidades por región — pasada NN`
  con **CUATRO `###`** (North America, EMEA, APAC, LATAM), **sin `### Global`**, y cierra con
  `### 🔧 Higiene de esta pasada`. Ids: **`NN-Gn`, `NN-Dn`, `NN-Pn`** — **en `travel` no
  existen `NN-Fn` ni `NN-Rn`** (son de `media`).
- **Serie de ruido:** el campo `travel` de `rotation.json` lee **23**; el máximo local leído en
  los ficheros es **#112**. Esta pasada publica **#113–#120**, uno por fichero de contenido.
  *(Regla de la flota, 5.ª vez que se aplica aquí y 8.ª en la flota:
  `max(campo, máximo local LEÍDO EN LOS FICHEROS) + 1`. Leer el campo solo habría re-emitido
  89 ids ya en uso.)*
- **`165-G0` RE-VERIFICADO HOY, Y EL DIAGNÓSTICO DE LA 165 ERA INCOMPLETO.** `main` de
  `gmilano/globant-kb` tiene ahora **3.424 cabezas, de las cuales 3.422 son
  `claude/ecstatic-mccarthy-*`** (la 165 midió 3.423/3.421: **+1 en un día**). Pero el hecho
  nuevo es otro: **`main` NO está congelado** — su `HEAD` es `8f251eb`, del **2026-12-31 17:44**,
  *«research: rss/reddit/news/github feeds (scheduled)»*. **`main` recibe commits de OTRA rutina
  mientras el `rotation.json` de `main` sigue leyendo `{"next": 6, "last_industry": "retail",
  "last_updated": "2026-12-28"}`.** ⇒ La 165 escribió *«nadie fusiona»*; lo medido dice
  **«`main` está vivo y es la rama de ingesta la que nunca aterriza en él»**, que es una causa
  distinta y apunta a un arreglo distinto. Ésta es la **11.ª pasada consecutiva de `travel`**.
- **Poblaciones enumeradas hoy, sin red** (los falsadores de abajo las nombran):
  **2.377** slugs distintos citados en los ocho ficheros (el «censo»); **2.025** citados dentro
  de una **fila de tabla**; **1.856** citados en una fila de tabla de los **tres ficheros de
  catálogo** (`agents/top.md`, `repos/foundations.md`, `verticals/solutions.md`); **1.111**
  slugs distintos en `agents/top.md` sobre **2.963** filas de tabla; **27** destinos canónicos
  en `compose/code/p165-canal/dest27.txt`.
- **Piso de salud de esta pasada, fijado aquí para que no se mueva después:** un repositorio es
  *recomendable* si cumple **`archived == false` Y `stargazers_count >= 50` Y `pushed_at` dentro
  de los últimos 12 meses**. Es el mismo piso de la 165 **más `archived`**, que es justamente lo
  que `apache/ofbiz` burló.

## Las seis cotas

### `166-P1` — El mapa de 27 renombres es una instantánea, no una tabla
Nominación 1 de la 165 (🥇🥇🥇). Se pasan los **27 destinos canónicos** de `dest27.txt` por el
canal `search/commits q=hash:<HEAD>` y se cuenta **cuántos resuelven a un TERCER nombre**
(distinto del viejo y del que la 164 escribió como canónico).
- **ACIERTO si ≥ 2 de 27 resuelven a un tercer nombre.** Entonces el mapa se fecha como
  instantánea y **ningún nombre canónico se vuelve a escribir sin `archived` + `pushed_at` al lado**.
- **REFUTADA si 0 ó 1.** Entonces el mapa es estable y puede escribirse como tabla.
- 🔴 **Caso ya conocido y NO contable para la cota** (se midió en la 165, no en ésta):
  `manasshete/checkout-auditor` → `anthonyrodrigues443/unticked`. **La cota se mide sobre los 26
  restantes y necesita ≥ 2 entre ellos.**

### `166-P2` — La clase «archivado y citado como vivo» está sin medir y es grande
Nominación 2 de la 165 (🥇🥇). Se barre **`archived`** sobre los **1.856 slugs de fila de tabla
de los tres ficheros de catálogo** (población nombrada arriba; **no** sobre los 2.377 del censo:
el límite de 30 consultas/minuto de la API de búsqueda no permite barrer 2.377 en una pasada, y
sellar una cota que no se puede ejecutar es peor que sellar una más chica).
- **ACIERTO si ≥ 10 de los barridos son `archived: true`.**
- **REFUTADA si ≤ 9.**
- **Se declarará en el marcador cuántos de los 1.856 se barrieron de verdad.** Si se barren
  menos de 300, **la cota se declara NO MEDIBLE en lugar de ACIERTO o REFUTADA**: un barrido
  parcial que alcanza la cota no prueba la cota, sólo prueba el parcial.
- 🔴 **`curl`, `ls-remote` y el campo `license` NO sirven aquí: los tres aprueban
  `apache/ofbiz`, que lleva 6,7 años archivado.**

### `166-P3` — El canal regional de CÓDIGO en idioma local existe fuera de APAC
Nominación 3 de la 165 (🥇). Se separan formalmente las consultas regionales en dos canales:
**(a)** las 4 mandadas de **regulación y jugadores** en inglés, y **(b)** 4 consultas nuevas de
**código en idioma local** — **zh/ja** para APAC, **es/pt** para LATAM, **de/fr** para EMEA, e
inglés para North America (que es su idioma local).
- **ACIERTO si ≥ 2 de las 3 regiones no anglófonas** (EMEA, APAC, LATAM) producen **al menos un
  repositorio ausente del censo de 2.377 que cumpla el piso de salud** de arriba.
- **REFUTADA si ≤ 1.**
- 🔑 **Lo que este falsador NO puede concluir, escrito antes de verlo** (lección de `165-P1`,
  cuyo falsador pedía concluir de más): un 0 aquí **no** dice que el canal no exista. Dice que
  **estas ocho consultas, con este piso, en este entorno, no lo encontraron.** APAC ya acertó a
  la primera en chino/japonés en la 165; **lo que se mide es si eso se repite, no si es posible.**

### `166-P4` — `agents/top.md` admite dos concesiones distintas para el mismo repositorio
Nominación 4 de la 165 (🔴). **Cero red.** Para cada uno de los **1.111** slugs de
`agents/top.md` se recogen todas las afirmaciones de licencia de sus filas y se normalizan
(minúsculas, sin `**`, sin paréntesis de bytes/estrellas).
- **ACIERTO si ≥ 3 repositorios cargan ≥ 2 afirmaciones de concesión DISTINTAS**, contando
  `LetsFG/LetsFG` (que ya se sabe contradictorio: `:38` «MIT + addendum comercial» frente a
  `:316` «MIT puro»). **Es decir: hacen falta ≥ 2 contradicciones NUEVAS además de LetsFG.**
- **REFUTADA si ≤ 2.**
- ⚠️ **Control obligatorio antes de leer el veredicto** (`165-D2`): una tabla **transpuesta**,
  donde `| Licencia | valor |` es una fila de atributo y no una cabecera, **no es una
  contradicción**. Y una fila que dice *«la 164 decía X, hoy se lee Y»* es una **re-medición
  fechada**, que es exactamente lo que esta KB debe hacer: **tampoco cuenta.** Si al aplicar
  los dos controles la cuenta baja de 3, **el veredicto es REFUTADA y se publica así.**

### `166-P5` — Los superlativos sin conjunto nombrado se pueden reparar, no sólo contar
Nominación 5 de la 165 y 3 de la 164. **Cero red.** Acento **literal** (`más`, nunca `m[aá]s`:
`164-D2` devolvió 0 donde la verdad era 230).
- **ACIERTO si ≥ 60 superlativos quedan reescritos o borrados** en `agents/top.md` y
  `repos/foundations.md`, **cada uno con el conjunto sobre el que es superlativo escrito al
  lado, o suprimido**.
- **REFUTADA si ≤ 59.**
- 🔴 **Un superlativo con su conjunto nombrado NO es un defecto y no se toca.** *«El repo de
  viaje más grande de la pasada»* es correcto: nombra el conjunto. *«Lo más maduro del
  vertical»* no lo es.

### `166-P6` — ¿Existe corpus de travel en es/pt en GitHub, sí o no?
Nominación 6 de la 165 (⚠️), **re-encuadrada como la 165 mandó**: no es trabajo de diccionario
—`165-P6` ya dio 0 repos y 0 concesiones en es/pt—, es una pregunta de existencia.
- **ACIERTO si una barrida de `search/repositories` con términos de viaje en es/pt
  (`viaje`, `vuelo`, `hotel`, `reserva`, `itinerario`, `viagem`, `voo`, `passagem`) devuelve
  ≥ 5 repositorios cuya descripción esté en es/pt.**
- **REFUTADA si ≤ 4.** Y si es **0**, la conclusión que se publica es dura y no se suaviza:
  **todo sesgo LATAM de esta KB es INMEDIBLE y hay que escribirlo así en `intel/market.md`,
  no dejarlo como silencio que parece cobertura.**

## Lo que este sobre NO promete

- No promete filas nuevas en `agents/top.md`. **La 165 publicó una sola fila nueva y ninguna
  recomendable con piso de salud; padding con licencia verificada sigue siendo padding.**
- No promete arreglar `165-G0`. **Ninguna pasada de ingesta puede: esta rutina empuja a
  `claude/ecstatic-mccarthy-ym17ah` y no tiene permiso de empuje a `main`.** Se re-verifica y se
  eleva, nada más.
- No promete resolver la licencia de `gmilano/travel-kb` ni los 8 dominios de regulador
  (`162-G2`, `162-G4`): **son decisión del dueño, 23.ª pasada que se nombra.**
