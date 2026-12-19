---
industry: travel
region: Global
updated: 2026-12-19
---

# Sobre sellado — pasada 78 (2026-12-19)

**Plano: LA CUARTA CLAUSURA — EL CONTRATO.** La 77 ordenó tres clausuras de una señal y midió que tienen
efectos distintos y ordenados: el **DERECHO** no mueve el código (ACARS, 22 de 22 del plano), el **CIFRADO** lo
DESPLAZA a la capa de señal (TETRA, 9 de 9 son demodulación/criptoanálisis, 0 de aplicación), y sólo retirar el
**RECEPTOR** lo ELIMINA (AIS satelital, 0 de 12 filas). La nominación de la 77 pidió la cuarta, que es la que de
verdad gobierna el negocio de `travel`: **el dato es técnicamente trivial de recibir —una petición HTTP— y está
cerrado por CONTRATO.**

## 🔴 LA RAMA (a) DE LA NOMINACIÓN SE HA DISPARADO, Y SE DICE ANTES DE SELLAR

La 77 pre-declaró: «`NDC` y `GTFS` **podrían estar ya censados** en esta KB […] hay que medirlo **ANTES**; si lo
están, se usa `(T2)` y **se declara que una sola pata no contesta**». **Medido contra `git show HEAD:` antes de
sellar este sobre, anclado a palabra, con 15 de 15 controles (6 negativos) pasados:**

| pata nominada | término | texto libre | **CABECERAS** | veredicto |
|---|---|---:|---:|---|
| (T1) GDS/NDC | `ndc` | 104 | **2** | **CENSADO** |
| (T1) GDS/NDC | `gds` | 66 | **3** | **CENSADO** |
| (T1) GDS/NDC | `amadeus` | 147 | **1** | **CENSADO** |
| (T3) GTFS | `gtfs` | 203 | **5** | **CENSADO** |
| (T3) GTFS | `gbfs` | 235 | **4** | **CENSADO** |
| (T2) tarifa | `atpco` | **1** | **0** | **VIRGEN de hecho** |
| (T2) tarifa | `fare filing` | **0** | **0** | **VIRGEN** |
| (T2) tarifa | `filed fare` | **0** | **0** | **VIRGEN** |
| (T2) tarifa | `tariff` | **0** | **0** | **VIRGEN** |

⇒ **DOS de las tres patas nominadas están CENSADAS y la tercera está VIRGEN.** Se cumple la instrucción: se usa
`(T2)` **y se declara que una sola pata no contesta una pregunta que se diseñó con tres.** 🔴 **Por eso esta
pasada NO ejecuta la nominación tal como venía escrita: la REPARA, y la reparación se sella aquí y no se
presenta después como si hubiera sido el plan.**

**Patas sustitutas, elegidas por estructura idéntica (receptor gratis + dato arrendado) y vírgenes en AMBAS
puertas:**

- **(L1) ATPCO / *fare filing*** — la tarifa aérea. `atpco` 1/0, `fare filing` 0/0, `filed fare` 0/0, `tariff` 0/0.
- **(L2) PROVEEDORES de horario frente a formato de horario** — `oag` **0/0**, `innovata` **0/0**,
  `official airline guide` **0/0**, `cirium` 1/0, **mientras que el FORMATO (`ssim` 102/1) y el sustituto abierto
  (`ourairports` 111/1, `openflights` 33/0) están CENSADOS.** 🥇 **Esa asimetría es la celda de control y no hubo
  que construirla: esta KB lleva 77 pasadas leyendo FORMATOS y no ha leído NUNCA a quien ARRIENDA el dato.**
- **(L3) Distribución de tarifa hotelera** — `rate parity` **0/0**, `hotelbeds` **0/0**, `farelogix` **0/0**,
  `kiwi.com` **0/0**, `tequila` **0/0**, con `ota` (138/1), `expedia` (58/0) y `booking.com` (106/0) CENSADOS
  como línea base.

## ⚠️ CONTAMINANTES PRE-DECLARADOS, Y UNO ES DE ESPECIE NUEVA

- 🔴🔴 **`era` = 332 aciertos / 18 CABECERAS, y es BASURA: `era` es el pretérito imperfecto de *ser* y esta KB
  escribe en español.** Leídas las cabeceras: «…y «open source» **era** una afirmación de su README», «LA ESPECIE
  **ERA** OTRA», «el cero de LATAM **era** del CANAL». **Ninguna es la European Union Agency for Railways.**
  ⇒ **BARRADO como sonda de cobertura.** 📌 **Especie nueva: la obligación 5 ancla a PALABRA y eso NO salva de un
  HOMÓGRAFO DE LA LENGUA ANFITRIONA.** Los contaminantes de `retail` 60/62 eran vocabulario de DOMINIO
  (`hours`, `trading`); éste es GRAMÁTICA, y es inmune al anclaje porque la coincidencia es una palabra entera.
  **Misma familia, previsible y no prevista: `ser`, `son`, `las`, `vi`, `sea`, `dar`, `van`.**
- **`ssim` = 102/1 y es un HOMÓNIMO PARTIDO:** hay `skhrvg/iata-ssim` y `ezzaze/ssim-parser` (el manual de
  horarios de IATA) **junto a** `rok/ssim` y `ramonvanschaik/ssim` (*structural similarity index*, métrica de
  imagen). **El término está censado en los dos sentidos a la vez ⇒ no se reabre y no se usa como sonda.**
- **`ota`, `otp`, `mds`, `efa`, `sita`** — siglas cortas; `sita ⊂ visitante` y `tarifa ⊂ tarifario` son dos
  casos NUEVOS medidos dentro de esta KB y ya incorporados como controles negativos de la sonda.

## ORDEN DECLARADO, Y DECLARADO COMO ES — NO COMO FAVORECE

**Este sobre se sella ANTES de la primera búsqueda web y ANTES de la primera llamada a la API de GitHub.** Lo que
**SÍ** se ejecutó antes de sellar, y se dice en vez de ocultarlo:

1. La **línea base de higiene del corpus propio**: `python3 -I compose/pasada77_puerta.py` ⇒ `defectos reales en
   el corpus: 0`, `tablas=1236`, `filas_de_datos=6932`, `sellos citados: ok=18`, `35 ficheros leídos`.
2. Las **dos baterías de virginidad** (31 + 46 términos) contra `git show HEAD:`, con sus controles.
3. La lectura de las cabeceras de `era`, `ssim` y `ota` para separar contaminantes.

**Son medición del corpus PROPIO, no búsqueda del plano.** 🔴 **`78-P6` nace de ahí y por eso NO se presenta como
predicción ciega: se presenta como CONSECUENCIA YA MEDIDA.**

🔧 **La obligación 25 queda resuelta POR CONSTRUCCIÓN y no por declaración:** la sonda lee `git show HEAD:<f>`, o
sea el corpus **anterior a toda escritura de esta pasada**, de modo que este sobre **no puede** contaminar su
propio sondeo. La 77 lo descubrió midiendo que `tetra` daba 8 y **siete eran su propio sobre**; aquí el defecto
es estructuralmente imposible. **Mejora sobre la 77, y es la diferencia entre declarar un sesgo y eliminarlo.**

## Qué se mide PRIMERO (obligación 12 — se sella el ORDEN, no el SIGNO)

**`78-P1`.** Se mide **primero** la virginidad y la **adyacencia de sustrato** de las tres patas sustitutas
(`atpco`, `fare filing`, `filed fare`, `oag`, `cirium`, `innovata`, `rate parity`, `hotelbeds`, `farelogix`) y
**sólo después** la composición por clase (C1 proveedor / C2 integrador / C3 aficionado) y la tasa de concesión
de licencia. **NO se sella qué pata gana.**

## Predicciones, con su falsador escrito

- **`78-P2`** — **(C3), el aficionado, saldrá AUSENTE del plano contractual.** Es la consecuencia directa de la
  ley de la 76/77: el aficionado existe donde hay algo que CAPTURAR. En una clausura contractual **el receptor es
  gratis pero no hay señal que capturar**, sólo una credencial que no se tiene. ⚠️ **Falsador: ≥ 3 repos de
  persona física, sin vínculo con proveedor ni integrador, sobre tarifa/horario arrendado.** 🔴 **Si (C3)
  APARECE, la ley de la 77 queda ACOTADA: el receptor no bastaría y haría falta un quinto término.**
- **`78-P3`** — **aparecerá la especie «envoltorio abierto sobre dato cerrado»: ≥ 1 repo con licencia permisiva
  LEÍDA POR BYTES cuyo README admita que requiere una credencial de pago.** El código se regala y el dato no.
  ⚠️ **Falsador: 0 repos así en el plano.**
- **`78-P4`** — **`atpco` devolverá < 50 repositorios en GitHub** (cota, no cifra). ⚠️ **Falsador: ≥ 50.**
- **`78-P5`** — **la obligación 1 se volverá a ejercer: ≥ 1 licencia del plano cuyo BLOB nombre a una licencia
  HERMANA**, de modo que sólo la LÍNEA DE TÍTULO discrimine. ⚠️ **Falsador: 0 casos en ≥ 8 licencias leídas.**
- **`78-P6`** — **YA MEDIDO, NO PREDICHO** (ver arriba): `era` es inservible como sonda en una KB en español.
- **`78-P7`** — **el organismo que define el formato no publica el código: `org:atpco` y `org:iata` darán ≤ 2
  repos ÚTILES entre ambos.** Sería la **sexta industria consecutiva**. ⚠️ **Falsador: ≥ 3 repos útiles.**
- **`78-P8`** — **NO se predice el signo de las regiones** (obligación 12). Se sella sólo que **las cuatro se
  escriben** y que **todo cero regional llevará su control intra-región en la MISMA frase** (obligación 6).
- **`78-P9`** — **ninguna cláusula contractual primaria será alcanzable** (17.ª pasada). Se escribirá
  **SECUNDARIA** explícitamente **o no se escribirá** (obligación de la rama (f) de la nominación).
- **`78-P10`** — **`curl -sI https://github.com/<slug>` devolverá 403 UNIFORME** (rechazo del proxy, no repos
  muertos), reproduciendo `retail` 61 y 62. ⚠️ **Falsador: cualquier 200 o cualquier 404 individual.** La puerta
  sustituta se **DECLARA**, no se esconde.

## Lo que esta pasada añadirá a la puerta (obligación de herencia: «más UNA», y que NAZCA de un defecto medido)

**`NUEVO 12` — sonda de HOMÓGRAFO DE LENGUA ANFITRIONA.** La puerta llevará una lista de palabras función del
español (`era`, `ser`, `son`, `las`, `vi`, `sea`, `dar`, `van`, `fue`, `una`) y **fallará si el corpus publica
una cifra de cobertura apoyada en cualquiera de ellas**, con controles positivos y negativos asertados antes del
escaneo. **Nace del defecto medido en esta misma pasada, no de un catálogo.** 🔴 **Y se declara el linaje: la
`pasada75_puerta.py` es BYTE-IDÉNTICA a la 74 (`sha256 6bf8511c06ae…`), así que el recuento de comprobaciones de
esta puerta no debe leerse como 78 pasos de trabajo: son menos.**
