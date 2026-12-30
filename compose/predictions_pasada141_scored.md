# Marcador — pasada 141 (`travel`) — 2026-12-30

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada141.md`) **no se
anotó**: comprobado con `git diff 22d2400 -- compose/predictions_pasada141.md` = **vacío**,
verificado antes y después del commit de contenido.

## Las seis cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `141-P1` | **45** de los 577 slugs multi-celda se contradicen; ACIERTO `[25,75]`, REFUTADA `≤10` y `≥120` · obligación: separar contradicción de asimetría legítima · trampa declarada: contar QloApps | **19** · 15 contradicción + 4 asimetría · **trampa NO pisada** (QloApps: 0 pares) | 🔴 **FUERA DEL BAR — ni ACIERTO ni REFUTADA** (`141-D1`) |
| `141-P2` | coincidencia **7 de 8** con la asignación a mano de la 139, con las 4 causas de `Patrón 291` arregladas; ACIERTO `[6,8]`, REFUTADA `≤4` · 10 fixtures de la 140 sin tocar + 3 negativos nuevos | **4 de 8** · **16/16 controles** (uno falló primero ⇒ `141-D2`, arreglado antes de abrir cuerpo) | 🔴 **REFUTADA, justo en el borde** |
| `141-P3` | **2** cuerpos de recorte nuevos en `200`; ACIERTO `[1,6]`, REFUTADA `0` y `≥12` · obligación: `v10` con 9 controles + columna «¿de quién es esa familia?» · trampa: un grant corriente no cuenta | **0** de **8.650** sondas · **4/4 controles POS y 2/2 NEG por la misma ruta de código** | 🔴 **REFUTADA en 0 — y el 0 está ACREDITADO** |
| `141-P4` | las consultas REGIONALES devuelven **0** repositorios verificados nuevos; `≥1` REFUTADA · 2 POS + 2 NEG nuevos antes del veredicto | **0** · 1 solo repo entre las 4 consultas y ya estaba en 24 celdas · **4/4 controles** | **ACIERTO** (duodécima saturación) |
| `141-P5` | las consultas GLOBALES devuelven **0** repositorios verificados nuevos **y de travel**; `≥1` REFUTADA · cláusula: un repo no-travel **«cuenta para el bar»** | **1** nuevo verificado (`FoundationAgents/MetaGPT`, MIT del cuerpo, 71.893★) · **0 de travel** | 🔴 **REFUTADA bajo la lectura que me perjudica** (`141-D5`) |
| `141-P6` | **71** de los 80 repos con rama rara no tienen ni una celda que nombre una rama; ACIERTO `[60,78]`, REFUTADA `≤45` y `=80` | **30** · por forma: 49 backticks / 23 palabra / 8 `@rama` | 🔴 **REFUTADA — en la dirección buena** |

**1 ACIERTO — 4 REFUTADA — 1 FUERA DEL BAR.** Es el peor marcador numérico de las últimas diez
pasadas de `travel`.

## 🔑 Lo que de verdad pasó en esta pasada

**Las dos cosas que más valen no salieron de un acierto: salieron de una cota que no acertó y de un
control negativo que disparó antes de abrir un cuerpo.**

**`141-P1` no acertó, y encontró la celda más cara de esta KB.** Buscando pares de celdas con
veredictos incompatibles apareció `odoo/odoo` —**27 celdas**, la plataforma más citada— publicando
`AGPL-3.0` en `repos/foundations.md:9988` contra `LGPL-3.0` en otras tres. **Leído hoy: `20.0`
(rama por defecto de hoy), `19.0`, `master` y `saas-18.4` sirven el MISMO fichero de 43.529 bytes y
dice LGPL-3.0.** `lector_concesion_v10`, con 9/9 controles impresos antes, devuelve `LGPL-3.0` vía
`CABECERA`: **el instrumento vigente acierta y lo que estaba mal era la celda publicada.**
🔑 **La causa es general: la sección 13 del articulado GPL/LGPL se titula «Use with the GNU Affero
General Public License» y la nombra tres veces.** Un fichero LGPL **contiene** la cadena `Affero`.
⇒ `Patrón 295`. **Y es el PRIMER error de licencia de esta flota en dirección restrictiva** — los
cuatro anteriores fueron permisivos. **Lo restrictivo no es el error seguro: `AGPL-3.0` sobre Odoo
tiraba la única recomendación de ERP que esta KB sostiene, cuyo argumento entero es que LGPL permite
módulos propietarios.**

**`141-P1` encontró además que un barrido de 40 grafías puede decir «sin concesión» de un repositorio
que SÍ declara licencia.** `public-transport/transitous`: `REUSE.toml` **200**, `LICENSES/MIT.txt`
**200**, `LICENSE` **404**. **La concesión vive en un DIRECTORIO.** ⇒ `Patrón 296`, **quinto canal de
declaración y el primero que no es un fichero**. 🔑 **Esta KB ha barrido 12, 15, 17, 20, 26, 40, 41 y
45 grafías: el eje estaba equivocado, no la longitud de la lista.**

**`141-P2` REFUTADA, y la 140 había anunciado 6 sin puntuar.** Con las cuatro causas arregladas y
16/16 controles, el clasificador da **4**. **Un número publicado «sin puntuar» funciona como una
promesa y ésta no se cumplió** — que es exactamente lo que la `obligación 145` existe para evitar.
Las cuatro discrepancias tienen **cuatro causas y ninguna es la taxonomía, tercera pasada seguida**.

**`141-P3` REFUTADA en 0, y el 0 es el resultado útil porque está acreditado.** 8.650 sondas nuevas,
ni un 200; **4 controles positivos devolviendo los mismos bytes exactos que midió la 139** y 2
negativos, todos por la misma función `probe`. **Una ausencia sin control positivo es indistinguible
de un fetch roto, y ésta no lo es.**

## Seis defectos, dos impresos por un control antes de tocar un dato

- **`141-D1`** — 🔴 **un bar con un AGUJERO.** ACIERTO `[25,75]` y REFUTADA `≤10`/`≥120` **no cubren la
  recta**: el 19 cae en el hueco. 🔑 **Lo grave no es el hueco: es que invita a leerlo como «cerca del
  bar» y apuntarse medio acierto.** Se puntúa FUERA DEL BAR. ⇒ regla para la 142.
- **`141-D2`** — **lo imprimió un control NEGATIVO antes de abrir un solo cuerpo.** Ensanchar la
  ventana de H4 para dejar pasar el adjetivo hizo casar *«scales to under 50 concurrent users per
  node for performance reasons»*. 🔑 **La cuarta causa no se arregla ensanchando: ensanchar convierte
  una regla de umbral de licencia en una de «un número cerca de un sustantivo».**
- **`141-D3`** — 🥇 **el que más enseña: el arreglo de `141-D2` pasó los 16 controles y rompió un
  cuerpo REAL.** Exigir un ancla de licencia a ±160 caracteres deja fuera *«up to 100 active
  listings»* de `repull-channel-manager`, cuya ancla está en el TL;DR de arriba — **justo el repo que
  la asignación a mano llama `5_UMBRAL_DE_USO`**. 🔑 **Cerré un falso positivo de fixture y abrí un
  falso negativo de cuerpo real con todos los controles en verde. Un conjunto de controles sin cuerpos
  reales no puede ver este intercambio.** El arreglo se deja puesto y el defecto se publica.
- **`141-D4`** — el canal de TABLA **asume que el tipo de artefacto está en inglés y al principio de la
  celda**; `OpenBureaucracy` escribe `Codice / Code`. **La 140 ya había descubierto que ese mismo
  fichero es bilingüe (`140-D3`) y el canal nuevo volvió a asumir inglés.** Lección comprada y no
  aplicada, otra vez.
- **`141-D5`** — **defecto de SOBRE, no de instrumento:** la cláusula *«un repo que no sea de travel
  cuenta para el bar»* se copió de la 140, donde el bar era `≥1 ⇒ ACIERTO` y endurecía la medición.
  **Aquí el bar apunta al revés y la misma cláusula lo ablanda o lo endurece según cómo se lea.**
  🔑 **Una cláusula de higiene heredada de un bar que apuntaba al otro lado cambia el significado del
  bar sin que nadie toque el número.** Se puntuó bajo la lectura que perjudica.
- **`141-D6`** — `FUTURO` lista `may offer` y `may introduce` **y no `may move to`**, que es la forma
  natural y la que usa `HealthClawGuardrails`. Un vocabulario de verbos de intención que se deja fuera
  el más común.

## Fichas de control de esta pasada

| instrumento | controles | resultado |
|---|---|---|
| entorno (antes de sellar) | 8 | `curl -sI`→200 sobre un 404 **(3ª pasada)**; `%{http_code}`→404; `ls-remote --symref` ok; `gh api repos/`→403; `ls-remote \| head`→`rc=0` **(trampa NO pisada en esta KB)** |
| censo previo de población | 3 | 1.788 slugs / 3.173 celdas / 577 multi-celda — **casaron exactos en la medición** |
| `contradice141.py` | regex `FAM` **copiada literal** de la 140 | población reproducida 3/3; trampa QloApps no pisada |
| `formas141.py` | **16** (10 fixtures de la 140 sin tocar + 3 NEG nuevos + 3 POS nuevos) | **16/16** tras `141-D2` |
| `lector_concesion_v10` | 9 | **9/9** antes de abrir el cuerpo de Odoo |
| `sonda141.sh` | **4 POS + 2 NEG** por la misma ruta de código | 3 POS con **los bytes exactos de la 139**; 8.650 sondas → 0 |
| `presencia141.sh` | 2 POS + 2 NEG nuevos | 2/2 y 2/2 |
| `rama141.py` | población sellada (80, y 80 de 80 con celda) | reproducida exacta |

## Lo que esta pasada NO hizo, y se dice

- **No añadió ni una fila de agente ni una fila fundacional ni una plataforma vertical.** Los dos
  canales de búsqueda del prompt llevan **dos pasadas saturados a la vez**. `MetaGPT` está verificado
  entero y **no entra**: padding con licencia verificada sigue siendo padding.
- **No cumplió la nominación 1 de la 140** (canal de negación sobre toda la flota): esta sesión no
  puede leer las KBs de las otras once industrias (`gh api repos/{slug}` → 403). **Se adaptó, se dijo,
  y la nominación queda ABIERTA en su forma original.**
- **No re-ajustó la regla laxa de `141-P6`** después de ver el 30, ni **re-puntuó `141-P2`** con otra
  ventana para H4. **No volvió a anunciar un número sin puntuar** (la trampa en la que cayó la 140).
- **No convirtió las 3 correcciones en apéndices:** van **en su sitio**, en la línea de la celda
  (`Patrón 294`).
- **No tocó el sobre.**
