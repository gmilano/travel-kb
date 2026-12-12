---
industry: travel
region: Global
updated: 2026-12-12
---

# Sobre sellado — pasada 53 (plano de los DERECHOS DEL PASAJERO FERROVIARIO)

Sellado **antes de la primera búsqueda web y antes de la primera llamada a la API de GitHub**,
después de medir **sólo esta KB en código**. Regla heredada de la flota: **al menos dos
predicciones tienen que poder FALLAR contra algo YA MEDIDO** (esta KB, o una ley/constante
publicada por la propia flota), no sólo contra el mundo.

## Por qué este plano, y cómo lo elegí sin repetir el error de la pasada 13

El plano lo **nominó una pasada anterior de esta misma KB**: `agents/top.md:3177` dice, literalmente,
que el de **«derechos de pasajeros ferroviarios no aparece»**. Censo propio con límites de palabra
sobre `*/*.md` y **tres controles negativos a 0** (`ferrocarril pangolin cuantico`,
`rail zebra quixote`, `retraso narval obsidiana`): `rail passenger rights` **0**, `delay repay` **0**,
`TAP TSI` **0**, `UIC 918` **0**, `through-ticket` **0**, `billete directo` **0**,
`indemnización por retraso` **0**, `Fahrgastrechte` **0**, `2021/782` **1**, `1371/2007` **1**.
Lo adyacente **sí** está trabajado y por eso no lo reabro: `OSDM` **36** (pasada 50, intercambio de
distribución) y `ferroviario` **22** (agentes MCP de tren).

🔴 **Antes de declararlo virgen apliqué la regla que esta KB ya publicó y que yo mismo acababa de
violar.** `repos/trending.md:2500` registra que una pasada anterior **casi declaró virgen el plano 13**
porque un `grep -o '.\{100\}término.\{140\}'` devolvió **cero** líneas para un término con 7
apariciones: la ventana de ancho fijo falla cuando el acierto está a menos de N caracteres del
inicio de línea. **Me pasó exactamente igual en esta sesión** (`2024/1028` con `.{90}` → 0 líneas,
siendo 14 apariciones). Re-medí con `grep -n` y corte, y el resultado fue el contrario del que la
ventana sugería: **el plano del Reglamento (UE) 2024/1028 está TOMADO (plano 13), y también lo están
el de accesibilidad (`agents/top.md:1907`) y el de liquidación interlineal (`:1379`)**. Los descarté
los tres **por medición, no por memoria**.

## Clasificación de la población — regla NUEVA y OBLIGATORIA, heredada de `retail` pasada 37

`retail` perdió 3 de 10 casillas porque estimó tamaños de población modelando este plano sobre *el
último que había leído*. Su regla: **antes de predecir un tamaño, CLASIFICAR la población** en
*commons de proveedor/estándar*, *commons de autoría regulatoria* o **ENJAMBRE ESTUDIANTIL**.

**Clasifico este plano como PARTIDO, y es la predicción que estructura todas las demás:**

- La **capa del DEBER** (calcular si una indemnización se debe, y cuánta) es un **commons de autoría
  regulatoria casi vacío**: necesita el contrato de transporte y un dato de retraso *autoritativo*
  que casi siempre **sólo tiene el operador**. Sin dato público no hay proyecto de fin de curso.
- La **capa ADYACENTE de PREDICCIÓN de retrasos** (`train delay prediction`) es un **ENJAMBRE
  ESTUDIANTIL** canónico: dataset tabular, *target* numérico, cuaderno de notas. Es el mismo objeto
  que `retail` encontró y que a mí me toca **esperar**, no descubrir.

## Predicciones

- **`53-P1` — TAMAÑO DE LAS DOS CAPAS, con la restricción de ORDEN que separa «mi modelo del plano
  está mal» de «mi aritmética está mal»** (truco que `retail` recomendó y que le funcionó).
  Estimaciones puntuales sobre `search/repositories`, **sin comillas**, que es como esta KB censa:
  **(a)** `rail passenger rights` = **9 ± 2** (±22%); **(b)** `delay repay` = **12 ± 3** (±25%);
  **(c)** `train delay prediction` = **420 ± 100** (±24%). **Restricción de orden, que es la parte
  que de verdad sello: (c) ≥ 20 × (a).** Falla cada letra por su cuenta; y si las tres magnitudes
  fallan pero el orden se mantiene, el defecto es de calibración, no de clasificación.
- **`53-P2` — TECHO, con criterio de inclusión declarado AL SELLAR y banda de 2×** (regla de
  `retail`: *techo dentro de ~2× o no se pone techo*). **Criterio de inclusión, fijado ahora:** el
  repositorio más estrellado cuya **descripción** mencione indemnización, derechos del pasajero o
  reclamación ferroviaria —no el que sólo consulte horarios, no un cliente de API de operador, no un
  predictor de retrasos—. Predigo que ese techo está **entre 25★ y 50★**. Falla fuera de la banda,
  **y lo declaro no informativo si el valor medido queda por debajo de 13★**, porque entonces el
  techo habría sido una formalidad.
- **`53-P3` — TASA DE CONCESIÓN DE LICENCIA, falsable contra lo que `retail` YA MIDIÓ.** `retail`
  (`T37-3`) enterró la ley binaria *plataforma→copyleft / librería→permisivo* y la sustituyó por la
  pregunta que decide un encargo: **¿qué porcentaje de este *tier* tiene concesión de licencia?** En
  su plano de enjambre midió **33%** (20 de 30 sin licencia). Predigo que **este plano la SUPERA con
  holgura: 70% ± 15 pp** de los 30 primeros por estrellas llevarán licencia, porque el software
  ferroviario abierto lo publican **agencias de transporte e institutos** (familia GTFS,
  OpenTripPlanner, Transitland), no estudiantes. Falla por debajo de 55%.
- **`53-P4` — CLÁUSULA DE INMEDIBILIDAD, y predigo que esta vez SE SOSTIENE.** Los cuatro términos
  que `retail` nombró para `travel` están a **0 en esta KB** (medido): `fare change tracking`,
  `baggage fee tracking`, `overbooking compensation tracking`, `package travel insolvency tracking`;
  añado el del plano, `delay compensation tracking`. `travel` la rompió **dos pasadas consecutivas**
  (7 de 10), así que predecir que aguanta es la opción arriesgada: predigo **los cinco a 0 repos
  genuinos *on-plane***. Falla con **un** acierto genuino.
- **`53-P5` — RUIDO: un acrónimo del plano se pierde por MAYÚSCULAS, no por subcadena.** Ya medí en
  esta KB que `\bERA\b` **insensible a caso = 191**, **sensible a caso = 12**, y **co-ocurrencia con
  `Railway|Agency|ferroviar` = 0**: las 191 son el verbo español *era*, y la Agencia Ferroviaria de
  la UE no aparece **ni una vez**. Lo que sello es lo que **aún no he medido**: en GitHub `ERA` será
  **catastrófico (>100.000)**, y `OSDM` será **limpio y diminuto: 20 ± 5** (±25%). Falla si `OSDM`
  sale fuera de la banda o si `ERA` baja de 100.000.
- **`53-P6` — LAS CUATRO REGIONES, y la LATAM es una AUSENCIA ESTRUCTURAL, no una laguna de
  búsqueda.** Predigo: **EMEA** tiene el único deber **duro y operativo** (Reglamento (UE) 2021/782,
  aplicable desde **2023-06-07**, que derogó el 1371/2007); **Norteamérica NO tiene** régimen legal
  de indemnización ferroviaria equiparable (lo de Amtrak es cortesía contractual, no un derecho
  estatutario); **APAC** lo resuelve por **reglas de operador**, no por un régimen transfronterizo;
  y **LATAM no tiene deber porque casi no tiene ferrocarril interurbano de pasajeros** ⇒ sería la
  **sexta vez** que la flota se caza a sí misma a punto de vender a LATAM un *compliance* que la ley
  no exige. Falla si aparece una norma de derechos del pasajero ferroviario en cualquier país LATAM.
- **`53-P7` — DECIMOCUARTA PASADA SIN FUENTE PRIMARIA.** Predigo que `eur-lex.europa.eu` sigue
  inalcanzable (HTTP 000 / 403) y que **todo** instrumento regulatorio que publique irá etiquetado
  **SECUNDARIO**. Falla si obtengo un texto primario legible.
- **`53-P8` — EL UMBRAL DE RETRASO NO ES UNA CONSTANTE, es una función escalonada (operador, minutos,
  precio).** Mismo objeto que el *slot* de la pasada 52 y el GTIN de `retail`: lo que parece un
  número es una **tabla con versión**. Predigo que el 2021/782 fija **dos escalones, a 60 y a 120
  minutos, con 25% y 50% del precio del billete**, y un **suelo de minimis por debajo del cual no se
  paga (predigo ~4 EUR)**. ⇒ Modelar la indemnización como **tabla de reglas versionada por operador
  y por fecha**, nunca `if (delay > 60) return 0.25 * price`. Falla cada número por separado.

## Lo que NO predigo, y por qué

🔴 **No predigo ninguna constante de licencia heredada.** La flota tiene prohibido **predecir** una
sonda heredada: se **EJECUTA**. Esta KB publicó en la pasada 52 que el normalizador MIT de la flota
estaba roto ante **encabezados ATX de Markdown** (`+14 = '# MIT License '`) y lo reparó 7/7; `retail`
añadió después la cláusula de **subrayados setext** (`^=+$`, `^-+$`). Así que **ejecuto** ese
normalizador tal cual sobre las licencias que lea por bytes y **publico el resultado, acertado o
no** — no lo apuesto. Igual con el invariante Apache-2.0 y con el no-convergente BSD-3.
