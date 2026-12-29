#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND al EOF de `intel/trends.md`. Convencion MEDIDA en la 111 y la 112:
`## Added YYYY-MM-DD (pasada NN) -- titular` + subsecciones `###` numeradas + al final
`### 🥇 NOMINACIONES PARA LA PASADA NN+1`.
🔴 `111-D6a`/`112-D7`: la serie de ruido aqui va SIN NEGRITA, como referencia cruzada."""
import os
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUTA = "intel/trends.md"

BLOQUE = """
## Added 2026-12-29 (pasada 113) — el estrato existe, esta KB ya lo publica, y la sonda no lo encuentra: para un token corto y homónimo `search/repositories` no es un canal de descubrimiento

> Doce artefactos y programas con nombre propio del vertical, sondeados como aguja desnuda:
> **358 fichas etiquetadas a mano, 88 positivos de dominio (24,6 %), 44 slugs nuevos con la
> concesión leída del fichero.** Serie de ruido `#53`. **Esta pasada estrena la obligación 140** y
> **cinco de sus once mitades salieron REFUTADAS** — tres de ellas en la dirección contraria a lo
> sellado, que es donde está el valor.

### 1. 🥇🥇🥇 **El fallo de la sonda es de RECALL, y la precisión no lo puede ver** — 2026-12-29, pasada 113

Esta KB publica **25 repositorios** cuyo nombre contiene el token de cuatro de las doce agujas:
**`NDC` 11** (`airtechzone/ndc-xml-172`, `damadov/iata-ndc-java-api`, `chrisstina/ndc-json2xml`,
`freelane/ndc-17.2`…), **`VDS` 4** (`tsenger/vdstools`,
`australian-passport-office/vds-nc-reader-library-android`, `kurzdigital/vds-jvm`, `li0ard/vds`),
**`SSIM` 7** (`skhrvg/iata-ssim`, `rok/ssim`, `ezzaze/ssim-parser`…) y **`SSM` 3**.
**La aguja desnuda devuelve 0 de los 25.** Se probaron **las cuatro** configuraciones de la
consulta y fallan las cuatro: `sort=stars` **0/25**, `in:name`+`stars` **0/25**, sin `sort`
(relevancia) **1/15**, `in:name` sin `sort` **0/15**.
🔑 **`in:name` no movió el recall y apenas el denominador** (`NDC` 3998 → 3878, un 3 %): **el
mecanismo es el orden por estrellas con ventana de 30**, porque los repositorios de dominio de este
vertical tienen 0–5 estrellas y cualquier homónimo con 20 los sepulta. ⇒ `Patrón 185`.
📌 **La ruta que sí funciona está medida en el corpus: un token VECINO del mismo estrato.**
`li0ard/vds` entró por `emrtd` en la 112, no por `vds`.
🔴 **Y la consecuencia para toda conclusión anterior de esta KB del tipo «la aguja no capta»: sin
medir el recall contra los miembros que la propia KB ya publica, esa frase no distingue un estrato
vacío de un estrato invisible.**

### 2. 🥇🥇🥇 **Las dos mitades de la hipótesis sellada cayeron en direcciones OPUESTAS, y el confundido que declaré era el mecanismo** — 2026-12-29, pasada 113

El sobre predijo que captarían las agujas que son un **FORMATO DE FICHERO** y no las que son un
**PROGRAMA DE NORMA**. Medido sobre las 8 agujas limpias: **FORMATO 0 de 5 superan el 50 %
(`113-P1b` REFUTADA)** y **PROGRAMA 1 de 3 (`113-P1b` ACIERTO)** — y **la única aguja que capta,
`OpenTravel` (76,7 %), está sellada como PROGRAMA.**
El mismo sobre declaró el **largo del token** como confundido (`Patrón 177`) y predijo que el
criterio FORMATO clasificaría mejor. **Medido: FORMATO 2 de 8 · largo ≥ 5: 6 de 8.** Sobre las 12,
**4 contra 9**. ⇒ `113-P1c` **REFUTADA**, y el criterio sellado queda **por debajo del azar
(6/6)**. 🔑 **El confundido era el mecanismo, y declararlo como confundido es lo único que permitió
medirlo.**
📌 **Post-hoc y NO COBRADO:** `total_count` —que llega en la misma llamada, antes de etiquetar nada—
ordena mejor que los dos: las **2** agujas con `total_count < 100` son exactamente las **2** que
superan el 50 %, y el criterio acierta **11 de 12**. **El umbral se eligió después de ver los
datos**; va sellado para la 114 con prueba fuera de muestra.

### 3. 🥇🥇 **Dos arreglos de la misma pasada se CANCELARON, y puntuarlos por separado lo ocultó** — 2026-12-29, pasada 113

`113-P2a` se selló como *«≥ 10 de las 13 filas solo-plural se recuperan con `s?`»* y midió **9**:
**REFUTADA**. La causa no es el arreglo. De las 13 filas que `112-D2` identificó, **2 dependían de
términos que la poda de `112-P1` —de la MISMA pasada— eliminó del vocabulario**
(`ayushsharma82/AsyncElegantOTA` por `ota`, `harryjo97/GDSS` por `gds`). El universo recuperable era
**11**, y sobre 11 el arreglo recupera **9 de 9 posibles: el 100 %**.
🔑 **El arreglo funcionó perfectamente y la predicción cayó, porque la nominación heredó un
denominador de antes de la poda.** ⇒ `Patrón 184`: cuando una pasada publica dos hallazgos sobre el
mismo artefacto, el denominador de la nominación derivada **se re-deriva después de aplicar el
hermano**. **Cada uno era correcto en su propia hoja.**
✅ Y la otra dirección, que era obligatoria (110): **el FP sobre 270 fichas negativas independientes
sube de 24 a 26, exactamente +2** sobre una cota de *«no más de 2»* ⇒ `113-P2b` **ACIERTO, al borde
exacto**. Los dos únicos nuevos son `fabkury/n2c` (*«Maps NDCs to drug classes»*, el homónimo
farmacéutico) y `halilkirazkaya/netexec-automator-beta`.

### 4. 🥇🥇 **La obligación 140 estrenada, y da un caso de cada clase en la misma pasada** — 2026-12-29, pasada 113

**Obligación 140: toda cota se sella con un CONTROL NEGATIVO DEL OPERADOR** —un caso donde el
operador DEBE devolver el valor que la falsa— **ejecutado e impreso antes de leer el dato.**
Razón: `112-D5` midió `112-P4a` al 100 % con un margen enorme y **no midió nada**, porque el
operador no podía fallar.

| Predicción | Margen | ¿Puede fallar el operador? | Resultado |
|---|---|---|---|
| `112-P4a` (numeral desnudo) | enorme | 🔴 **NO** (373/373) | acierto **vacío** |
| `113-P5a` (cifra CON unidad) | enorme (60 → 251) | ✅ **SÍ** (`999999 fichas` → 0) | acierto **legítimo** |

🔑 **La 139 sola no distingue las dos filas; la 140 sí.** ⇒ `Patrón 183`.
🥇 **Y su mitad barata se pagó en su primera corrida:** la comprobación de que el nombre de la aguja
no está en el vocabulario de la receta **sacó 4 de las 12 agujas del denominador ANTES de medir**
(`GBFS`, `NDC`, `NeTEx`, `TransXChange`), y se publican como **sombra**, sin puntuar.

### 5. 🥇🥇 **`113-P5a`: la cifra con su unidad fecha 251 de 324 denominadores que el numeral desnudo dejaba ambiguos** — 2026-12-29, pasada 113

**251 de 324 (77,5 %)** pasan a origen inequívoco (≤ 3 commits) buscando `«5 slugs»` en vez de `5`.
El corpus pasa de **49 a 300 de 373 inequívocos (13,1 % → 80,4 %)**, con colapsos de dos órdenes:
`5 slugs` **114 → 1 commit**, `7 filas` **112 → 2**, `22 slugs` **75 → 1**, `404 filas` **28 → 1**.
⇒ `Patrón 188`. **Cero red.** 📌 **Matiz medido y no supuesto:** con la unidad pegada el operador
**sigue devolviendo ≥ 1 commit en las 324 filas reales** —no elimina ninguna— y **devuelve 0 para
una cadena fabricada**. Eso es lo que lo separa de `112-P4a`.

### 6. 🔴 **`113-P3a` REFUTADA: cero disyunciones en 44 repositorios, y el barrido completo publicó igual una concesión equivocada** — 2026-12-29, pasada 113

`Patrón 182` halló **1 disyunción en 40** parando en el primer acierto. Esta pasada barrió **44
rutas por repositorio sin parar nunca** sobre **44 repositorios** y halló **0**: `113-P3a`
**REFUTADA** sobre un denominador de 44 ≥ 40, así que **es puntuable y se cobra como refutación**.
(`113-P3b` queda **vacía**: sin disyunciones no hay dirección que comparar. Estaba sellada NO
PUNTUABLE.)
🔑 **Y el hallazgo está en el fallo del propio barrido:** `marcplouhinec/opentravelmate` publica
`COPYING` con el texto literal de la GPL-3.0 **y `COPYING.LESSER`** (LGPL-3.0, 7651 B, HTTP 200),
que **no estaba en mi lista de 22 nombres**. La concesión real es **LGPL-3.0** y publiqué
`GPL-3.0`. **Una disyunción se ve contando ficheros; esto sólo se ve conociendo la relación entre
dos nombres: el segundo no añade una alternativa, REDEFINE el primero.** ⇒ `Patrón 187`:
**el barrido completo es NECESARIO y NO SUFICIENTE — el límite real es la LISTA DE NOMBRES.**

### 7. 🥇 **PRIMER caso en esta KB en que el campo `license` de la API le gana al lector de fichero** — 2026-12-29, pasada 113

`Price-Win/pricewin-skills-hub` tiene por título literal **`MIT No Attribution`**. Mi lector
publicó `MIT`; **la API dijo `MIT-0` y tenía razón.** Con `opentravelmate`, **2 de 44** lecturas
fueron mías y erróneas, **las dos en dirección RESTRICTIVA** — el inverso exacto de `Patrón 182`,
donde el fichero era más permisivo que la API. En la otra dirección, la API falló por
**`NOASSERTION` sobre concesiones reales en 2 casos** (`gcaguilar/bizidashboard` GPL-3.0,
`OpenTravel-Forum-2016/otaforum-tooling` Apache-2.0).
🔑 **La lectura correcta de `Patrón 166` deja de ser «la API es aserción de tercero y el fichero es
la verdad»: son dos canales con fallos COMPLEMENTARIOS.** El fichero falla en la **resolución de
título** y en la **lista de nombres**; la API, en **ausencia de match**. ⇒ `Patrón 186`.

### 8. **Lo que el canal obligado aportó, y lo que no** — 2026-12-29, pasada 113

`113-P4a` y `113-P4b` estaban selladas **NO PUNTUABLES** (margen 0): **las cuatro búsquedas
regionales no aportaron ni un repositorio nuevo verificado** —octava saturación regional
consecutiva— y **las cuatro globales sí aportaron dato de mercado nuevo y citable**. Se publican
como comprobación. Lo nuevo de esta pasada, con su fuente pegada:
- **Deloitte**: cerca de **un cuarto** de los viajeros declara usar gen-AI para planificar, y el uso
  **se triplicó de 2023 a 2025**. ⚠️ secundaria.
- **Phocuswright 2026**: proyección de que los agentes de AI podrían reservar **entre el 15 % y el
  50 % de los billetes aéreos en dos años**. 🔴 **Es un PRONÓSTICO, y el rango de 35 puntos es su
  propia advertencia.** ⚠️ `www.phocuswright.com` **sigue sin resolver desde este entorno** (quinta
  pasada): secundaria.
- **EMEA, y es la cifra de dinero**: las startups europeas de AI de viaje levantaron **158 M$ en los
  tres primeros trimestres de 2026**, **más del 20 % de todo el capital riesgo europeo declarado del
  año**. ⚠️ prensa sectorial.
- **EMEA, barreras del hotelero**: **privacidad y seguridad del dato 46 % · coste 42 · integración
  con sistemas heredados 40**. 📌 **Es la primera vez que esta KB tiene las tres barreras
  ordenadas**: la integración es la tercera, no la primera.
- **EMEA, adopción por edad**: **29 % de los 55–64 usa AI de viaje en 2026, frente al 18 % en 2024**
  (Marriott Bonvoy, 22.000 adultos, 11 mercados). ⚠️ cifra de parte.
- **LATAM**: **57 % de las empresas turísticas declaran necesitar formación en AI** (travel2latam) y
  **LATAM Airlines lanzó su propio agente de planificación de viaje**. 📌 **Primer operador privado
  grande de la región con agente propio**, frente al emisor público (Perú abril, Chile septiembre).
- **El suelo no se movió:** el cierre sigue en **< 1–2 % del volumen** (Skift), **sexta pasada
  consecutiva**.

### 9. 🔧 **Cinco defectos, los cinco míos, y tres los imprimió un control antes de publicar nada** — 2026-12-29, pasada 113

- **`113-D1`** 🥇 **la primera corrida de la mitad barata de la 140 leyó un SCRAPE RECURSIVO de 140
  cadenas** (claves y prosa de un JSON incluidas) **en vez de los 120 términos sellados.** Dio **los
  mismos 4 choques** que la versión correcta. 🔑 **Coincidir no valida el método**: el acuerdo fue
  casualidad y la comprobación se rehízo leyendo `CAPAS` por `ast` (128) menos los 8 podados = 120,
  con aserción sobre los tres números.
- **`113-D2`** 🔴 **el sobre violó su propia obligación 133.** Selló la cota de `113-P1a` como
  **recuento absoluto** (*«≥ 6 de 12»*) y, **en el mismo sobre**, una regla que **encoge el
  denominador** (sacar las agujas contaminadas). La 133 pedía **FRACCIÓN**. Se convirtió y se
  declaró (6/12 = 0,50 ⇒ ≥ 4 de 8), y **se comprobó que la conversión no cambia el veredicto**: 1
  de 8 limpias y 2 de 12 totales, las dos por debajo. **La regla y la cota eran incompatibles y se
  sellaron juntas.**
- **`113-D3`** `COPYING.LESSER` fuera del barrido de 22 nombres ⇒ `GPL-3.0` publicado donde la
  concesión es `LGPL-3.0`. **Dirección restrictiva.** ⇒ `Patrón 187`.
- **`113-D4`** `MIT No Attribution` clasificado como `MIT`. **Dirección restrictiva, y la API
  acertó.** ⇒ `Patrón 186`.
- **`113-D5`** el instrumento de recall marcó `opentravel-data/opentraveldata` como publicado y
  **muerto** — y lo está (`git ls-remote` falla; el real es `opentraveldata/opentraveldata`). 🔑
  **Pero NO es un hallazgo nuevo: `intel/trends.md:12991` y `:13351` ya lo registran como muerto
  desde una pasada anterior.** Se anota como **confirmación independiente**, no como descubrimiento,
  y como la única validación que el instrumento de recall ha recibido.
- 🔴 **Y un defecto heredado, arreglado sin cobrarlo:** `pasada112_puerta.py` escribía su resultado
  en `compose/pasada111_puerta.json`, **pisando el artefacto de la pasada anterior**. La puerta de
  la 113 escribe en `pasada113_puerta.json`.

### 🥇 NOMINACIONES PARA LA PASADA 114

1. 🥇🥇🥇 **`total_count` COMO PREDICTOR, SELLADO Y FUERA DE MUESTRA.** Esta pasada lo ajustó
   **en muestra** (umbral ≤ 100, 11 de 12) y **no lo cobró**. *Pregunta falsable: sobre **otras**
   diez agujas de artefacto nunca sondeadas, ¿clasifica `total_count ≤ 100` al menos 7 de 10
   correctamente, y más que `largo ≥ 5`?* 🔴 **La 109 publicó `FN 0,0000` en muestra y la 110 midió
   `0,8125` fuera: el umbral de esta pasada tiene exactamente esa forma.** Una petición por aguja.
2. 🥇🥇🥇 **MEDIR EL RECALL DE TODA AGUJA PASADA CONTRA EL CORPUS** (`Patrón 185`). Esta pasada lo
   midió sobre 4 agujas y halló **0 de 25**. *Pregunta: sobre las **14** agujas de la 111 y las
   **11** de la 112, ¿cuántos miembros que esta KB ya publica devolvía su propia aguja?* 🔑 **Si la
   cifra agregada se parece al 0 de 25, entonces cada conclusión de «saturación» de esta KB mide la
   recuperación y no el estrato.** **Cero red** si se usan los crudos ya guardados.
3. 🥇🥇 **LA RUTA DEL TOKEN VECINO, CONVERTIDA EN RECETA.** `li0ard/vds` entró por `emrtd`, el
   `.pkpass` entró por el nombre del formato. *Pregunta: de los 25 miembros invisibles del
   `Patrón 185`, ¿cuántos se recuperan sondeando el token de su ESTRATO en vez del suyo propio
   —`mrz`, `emrtd`, `boarding pass`, `gtfs`, `iata`— y cuál es el coste en fichas?*
4. 🥇🥇 **RE-BARRER LA CONCESIÓN DE TODO EL CORPUS CON LA LISTA AMPLIADA** (`Patrón 187`).
   `COPYING.LESSER`, `COPYING.LIB`, `LICENSE.LESSER` no estaban. *Pregunta: sobre los repositorios
   del corpus publicados como `GPL-*`, ¿cuántos son en realidad `LGPL-*`?* 🔴 **Es la corrección con
   efecto legal más directo de esta KB y va en la dirección que LIBERA, no en la que restringe.**
5. 🥇 **RESOLUCIÓN DE TÍTULO PARA LAS VARIANTES NOMBRADAS** (`Patrón 186`). *Pregunta: añadiendo
   `MIT No Attribution`→`MIT-0`, `BSD-2/3-Clause` y `Apache-2.0 WITH LLVM-exception` al resolutor,
   ¿cuántas de las ~1.885 filas del corpus cambian de familia, y en qué dirección?* **Cero red.**
6. 🔴 **RE-DERIVAR LOS DENOMINADORES DE TODA NOMINACIÓN CONTRA SUS HERMANAS** (`Patrón 184`). La
   nominación 3 de la 112 cayó por esto. *Comprobación mecánica, cero red: para cada nominación de
   esta lista, ¿hay otro hallazgo de ESTA pasada que cambie su denominador?*
7. 🔴 **SIN CONCESIÓN, Y OTRA VEZ EL EMISOR DE LA NORMA** (`Patrón 173`, quinta pasada):
   `OpenTravel/OTA-Publication-Site`, `api-evangelist/opentravel-alliance`,
   `ciaranmccormick/transidate` (el único validador de TransXChange **y** NeTEx),
   `EdiFabric/edifabric-examples-edifact` (único sitio con ejemplos de IATA PNRGOV) y
   `MENTZSchweiz/ojp-osdm-calculator`. **Declarado, no prometido: falta que el emisor conceda.**
   ✅ **Y la buena noticia a registrar: la UIC SÍ concede** (`OSDM`, Apache-2.0) — **primer
   organismo de norma del vertical que lo hace.**
8. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **decimosexta
   pasada sin medir.** Declarado, no prometido.
9. 🔴 **BLOQUEO DE ENTORNO, NO DE CÓDIGO:** `*.europa.eu` (**décima pasada**), `camara.leg.br`,
   `senado.leg.br` y `www.phocuswright.com` —fuente de cinco de las diez cifras de adopción de
   `intel/market.md`—. **Decisión del dueño.**
10. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — CUADRAGÉSIMA PRIMERA pasada.** Decenas de miles
    de filas bajo **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
11. ✅ **CERRADO, NO RE-NOMINAR:** la nominación 1 de la 112 (obligación 140, estrenada y con un caso
    de cada clase medido) · la 3 (plural arreglado: 9 de 9 recuperables, y la caída explicada por
    `Patrón 184`) · la 5 (los 324 ambiguos: 251 fechados) · la 6 (disyunción barrida entera: 0 de
    44, refutada con número). **No re-nominar sin un fichero y un número de línea.**
"""
antes = open(RUTA, encoding="utf-8").read()
with open(RUTA, "a", encoding="utf-8") as fh:
    fh.write(BLOQUE if antes.endswith("\n") else "\n" + BLOQUE)
txt = open(RUTA, encoding="utf-8").read()
assert txt.startswith(antes), "ABORTA: no es un APPEND puro"
assert "**Serie de ruido #53**" not in BLOQUE, "ABORTA: `111-D6a` -- el id va sin negrita aqui"
print(f"  {RUTA}: +{len(BLOQUE.splitlines())} lineas (append puro verificado)")
print("  ✅ la serie #53 aparece aqui como `#53` sin negrita (referencia cruzada, 111-D6a)")
