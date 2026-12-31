# Sobre sellado — pasada 143 (`travel`) — 2026-12-31

**Se escribe y se COMMITEA ANTES de la primera sonda y de la primera búsqueda.**
**No se anota después.** La comprobación es `git diff <sha-del-sobre> -- compose/predictions_pasada143.md`
= vacío, verificada antes y después del commit de contenido y citada en el marcador.

Convenciones medidas en código antes de escribir nada (no copiadas de `retail`):
idioma **español**; unidad **`pasada NN`**, cerrada en la **142**; `compose/patterns.md` lleva
**`## Patrón NNN` en secuencia GLOBAL (máximo local leído: 300)** y además **`## Receta P{NN}-{n}`
por pasada**; los dos `trending.md` **PREPEND** (`agents/trending.md` en la línea **17**,
`repos/trending.md` en la **16**, medidas con `grep -n '^## 2026-'`); los otros seis ficheros
**APPEND al final**; `intel/market.md` lleva `## Tamaño de mercado — addendum`, luego
`## Oportunidades por región` con **cuatro `###` (North America · EMEA · APAC · LATAM) y NINGÚN
`### Global`**, luego `## Pasada NN — lectura cruzada entre regiones` y `### 🔧 Higiene de esta pasada`.
Ids: cotas `143-Pn`, defectos `143-Dn`, huecos `143-Gn`.

**Regla de la 142 (de `141-D1`), aplicada a las seis cotas: las zonas de ACIERTO y de REFUTADA
cubren la RECTA ENTERA. Ningún resultado puede caer en un hueco.** Comprobado cota a cota abajo.

**Regla nueva, de la nominación 5 de la 142 (`Patrón 300`), y se aplica DESDE ESTA PASADA:
antes de numerar un patrón se mide si el canal ya está publicado en esta KB** (`grep` sobre
`compose/patterns.md` + los siete ficheros de contenido). Un contador que sólo sube certifica
novedad sin comprobarla; la 96, la 141 y la 142 numeraron tres veces el mismo canal REUSE.

---

## `143-P1` — nominación 2 de la 142: los 19 de `141-P1` con la regex `FAM` arreglada. **CERO RED**

`142-D4` midió que la regex `FAM` —copiada literal de la 140 y heredada por la 141— casa
**`sin concesi[oó]n`**, **`NO USAR`**, **`OTRA`** y **`no le[ií]do`** como si fueran familias de
licencia. **No lo son: son veredictos de AUSENCIA o de NO-LECTURA.** La regla de contradicción de
la 141 exige los dos conjuntos NO VACÍOS; si una celda sólo casaba un token de ausencia, su
conjunto deja de estar vacío por un artefacto y el par entra como contradicción.

**Población: los 19 slugs de `contradice141.json`** (15 `contradiccion` + 4 `asimetria`).
**No hay que volver a contarla.**

- **Cota sellada: `13` de los 19 sobreviven** al retirar del vocabulario **exactamente los dos
  tokens que nombra la nominación** (`sin concesi[oó]n`, `NO USAR`).
- **ACIERTO `[10,16]` · REFUTADA `[0,9]` ∪ `[17,19]`.** Cobertura de `0` a `19`, sin hueco.
- **Obligación sellada:** se mide TAMBIÉN la retirada de los **cuatro** tokens no-familia
  (añadiendo `OTRA` y `no le[ií]do`), **y ese segundo número NO se puntúa contra esta cota**,
  porque la nominación sólo nombra dos. Se publica al lado. Arreglar el vocabulario después de
  ver el resultado sería mover el bar.
- **Controles por la MISMA ruta de código, impresos ANTES del veredicto:** 2 positivos
  (`odoo/odoo`, que la 141 midió como la celda más cara y cuyo par `AGPL-3.0`/`LGPL-3.0` **no
  contiene ningún token de ausencia**, debe SOBREVIVIR; `public-transport/transitous`, par
  `CC0-1.0`/`AGPL-3.0`, debe SOBREVIVIR) y 2 negativos (`michaelpersonal/trip-optimizer`, que
  `agents/top.md:8932` publica como **«404 en las 15 grafías»** y por tanto cuya contradicción
  **debe DESAPARECER**; y un slug inventado, que debe dar 0 celdas).
- 🔴 **Trampa declarada: `EULA`.** Sigue en el vocabulario y **no se retira**, porque un EULA sí
  reparte derechos aunque no sea una familia SPDX. Si el número se mueve por `EULA` y no por los
  dos tokens sellados, se dice.

## `143-P2` — nominación 1 de la 142: ¿cuántas de las celdas de ausencia han CADUCADO?

Población: **los 238 slugs distintos** de `censo142.json` (300 celdas, 292 que afirman ausencia y
traen slug), cada uno **en la rama que registró la 139/142** (`poblacion_ramas142.tsv`).
**Ya contada: no se vuelve a contar.**

- **Cota sellada: `18` de los 238** devuelven `200` en **≥1 de las 5 grafías canónicas**
  (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE` — las de
  `compose/pasada128_candidatos.py:18`) sobre su rama registrada.
- **ACIERTO `[8,40]` · REFUTADA `[0,7]` ∪ `[41,238]`.** Cobertura de `0` a `238`, sin hueco.
- **Obligación sellada:** cada `200` se publica **con la fecha de la celda que afirma la ausencia
  al lado**, porque el hallazgo de la nominación es que **una celda de ausencia sin fecha se lee
  como un hecho permanente**. Un `200` sin la fecha de su celda no cuenta como celda caducada.
- **Controles por la misma función `sonda()`, antes de cualquier dato:** 3 positivos
  (`odoo/odoo@master/LICENSE`, `MobilityData/gbfs@master/LICENSE`,
  `public-transport/transitous@main/LICENSES/MIT.txt` → los tres `200`) y 2 negativos
  (`public-transport/transitous@main/NO-EXISTE-143.txt`, `gmilano/no-existe-143-xyz@main/LICENSE`
  → los dos `404`). **Sin los 5 controles no se publica número.**
- 🔴 **Trampa declarada: un `200` NO es una concesión.** `Patrón 297` de la 142 lo midió sobre
  `transitous`: `LICENSES/MIT.txt` da `200` y el código es `AGPL-3.0-or-later`. Esta cota mide
  **PRESENCIA DE FICHERO**, no familia, y se dice así en la tabla. Un fichero de 0 bytes no cuenta.

## `143-P3` — ¿y cuánto SUBCUENTA el instrumento que la propia nominación manda usar?

La nominación 1 manda **5 grafías**. Esta KB barre **15–16 nombres × 2 ramas** desde la pasada 84,
y `89-D9` de `retail` midió que una sonda de 4 grafías casi publica dos repos Apache-2.0 como sin
licencia (`LICENCE` británica, `COPYING@master`), y `84-D3` de esta KB midió `LICENSE.md@master`
con 12 grafías de raíz en `main` en 404. **Una cota que acepta el instrumento de su nominación sin
medirlo hereda su sesgo.**

- **Cota sellada: `5` slugs ADICIONALES** aparecen al extender los que dieron `0/5` al resto de
  los 16 nombres de `BASE` (`compose/pasada115_lector_concesion.py:52`) **× las 2 ramas**
  (`main`, `master`), es decir las 11 grafías que las 5 canónicas no cubren más la segunda rama.
- **ACIERTO `[2,15]` · REFUTADA `[0,1]` ∪ `[16,238]`.** Cobertura entera, sin hueco.
- Si el número es `0`, la cota queda REFUTADA **y las 5 grafías quedan vindicadas**: se dirá así,
  y la nominación 1 de la 144 dejará de pedir 16 nombres.

## `143-P4` — las 4 consultas REGIONALES (decimocuarta prueba de saturación)

- **Cota sellada: `0` repositorios de `github.com` NUEVOS** (no presentes ya en una fila de los 8
  ficheros de contenido) devueltos por las 4 consultas regionales
  (North America · EMEA · APAC · LATAM).
- **ACIERTO `0` · REFUTADA `≥1`.** Partición de la recta.
- 🔴 **Declarado ANTES de medir: esta cota ha acertado trece veces seguidas y por sí sola NO
  ENSEÑA NADA.** Se sella porque el prompt manda correr las consultas y porque el valor está en
  el DENOMINADOR (cuántos slugs vuelven y cuántas celdas tiene cada uno), no en el veredicto.
  **Si acierta, el marcador lo contará como acierto que no enseña, igual que la 142.**
- **Controles de presencia (`grep -F` sobre los 8 ficheros):** 2 positivos
  (`Qloapps/QloApps`, `public-transport/transitous` → `>0` celdas) y 2 negativos NUEVOS de esta
  pasada (`gmilano/no-existe-143-alpha`, `fictional-org/repo-inventado-143` → `0` celdas).

## `143-P5` — las 4 consultas GLOBALES

- **Cota sellada: `0` repositorios NUEVOS Y DE TRAVEL.** Un repo nuevo que no sea de travel
  (clase medida por `retail` en su pasada 89 y por esta KB en la 140) **no cuenta como acierto ni
  como refutación: se declara y NO se escribe fila.** Rellenar con una licencia verificada al lado
  sigue siendo relleno.
- **ACIERTO `0` · REFUTADA `≥1`.** Partición de la recta.
- **Obligación sellada:** se publica el conteo de celdas de CADA slug devuelto, para que
  «recirculación» sea un número y no un adjetivo.

## `143-P6` — nominación 6: el comando que el prompt manda usar. **Afecta a las doce industrias**

El prompt de ingesta manda **verificar cada URL con `curl -sI`**. Esta KB lleva **cuatro pasadas**
(139, 140, 141, 142) declarando que ese comando **devuelve `200` en su primera línea para toda URL,
incluidas las 404**. `retail`, en su pasada 89, declaró lo contrario: que `curl -sI` **es 403** en
su entorno. **Dos industrias, dos lecturas, y ninguna de las dos se ha re-medido con la otra
delante.** Copiar la propia nota de la pasada anterior es exactamente lo que `Patrón 300` castiga.

- **Cota sellada: `curl -sI` sobre una URL de `raw.githubusercontent.com` que es un `404`
  comprobado imprime `200` en su primera línea** — se confirma la lectura de las cuatro pasadas,
  quinta vez.
- **ACIERTO: la primera línea contiene `200`. REFUTADA: contiene `404`, o `403`, o cualquier otro
  código, o el comando falla.** Cobertura entera: todo resultado posible cae en una de las dos.
- **Obligación sellada:** sobre **la misma URL** y en la misma corrida se imprime
  `curl -s -o /dev/null -w '%{http_code}'`, que debe dar `404`. **Si los dos dan lo mismo, no hay
  defecto que declarar y se retira la nominación 6.** Si difieren, el defecto queda medido con los
  dos comandos uno al lado del otro, que es lo que las cuatro pasadas anteriores no hicieron.

---

## Lo que esta pasada NO va a hacer, dicho antes de empezar

- **La nominación 4 (la cabecera SPDX por fichero como canal propio) NO se corre.** Exige adivinar
  la ruta del fichero de entrada de 238 repositorios; un barrido de rutas adivinadas devolvería
  mayoría de 404 y **la ausencia de una ruta adivinada no es la ausencia de una cabecera**. Se
  re-nomina con población explícita en vez de correrse mal. **Un instrumento más estrecho que su
  bar produce veredictos que no son del bar** (`142-D5` de `retail`, `89-D5`).
- **La nominación 1 de la 140 (canal de negación sobre TODA la flota) sigue sin poder correrse:**
  `gh api repos/{slug}` → **403** para las otras once KBs. **Quinta pasada que lo declara.**
- **Las nominaciones 7 (licencia propia del repositorio) y 9 (el bloqueo de rotación) no son
  medibles desde dentro de una pasada: son permiso de escritura del dueño.** Se vuelven a declarar
  con su medición, no se vuelven a «intentar».
