---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 70 (travel)

**Sellado 2026-12-14T18:54Z, ANTES de la primera llamada a `WebSearch` y ANTES de la primera a
`search/code` y `search/repositories`.** Copia fuera del repositorio verificada byte-idéntica con `cmp`.

## Encargo heredado de la pasada 69

🎯 **La LEY nominada, no el ejemplo:** *cuando un emisor cambia el **TIPO** de un campo —no su nombre ni su
valor—, ¿qué les pasa a los consumidores, y cuántos se enteran?*

- **(H1)** el cambio de tipo rompe **más** consumidores que un rename, porque nadie lo ve venir ⇒ lo vendible
  es una **auditoría de TIPO**, no de nombre.
- **(H2)** el daño sigue al **lenguaje del consumidor**: tipado estático rompe al compilar (barato), dinámico
  en producción (caro).
- **(H3)** el daño sigue a si el emisor **versionó el endpoint** (v2 y v3 coexistiendo) ⇒ arreglo barato y del
  emisor.

## Corpus elegido, y por qué NO es el de la pasada 69

**Plano: el fichero `aircraft.json` de ADS-B y su campo `alt_baro`.** Dos emisores del MISMO nombre de campo:
[`flightaware/dump1090`](https://github.com/flightaware/dump1090) (origen) y
[`wiedehopf/readsb`](https://github.com/wiedehopf/readsb) (fork vivo). El ⛔ de la 69 cierra **GBFS, la
identidad de clave de estación, `systems.csv` y el plano de licencias de GBFS/OTP**. Se honra la ley y se
cambia **emisor, dato, formato, campo y tipo de cambio**: aquí no hay clave ninguna, hay una **UNIÓN
`number | string` sobre un campo de ALTITUD**.

⚠️ **Solapamiento declarado por adelantado:** la pasada 68 midió `pyModeS` (datado por contenido) y la 55 el
padrón de aeronaves civiles. **Lo virgen, y lo único que se mide aquí, es el TIPO del campo `alt_baro` y su
tratamiento en los consumidores.** Si al medir resulta que alguna pasada ya tocó `aircraft.json`, se dice y se
abandona el plano.

## DADOS — censo de la VARIABLE INDEPENDIENTE, leído ANTES de sellar (obligación 1 de la pasada 69)

🥇 **Esta sección es la novedad de método de la pasada: la obligación 1 exige medir la DISTRIBUCIÓN de la
variable independiente antes de sellar, y sellar sólo la HIPÓTESIS.** Todo lo de aquí abajo está leído **por el
canal `git`** (`clone --depth 1 [--filter=blob:none --no-checkout]`, `ls-tree`, `cat-file`), que no es
`WebSearch` ni `search/*`, y **antes** de escribir una sola predicción.

### El cambio de tipo existe y está leído por bytes

| Emisor | Fichero | Bytes / `sha256₁₂` | Qué dice, literal |
| --- | --- | --- | --- |
| `flightaware/dump1090` | `README-json.md` | **13.303 B / `257bd2cc2720`** | línea 51: *«alt_baro: the aircraft barometric altitude in feet»* — **SÓLO NÚMERO** |
| `flightaware/dump1090` | `net_io.c` | **103.581 B / `e8146ab62cfb`** | línea 1769: `,"alt_baro":"ground"` · línea 1772: `,"alt_baro":%d` — **EMITE LOS DOS TIPOS** |
| `wiedehopf/readsb` | `README-json.md` | **22.058 B / `abb581d94e5c`** | línea 56: *«alt_baro: the aircraft barometric altitude in feet **as a number OR "ground" as a string**»* |

🔴 **Dado, no predicho: el emisor de origen EMITE la unión y DOCUMENTA sólo una rama, en el mismo
repositorio.** El fork la documenta. **La asimetría doc↔código es DADO de partida, no hallazgo de la pasada.**

### Censo de consumidores y su LENGUAJE (los dos denominadores, obligación 12)

| Consumidor | `HEAD` | Lenguaje(s) | Ficheros que tocan `alt_baro` | Ocurrencias |
| --- | --- | --- | --- | --- |
| `wiedehopf/tar1090` | `9e1b6a4`, 2026-11-20 | **JavaScript** (dinámico) | **4** (`html/formatter.js`, `html/planeObject.js`, `html/script.js`, `tar1090.sh`) | **18** |
| `Jxck-S/plane-notify` | `a5d01e8`, 2026-11-13 | **Python** (dinámico) | **1** (`planeClass.py`) | **3** |
| `Mictronics/readsb-protobuf` | `845b65e`, 2026-06-28 | **C + TypeScript + JS + protobuf** | **13** | **52** |
| `sdr-enthusiasts/docker-planefence` | — | Shell | **0** ⇒ rama **(a)**, EXCLUIDO | 0 |
| `wiedehopf/graphs1090` | — | Shell/Python | **0** ⇒ rama **(a)**, EXCLUIDO | 0 |
| `sdr-enthusiasts/docker-adsb-ultrafeeder` | — | YAML/Shell | **0** ⇒ rama **(a)**, EXCLUIDO | 0 |
| **Total clonado / que tocan el campo** | — | — | **6 / 3** | **73** |

⚠️⚠️ **RAMA INCONTESTABLE PRE-DECLARADA, Y SE DECLARA CON EL NÚMERO EN LA MANO (no después):** el brazo de
**tipado estático lo surte UN SOLO REPOSITORIO** (`Mictronics/readsb-protobuf`). **Con n=1 estático, `H2` NO SE
PUEDE DECIDIR ENTRE REPOSITORIOS.** El único control disponible es **INTRA-REPOSITORIO** (su brazo C frente a
su brazo TypeScript). 🔴 **Y si ese brazo TS resulta GENERADO desde el `.proto` en vez de escrito a mano, el
control intra-repositorio también cae y `H2` queda declarada INDECIDIBLE en esta población** — se publica el
censo crudo y el hueco, sin veredicto, que es la rama **(f)** del encargo.

## Predicciones — escritas SOBRE la distribución ya conocida

| # | Predicción | Cláusula de REFUTACIÓN explícita |
| --- | --- | --- |
| `70-P1` | **Ningún** consumidor usa una prueba de TIPO (`typeof`, `isinstance`, `is_a`): todos comparan contra el literal `"ground"` o contra un booleano derivado | se refuta si ≥1 hace prueba de tipo sobre `alt_baro` |
| `70-P2` | ≥1 consumidor aplica una operación **aritmética o relacional** a `alt_baro` sin guarda de `ground` previa en el mismo camino ⇒ defecto latente | se refuta si los 3 guardan TODO uso aritmético |
| `70-P3` | **(H2)** el brazo **estático** resuelve la unión **EN LA FRONTERA**, partiéndola en dos campos (numérico + bandera/centinela); los dinámicos la meten **DENTRO** de la aplicación | se refuta si el brazo C guarda la cadena, o si un brazo dinámico normaliza en la frontera |
| `70-P4` | **(H3)** **no existe** versión de ESQUEMA que gobierne el tipo de `alt_baro`; el `version` que aparece en `aircraft.json` es la versión **ADS-B del emisor del avión**, no del esquema ⇒ el arreglo barato de `H3` **NO ESTÁ DISPONIBLE** en este plano | se refuta si existe un campo de versión de esquema |
| `70-P5` | el cambio de tipo **re-semantiza un campo HERMANO** (`track` pasa a ser rumbo verdadero cuando `altitude == "ground"`) y ≥1 consumidor **no** condiciona `track` al estado de suelo | se refuta si los 3 lo condicionan |
| `70-P6` | **(rama (c))** ningún consumidor cita changelog, versión ni fecha del cambio de tipo: el saber vive como **literal en línea** | se refuta si ≥1 comenta la procedencia |
| `70-P7` | el `.js` de `readsb-protobuf` es **salida compilada** de su `.ts` ⇒ **no son dos observaciones independientes** y el control intra-repositorio vale **1, no 2** | se refuta si el `.js` está escrito a mano y diverge del `.ts` |
| `70-P8` | licencias leídas por blob: ≥1 desacuerdo insignia↔blob **o** ≥1 longitud nueva; GPL-3.0 **≠** 35.149 y **≠** 35.140, MIT **∉** {1.068, 1.093} si aparecen | se refuta si todas las longitudes repiten valores ya publicados por la flota |
| `70-P9` | **(regla de la 69 sobre tokens)** `alt_baro` es un token **limpio** (campo) y `adsb` es una **colisión**: ≥7 de 10 de la cabeza de `adsb` son SDR/hardware/decodificador, **no** aplicaciones de viaje | se refuta si ≤6 de 10 son hardware |
| `70-P10` | los dos emisores divergen en MUCHO más que `alt_baro`: ≥10 campos presentes en el `README-json.md` de `readsb` y ausentes en el de `dump1090` | se refuta si <10 |

## Ramas INDECIDIBLES pre-declaradas (heredadas del encargo, más la propia)

- **(a)** consumidor que **no toca** el campo cambiado **se excluye** y no cuenta como apoyo de nada — **ya
  disparada: 3 de 6**.
- **(b)** consumidor que fijó la versión del feed **nunca ve el cambio**: caso aparte.
- **(c)** el efecto se lee del **código y del historial**, nunca del CHANGELOG del emisor.
- **(d)** celda nombrada por adelantado que puede quedar vacía: **«ningún consumidor sobrevivió al cambio de
  tipo»** ⇒ no hay gradiente y se dice.
- **(e)** si todos los consumidores fueran del mismo lenguaje ⇒ obligación 1, cambiar de población **antes**.
  **No disparada: el lenguaje SÍ varía (JS · Python · C/TS).**
- **(f)** censo legible por árbol ≤2 ⇒ comparación incontestable, censo crudo y hueco, **sin veredicto**.
- **(g) PROPIA DE ESTA PASADA:** `H2` con **n=1** en el brazo estático ⇒ veredicto **sólo** por control
  intra-repositorio, y si `70-P7` acierta, **ni eso**.

## Controles de la puerta (`compose/pasada70_puerta.py`), con bytes de terceros tomados ANTES de sellar

**Positivos (obligación 8 — bytes del plano NO escritos por mí):** las tres filas de la tabla de emisores
(`257bd2cc2720` · `e8146ab62cfb` · `abb581d94e5c`) más los `HEAD` de los cinco repositorios censados.
**Negativos (deben morir):** `gmilano/altbaro-type-audit-70` y `flightaware/aircraft-json-schema-registry`.
**Inertes (deben NO disparar):** una fila de cabecera `| Nombre | Repo | Licencia |` dentro de un bloque
cercado, un `N/A` cuyo hallazgo ES la ausencia, y la cadena `"ground"` citada como dato.

## Lo que esta pasada promete NO hacer

- No tocar ninguna línea `updated:` ya fechada hoy (⇒ **0 borrados**).
- No ejecutar código de terceros (**26.ª pasada consecutiva, es política**).
- No escribir ninguna URL sin `git ls-remote` previo, y **no «corregir» una URL muerta con una nota al pie**
  (obligación 3, defecto 2 de la pasada 69): se reescribe la fila.
- No promover ninguna longitud de licencia a constante.
- No dejar ninguna cabecera de tabla como dato.
