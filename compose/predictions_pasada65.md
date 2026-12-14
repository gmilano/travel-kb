---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 65

**Sellado 2026-12-14T13:34Z**, ANTES de la primera llamada a `WebSearch` y ANTES de la primera llamada a
`search/repositories`. `HEAD` del repo al sellar: `6eb4714` (pasada 64).

## Controles positivos — bytes del plano NO escritos por mí, tomados ANTES de sellar (obligación 3)

| Fichero | `sha256₂₄` | Bytes |
| --- | --- | --- |
| `intel/market.md` | `4255ff9316e820dc2716db94` | 1.148.075 |
| `intel/trends.md` | `b95c7c361c90857c777d9ed9` | 870.915 |
| `agents/top.md` | `6c134fee67c7cfcaf4c4b257` | 512.283 |
| `repos/foundations.md` | `58b095707c85a0584d46aab0` | 473.226 |

## Qué se mide, y por qué este plano y no el nominado

La pasada 64 nombró **la LEY**: *un solo plano, un solo contenedor versionado, y el MISMO emisor medido en DOS
MOMENTOS a distinto peldaño de versión — conformidad del valor entregado antes y después del salto*. Nombró
además **un ejemplo**: `MaxHalford/bike-sharing-history`, que es **GBFS**, y GBFS está en la lista
⛔ **MEDIDO Y NO VIRGEN** de la propia pasada 64. Honro **la ley** y **cambio el ejemplo**, que es la
meta-lección honrada por vigesimocuarta pasada consecutiva.

**Plano elegido: el CONTENEDOR DE ESPECIFICACIÓN de la API de distribución de viaje** — el fichero
`openapi`/`swagger` que un proveedor de viaje (GDS, agregador, API de reserva) publica como oferta de
integración. Virginidad medida sobre las 64 pasadas con grep desnudo, antes de sellar: **`oas 3` = 0
apariciones · `feedheader` = 0 · `swagger` = 1 (incidental, una URL de endpoint) · `openapi` = 13 (todas
incidentales: nunca como plano medido, siempre como atributo suelto de un repo de otro plano)**.

**Por qué este contenedor satisface la ley mejor que el nominado:** el peldaño **está escrito dentro del
fichero** (`swagger: "2.0"` frente a `openapi: 3.x.y`), de modo que se lee de **la marca del contenedor** y
jamás de los campos medidos (obligación 5); y el histórico `git` del mismo emisor **es** el corpus
longitudinal: cada commit es una captura fechada del mismo emisor.

## Comprobaciones, definidas ANTES de mirar un solo fichero (obligación 7: por comprobación, nunca agregadas)

| id | Comprobación | Aplicabilidad |
| --- | --- | --- |
| `C1` | Claves raíz obligatorias presentes (`info`, `paths`) | ambos peldaños |
| `C2` | `info.title` **y** `info.version` presentes | ambos peldaños |
| `C3` | Locus del servidor correcto para el peldaño (`host` en 2.0 · `servers` en 3.x) | por peldaño |
| `C4` | Locus del esquema correcto para el peldaño (`definitions` en 2.0 · `components.schemas` en 3.x) | por peldaño |
| `C5` | **Sin contaminación entre peldaños** (un 3.x que aún lleva `definitions`/`host`/`basePath`, o un 2.0 que ya lleva `servers`/`components`) | por peldaño |
| `C6` | Los `$ref` apuntan al locus del peldaño declarado (`#/definitions/…` vs `#/components/schemas/…`) | por peldaño |

`C5` y `C6` son las que pueden separar H1/H2/H3: son **residuo de migración**, y el residuo tiene fecha.

## Predicciones

- **`65-P1`** — Existe al menos **un emisor de viaje** con un repositorio público de especificación cuyo
  histórico `git` contiene capturas **a ambos lados** de un salto `swagger: "2.0"` → `openapi: 3.x`.
  **Si no existe, se dispara la rama (a) y NO se sustituye por dos emisores distintos.**
- **`65-P2`** — El salto de peldaño **no** se publica como un commit aislado: el commit que cambia la marca
  del contenedor cambia **además** el locus del esquema y el del servidor en el mismo diff (migración
  atómica, hecha por herramienta). **Z:** si el salto llega en un commit que cambia **sólo** la marca y deja
  el cuerpo en el peldaño viejo, gana el residuo y `C5` falla justo después del salto.
- **`65-P3`** — **H3 por delante de H2, y H2 por delante de H1.** Esto es: la conformidad empeora *justo
  después* del salto y se recupera, con más varianza por MOMENTO que por VERSIÓN, y más por VERSIÓN que por
  EMISOR. **Rama de empate pre-declarada:** si la varianza por emisor domina, gana H1 y lo que se vende es
  formación, no arquitectura.
- **`65-P4`** — En el corpus habrá **más** especificaciones `3.0.x` que `3.1.x`, y **`3.1.0` será minoría
  absoluta** pese a llevar años publicada: el peldaño que un emisor ocupa lo fija su generador, no la norma.
- **`65-P5`** — El token `openapi` en `search/repositories` está **dominado por tooling genérico**, no por
  viaje: en la cabeza de diez habrá **≤ 1 repositorio de un emisor de viaje**. El token del plano **no es el
  token del comprador** (quinta confirmación esperada de esta regla en esta KB).
- **`65-P6`** — Al menos **un** repositorio de especificación de un emisor de viaje real **no lleva fichero
  de licencia**, y por tanto **se lee pero no se importa** — el mismo defecto que `MaxHalford/bike-sharing-history`
  tiene en el ejemplo nominado.
- **`65-P7`** — Aparecerá al menos **una** longitud MIT **nueva** para esta KB, y **ninguna** longitud medida
  se promoverá a constante (cuarto aviso de la flota sobre esto). **Apache-2.0, si aparece, volverá a salir
  hasheable A MEDIAS** (`R64-3`).
- **`65-P8`** — **Regionalmente: North America y EMEA tendrán emisor identificable; LATAM tendrá CERO
  emisores de especificación de viaje y el control intra-región existirá y será grande** (`R64-5`: la región
  lee el feed ajeno y no publica el propio). **APAC: no la pre-declaro — es la celda que puede quedar
  vacía** (rama (d)).
- **`65-P9`** — La puerta de placeholders y la puerta estructural de tablas cantarán **0 reales** y el anclaje
  `^## Opportunities by region$` casará **exactamente 1 vez**, mientras la subcadena laxa casará **> 30**.
- **`65-P10`** — **Mi defecto de sonda de esta pasada estará en el PARSEO, no en la red**: un fichero de
  especificación que mi lector dará por *no conforme* cuando en realidad es *no parseable por mi lector*
  (YAML multi-documento, anclas, o `$ref` externos). Lo publicaré con su efecto medido (obligación 8) y con
  **dos denominadores** (obligación 2).

## Ramas indecidibles PRE-DECLARADAS (obligación 9)

- **(a)** Si **ningún** emisor cruza una frontera de versión dentro del histórico disponible: se declara
  **irrealizable** y **NO** se sustituye por dos emisores distintos.
- **(b)** Si el histórico no alcanza **≥ 2 capturas a cada lado** del salto: se publican intervalos y **no se
  canta dirección**.
- **(c)** El peldaño se identifica por **la marca del contenedor**, jamás por los campos medidos.
- **(d)** Celda que puede quedar vacía, nombrada por adelantado: **«emisor que migró pero cuyo histórico
  empieza DESPUÉS del salto»** — y su gemela en este plano, **«emisor cuya especificación nació ya en 3.x»**.
- **(e)** Si el corpus llega por un transporte que puede devolver punteros (LFS), **se comprueban los
  primeros bytes ANTES de contar** (obligación 1, la central de la pasada 64).
- **(f)** 🔴 Nueva y propia de este plano: **si el fichero de especificación no está en el repositorio sino
  detrás de un portal**, el emisor va al **segundo denominador** (NO CLASIFICABLE) y no al primero.

## Lo que este sobre NO promete

No promete que el plano tenga agentes de IA: si no los tiene, se escribe que no los tiene y se dice qué se
buscó (regla permanente de esta KB). No promete cinco filas por tabla: **menos filas reales siempre ganan al
relleno**.
