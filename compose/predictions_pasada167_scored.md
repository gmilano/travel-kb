# Marcador — pasada 167 (`travel`) — 2027-01-01

**5 ACIERTO · 1 REFUTADA.** 🔑 **Y 5-de-6 NO es un buen resultado aquí: `167-P3` y `167-P5` se
cumplieron por su DISYUNTO DÉBIL, y el hallazgo más valioso de la pasada —los términos de consulta
envenenados— NO ESTABA SELLADO.** El sobre no se anotó: `git diff faa8d09 -- compose/predictions_pasada167.md` = vacío.

| Cota | Veredicto | Medición |
|---|---|---|
| `167-P1` — 185 «sin fila», uno a uno | ✅ **ACIERTO** | **181 de 185 vivos (97,8 %)** vs cota ≥ 120 ⇒ **1,5× la cota**. 4 `NO_RESUELVE` |
| `167-P2` — el renombre como 4.ª causa | ✅ **ACIERTO** | **12 de 27** nombres viejos de `pares27.tsv` entre los 185 vs cota ≥ 8 |
| `167-P3` — los 27 destinos canónicos | ✅ **ACIERTO (por el disyunto débil)** | **6 de 27** vs cota ≥ 3 — pero **5 son ARCHIVADOS y 0 son un tercer nombre** |
| `167-P4` — proteger las 36 filas falsas | ✅ **ACIERTO** | **5 tablas / 36 filas** antes y después; **5 notas insertadas; 0 líneas borradas** |
| `167-P5` — canal regional (b) | ✅ **ACIERTO (y la cota midió poco)** | **1 de 4 regiones** (APAC: `zhilv-yuntu`, 384★) vs cota ≥ 1 — **pero el repo NO TIENE CONCESIÓN** |
| `167-P6` — canal global | 🔴 **REFUTADA** | **1** (`aws-samples/personalized-travel-itinerary-planner`, MIT-0) vs cota ≥ 2 |

## Lo que de verdad se aprendió, y ninguna de las tres cosas era una cota

1. **🥇🥇🥇 LOS TÉRMINOS DE LAS CONSULTAS REGIONALES OBLIGATORIAS ESTÁN ENVENENADOS.**
   `turismo` → **Gran Turismo, 19 de 27 (70,4 %)**; `voyage` → **Voyager, 23 de 30 (76,7 %)**;
   `Reise` → **1 resultado en total**. **Seis pasadas de «el canal regional está saturado»
   descansaban en parte sobre consultas que nunca llegaron a preguntar.** Corrige parcialmente una
   conclusión que esta KB sostiene desde la 158. **Emergió del barrido; no la predijo nadie.**
2. **🥇🥇 `pushed_at` NO VE UN AVISO DE ABANDONO (`167-D2`).** `findtrip`: 497★, push 2026-02-23,
   `archived: false` — **pasa el piso de salud** — y su README empieza con `作者声明：此项目不在维护`.
   La regla de `retail` (`89-P3`, construir sobre `pushed_at`, 29×) es correcta y **aun así
   insuficiente: mide COMMITS, no INTENCIÓN.**
3. **🥇 EL MAPA DE RENOMBRES ES UN PREDICTOR, NO DOCUMENTACIÓN (`167-P2`).** 12 de 27, y el
   mecanismo probado: `repo:facebook/prophet` → **HTTP 422**, y **un 422 tumba un lote de 10**.
   **El fichero estaba en disco desde la 164 y nadie lo usó para pre-traducir.**

## Defectos

- **`167-D1`** 🔴 **Mi lector devolvió `MIT` y la concesión es `MIT-0`.** El patrón
  *«permission is hereby granted, free of charge»* casa las dos, porque **lo que distingue a MIT-0
  es una AUSENCIA** (le falta la cláusula de atribución). **Una subcadena no puede ver una cláusula
  que no está.** 🔑 **Y la API acertó donde el lector de bytes falló — primera vez en esta KB.**
  La regla *«la API es una afirmación de terceros»* sigue valiendo; **lo que NO vale es su
  recíproca: leer el fichero tampoco basta si sólo se buscan presencias.**
- **`167-D2`** 🥇🥇 Ver arriba. **El piso de salud necesita un segundo canal: la prosa del README.**
- **`167-D3`** 🔴 **`LICENCE.txt`, la grafía británica, otra vez — y en EUROCONTROL.**
  `eurocontrol-bada/pybada` es **AGPL** y una sonda de 4 grafías lo habría publicado como «sin
  concesión». Esta KB y `retail` ya lo habían pagado (`89-D9`). **El lector de esta pasada barre
  16 grafías × 2 ramas y por eso lo vio. La lección se aplicó ANTES de volver a pagarla.**
- **`167-D4`** 🔴 **LA INSTRUCCIÓN DE LA NOMINACIÓN ERA INERTE.** Se pedía *«registrar el código
  HTTP»* y es **403 en los 185, incluidos los 4 que no resuelven.** **Un canal constante no separa
  nada**; usado solo, habría dictaminado «185 de 185 muertos». El veredicto de `167-P1` descansa
  **entero** en `ls-remote`. 🔑 **Sólo se vio por correr los dos canales a la vez.**
- **`167-D5`** 🟢 **Positivo, y conviene registrarlo:** ante la **OSL-3.0** de QloApps el lector
  devolvió **`SIN_FAMILIA_RECONOCIDA`** en vez de inventar una familia. **Es el inverso exacto del
  `89-D3` de `retail`** (allí el clasificador llamó PROPIETARIA a la OpenLDAP Public License).
  **Una clase residual honesta vale más que una familia equivocada.**
- **`167-D6`** 🔴 **Tres cifras de adopción que no concuerdan**, dos atribuidas al mismo instituto
  (**52 %** desde 33 % vs **56 %** desde 43 %) y dos que difieren **7,5×** (**6 %** «escalando en
  producción» vs **45 %** «escalando o ya escalado»). **Se publican las cuatro en la misma tabla
  con su base**, que es la lección de `166-D5` aplicada en vez de re-aprendida.
- **`167-D7`** 🔴 **El PL 2338 brasileño está EN DISPUTA**: una fuente lo da ya pasado por la
  Cámara; otra espera el voto en **feb-2027**. La 166 escribió *«Brasil apareció … si prospera»*
  **sin fijar la cámara**, que es el dato del que depende la fecha.

## Huecos

- **`167-G0`** 🔴🔴🔴 **12.ª pasada consecutiva de `travel`.** `origin` de `gmilano/globant-kb`:
  **3.425 cabezas, 3.423 `claude/ecstatic-mccarthy-*`** (+1 en un día). `rotation.json` en `main`
  sigue en `{"next": 6, "last_industry": "retail", "last_updated": "2026-12-28"}`; `HEAD` de `main`
  sigue siendo **`8f251eb` del 2026-12-31 17:44** — **hoy no ha empujado nadie, ni la otra rutina.**
  **Decisión del dueño.**
- **`167-G1`** 🔧 **Un TERCER estado de `search/repositories`**: **422** (no indexado/renombrado,
  **y tumba el lote**) ≠ **`total_count: 0` bien formado** (`git` resuelve, el índice no tiene fila)
  ≠ **fila**. **Mi propio bucle guardó el segundo como `null` tras un `--jq` con `2>/dev/null`** y
  estuvo a un paso de publicarlo como ausencia (`89-D8` de `retail`). Detectado **releyendo la
  respuesta cruda, no el resumen.**

## Límites de fuente de esta pasada

**FUNCIONA:** `WebSearch` (las 8 consultas obligatorias + 6 de idioma local), `gh api
search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`, `archived`),
`raw.githubusercontent.com`, `git ls-remote`.
🔴 **NO FUNCIONA:** `curl -sI` → **403, 18.ª pasada**; `gh api repos/{slug}` → **403**;
**el HTML de `github.com` → 403 CONSTANTE, así que el código HTTP no es un canal de vida**;
los dominios oficiales de la UE **siguen inalcanzables** (3.ª pasada declarándolo).
**`gmilano/travel-kb` necesitó `add_repo(access:push)` antes de poder empujar: presupuestar ese paso.**

## Tokens inutilizables que añadiría esta pasada si se leyera mal

Una cota de «repo nuevo» **sin exigir concesión** (`167-P5` se cumplió y no produjo nada
adoptable) · un disyunto débil (`o están archivados`) leído como si hubiera probado el fuerte
(`167-P3`: **0 terceros nombres**) · `pushed_at` como prueba de mantenimiento ·
el **código HTTP** como canal de vida en este entorno · una subcadena de concesión como prueba de
**familia** cuando la familia se define por una **ausencia** · una traducción del término de
consulta como si fuera el término · **«sin fila» como «muerto»** (97,8 % de contraejemplos).
