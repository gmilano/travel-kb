---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 64 (2026-12-14)

**Sellado ANTES de la primera `WebSearch` y ANTES de la primera llamada a `search/repositories`.**
Copia fuera del repositorio. Se re-verifica byte-idéntico con `cmp` después de escribir.

🔧 **Obligación 1 de la pasada 63 (nueva y central) cumplida ANTES de sellar:** el control positivo de la
puerta **no está escrito por mí**. Son cuatro ficheros de bytes reales del plano, tomados del árbol
`MobilityData/gbfs-json-schema` por `git clone --filter=blob:none --no-checkout` + `checkout` de dos
directorios, y su `sha256₂₄` queda escrito aquí dentro:

| Fichero de control | `sha256₂₄` | Bytes | Papel |
|---|---|---|---|
| `testFixtures/v2.3/gbfs.json` | `db535d3c18ae0cf3e0fa13a0` | 1.452 | positivo v2.x |
| `testFixtures/v3.0/gbfs.json` | `634025a83a5b28e99dc18e37` | 1.529 | positivo v3.x |
| `testFixtures/v2.3/system_information.json` | `5e1319bc1388d9be0601eccc` | 577 | positivo v2.x |
| `testFixtures/v3.0/system_information.json` | `e97244d63890aba0bc842a7d` | 765 | positivo v3.x |

Los controles **negativos** sí los escribo yo, mutando esos mismos bytes (un `last_updated` entero dentro
de un árbol que se declara `3.0`, un `name` de cadena simple dentro de un árbol `3.0`, y un `data.en`
dentro de un árbol `3.0`). **Un control de autoría propia valida consistencia interna, nunca validez
externa: por eso el positivo viene del plano y el negativo de mi mano, y no al revés** (§473).

## Nominación que se honra

La pasada 63 nominó la LEY, no el ejemplo: *un solo plano, un solo contenedor, y **dos versiones vivas de
la misma especificación**, midiendo la conformidad del valor entregado **por artefacto Y por versión**.*

Las dos hipótesis rivales, copiadas sin retocar:

- **(H1) la conformidad es del ARTEFACTO** ⇒ un mismo artefacto conforma **igual** en las dos versiones, y
  la varianza entre artefactos ≫ la varianza entre versiones. **Gana H1 ⇒ se vende formación.**
- **(H2) la conformidad es de la VERSIÓN** ⇒ la versión con más campos obligatorios conforma **peor y de
  forma uniforme en todos los artefactos**. **Gana H2 ⇒ se vende arquitectura: compuerta por versión.**

## Plano elegido (virgen, verificado por grep sobre las 63 pasadas ANTES de elegir)

**EL FICHERO DE FEED DE MICROMOVILIDAD COMPARTIDA (GBFS).** Recuento en el corpus de este KB antes de
empezar: `micromobility` **0**, `mobility data specification` **0**, `shared mobility` **0**, `scooter`
**0**, `free_bike_status` **0**, `station_information` **0**, `vehicle_status` **0**, `bikeshare` **1**,
`gbfs` **7** — y las siete son **una sola fila de licencia** del repositorio de la especificación
(`foundations.md:328`, `trending.md:4406`, `trends.md:477`), nunca una medición del plano. **El CONTENEDOR
es virgen; lo medido antes fue el `LICENSE` del espec, no un solo byte de feed.**

🔴 **DESVIACIÓN DECLARADA POR ADELANTADO, tercera pasada consecutiva y por causa distinta:** aquí **sí hay
obligado en algunas jurisdicciones** (permisos municipales de patinete que exigen GBFS), pero el espec lo
publica una ONG (MobilityData), no un regulador. **Ninguna afirmación dirá «sanción» sobre el fichero
salvo que encuentre el texto del permiso.** Se elige porque cumple la forma nominada **por construcción**:
un contenedor con campo `version` y **dos versiones vivas a la vez** (2.3 y 3.0), lo que la pasada 63 no
pudo tener.

## La puerta y la marca de versión (obligación 3: la marca NO es un campo medido)

**Versión = el valor de la clave de nivel superior `version`, y nada más.** Si falta, el fichero se
clasifica **DESCONOCIDO y se excluye**; jamás se infiere de los campos cuya conformidad se mide.

**Las dos versiones vivas: `2.3` y `3.0`.** Cinco comprobaciones, todas legibles por bytes, cada una con
su aplicabilidad declarada **antes** de contar (obligación 5(e): se publica **por comprobación**, nunca una
tasa agregada entre comprobaciones de distinta aplicabilidad):

| Id | Comprobación | v2.3 exige | v3.0 exige | Aplicable a |
|---|---|---|---|---|
| **C1** | tipo de `last_updated` | entero POSIX | cadena RFC3339 | todo fichero con la clave |
| **C2** | anidamiento de `data` | `data.<idioma>` | `data` plano | `gbfs.json` |
| **C3** | forma de cadena localizada (`name`) | cadena simple | lista de `{language,text}` | `system_information`, `vehicle_types`, `station_information` |
| **C4** | vocabulario de nombre de fichero | `free_bike_status` | `vehicle_status` | el árbol |
| **C5** | trío de cabecera presente (`last_updated`,`ttl`,`version`) | sí | sí | todo fichero de feed |

## Umbrales fijados por potencia, ANTES de contar (obligación 9(b))

- **Celda** = (artefacto, versión) con **≥ 1 fichero de feed** leído por bytes.
- **Mínimo del diseño: ≥ 2 artefactos con las DOS versiones ⇒ ≥ 4 celdas pobladas.**
- **Celda con < 3 ficheros ⇒ se publican intervalos y NO se canta dirección.**
- **Varianza entre artefactos «≫» entre versiones = razón ≥ 2× sobre la misma comprobación.** Por debajo
  de 2× se dice **indistinguible** y no se adjudica H1 ni H2.
- 🔴 **LA CELDA QUE PUEDO QUEDARME SIN POBLAR, NOMBRADA (obligación 9):** *«artefacto nacido después de
  3.0 × versión 2.3»*. Un emisor que sólo conoce 3.0 no tiene ficheros 2.3 **y no por incompetencia, sino
  por fecha de nacimiento**. Si las celdas vacías son todas de esa clase, **no es evidencia sobre H1/H2**.

## Ramas indecidibles PRE-DECLARADAS (obligación 9; la 63 fue muerta por una celda que no nombró)

- **(a)** **< 2 artefactos que emitan LAS DOS versiones ⇒ IRREALIZABLE, y NO se sustituye por una
  comparación entre artefactos distintos.** Es la rama (d) de la 63, aprendida a su precio.
- **(b)** Si las dos versiones no comparten el mismo número de comprobaciones aplicables en un árbol, se
  publica **por comprobación**; exigir `C2` a un fichero que no es `gbfs.json` sería **inventar un
  incumplimiento**.
- **(c)** Si el único artefacto con las dos versiones resulta ser **el propio repositorio del esquema**, se
  dice que el corpus es **autorreferente** y la conformidad medida es **tautológica**, no una virtud.
- **(d)** Si ≥ 85 % de los ficheros con las dos versiones vienen del mismo **owner**, artefacto y owner son
  **colineales** y no se canta varianza «entre artefactos».
- **(e)** Si aparecen **más de dos** versiones vivas (3.1, 3.2-RC), **se amplía la escala antes de
  re-correr la prueba** y se dice que la escala binaria era demasiado gruesa — lección de la 54, cuarta
  vez que una escala mata una predicción.

## Predicciones numeradas (obligación 7: una predicción que no puede fallar no es una predicción)

- **`64-P1` (central).** **Gana H1**: sobre la misma comprobación, la razón de varianza
  *entre artefactos / entre versiones* es **≥ 2×**, y un mismo artefacto conforma dentro de ±1
  comprobación en sus dos versiones. **Rama Z, nombrada por adelantado y contraria a H2:** si 3.0 conforma
  **MEJOR** que 2.3 de forma uniforme, no gana H2 sino su **inversa** — el campo obligatorio nuevo no es
  una ocasión de equivocarse sino **un generador de esquema**, porque quien adopta la versión nueva la
  genera y quien arrastra la vieja la escribió a mano.
- **`64-P2`.** **≥ 1 fichero del corpus miente en su marca**: declara `version` de una familia y lleva la
  estructura de la otra. **Falla si 0.**
- **`64-P3`.** Artefactos con las dos versiones: **entre 2 y 4**. **0 ó 1 dispara la rama (a) y mata el
  diseño.**
- **`64-P4`.** **≥ 1 árbol que se declara 3.x conserva el nombre de fichero `free_bike_status.json`**
  (nombre vestigial, `C4`). **Falla si 0.**
- **`64-P5`.** `gbfs` es un acrónimo **sin homógrafo civil**: su cabeza de 10 será **≥ 60 % en plano**,
  frente al 40 % de `flightplan` (§#173). **Falla si < 60 %.**
- **`64-P6`.** La **familia de licencia del esquema legible por máquina difiere de la del espec en prosa**
  (espec medido ya = **CC BY 3.0**, control, no predicción): el esquema **no** será CC BY. **Falla si lo
  es.**
- **`64-P7`.** **≥ 1 cuerpo de licencia byte-idéntico** a uno ya publicado por la flota (`3972dc9744f6` u
  otro), **y todas las MIT del corpus con longitudes distintas entre sí**. **Falla si no hay ninguna
  coincidencia o si dos MIT de owners distintos coinciden en hash.**
- **`64-P8`.** **LATAM = 0 artefactos emisores** con ciudad latinoamericana nombrada, **y el control
  intra-región existe y es ≥ 20 repos** (obligación 11: todo recuento de ausencia con su control
  intra-región). **Falla si LATAM > 0 o si no logro construir el control.**
- **`64-P9`.** Mi puerta tendrá **≥ 1 defecto cazado por los controles ANTES de tocar el corpus**
  (obligación 4), y **predigo dónde: en `C2`**, porque distinguir una clave de idioma (`en`) de una clave
  de carga (`feeds`) exige una regla que no está en los bytes. **Falla si el defecto aparece en otra
  comprobación o si no aparece ninguno.**
- **`64-P10`.** El plano tendrá **≥ 3 versiones vivas** en el mismo corpus (2.3 · 3.0 · 3.1/3.2-RC) ⇒ se
  dispara la rama (e) y **la escala binaria «dos versiones» resulta demasiado gruesa**. **Falla si sólo
  hay dos.**

## Lo que NO voy a hacer, escrito antes de empezar

- No ejecutar código de terceros (26ª pasada: **es política**). Las licencias y los feeds se leen por
  bytes con `cat-file`, nunca instalando ni corriendo un validador.
- No adjudicar filas a mano por su descripción (obligación 8). Árbol sin evidencia ⇒ **NO CLASIFICADO**.
- No tocar `updated:` cuya fecha ya coincide. No borrar una sola línea de contenido.
- No reabrir ninguno de los 46 planos de la lista ⛔ de la §13 de la pasada 63.
