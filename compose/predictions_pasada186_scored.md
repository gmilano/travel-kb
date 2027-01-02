# Cuaderno de puntuación — pasada 186 (`travel`) — 2027-01-02

> Sobre sellado en **`1a1ab34`**, antes de la primera `WebSearch`. **No anotado**: verificado con
> `git diff 1a1ab34 -- compose/predictions_pasada186.md` = **vacío**.
> Contenido en **`1a14fb1`**. Este cuaderno va en **su propio commit**, después de la medición.

## Resultado: **3 ACIERTO / 3 REFUTADA**

| Cota | Veredicto | Cifra |
|---|---|---|
| `186-P1` — refinar el oro en las 8 celdas | ✅ **ACIERTO** | **8 de 8** cuerpos legibles; brazo F **63 → 71** (pedía ≥ 70) |
| `186-P2` — reparar el guion bajo y re-derivar | 🔴 **REFUTADA** | **0** filas (pedía ≥ 10); delta **+0** en las 4 combinaciones |
| `186-P3` — modo gramatical del canal README | 🔴 **REFUTADA** | **0 de 129** propositivos (pedía ≥ 3) |
| `186-P4` — ¿es 174 la población de celdas CC? | 🔴 **REFUTADA** | **198** en bruto / **190** limpia (pedía exactamente 174) |
| `186-P5` — **la comparativa** de descubrimiento | ✅ **ACIERTO** | canal B **9** nuevos contra canal A **0** (pedía ≥ 2) |
| `186-P6` — canal regional como UMBRAL | ✅ **ACIERTO** | **0** slugs nuevos (pedía ≤ 1) |

🔑 **3 de 6, y como en la 185 el reparto importa más que el recuento — pero al revés que en la 185:
aquí las dos cotas que más enseñan son una de cada clase.** `186-P1` (ACIERTO) corrige una
atribución publicada por esta KB; `186-P2` (REFUTADA) corrige una **nominación** de esta KB.
**Las dos acusan a la KB, no al mundo, y ninguna de las tres refutaciones acusa al sobre** — que es
la diferencia con la 185, donde dos de tres se perdieron por cómo estaban selladas.

## Lo que se midió en cada una

### `186-P1` — ACIERTO, y el resultado es de SUMA CERO
Control de fidelidad **leído corriendo el instrumento viejo** (`185-D2`), no recordado:
`python3 -I puntua185.py` ⇒ E **71** / F **63** exactos, **8** rotos, **0** degradaciones,
jerárquicos **77 = 77**, `refina(F,oro)=True` en los 8.

| oro | brazo E | brazo F |
|---|---:|---:|
| `oro185` | **71** | 63 |
| `oro186` (8 de 88 corregidas a mano) | 63 | **71** |

**Los dos brazos se intercambian por los mismos 8 cuerpos.** 8 de 8 traen versión o recuento legible:
3 por título (`EUPL-1.2`, `BSD 3-Clause License` ×2), 1 por frase de concesión (`odoo/odoo`), 1 por
título + línea de versión (`PyNFe`), **3 por RECUENTO DE CLÁUSULAS** (`go-bcbp`, `go-bcbp-wasm`,
`ledger/ledger`) — y `ledger/ledger` **ni título ni números, sólo viñetas**: se resuelve preguntando si
existe la cláusula de no-endoso y si falta la de publicidad. ⇒ `Patrón 466`, `Receta P186-1`.
⚠️ **El riesgo que el sobre declaró sobre `normaliza()` NO EXISTÍA** (`186-D1`): la ruta de acierto
exacto compara cadenas crudas. Las 5 celdas `BSD` puntuaron con normalidad.

### `186-P5` — ACIERTO, la comparativa, y el 100 % se auditó antes del titular
Canal A (4 mandadas, literales) **0 de 26 nuevos = 100,0 % ya en censo**; canal B (4 mismas
intenciones por artefacto curado) **9 de 21**.
🔴 **`184-D3` aplicado al 100,0 %:** auditado candidato a candidato, **los 26 están en censo Y corpus,
los 26 citados como REPO con URL `github.com` en `agents/top.md`, ninguno casa una ruta de fichero**
(`87-D1`/`89-D7`). **El 100,0 % es real.**
🔴 **Y el hallazgo se recortó a sí mismo de 10 a 9** (`186-D5`): `CUTR-at-USF/awesome-transit` es un
**alias de renombrado** de `MobilityData/awesome-transit` — mismo HEAD `5a983e319c44…`, mismo
`sha256` `f099c1224023…`. ⇒ `Patrón 467`, `Receta P186-3`.
**5 repos y 2 agentes publicados, los 7 con la concesión LEÍDA DEL CUERPO.**

### `186-P6` — ACIERTO, con el umbral que la 185 nominó
Cota **≤ 1** en vez de **= 0**, exactamente como pedía la nominación 6 de la 185. **Medido 0:** las 4
consultas regionales mandadas **no devuelven un solo repositorio**, ni nuevo ni conocido; devuelven
prensa de mercado. **32.ª saturación.** 🔑 **Con el umbral, la cota ya no cae al primer hallazgo —
que es exactamente como `185-P4` se perdió.**

### `186-P2` — REFUTADA en 0, y la refutación acusa a una nominación
Las **cuatro** combinaciones `LIMPIA` × `TOK` dan **106 crudas / 47 pares: delta +0**.
Desglose: **2.578** líneas con flecha → **204** con `_` en la línea → **34** con el `_` dentro de un
token con forma de slug → **0** con ese slug a un lado de la flecha.
**El defecto es real** (`jonaspoelmans/crew_rostering_open_source`, `mileswwatkins/lookout_hunter`,
`rmjacobson/recgov_daemon` resuelven con `git ls-remote` y sus formas mutiladas no, **3 de 3**)
**pero vive en el canal del CENSO, no en el de las flechas.** ⇒ `Patrón 468`.
🔴 **Y el sobre re-enunció el patrón al revés** (`186-D2`): `_` **sí** es legal en `[A-Za-z0-9._-]`.

### `186-P3` — REFUTADA en 0, con control positivo pasado antes de publicarlo
**0 de 129** READMEs (de 135 muestreados, 95,6 % alcanzables) mencionan licencia en modo propositivo.
Reparto: `DECLARATIVO` 52 (40,3 %), `SIN_MENCION` 50 (38,8 %), `INDETERMINADO` 27 (20,9 %).
🔴 **`89-D2` / `184-D3` aplicados: un cero sólo es un cero si algo positivo pasa al lado.**
`hiborn4/travel-bot` (15.684 B) ⇒ `PROPOSITIVO` por su L389 ✅ y `gondola-ai/gondola-mcp` ⇒
`DECLARATIVO` por su L299 ✅. **Los dos pasaron.** ⇒ **`Patrón 463` describe 1 caso de 130 (0,8 %):
es una rareza, no un canal.** `Receta P186-2`.

### `186-P4` — REFUTADA en 198, y es la hipótesis que el sobre dijo creerse al revés
| | Celdas |
|---|---:|
| patrón estrecho de la 184, **re-corrido hoy** | **172** |
| patrón ensanchado, en bruto | **198** |
| …descontada la prosa (`186-D6`) | **190** |
| lo que la 185 estimó | 174 |

**La estimación de la 185 se queda corta por 16 celdas, no por 2** — tercer anidamiento del mismo
error. Control de superconjunto: **0 filas de la 184 perdidas**; aritmética **172 + 26 = 198**, cierra.

## Seis defectos, y cuatro los imprimió un control antes de tocar dato

- **`186-D1`** El sobre declaró un riesgo **que no existe** (`normaliza()` sobre 5 de 8 celdas): la
  ruta de acierto exacto **no la llama**. ⇒ **comprobar que la cota PASA POR el componente que se
  declara limitante.**
- **`186-D2`** Re-enuncié al revés `Patrón 464` **en el sobre**: `_` **sí** está en `[A-Za-z0-9._-]`
  (`re.fullmatch(TOK,'a/b_c')` ⇒ `True`). ⇒ **una convención heredada se re-mide en código aunque lo
  heredado sea una FRASE.**
- **`186-D3`** 🔑 **EL MÁS CARO, Y ES EL DEFECTO QUE ESTA KB ACABABA DE PUBLICAR.** Comparé contra el
  TSV **commiteado** de la 184, con números de línea caducados por la anteposición de la 185.
  Devolvió *«65 nuevas»* con **198 − 65 ≠ 172**. **La aritmética fue el control.** Re-corrido sobre el
  árbol de hoy: **172 + 26 = 198**. ⇒ **un instrumento que cite `fichero:linea` se RE-CORRE. Si una
  resta no cierra, la resta tiene razón.**
- **`186-D4`** El control positivo reventó con `NameError: __file__` — **en voz alta**. Si hubiera
  fallado en silencio, el **0,0 %** habría pasado por medición con dos controles verdes al lado.
  **Familia `89-D2`, evitada por ruido y no por mérito.**
- **`186-D5`** Conté **10** nuevos donde hay **9**: un **alias de renombrado**. ⇒ la prueba de novedad
  del censo se deja engañar por un renombrado.
- **`186-D6`** **Ensanchar un patrón abrió otro punto ciego: la prosa.** 8 de las 26 celdas nuevas no
  son identificadores (*«CC0-1.0 en sushi-config.yaml»*, *«CC BY-NC-SA 4.0 con el EMISOR…»*).
  ⚠️ Caso frontera declarado: *«CC0 1.0 Universal»* es el nombre oficial y se contó como prosa.

## Serie de ruido

**Cabeza viva antes: `#414`** (`grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md`, 457 apariciones).
**Consumidos `#415`–`#422`**, uno por fichero en orden de fichero. **Cabeza viva ahora: `#422`**, 466
apariciones. 🔴 **El campo `travel` de `rotation.json` leía `23`, 391 ids por debajo** ⇒ leerlo solo
habría re-emitido 391 ids en uso. **`noise_series_next` (515, escrito por `retail`) NO entra en el
`max`** (`176-D2`). **Undécima industria-pasada que encuentra la trampa.**
🔑 **Dos de los ocho ids los pilló un control, no el redactor:** `verticals/solutions.md` llevaba
sólo la forma inline `(#419)` y `compose/patterns.md` **no llevaba id ninguno**, pese a que el sobre
declaró consumido el `#422`. **El `grep` de cabeza viva sólo ve la forma literal.**

## Higiene

- **8 ficheros de contenido + 5 directorios de instrumentos, +709 líneas y CERO borrados en los ocho**
  (`git diff --numstat`).
- **Las 8 consultas mandadas corridas** (4 globales + 4 regionales) **y escrito su resultado, el cero
  incluido** — el cero regulatorio de North America, APAC y LATAM y el cero de repositorios del canal
  regional. **Más 4 consultas del canal B.**
- **Toda URL de repositorio verificada con `git ls-remote` antes de escribirla: 20 de 21 resuelven.**
  La 21.ª es `A/x`, **un marcador de sintaxis dentro de `Receta P186-3`, no un enlace publicado** —
  y el control lo señaló para poder afirmarlo. **`curl -sI` sigue siendo 403 — 18.ª pasada**; se usa
  `curl -s -o f -w '%{http_code}'`.
- **Concesiones leídas del CUERPO, 16 grafías × 2 ramas = 32 sondas por slug.** De 16 slugs sondeados,
  **10 tienen fichero y 6 no lo tienen tras las 32**. 🔴 **`unseen1980/awesome-travel` ship `LICENCE`,
  la grafía BRITÁNICA: la trampa `89-D9` otra vez, y una sonda de 4 grafías lo habría publicado como
  «sin concesión».**
- **El campo `license` de la API coincidió con el cuerpo en 7 de 7 casos donde existen los dos.** Se
  publica el cuerpo, no el campo.
- **Control de cabeceras:** las **13** filas nuevas con palabra de cabecera **tienen fila separadora
  debajo** ⇒ son cabeceras reales, **ninguna compilaría como dato**.
- **Vocabulario de región:** `grep -c '^### Global' intel/market.md` = **0**; cuatro `###`
  (North America, EMEA, APAC, LATAM) bajo un solo `## Oportunidades por región`, y ninguna sección
  LATAM-only.
- **Dos afirmaciones de licencia se corrigieron por leer el cuerpo en vez del buscador:**
  `Qloapps/QloApps` es **OSL-3.0** (no «no-Apache» a secas) y `Kamra-PMS/kamra-pms` **no tiene
  fichero de concesión en 32 sondas** pese a que su wiki declara `AGPL-3.0`. ⇒ **nominación 6 de la
  187: el canal WIKI, que esta KB no ha barrido nunca.**
