# Marcador — pasada 117 (`travel`)

**3 ACIERTO · 2 REFUTADA · 1 NO PUNTUABLE (declarada así *en el propio sobre*)**

🔑 **Y el 3-a-2 describe mal esta pasada: las DOS REFUTACIONES son el hallazgo, y una de ellas
desmonta la lectura que la pasada anterior invitaba a hacer de su propio acierto.** Un marcador leído
sólo por el recuento habría archivado la 117 como floja; lo que deja medido es que **el sesgo de
lector que la 116 celebró haber encontrado era de UNA MUESTRA y no del CORPUS**.

---

## 🥇🥇🥇 Lo primero, porque no estaba en ninguna cota: la capa que faltaba no faltaba

**`TelivityAI/otaip`** — *Open Travel AI Platform*, **Apache-2.0 leída de `main/LICENSE`
(11 357 B)**, **50 ★**, push del **2026-12-29**, TypeScript — declara modelar el ciclo completo:
**búsqueda → tarificación → reserva → emisión → cambio/reembolso → liquidación BSP/ARC**, como
agentes tipados con contrato de *pipeline*.

🔑 **La tesis central de esta KB desde la pasada 1 —«el agente planifica; el humano todavía paga»— se
apoyaba en que la capa de RESERVA Y LIQUIDACIÓN no existía en abierto. Existe, y con concesión de
patente.** 🔴 **Y lo honesto es separar qué se verificó:**

| Verificado esta pasada | 🔴 NO verificado, y es autodeclaración de su README |
|---|---|
| Existencia (`git ls-remote`) | los **77 agentes** |
| Estrellas, `pushed_at`, lenguaje (`search/repositories`) | los **27 adaptadores de distribución** |
| **Concesión, LEYENDO `main/LICENSE`** (`Patrón 173`) | los **«3643 tests passing»** |

📌 **Creado el 2026-03-30: nueve meses de vida en un camino de dinero no es un camino de dinero
probado — y el propio repositorio lo admite publicando criterios de aptitud (`PRODUCTION_DOD.md`) en
vez de declararse apto.** ⇒ **nominación 1 de la 118: auditarlo contra su propia autodeclaración.**

---

## Las cotas, una por una

### `117-P1` — ¿cuánto del «sin concesión» de esta KB era mi lector? ⇒ 🔴 **REFUTADA, 8 de 65 = 12,3 %** (cota `≥ 20 %`)

- ✅ **`117-P1a` (control del operador, obligación 140): PASÓ EN LOS DOS SENTIDOS, y antes del dato.**
  Positivo de manifiesto `ipea/gtfs2gps` ⇒ **MIT por `DESCRIPTION`**; positivo de fichero
  `public-transport/hafas-client` ⇒ **ISC**; negativo `gmilano/no-such-repo-117-xxtex` ⇒ **no
  recupera, 0 errores de transporte**. **La cota era puntuable.** 📌 **Los tres controles están FUERA
  del conjunto de 65.**
- ✅ **La regla de selección se declaró ANTES de elegir (nominación 2 de la 116, `Patrón 207`): el
  conjunto es un CENSO CERRADO, no una muestra** — las **132 filas / 65 slugs** que una fila de tabla
  declara sin concesión, enumeradas por `pasada117_medida_local.py` antes de mirarlas.
  🔑 **Es la primera cota de esta KB que `Patrón 207` no puede invalidar a posteriori: no hay cesta,
  hay censo.**
- **Medido: 8 de 65 ⇒ 12,3 %, sobre 62 rutas por slug (4030 rutas, 0 errores de transporte).**
  **Cota `≥ 20 %` ⇒ REFUTADA.**
- 🥇 **EL HALLAZGO ESTÁ EN LA REFUTACIÓN:** la 116 midió que su arreglo valía **17,6 puntos** sobre
  los `NOASSERTION` y nominó extrapolarlo al corpus. **Sobre las ausencias declaradas vale 12,3 %, y
  56 de los 65 no tienen NINGÚN fichero en 62 rutas.** ⇒ **las ausencias de esta KB son, en su gran
  mayoría, ausencias de verdad**, y el sesgo era **de una muestra**.
- 🔴 **El titular de la 116 no se reproduce ni una vez: CERO ficheros de parámetros de plantilla en
  los 65**, y **el canal `DESCRIPTION` recuperó CERO**. Sólo `package.json` (**3**) y
  `pyproject.toml` (**2**) produjeron familia; `pom.xml`, cero. ⇒ `Patrón 210`.
- **`117-P1b` (concentración por dueño, declarado por anticipado): los 8 son de 8 DUEÑOS DISTINTOS.**
  📌 **Se declaró que una recuperación concentrada en un dueño NO sería una recuperación del corpus;
  salió lo contrario — es dispersa, y por eso es cara de cazar.**
- **`117-P1c`: 56 de 65 sin fichero alguno, 0 plantillas, 0 ficheros presentes sin familia.**
- 🥇 **Y las ocho filas que SÍ estaban mal, con su dirección:** siete **restrictivas** —la peor,
  `michaelpersonal/trip-optimizer`, escrita en **cuatro filas** como *«SIN LICENCIA ⇒ NO IMPORTAR»*,
  **una de ellas publicada por la 116 anteayer**, y que declara **MIT en `master/package.json`
  (1116 B)**— y dos **permisivas**: `mgoberfield/GIFTs` es **GPL-3.0** (`LICENSE.md` 711 B +
  `COPYING` 32 473 B) y `MobilityData/gbfs` es **CC-BY-3.0** (19 467 B, licencia de CONTENIDO sobre
  una especificación). 🔑 **Ninguna regla de «fíate de lo escrito» sirve, igual que ninguna de
  «fíate de la API» (`Patrón 204`).**

### `117-P2` — ¿116 menciones de `PolyForm` son 116 filas o son prosa? ⇒ 🔴 **REFUTADA, 10 slugs** (cota `≤ 3`)

- ✅ **Control del operador (140) corrido antes de contar, los dos sentidos:** una fila de tabla con
  slug ⇒ `{a/b}`; una frase de prosa que nombra PolyForm ⇒ `∅`.
- **Medido: 10 slugs distintos, 11,6 menciones por repositorio; 12 en unión con `Elastic License`.**
  **⇒ REFUTADA, y el sobre ya declaró que ésta era la salida interesante: existe un estrato no
  comercial real que esta KB venía nombrando sin haberlo contado.**
- ✅ **`117-P2a` — y aquí la noticia es buena, que es raro en este marcador: de los 12, los 12 están
  escritos CORRECTAMENTE como no comerciales. CERO escritos como permisivos. CERO como ausencia.**
  🔑 **La nominación 6 de la 116 preguntaba «¿cuántos están hoy escritos como permisivos o
  desconocidos?» y la respuesta medida es NINGUNO. El riesgo de `116-D6` era un defecto de MI LECTOR,
  no una deuda del corpus. Se CIERRA.**
- ✅ **`117-P2b` cumplido:** `PolyForm-NC`, `PolyForm-Shield`, `Source-Available` y `CC-BY-3.0`
  añadidos al lector y **verificados con una tabla de pruebas en los dos sentidos**, no de palabra.

### `117-P3` — el canal obligado, DECIMOSÉPTIMA pasada ⇒ ⬜ **NO PUNTUABLE (declarado en el sobre)**

- **Las 4 consultas regionales devolvieron 0 repositorios nuevos verificados: decimoséptima
  consecutiva.** **Tasa base 16 de 16 ⇒ margen cero ⇒ no se cobra, tal como se selló** (obligación
  139/142). **Se midió igual, porque un hueco declarado es información y el silencio se parece
  demasiado a la cobertura.**
- ✅ **`117-P3a` — la mitad puntuable: ACIERTO.** Las consultas **GLOBALES** devolvieron **cinco**
  repositorios nuevos verificados del vertical, **con la concesión leída del fichero**:
  `TelivityAI/otaip` (Apache-2.0, 11 357 B), `VirajMishra1/wander-agent` (MIT, 1069 B, 11 ★),
  `carlyrichmond/context-engineering-ai-agent` (Apache-2.0, 11 357 B, 26 ★) y los dos
  `felixsastre/typeb-reader*` (MIT, 1069 B). Más dos publicados **con su ausencia al lado**
  (`yealexchen/flyai`, `danatoku/travelcrm-suite`).
  🔑 **Segunda pasada consecutiva en que la mitad regional está agotada y la global NO: la medida
  separada que la 116 estrenó se confirma, no era un artefacto de una pasada.**
- 📌 **Y la lección de `retail` 89 aplicada en vez de citada, por segunda vez:** las globales también
  devolvieron agentes de propósito general con licencia verificada (**OpenHands, Browser-Use,
  MetaGPT**). **No son de viaje y NO se escribieron en las tablas.**

### `117-P4` — el capítulo 4/5 de SSIM (`SSM`/`ASM`) ⇒ ✅ **ACIERTO, 2 repositorios** (cota `≥ 1`)

- **Las cinco agujas, con su `total_count` publicado como exigía el sello:** `SSM ASM IATA` ⇒ **0** ·
  **`IATA SSM message` ⇒ 2** · `Standard Schedules Message IATA` ⇒ **1** (y es `Avionworx/Gna.Iata`,
  que esta KB ya tenía) · `Ad Hoc Schedules Message` ⇒ **0** · `SSIM chapter 4` ⇒ **0**.
  📌 **Una de cinco agujas hizo todo el trabajo: la que nombra el MENSAJE y el ORGANISMO juntos.**
- ✅ **`117-P4a` cumplido: concesión leída del fichero y publicada con ruta y bytes** —
  `main/LICENSE`, **1069 B**, **MIT**, en los dos.
- 🥇 **El hallazgo que NO estaba en la cota, y es el que vale: el error de cinco pasadas era de CLASE
  DE ARTEFACTO, no de nombre.** `SSM` no vive en «un parser de SSIM»: vive en **un lector de mensajes
  Type B de teletipo**. **La foto del horario es un FICHERO que se carga; el cambio es un MENSAJE que
  se recibe.** `Patrón 208` sigue siendo literalmente cierto y resulta irrelevante. ⇒ `Patrón 212`.
- 🔴 **La reserva, del propio README y en sus palabras:** *«prueba de concepto… no está preparada para
  uso en producción, y no debería usarse con reservas, tarifas o tráfico reales»*, probada **sólo con
  mensajes inventados**, **0 ★**. 📌 **El hueco no se cierra: se ABARATA, porque la gramática ya está
  escrita, es MIT y añadir un tipo de mensaje es añadir un fichero.**
- 🔴 **Y lo que NO se halló, declarado: `ASM` no apareció en ninguna de las cinco agujas.** Sólo
  `SSM` y `MVT`. ⇒ **nominación 6 de la 118.**

### `117-P5` — el puntero regional y la higiene de `intel/market.md` ⇒ ✅ **ACIERTO, desfase `[0,0,0,0,0]`**

Verificado contra **`git show HEAD:intel/market.md`** —el fichero ANTES de tocarlo— y no contra mi
propio fichero a medio escribir (`115-D7`). **562 · 4447 · 9268 · 13590 · 18368**, exactamente lo que
la 116 publicó. ⇒ **la racha honesta de desfase cero llega a 17.** **Medido dos veces: al sellar y en
el instrumento.**

- ✅ **`117-P5a`: ACIERTO.** Tras el append: **UNA** `## Opportunities by region`, **cuatro** `###`,
  **cero** `### Global`, **cuatro** bloques `#### Añadido pasada 117`, cada uno bajo su región.
  **Contado con regex anclada a línea sobre el fichero releído**, no afirmado de palabra (`115-D8`).
- 🔴 **Control de `116-D9` reproducido en código: la subcadena `### EMEA` aparece 17 veces en
  `intel/market.md` y la cabecera real anclada a línea es UNA. Comprobar con subcadena habría contado
  17 donde hay 1** — y la 116 midió 13 sobre el mismo fichero, así que **el falso positivo CRECE con
  cada pasada que escribe prosa.**
- **Puntero publicado para la 118: `562 · 4482 · 9336 · 13692 · 18517`.**

---

## Seis defectos, los seis míos, y dos cambiaron un número que ya estaba escrito

| id | Qué | Por qué importa más que el acierto de al lado |
|---|---|---|
| **`117-D1`** | **`UNLICENSED` resuelto a `Unlicense`** porque la regex casaba la subcadena | 🔴 **Significados OPUESTOS** —`UNLICENSED` es «ninguna concesión», `Unlicense` es dominio público— **y el error va en dirección PERMISIVA, la que cuesta un entregable.** Verificado leyendo `contextsprite/plugin-transitous` `main/Cargo.toml:5`. **9 → 8 recuperados, 13,8 % → 12,3 %; el veredicto NO cambia, y decirlo es lo que distingue un arreglo de un ajuste.** ⇒ `Patrón 209` |
| **`117-D2`** | el barrido de **2 ramas duplica el 28,6 %** de sus hallazgos de fichero | `main` y `master` existen las dos y apuntan al mismo commit en **4 de 8** recuperados, con **bytes idénticos**. **Control: rama inexistente ⇒ `404`**, luego `raw` no resuelve a la rama por defecto. 🔑 **No infla el recuento de SLUGS (`115-D3` ya lo dedupe) pero sí todo recuento de FICHEROS HALLADOS, y esta KB los publica** (*«33×404 en 17 grafías × 2 ramas»*) |
| **`117-D3`** | mi detector de familia permisiva corría sobre la **FILA ENTERA** y casó **prosa** | `MikkoParkkola/trvl` dice *«aparece junto a los MIT en toda búsqueda»* en su celda de **descripción** mientras su celda de **licencia** dice PolyForm. 🔴 **Habría archivado una acusación FALSA contra la KB.** Sólo no ocurrió porque la misma fila casaba también el patrón no comercial — **es decir, me salvó el azar, no el diseño.** Familia exacta de `116-D9` |
| **`117-D4`** | mi lista de familias no conoce **`Source-Available`** | `Jxck-S/plane-notify` (**2554 ★**) publica una **licencia A MEDIDA**: *«Plane Notify Source-Available License 1.0»*, 12 453 B, **adaptada de PolyForm Shield 1.0.0 y Elastic License 2.0**. 🔑 **Ninguna lista cerrada de familias puede nombrar una licencia que su autor escribió**, y por tanto *«no resuelve a familia»* nunca podrá significar *«no concede»* |
| **`117-D5`** | **`search/repositories` ⇒ HTTP 422 «the resources do not exist»** de repositorios que **existen** | **Dos VIVOS** por `ls-remote` y `raw` (`yealexchen/flyai`, `danatoku/travelcrm-suite`) **y uno que de verdad no existe** (`pydevcasts/travelai`, devuelto como enlace por una búsqueda web): **el mismo código y el mismo texto para los dos casos opuestos.** ⇒ `Patrón 211`, familia del *rename signature* de `retail` 89 |
| **`117-D6`** | `wander-agent` declara **66** herramientas en GitHub y **75** en su README | Menor, y aun así: **los dos números son autodeclarados y se contradicen.** Recordatorio de que el alcance que un repositorio publica de sí mismo no es un dato medido — **el mismo problema, a otra escala, que los «77 agentes» de `otaip`** |

🔑 **Tres de los seis (`D1`, `D3`, `D5`) son la MISMA familia: UNA CADENA QUE PARECE OTRA.**
`UNLICENSED` que parece `Unlicense`; `MIT` en prosa que parece `MIT` en la celda de licencia; `422`
que parece «no existe». 📌 **La regla que esta pasada deja: antes de creer una coincidencia,
pregúntate qué OTRA cosa casa ese mismo patrón — y si la respuesta tiene significado OPUESTO, el
operador está mal escrito, no «es aproximado».**

---

## Lo que esta pasada deja medido para la siguiente

- 🔴 **El sesgo del lector era de UNA MUESTRA, no del corpus: 12,3 % contra los 17,6 puntos de la
  116.** **Nominación 1 de la 116: CONTESTADA y REFUTADA.** ⇒ `Patrón 210`.
- 🔴 **Ocho filas corregidas con nombre, siete restrictivas y dos permisivas** — y **las cuatro filas
  que llaman «NO IMPORTAR» a `trip-optimizer` SIGUEN DICIÉNDOLO en sus tablas de origen.**
  ⇒ **nominación 3 de la 118, y es deuda, no hallazgo.**
- ✅ **La capa de reserva y liquidación BSP/ARC existe en Apache-2.0** y **sólo su licencia está
  verificada.** ⇒ **nominación 1 de la 118.**
- ✅ **`SSM` implementado en MIT, en otra clase de artefacto**; **`ASM` sigue sin aparecer.**
  ⇒ `Patrón 212`, **nominación 6 de la 118.**
- ✅ **El estrato no comercial, enumerado: 10 slugs PolyForm, 12 con Elastic, y los 12 bien
  archivados.** **Nominación 6 de la 116: CERRADA.**
- 🥇 **Tendencia nueva, medida en dos regiones por dos encuestadores: la DESCUBRIBILIDAD está aguas
  arriba de la integración y de la licencia.** ⇒ **nominación 4 de la 118.**
- 🔴 **El crecimiento de 2026 fue de PRECIO; el de LATAM 2025, de DIVISA. Dos multiplicadores, y
  ninguno es transacciones — que es por lo que se cobra una capa de agente.**
- ✅ **Racha honesta de desfase cero del puntero regional: 17.**
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA QUINTA pasada sin concesión.**

**El sello de esta pasada NO fue anotado:** `git diff` sobre `compose/predictions_pasada117.md` entre
su commit (`e6de1d9`) y el commit de contenido sale **vacío**, verificado por `pasada117_puerta.py`
antes de este marcador.
