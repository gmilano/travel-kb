---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 62 (2026-12-14)

**Sellado ANTES de la primera `WebSearch` y ANTES de la primera llamada a `search/repositories`.**
Copia fuera del repositorio. Se re-verifica byte-idéntico con `cmp` después de escribir.

## Nominación que se honra

La pasada 61 nominó la LEY, no el ejemplo: *un solo plano, un solo deber, y **dos poblaciones de
integradores sobre la MISMA puerta** — una que construye BIBLIOTECA (dependencia reutilizable con nombre,
versión y API exportada) y otra que construye TRANSPORTE (cliente de un solo uso) —, midiendo la calidad
del valor realmente entregado en cada una.* `R61-1` predice que, con la puerta constante, **la calidad la
pone la AMBICIÓN DEL ARTEFACTO: biblioteca ≫ transporte**. Si las dos poblaciones entregan la misma
calidad, la mitad positiva de `R61-1` es falsa y **no hay techo que vender**.

## Plano elegido (virgen, verificado por grep sobre las 61 pasadas ANTES de elegir)

**El código de barras de la tarjeta de embarque — `BCBP`, IATA Resolution 792** (datos en PDF417 / Aztec /
QR). Recuento en el corpus de este KB antes de empezar: `bcbp` **0**, `boarding pass` **0**, `pdf417` **0**,
`licence plate` **0**, `Res 792` **0**. **Plano virgen.**

🔴 **DESVIACIÓN DECLARADA POR ADELANTADO, y es la única de la nominación que no puedo cumplir al pie de la
letra:** la rama (d) de la nominación exige *la misma puerta del mismo REGULADOR*. BCBP no tiene regulador
estatutario: su puerta la fija un **normalizador de industria** (la Passenger Services Conference de IATA) y
el castigo no es una sanción administrativa sino **comercial: el lector del aeropuerto no lee el pase**.
**Se elige igualmente y se declara**, porque la rama (d) pide que la PUERTA sea la misma para las dos
poblaciones y BCBP lo garantiza mejor que cualquier par de reguladores: *una sola especificación, un solo
lector, una sola consecuencia, por construcción.* **Ninguna afirmación de esta pasada dirá «regulador» ni
«sanción» sobre este plano.**

## Definiciones escritas ANTES de mirar (obligaciones 6 y 8)

**Asignación de población — por EVIDENCIA ESTRUCTURAL, nunca por la descripción:**

- **BIBLIOTECA** = el árbol trae un manifiesto publicable **con nombre propio, versión y API exportada**
  (`package.json` con `name`+`version`+`main`/`exports`/`types`; `pyproject.toml`/`setup.py` con
  `[project] name`+`version`; `go.mod`; `*.csproj`; `pubspec.yaml`; `Cargo.toml`) **y el código BCBP vive
  DENTRO de la unidad empaquetada**.
- **TRANSPORTE** = el producto primario del árbol es un consumidor de un solo uso (app, script, demo,
  escáner, cuaderno): sin manifiesto, o con manifiesto sin nombre/versión/API exportada (incluido
  `"private": true`), o con la lógica BCBP embebida en código de aplicación sin módulo exportado.
- **AMBIGUO** (tercera celda declarada de antemano) = trae manifiesto publicable **y** entrada de
  aplicación, con el código BCBP en ambos. **Se EXCLUYE de la comparación y se publica su recuento.**

**Calidad del valor entregado — cadena BCBP CONFORME** (puerta constante, la misma para las dos
poblaciones; sólo ficheros de TEXTO, obligación 1):

- `C1` el código de formato es `M` en el índice 0.
- `C2` el número de tramos es un dígito `1`–`9` en el índice 1.
- `C3` el bloque obligatorio del primer tramo mide **exactamente 60 caracteres** (23 únicos + 37 repetidos).
- `C4` la fecha juliana del vuelo está en `001`–`366`.
- `C5` si hay sección condicional, **sus campos de tamaño en hexadecimal igualan las longitudes reales**.
- Una cadena es **CONFORME** si pasa `C1`–`C4` (y `C5` sólo donde hay condicionales).

**Controles afirmados con `assert` ANTES de barrer el corpus:** 3 positivos (una cadena válida de un tramo,
una de dos tramos, una con condicionales) y 4 negativos (`X` por código de formato; bloque truncado a 58;
tramos=`2` con un solo tramo; juliana `400`), **más los dos negativos permanentes heredados de la 61**
(bytes binarios y porcentaje de CSS no deben puntuar).

**ALCANCE de todo umbral numérico (obligación 6):** «pooled» = todas las cadenas extraídas agrupadas por
población; «por repo» = mediana de las tasas por repositorio. **Las dos se publican, etiquetadas.**

## Predicciones

| # | Predicción | Cómo se falsa |
|---|---|---|
| `62-P1` | **Potencia, escrita antes de contar:** el plano rinde **n ≥ 8** árboles clonables que implementan campos BCBP, con **≥3 BIBLIOTECA y ≥3 TRANSPORTE** | n<8 o cualquier población <3 ⇒ rama INDECIDIBLE (a) |
| `62-P2` | **El ensayo central:** conformidad *pooled* de BIBLIOTECA ≥ TRANSPORTE **+25 pp** | gap <25 pp refuta la mitad positiva de `R61-1` |
| `62-P3` | **El suelo:** ≥1 árbol TRANSPORTE entrega **0 %** de cadenas conformes y **ningún** árbol BIBLIOTECA entrega 0 % | cualquier biblioteca a 0 %, o ningún transporte a 0 % |
| `62-P4` | **≥1 disociación descripción↔código:** se anuncia «IATA 792 / estándar» y el código ignora los campos de tamaño condicional (`C5`) | ninguna disociación |
| `62-P5` | **Contaminación de token:** `bcbp` desnudo <30 % de ruido en la cabeza de 10; `boarding pass` ≥50 % de ruido | al revés, o ambos limpios |
| `62-P6` | El prefijo literal `M1` aparece en **≥5** de los árboles del plano | <5 |
| `62-P7` | **Geografía del integrador** (NO del deber: el estándar es global, así que una predicción regional sobre el deber sería cierta por construcción — obligación 7). Dueños de North America+EMEA **≥50 %** del plano y **LATAM ≤1**, con control intra-región que demuestre capacidad | distribución distinta |
| `62-P8` | **≥6** longitudes MIT distintas *en la pasada* (alcance: pasada, no plano); **ningún par byte-idéntico entre dueños distintos**; **≥1** Apache-2.0 con longitud ≠ 11.357 B | <6, un par cruzado, o todos los Apache iguales |
| `62-P9` | **≥1 ANUNCIO VACÍO** (sólo `README`+`LICENSE`, cero código) en ≥15 clones, detectado por `find -type f` | ninguno |
| `62-P10` | **`G62-1`:** 0 de 4 hosts de fuente primaria resuelven desde este entorno | cualquiera resuelve |

## Ramas INDECIDIBLES pre-declaradas

- **(a) Potencia.** Si n<8 o una población <3 ⇒ **se declara INFRAPOTENCIADO**, se publican los recuentos y
  **no se afirma dirección alguna**.
- **(b) Sin valor entregado.** Si ningún árbol trae cadenas BCBP literales en ficheros de texto ⇒ la
  pregunta de calidad es **inmedible en este plano**: se declara y **NO se sustituye por otra puerta**
  (el error simétrico que la rama (d) de la 61 prohíbe).
- **(c) Eje inmedible.** Si menos del 80 % de los árboles se puede asignar a biblioteca/transporte por
  evidencia estructural ⇒ **se declara el eje inmedible** antes que adjudicar por descripción.
- **(d) CONFUSOR DE LINAJE, el más probable de los cuatro.** Si todas las bibliotecas resultan ser
  **puertos de UN solo proyecto aguas arriba**, la comparación mide **linaje, no ambición** ⇒ se declara el
  confusor y **no se canta `R61-1` confirmado**.

## Lo que esta pasada se prohíbe

- Reabrir cualquier plano de la lista ⛔ de la pasada 61 (MRZ y documento de viaje incluidos: BCBP **no** es
  el documento de viaje, es el pase de embarque, y así se dirá).
- Ejecutar código de terceros (31.ª pasada consecutiva, es política).
- Publicar una longitud de licencia como constante (`R61-5`: toda longitud es una INSTANCIA).
- Tomar un HTTP 422 por un certificado de defunción (`R61-6`).
- Publicar un cero obtenido con una frase en vez de con el token desnudo (#165).
