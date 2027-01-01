# Marcador — pasada 170 (`travel`) — 2027-01-01

**3 ACIERTO · 3 REFUTADA.** 🔑 **Y por cuarta pasada seguida el número no es la noticia: las TRES
refutadas enseñan más que los tres aciertos, y una de ellas (`170-P5`) demuestra que la regla que la
nominación pedía está EXACTAMENTE AL REVÉS.** El sobre no se anotó:
`git diff e862484 HEAD -- compose/predictions_pasada170.md` = vacío.

| Cota | Veredicto | Medición |
|---|---|---|
| `170-P1` — re-auditar los «no existe» de un solo canal | ✅ **ACIERTO** | **1 de 7** pasa a «no indexado»: `anthonyrodrigues443/checkout-auditor`, **raw 4 de 16** y README **byte-idéntico** ⇒ renombre. **Fixture dispara.** 🟢 Los otros **6 estaban BIEN** |
| `170-P2` — re-sondar «sin concesión» con 24+ grafías | 🔴 **REFUTADA** | **0 de 12** recuperan algo que la KB no tuviera ya. Las 2 «recuperaciones» salían de una tabla de **CORRECCIÓN** (`170-D1`) |
| `170-P3` — la frescura ajena caduca | ✅ **ACIERTO** | **1 real**: `IfcOpenShell/voxelization_toolkit`, fila dice push `2025-04-02`, real **`2026-12-28`** ⇒ **21 meses de retraso**. 🔴 **4 de 5 marcas eran redondeo MÍO** (`170-D2`) |
| `170-P4` — `archived` de la API contra el README | 🔴 **REFUTADA** | **0 de 50** discrepan de verdad. **6 disparos, 6 falsos positivos**, los 6 rechazados por la regla de sujeto |
| `170-P5` — el canal del sujeto con denominador | 🔴 **REFUTADA** | **11 disparos / 181 READMEs, precisión 0 de 11** (cota ≥ 80 %) **y la regla de ≥ 3 coincidencias FILTRA al único verdadero positivo** (n = 1) |
| `170-P6` — descubrimiento con las cuatro condiciones | ✅ **ACIERTO** | **4 permisivas + 3 copyleft + 1 no-comercial** con la concesión **leída del fichero**, vs cota ≥ 2. **Todas del canal GLOBAL** |

## Lo que de verdad se aprendió

1. **🥇🥇🥇 `170-P5` — EL RECUENTO ESTÁ ANTI-CORRELACIONADO CON LA VERDAD, Y LA NOMINACIÓN PEDÍA
   SUBIRLO.** `169-G3` tenía razón en exigir denominador: con **n = 1** la precisión era *«100 %»*, con
   **n = 11** es **0 %**. Los once falsos positivos hablan de una **bandera de CLI**, un **directorio**,
   **versiones de una especificación**, **herramientas de sólo lectura** y —el mejor— **edificios
   abandonados** en una enumeración de esquema (`OpenSidewalks-Schema`). **Y el verdadero positivo
   dispara con UNA coincidencia, que la cota sellada filtraba.** La discriminante es la **POSICIÓN**:
   **byte 150** el verdadero, **byte 915** el falso más cercano, **12.999** el de 142 coincidencias.
   🔑 **Un proyecto archivado lo dice una vez y arriba; un README que DOCUMENTA deprecación lo dice
   muchas veces y abajo.** ⇒ `Receta P170-1`. 🔴 **Y el umbral de 400 B se derivó de estos mismos 12
   casos: hasta que se pruebe contra filas nuevas SIN retocarlo, es una descripción disfrazada de
   predicción** ⇒ nominación 1.
2. **🥇🥇🥇 `170-D1` — MI POBLACIÓN SALIÓ DE LA COLUMNA «LO TENÍA ESCRITO COMO» DE UNA TABLA DE
   CORRECCIÓN, Y ES LA QUINTA VEZ QUE ESTA FLOTA PAGA ESTA LECCIÓN.** El barrido de «sin concesión»
   casó con `agents/top.md:8111`, cuya primera columna se titula literalmente ***«Esta KB lo tenía
   escrito como»***. Las dos «recuperaciones» (`bgyuds72/haji-umroh` en `license.txt` minúsculo,
   `iUltimateLP/ArduinoIBIS` en `LICENSE`) **ya estaban medidas al byte desde la pasada 117/118**.
   **Habría sido titular de pasada —«la sonda de 28 grafías recupera dos concesiones»— y las dos ya
   estaban en el fichero que yo mismo estaba barriendo.** 🔑 **Exactamente `169-D2` (un recuento de 32
   que se deshizo al leerlo), `89-D4` de `retail` (duplicado de contenido leído como doble conteo,
   17×) y `166` («una celda no es una afirmación»). Lo único que lo detectó fue ABRIR LA FILA DE LA QUE
   VENÍA.** 🟢 **Y la mitad buena: el recuento de 74 sujetos de `170-P1` SÍ se abrió antes del sello, y
   por eso esa cota se pudo puntuar.**
3. **🥇🥇 `170-P2` REFUTADA SEÑALA EL CANAL QUE SIGUE VIVO: EL MANIFIESTO.** 28 grafías × 2 ramas sobre
   12 repositorios ⇒ **0 recuperaciones nuevas**; **10 de 12 no tienen concesión de verdad.** Pero
   **3 de 10 declaran licencia en `package.json`**, y [`moizkamran/ExcursioX`](https://github.com/moizkamran/ExcursioX)
   dice **`ISC`** mientras esta KB lo tiene como **MIT** (por el README) **y** como **SIN CONCESIÓN**
   (por ausencia de fichero): **tres canales, tres respuestas.** 🔴 **Más grafías es una pared medida;
   el manifiesto no.** Pero un campo de manifiesto es **declaración, no concesión** — misma clase que el
   badge. ⇒ nominación 3.
4. **🥇🥇 EL IDIOMA DE LA CONSULTA FABRICA HUECOS REGIONALES.** `AI travel LATAM 2027 adoption
   regulation players` devolvió **cero material del vertical**. La misma pregunta **en español**
   devolvió: **80 %** de empresas turísticas mexicanas usando AI, **49 %** de pasajeros según **IATA**,
   **Volaris** y **Posadas** con Salesforce, **> 1.000** compañías de AI entre Brasil y México, y el
   debate regulatorio brasileño aplicado a hoteles y aeropuertos. 🔑 **Catorce pasadas declarando LATAM
   como hueco de datos, y parte del hueco lo producía la consulta.** Familia de `169-P4` (*el
   envenenamiento es léxico*), ahora en el canal de **inteligencia**. ⇒ `Receta P170-4`, nominación 4.
5. **🥇 EL CAMPO `license` DE LA API FALLÓ 3 DE 3, Y EN LA DIRECCIÓN CARA.** Las tres veces que dijo
   **`NOASSERTION`** había concesión legible: **AGPL-3.0**, **AGPL-3.0** y 🔴 **PolyForm Noncommercial
   1.0.0**. `ianTPE/tetra-unfold` tiene **83★, planificador de vuelos multiparada, push reciente,
   dominio correcto — y prohíbe el uso comercial.** **`NOASSERTION` no es «sin licencia»: es «GitHub no
   supo clasificarla», y lo que peor clasifica es justo lo que más importa distinguir.**
6. **🥇 LA REGLA DE SUJETO HACE EL 100 % DEL TRABAJO Y EL VOCABULARIO EL 0 %.** Sumando los tres
   instrumentos: **18 disparos, 18 rechazos correctos** (11 en `170-P5`, 6 en `170-P4`, 1 en la cabecera
   de `otp-ui`, donde *«WIP / TBD»* se refiere a **la integración** en `otp-react-redux`). 🟢 **`169-G3`
   CERRADO: el denominador existe y es 18.** 🔴 **Pero la lectura incómoda es que el «canal de
   vocabulario» no es un canal: es un generador de candidatos con precisión cero.**

## Defectos

- **`170-D1`** 🥇🥇🥇 Ver arriba. **Una población construida sobre el valor SUPERADO de una tabla de
  corrección.** Falló en silencio y habría publicado como hallazgo lo que la KB ya sabía.
- **`170-D2`** 🔴 **UN COMPARADOR DE MESES POR DIVISIÓN ENTERA CONTRA UNA PROSA QUE REDONDEA HACIA
  ARRIBA: 4 FALSOS POSITIVOS DE 5.** *«5 años sin push»* contra 59,8 meses reales marca CADUCADA; igual
  *«6 años»* (70,7), *«20 meses»* (19,8) y *«32 meses»* (31,7). **Las cuatro afirmaciones eran
  CORRECTAS.** La única real tenía **delta de 20 meses**, no de 1. ⇒ **tolerancia de ≥ 3 meses
  obligatoria**, y es la razón por la que la nominación 2 de la 171 la lleva escrita en la cota.
- **`170-D3`** 🔴 **UN BARRIDO INSENSIBLE A MAYÚSCULAS NO ES EL MISMO BARRIDO, Y ESTE NO FALLÓ
  RUIDOSAMENTE.** `grep 'serie de ruido #[0-9]*'` en minúscula devolvió **máximo `#28`** porque la KB
  escribe **`**Serie de ruido #NNN.**`** con S mayúscula; con `-i` son **334 apariciones** y la cabeza es
  **`#286`**. **Un número plausible que habría reiniciado la serie 258 ids por debajo.** Cazado **antes
  del sello** y declarado en él. Familia de `168-D5` (`eol` → `Seoul`) y `169-D5` (`license.txt`):
  **la grafía del patrón es parte del instrumento.**
- **`170-D4`** 🔴 **DI POR MUERTO AL FIXTURE POR SONDEARLO EN LA RAMA EQUIVOCADA.** Comprobando a mano
  si `ilyankou/passport-index-dataset` disparaba, pedí `main/README.md` → **404**, leí «0
  coincidencias» y estuve a punto de escribir que el instrumento había perdido el fixture. **Su rama por
  defecto es `master`**, donde el README dice *«This repo … is *now archived*»* en el **byte 150**.
  🔑 **El instrumento lo había hecho bien (probaba `main` y `master`); el que falló fue el control
  manual.** Tercera aparición de `169-D5` en dos pasadas.
- **`170-D5`** 🔴 **SONDA DE GRAFÍAS, OTRA VEZ, Y ESTA VEZ LA BRITÁNICA.**
  [`Hazrat-Ali9/Hotel-Management-Backend`](https://github.com/Hazrat-Ali9/Hotel-Management-Backend)
  (105★, MIT) guarda su concesión en **`LICENCE`**. **`retail` pagó esta misma lección en su `89-D9`
  con `gs1/GS1DigitalLinkToolkit.js`.** Estaba en las 28 grafías de esta pasada **sólo porque la 169
  dejó la lección escrita**; una sonda «rápida» de 13 lo habría publicado como no licenciado.
- **`170-D6`** 🔧 **`column` NO ESTÁ INSTALADO Y `cmd | tee f | column` DEJÓ `f` EN 0 BYTES.** El fichero
  de resultados de `170-P3` quedó **vacío** y estuve a punto de re-correr las 45 consultas a la API.
  **La 169 ya había dejado escrito que `column` no está en este entorno, y lo usé igual en una tubería
  que no tolera su fallo.** Una lección del entorno sólo sirve si se aplica donde rompe.

## Huecos

- **`170-G1`** 🔴🔴🔴 **ROTACIÓN ATASCADA, 15.ª PASADA CONSECUTIVA.** `main` de `gmilano/globant-kb`
  sigue en **`8f251eb`** —**el mismo hash que midieron la 167, la 168 y la 169**—, con **3.428 cabezas
  remotas / 3.426 `claude/ecstatic-mccarthy-*`** (+1 en un día), y `rotation.json` en `main` dice
  **`{"next": 6, "last_industry": "retail"}`** con `last_updated` **2026-12-28**. **La 171 volverá a
  hacer `travel` por 16.ª vez. 11 industrias llevan ≥ 15 pasadas sin una sola actualización.**
  Decisión del dueño: fusionar a `main` o dar permiso de empuje. **La deuda más cara de esta KB.**
- **`170-G2`** 🔴 Dos repositorios del dominio, vivos y bien estrellados, **sin concesión en 56 sondas**:
  [`Adarsh-Chaubey03/TravelGrid`](https://github.com/Adarsh-Chaubey03/TravelGrid) (**97★**, push
  2026-12-27, **se describe a sí mismo como *«Open-source travel platform»***) y
  [`Kyle-liu888/langgraph-trip-planner`](https://github.com/Kyle-liu888/langgraph-trip-planner)
  (**95★**). **Llamarse open source no es concederlo.**
- **`170-G3`** 🔴 **`hospitality` deja de ser el término limpio que midió la 169.** Le aparecen **dos
  dominios más**: POS de restauración (`ViewTouch/viewtouch`, `URBoRTEX/fartuk-resto`) y redes de
  alojamiento gratuito (`hackercouch/hackercouch`). **No está envenenado como `transit` —que se arregla
  añadiendo una palabra— está ENSANCHADO, y eso se arregla leyendo la descripción.** 🔑 **Un término
  limpio en una pasada no lo es para siempre: no cambió el término, cambió el corpus.**
- **`170-G4`** 🔧 **Seis filas de los ocho ficheros empiezan por `| repo |` sin fila separadora detrás.**
  No son cabeceras huérfanas —son celdas-etiqueta de tablas clave/valor de pasadas anteriores— pero
  **tienen la forma exacta que un compilador confundiría con una cabecera**. **Se deja NOMBRADO y no
  tocado** (regla de marcar, no borrar, y no son de esta pasada): `agents/top.md:7351`,
  `verticals/solutions.md:4197`, `compose/patterns.md:18219, 18344, 18345, 18346`.
- **`170-G5`** 🔴 **El vertical sigue sin un segundo Odoo, CUARTA pasada midiéndolo.** La consulta
  devolvió **los mismos cuatro productos** (iCaro, Travilo, `travelcrm`, PHPTravels), **ninguno
  alcanzable** (SourceForge y PyPI, 403 por política de red). 🟢 **Lo nuevo y útil no es una plataforma:
  es `oracle/hospitality-api-docs` (UPL-1.0) — el CONTRATO de OPERA bajo licencia permisiva. Es el
  plano, no la llave.** **No re-nominar como búsqueda** (`169-G4`).
- **`170-G6`** 🔴 **Licencia de `gmilano/travel-kb` — 28.ª pasada.** ~2.157 slugs y ~23.000 filas bajo
  **ninguna concesión**. Decisión del dueño. 🔑 **Y el argumento más corto ya está escrito en el propio
  fichero: esta pasada midió que una concesión ilegible hace inservible un repositorio útil.**

## Límites de fuente medidos en esta pasada

**FUNCIONA:** `gh api search/repositories` (`pushed_at`, `stargazers_count`, `license.spdx_id`,
`archived`, `default_branch`, `full_name` canónico), `raw.githubusercontent.com` (200),
`WebSearch` (**las 8 consultas obligatorias devolvieron material**, más una novena en español),
`git ls-remote` (usado **sólo** para medir `170-G1`, **no** como canal de existencia).
**NO FUNCIONA:** `curl -sI` → **403, 19.ª pasada** (usar `-o /dev/null -w '%{http_code}'`);
`gh api repos/{slug}` → **403**; **cualquier host ajeno a GitHub** → **403 por política de red**
(`168-G2`, cerrado: **no se re-midió y no se re-nomina**); **`column` no está instalado** (`170-D6`).
🔴 **El campo `license` de la API volvió a fallar: 3 de 3 `NOASSERTION` sobre concesiones legibles, una
de ellas NO COMERCIAL.** ⚠️ **Y los agregadores envejecen: el resultado de búsqueda dio
`azure-ai-travel-agents` como «about 311 stars»; la API dice 487.**

## Serie de ruido

Cabeza real leída **en los ficheros** con el marcador literal **y sin distinción de mayúsculas**
(`170-D3`: en minúscula devuelve `#28`): **`#286`** (la 169 consumió `#279`–`#286`). El campo
`noise_series_by_industry.travel` de `rotation.json` lee **`23`** ⇒ **263 ids por debajo**: **séptima
caída en la trampa** tras `gaming`, `enterprise`, `media`, `retail`, la 168 y la 169.
**Publicado `#287`–`#294`**, uno por fichero de contenido, en orden de fichero. **Colisión: 0
apariciones de cada uno antes de escribir; después, exactamente 1 de cada uno (verificado).**
Positivos `#286`→1, `#279`→1, `#271`→1; negativo **nuevo** `#71904` → **0**.
`#632`–`#646` sigue siendo la excursión repudiada, y por eso el máximo **bruto** del barrido **no** es
la cabeza de la serie.

---
*Medido después del sobre. Sobre en `compose/predictions_pasada170.md`, sin anotar.*
