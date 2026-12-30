#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appends finales de la pasada 119: puntero de intel/market.md, compose/patterns.md e
intel/trends.md (con las NOMINACIONES PARA LA PASADA 120 al final del todo). CERO RED.
119-D4 (propio): la comprobacion de `cero borrados` de los scripts anteriores era O(n^2)
   (`l not in rel.splitlines()` dentro de un bucle) y sobre un fichero de 25.700 lineas
   tardo mas que todo el resto de la pasada junta. Aqui se hace con CONJUNTOS."""
import json, re, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PUNTERO = """

**Puntero regional para la pasada 120** (líneas de `### North America`, `### EMEA`, `### APAC`,
`### LATAM` y `## Posicionamiento Globant` en este fichero, medidas tras el append):
**562** · **4544** · **9472** · **13892** · **18783**

🔑 **`119-M3`: el puntero que publicó la 118 (`562 · 4515 · 9412 · 13806 · 18666`) salió EXACTO contra
`git show HEAD:intel/market.md` — racha honesta de desfase cero: 19.** **No se selló como cota porque
ya estaba medido al abrir el sobre, y una cota sobre un número que ya está en pantalla no es una cota.**
"""

PATRONES = """

## Patrón 216 — «No tiene test» y «no tiene ensayo del camino del dinero» son dos cosas, y confundirlas le atribuye a un tercero una carencia que no tiene

**Medido en la pasada 119 sobre el clon `1be0d6f` de `TelivityAI/otaip`:** el *scorecard* del
proyecto nombra **10** adaptadores como *«covered money-path surfaces»*; el README dice **27**. La
pasada 118 restó y escribió **17 «que existen pero no están probados»**, y `Receta P118-2` mandó
citar esa frase en una propuesta.

**Al abrir los 228 ficheros de test:** **27 de 27 adaptadores tienen fichero de test propio**, y
**17 de 17 de los supuestamente «no probados» invocan `runAdapterTck` / `runLodgingAdapterTck`**,
el kit de conformidad del propio proyecto. **Cero adaptadores con sólo un test genérico.**

**La regla:** cuando un proyecto publica dos cifras, la diferencia **no es una carencia**: es que las
dos cifras **miden predicados distintos**. Antes de restar, hay que nombrar el predicado de cada una.
Aquí: *«existe el directorio»* (27) frente a *«está cubierto por los ensayos del camino del dinero»*
(10) frente a *«tiene algún test»* (27) frente a *«tiene ensayo money-path propio»* (**7**).

🔴 **La cifra que una propuesta puede defender es «20 adaptadores sin ensayo de camino del dinero
propio».** Y la frase que de verdad acota el encargo la da un cuarto canal,
`docs/architecture/ADAPTER_STATUS.md`: ***«not supplier-certified in CI»***.

🔑 **Corolario de coste: la resta se hizo en la 118 y se publicó como partida de trabajo. Una resta
entre predicados distintos produce un número con la forma correcta y el significado equivocado, y
ningún control de licencia, de existencia ni de URL lo habría detectado — sólo abrir los ficheros.**

## Patrón 217 — Un recall alto de `search/repositories` puede ser casamiento de NOMBRE, no recuperación semántica

`Patrón 192` (pasada 114) dice que las agujas que son **nombre de objeto** del vertical recuperan por
encima del 50 % y las palabras genéricas recuperan cero. La pasada 119 lo puso a prueba fuera de su
muestra, sobre el estrato `wallet` (20 miembros), con siete tokens de objeto sellados de antemano:
**recuperó 12 de 20 = 60,0 %** ⇒ `119-P5` ACIERTO.

🔴 **Y al desglosar el acierto, se cae casi entero: 10 de los 12 recuperados llevan el token EN EL
NOMBRE del repositorio.** Sólo **2 de 20 = 10 %** se recuperaron **sin** que el token estuviera en su
nombre (`a-sit-plus/wallet-relying-party` y `procivis/one-core`).

| Token sellado | Recupera | De ellos, con el token en el NOMBRE |
|---|---|---|
| `eudi` | **10** | **10** |
| `openid4vp` | 5 | 0 |
| `mdl` | 2 | 0 |
| `mdoc` · `sd-jwt` · `pid issuer` · `iso 18013-5` | 1 cada uno | 0 · 0 · 1 · 0 |

**La regla:** antes de atribuirle a la API una capacidad de recuperación **semántica**, réstale los
aciertos en que el token es **subcadena del nombre**. `eudi` no recuperó diez repositorios de
identidad digital: recuperó los diez repositorios **llamados `eudi-*`**.

🔑 **`Patrón 192` sobrevive con un enunciado más estrecho y más útil: lo que separa a una aguja buena
de una mala no es ser «nombre de objeto», es APARECER EN LOS NOMBRES. Y eso se puede comprobar antes
de gastar la consulta.**

## Patrón 218 — Una palabra que nombra DOS objetos no es un estrato, y su recall no se puede interpretar

El estrato `wallet` llevaba **ocho pasadas** nominado como *«0 de 17, la mejor nominación sin tocar»*.
Al medirlo, **los 8 miembros que ningún token de identidad recuperó resultaron ser todos del OTRO
sentido de la palabra**: `passkit`, `php-pkpass`, `passlet`, `fosswallet`, `passes-android` —
contenedores de **pases de Apple/Google Wallet**, no carteras de identidad digital.

**Un solo token del segundo sentido, `pkpass`, recupera 5 de esos 8.** Recall combinado de los dos
sentidos: **17 de 20 = 85 %**, frente al 60 % de los tokens de un solo sentido y al 0 % de la palabra
genérica.

**La regla:** antes de medir el recall de un estrato, comprobar que **el estrato es uno**. Un término
que agrupa dos objetos distintos (identidad digital / contenedor de pases) produce un recall bajo que
**parece una limitación del canal y es una definición mal hecha del conjunto**.

🔑 **Y el aviso que esta KB se debe a sí misma: «sin medir» no es «no medible». Dos de las tres
mitades de esta nominación —el tamaño real del estrato (20, no 17) y su ambigüedad— costaban una
regex y cero red, y se declararon pendientes ocho veces.**

## Receta P119-1 — Poner el camino del dinero de `otaip` en una propuesta, con la cifra que aguanta una auditoría (CORRIGE a `Receta P118-2`)

🔴 **`Receta P118-2` queda SUPERSEDIDA en su cifra central.** No se borra —es append-only y su
historia importa— pero **no se debe citar como estaba.**

**Lo que NO se puede decir** (y suena bien, que es lo peligroso):
> ~~*«entregamos los 17 adaptadores que existen pero no están probados y los 13 agentes sin
> cobertura»*~~ — **los 17 tienen test propio y los 17 invocan el kit de conformidad.**

**Lo que sí se puede decir, con fichero y número al lado:**

> *«La plataforma declara 8/8 en sus propios criterios de aptitud del camino del dinero. De sus **27**
> adaptadores de distribución, **27 tienen test propio** y **20 invocan su kit de conformidad
> (`runAdapterTck`)**; **7** tienen ensayo `money-path` propio, de modo que **20 carecen de ensayo del
> camino del dinero específico**. Su propia documentación de arquitectura los clasifica como
> **«library / sandbox-tested with mocks — not supplier-certified in CI»**, con **2 capacidades
> `Pending`** (el `Book` de SiteMinder). **Nuestro alcance es la certificación contra sandbox del
> proveedor con credenciales vivas, los 20 ensayos de camino del dinero que faltan, y las tres piezas
> que el proyecto declara `deployer-owned`: app de producto, credenciales de proveedor/PSP e
> infraestructura Postgres/Redis.»*

**Cómo se verifica, por si el cliente lo pide:** `git clone --depth 1 https://github.com/TelivityAI/otaip`,
luego `ls packages/adapters` (15) y `ls packages/connect/src/suppliers` (12 + plantilla), y
`grep -rl "runAdapterTck\\|runLodgingAdapterTck" --include="*.test.ts" .` (20).
🔴 **No se cita ningún número de tests «pasando»: esta pasada contó 734 llamadas `it`/`test` de forma
ESTÁTICA y no ejecutó ninguna.**

## Receta P119-2 — Medir la descubribilidad de un hotel en respuestas de asistente, con sustrato MIT, y construir sólo la mitad que falta

**Las piezas, todas con la concesión LEÍDA del fichero:**

```
[Censo de adherencia a schema.org]   Ospivia (pasada 118, MIT, 0★)   -- ¿está la ficha marcada?
          ↓
[Medidor de RESPUESTA del asistente] oneglanse/oneglanse (MIT, 287★) -- ¿la nombra el asistente?
          +                          ansvisor/ansvisor   (MIT, 288★)    ¿cómo la describe?
          +                          nibzard/llm-answer-watcher (MIT)   ¿qué dominios cita?
          ↓
[Medidor de REFERRAL]                🔴 NO EXISTE -- ES EL ENTREGABLE
          ↓
[Atribución]                         analítica propia del hotel (GA4/Matomo) + UTM por asistente
```

**Cómo se enchufa:** `oneglanse` lanza los prompts contra **las UI reales** (no las APIs) y devuelve,
por consulta, si la marca aparece, su descripción y los **dominios citados**. Ese último campo es la
bisagra: **se cruza con el log de referrers del propio hotel** para pasar de *«el asistente me
nombra»* a *«el asistente me trae tráfico»*. **El cruce no existe en ninguno de los tres repos y es
exactamente la pieza que un estudio entrega.**

🔴 **Dos avisos de diligencia antes de recomendarlo a un cliente:**
1. **Ninguno de los tres es de travel.** Son herramientas de marketing genéricas: el catálogo de
   prompts, las entidades y la noción de competidor hay que construirlos para hotelería.
2. **`ansvisor` tiene titular de copyright CORPORATIVO** (*«Copyright (c) 2026 Empler AI Inc.»*) y se
   presenta como alternativa abierta a productos de pago. **MIT leído y titular corporativo no se
   contradicen, pero la pregunta de mantenimiento a tres años es distinta que con un proyecto de
   comunidad.**

## Patrón 219 — `master` es ALIAS de `main`, y el denominador de rutas de esta KB cuenta dos donde hay una

**Medido en la pasada 119 con controles en los dos sentidos:**

| Repositorio | Ramas reales (`git ls-remote --heads`) | `raw/main/…` | `raw/master/…` | `raw/<rama inventada>/…` |
|---|---|---|---|---|
| `yealexchen/flyai` | **sólo `main`** | **200** | **200** | **404** |
| `esakrissa/hotels_mcp_server` | **sólo `main`** | **200** | **200** | **404** |
| `llathrop/Dive_Service_Management` | `master` (+2) | **404** | **200** | **404** |

🔑 **No es un *fallback* general a la rama por defecto —una rama inventada da 404— sino un ALIAS
ASIMÉTRICO: `master` se sirve como alias de `main`, y `main` NO se sirve como alias de `master`.**

🔴 **Consecuencia para esta KB:** todas sus sondas cuentan `main` y `master` como **dos rutas
independientes**. Para un repositorio *main-only* **son una**. En el re-sondeo de la 119, **21 cuerpos
hallados eran 11 ficheros distintos: 10 contados dos veces.** ⇒ **toda cifra de esta KB del tipo
«ausente en 62 rutas» está inflada en la dimensión de rama, y el tamaño de esa inflación en las
pasadas anteriores NO se ha medido aquí — se declara, no se estima.**

📌 **La corrección es barata: sondear `HEAD` en vez de `main`+`master`, o resolver las ramas con
`git ls-remote --heads` antes de construir el producto cartesiano.**

"""

TRENDS = """

## Added 2026-12-29 (pasada 119) — la cifra que esta KB mandaba citar en una propuesta era falsa y se descubrió abriendo ficheros, el estrato que ocho pasadas llamaron «sin medir» eran DOS estratos y una regex, y `master` resultó ser un alias de `main` que lleva 119 pasadas inflando el denominador de rutas

### 1. 🥇🥇🥇 **`119-P1` REFUTADA en 0 de 17, y la refutación corrige una receta de esta KB que mandaba decirle a un cliente algo falso sobre un tercero** — 2026-12-29, pasada 119

`Receta P118-2` manda escribir en una propuesta *«entregamos los 17 adaptadores que existen pero no
están probados»*. **Medido sobre los 228 ficheros de test del clon `1be0d6f` de `TelivityAI/otaip`:
los 27 adaptadores tienen test propio, y los 17 «no probados» invocan LOS 17 el kit de conformidad
del propio proyecto (`runAdapterTck`).** Cero adaptadores con sólo un test genérico.

**La partición real no es 10/17 sino 7/20:** sólo **7** de los 27 tienen ensayo `money-path` propio
(`amadeus`, `duffel`, `haip`, `hotelbeds`, `navitaire`, `sabre`, `trippro`); `travelport`, `verteil`
y `accelya` —que el scorecard SÍ cuenta entre sus 10— entran por el TCK. ⇒ **la cifra defendible es
«20 sin ensayo de camino del dinero propio»**. ⇒ `Patrón 216`, `Receta P119-1`.

🔑 **Lo que esta pasada aprende de sí misma: la 118 obtuvo ese 17 RESTANDO dos cifras publicadas por
el repositorio (27 − 10) sin preguntar qué medía cada una. La resta era aritméticamente correcta y
semánticamente falsa, y ningún control de los que esta KB ejecuta —licencia, existencia, URL, estrellas—
la habría detectado. Sólo abrirlo.**

### 2. 🥇🥇 **El cuarto canal de autodeclaración dice lo único que importaba, y lo dice el propio repositorio: NINGUNO de los 27 está certificado contra el proveedor** — 2026-12-29, pasada 119

`docs/architecture/ADAPTER_STATUS.md` (declarado en el sello como *«existe y no se ha abierto»*)
clasifica la madurez: ***«library / sandbox-tested with mocks — not supplier-certified in CI»***, con
**12 celdas `TCK verified`** y **2 `Pending`** (el `Book` de SiteMinder). 📌 **Es la frase que acota un
encargo, y lleva publicada todo este tiempo en el repositorio mientras cuatro pasadas discutían
recuentos de adaptadores.**

### 3. 🥇🥇 **El estrato `wallet`: ocho pasadas de «sin medir» y eran DOS estratos, uno de los cuales se recupera con un solo token** — 2026-12-29, pasada 119

Las pasadas 115–118 declararon *«estrato `wallet`, 0 de 17: N-ésima pasada sin medir — la mejor
nominación sin tocar»*. Esta pasada la partió en tres mitades y midió las tres:

1. **El tamaño (cero red, una regex, al sellar):** el estrato tiene **20 slugs en 57 filas**, no 17.
   **17 era el denominador de la pasada 114 y nadie lo volvió a contar en ocho pasadas.**
2. **El recall con tokens de objeto (`119-P5`, ACIERTO):** **12 de 20 = 60,0 %** frente al 0 de 17 de
   la palabra genérica. 🔴 **Pero 10 de los 12 llevan el token EN EL NOMBRE del repositorio: el recall
   semántico real es 2 de 20 = 10 %.** ⇒ `Patrón 217`.
3. **El residuo (`119-P5a`, ACIERTO en 8), y aquí está el hallazgo:** los 8 que ningún token de
   identidad recuperó son **todos del otro sentido de `wallet`** —pases `pkpass` de Apple/Google, no
   carteras de identidad—. **Un solo token fuera del sello, `pkpass`, recupera 5 de los 8.** Recall
   combinado **17 de 20 = 85 %**. ⇒ `Patrón 218`.

### 4. 🥇🥇 **`master` es un alias ASIMÉTRICO de `main`, y el denominador de rutas de esta KB lleva 119 pasadas contando dos donde hay una** — 2026-12-29, pasada 119

Un control de rutina sobre el re-sondeo destapó que `raw.githubusercontent.com/<slug>/master/<f>`
devuelve **200** en repositorios cuya única rama es `main` (`git ls-remote --heads` lo confirma), que
una **rama inventada da 404** (luego no es un *fallback* general) y que **la inversa no se cumple**:
en un repositorio *master-only*, `main` da **404**. ⇒ **de los 21 cuerpos hallados en el re-sondeo,
11 eran ficheros distintos y 10 estaban contados dos veces.** ⇒ `Patrón 219`.
🔴 **Toda cifra de esta KB del tipo «ausente en 62 rutas» está inflada en la dimensión de rama. El
tamaño de la inflación en pasadas anteriores NO se midió aquí: se declara.**

### 5. 🥇 **`119-P2` ACIERTO en 0 de 56: la ausencia de concesión es un estado PEGAJOSO, y los 21 cuerpos que sí aparecieron son manifiestos sin campo `license`** — 2026-12-29, pasada 119

560 peticiones a `raw` sobre los **56** slugs que la 117 dejó sin concesión, con el juego de rutas
sellado en el sobre. **Ni uno concede hoy.** De los 56, **45 no devolvieron ningún fichero** en las 10
rutas y **11 devolvieron un manifiesto** (`package.json` o `pyproject.toml`) **sin campo `license`** —
entre ellos `yealexchen/flyai`, `1012ayush/hospitality-cms`, `esakrissa/hotels_mcp_server` y
`eduardowanderleyde/turismo-brasil-lakehouse`.

🔴 **Y la frase obligada por el propio sobre, que es el único modo honesto de publicarlo:** esto es
**«ausente en 10 rutas»**, NO «sin concesión». La 117 sondeó 62 rutas; esta pasada sondeó 10, y con
`Patrón 219` encima, **las 10 son 5 para un repositorio *main-only*.**

### 6. 🔴 **`119-P2a` ACIERTO en 8 de 56 — y el acierto REFUTA a su propio operador, que es el hallazgo de verdad** — 2026-12-29, pasada 119

La cota pedía **≥ 1** slug del censo con un repositorio **hermano bajo otro dueño que sí concede**.
Salieron **8** (y 15 de 56 tienen algún homónimo). **Pero al leerlos uno a uno, el operador
`<nombre> in:name` no encuentra hermanos: encuentra HOMÓNIMOS.**

| Slug del censo | Homónimos | «Hermano que concede» que habría publicado | Lectura |
|---|---|---|---|
| `aisstream/example` | **27** | `golang/example` (**2987★**, BSD-3-Clause) | 🔴 **absurdo: `example` es un nombre genérico** |
| `mikey92/gate-check` | 15 | tres `gate-check` MIT sin relación | 🔴 colisión |
| `tchophel/fds` | 11 | `DagsHub/fds` (393★, MIT) | 🔴 otro producto |
| `yichunfu5-prog/travel-agent` | 8 | `Prism-Shadow/travel-agent` (53★) | 🔴 nombre genérico del dominio |
| `0chu0/Triply-travel-planner` | 5 | `arinjadhav/Triply-Travel-Planner` (0★, MIT) | ⚠️ plausible |
| `KoDesigns/open-apis` | 3 | `haxtheweb/open-apis` (Apache-2.0) | ⚠️ dudoso |
| `howl-anderson/ATIS_dataset` | 3 | `bebound/atis_dataset` (0★, MIT) | ⚠️ plausible mismo dataset |
| `public-transport/transitous` | **1** | `udondan/transitous` (1★, Apache-2.0) | ✅ plausible mismo producto |

🔑 **El discriminador es gratis y estaba en la propia medida: el NÚMERO DE HOMÓNIMOS. Con 27, el
nombre es genérico; con 1, es específico.** El precedente que originó la nominación
(`yealexchen/flyai` → `alibaba-flyai/flyai-skill`) era una relación REAL, pero **el operador que la
generaliza casa sólo el nombre**, y un nombre genérico fabrica parentescos.
🔴 **Si esta pasada hubiera publicado la cota sin leer las filas, habría escrito que el hermano de un
repositorio de datos AIS es `golang/example`.** Es la familia de los cinco defectos de la 118: **una
cadena que parece otra.**

### 7. 🥇 **`119-P4` REFUTADA: el medidor de respuestas de asistente existe y es MIT — pero el de REFERRALS no, y ninguno es de travel** — 2026-12-29, pasada 119

Tres repositorios con licencia **leída del fichero**:
[`oneglanse/oneglanse`](https://github.com/oneglanse/oneglanse) (MIT, **287★**, lanza prompts contra
las **UI reales** y registra marca, descripción y **dominios citados**),
[`ansvisor/ansvisor`](https://github.com/ansvisor/ansvisor) (MIT, **288★**, empujado **hoy a las 21:34
UTC**, titular **`Empler AI Inc.`**) y
[`nibzard/llm-answer-watcher`](https://github.com/nibzard/llm-answer-watcher) (MIT, 10★).

**Lo que miden es MENCIÓN y CITA, no CLIC.** La mitad «referrals» de la cota **sobrevive** y es el
entregable. ⇒ `Receta P119-2`. 📌 **Y `Patrón 89-3` se reproduce en `travel` por primera vez: el
buscador daba `aryamantodkar/oneglanse` (raw **200**, búsqueda **422**) y el canónico es
`oneglanse/oneglanse`. `raw` sigue un renombrado; el índice no.**

### 8. 🥇 **`119-P6` ACIERTO: `ASM` tiene precio —USD 1.256— y las fuentes públicas ni coinciden en qué CAPÍTULO lo define** — 2026-12-29, pasada 119

**No existe publicación abierta y autoritativa del subconjunto `ASM`.** Los dos repositorios que lo
tocan lo declaran: [`skhrvg/iata-ssim`](https://github.com/skhrvg/iata-ssim) (MIT, 3★) lo tiene como
*«planned»*, y [`adamf/jetway`](https://github.com/adamf/jetway) (MIT, 21★, el mismo que auditó la
118) dice que **las especificaciones son de pago y no se compraron**.

**`119-P6a` ACIERTO con cifra:** manual SSIM **36.ª edición** (vigente **1-mar-2026 → 28-feb-2027**),
**USD 1.256,00** impreso (`IATA9179-36`) y **USD 1.055,00** digital (`IATA6179-36`), coincidiendo esta
última con la del IATA Store. ⚠️ **Procedencia declarada: el precio viene de RESULTADOS DE BÚSQUEDA
que citan el catálogo — `www.labeline.com` está BLOQUEADO en esta sesión (`connect_rejected, HTTP
403`), así que la página del distribuidor NO se leyó.**

🥇 **Y el hallazgo barato: tres fuentes públicas dan tres capítulos distintos para `ASM`** — IATA
sitúa la mensajería en el **cap. 4**, OAG dice **cap. 7**, la documentación de los parsers dice
**cap. 5**. 🔑 **No se puede ni localizar la especificación sin comprar el manual. Eso es, con precio
y edición, la partida de compra que `Patrón 213` pedía nombrar.**

### 9. 🔧 **Cuatro defectos, los cuatro míos, y tres los imprimió un control antes de publicar un número** — 2026-12-29, pasada 119

| id | Qué | Por qué importa |
|---|---|---|
| **`119-D1`** | el operador de cobertura buscaba el kit de conformidad **por el NOMBRE DEL FICHERO** (`money-path|tck`) y devolvió **7 de 10** | **El TCK no se invoca desde un fichero central: `runAdapterTck` se LLAMA DESDE EL TEST PROPIO de cada adaptador.** Con el canal correcto son **10 de 10**. Familia exacta de `89-D5`: **un instrumento más estrecho que su cota, devolviendo un REFUTADO que no era del mundo sino del operador** |
| **`119-D2`** | sondear `main` **y** `master` como dos rutas independientes | `master` es **alias de `main`**: **10 de 21 cuerpos estaban contados dos veces**. Lo imprimió un `git ls-remote --heads` de control. ⇒ `Patrón 219` |
| **`119-D3`** | la corrida completa de `119-P2a` **perdió su stdout** (fichero de 0 B) tras sondear los 56 | **El recuento sobrevivió porque el progreso iba a stderr y quedó en el log.** Se re-sondearon **sólo los 8** con detalle en vez de repetir 56. 🔑 **Un instrumento que sólo escribe al final puede perder una hora de red; el que imprime mientras avanza, no** |
| **`119-D4`** | mi propia comprobación de «cero borrados» era **O(n²)** (`l not in rel.splitlines()` dentro del bucle) | Sobre `intel/market.md` (**25.700 líneas**) tardó **más que todas las sondas de red juntas** y hubo que moverla a segundo plano. **El control era correcto y el coste, absurdo.** Se rehízo con conjuntos |

🔑 **Y uno que NO es defecto y se publica para que no se cuente como hallazgo: `agents/top.md` decía
2★ de `skhrvg/iata-ssim` y hoy son 3.** Un delta de una estrella en siete meses **no es una
corrección, es ruido**, y se anota con su tamaño.

### 10. 📡 **Las ocho consultas obligadas: las cuatro regionales devolvieron PRENSA en las cuatro regiones, y cero repositorios nuevos — `Patrón 214` confirmado fuera de su muestra** — 2026-12-29, pasada 119

**Año calculado (`date +%Y` = 2026), nunca escrito a mano.** Las cuatro regionales
(`AI travel {región} 2026 adoption regulation players`) devolvieron **contenido de prensa en las
cuatro regiones** y **ningún repositorio nuevo verificable**. 🔑 **Es exactamente lo que `Patrón 214`
predijo en la 118: la consulta regional mide COBERTURA DE PRENSA, no producción de software. Dieciocho
pasadas leyeron sus ceros como una propiedad de las regiones.**

**Las cuatro globales:** la de agentes devolvió **recopilatorios de AI genérica** y un directorio de
«agentes de viaje» con **cero entradas**; la de plataformas confirmó que **no hay ERP/CRM de travel
con licencia permisiva** (ICARO es GPLv2, PHPTravels es *open-core*) — **decimonovena pasada
consecutiva con el mismo resultado, y sigue siendo el argumento de `Odoo` + módulos**; la de
*trending* devolvió repositorios **que ya están en esta KB**.

### 🥇 NOMINACIONES PARA LA PASADA 120

1. 🥇🥇🥇 **MEDIR LA INFLACIÓN DE `Patrón 219` SOBRE TODO EL CORPUS.** `master` es alias de `main`, y
   esta KB ha publicado docenas de cifras de la forma «ausente en N rutas». *Pregunta falsable y
   barata: de los slugs con una ausencia publicada, ¿cuántos son main-only, y por tanto qué fracción
   del denominador de rutas era un alias?* 🔴 **Séllese la cota ANTES de correr `ls-remote`, y
   sondéese `HEAD` en vez del producto cartesiano de ramas.**
2. 🥇🥇🥇 **LOS 20 ENSAYOS DE CAMINO DEL DINERO QUE FALTAN EN `otaip`, UNO A UNO.** `Receta P119-1` ya
   manda citar «20 sin `money-path` propio». *Pregunta: de esos 20, ¿cuáles tienen la capacidad `Book`
   implementada (y por tanto un ensayo que escribir) y cuáles la tienen `Pending`?* **Se cruza
   `ADAPTER_STATUS.md` con el árbol. Termina en una tabla adaptador × capacidad × ensayo, que es un
   anexo de propuesta.** Sin red más allá de un clon.
3. 🥇🥇 **EL DISCRIMINADOR DE HOMÓNIMOS, CONVERTIDO EN OPERADOR.** `119-P2a` mostró que el número de
   homónimos separa un hermano real de una colisión. *Propuesta falsable: fijar un umbral (p. ej. ≤ 3
   homónimos) y medir su precisión contra las 8 filas de esta pasada leídas a mano.* 🔴 **No
   re-nominar «busca hermanos» sin este umbral: el operador sin él fabrica parentescos.**
4. 🥇 **EL MEDIDOR DE REFERRALS, QUE ES EL ENTREGABLE.** `119-P4` cayó en su primera mitad y sobrevivió
   en la segunda. *Pregunta: ¿existe algún repositorio abierto que cruce los DOMINIOS CITADOS por un
   asistente con el log de referrers de un sitio?* **Si no existe —y esta pasada apuesta a que no—, se
   escribe como entregable y se acota el esfuerzo.**
5. 🔴 **LA NOMINACIÓN 2 DE LA 117 (canal `package.json` sobre los 1979 slugs, agrupado por lenguaje):
   CUARTA pasada declarándola sin intentarla.** **Sigue viva y sigue siendo la más grande.** 📌 **Y
   esta pasada le añade un motivo: 11 de los 56 re-sondeados tenían manifiesto SIN campo `license`, así
   que el canal tiene una tasa base que medir.**
6. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **vigesimocuarta
   pasada sin medir.** Declarado, no prometido.
7. 🔴 **BLOQUEO DE ENTORNO, CON CAUSA EXACTA Y YA NO COMO IMPRESIÓN:** `travel-europe.europa.eu`,
   `home-affairs.ec.europa.eu` (**decimosexta**), `camara.leg.br`, `senado.leg.br`,
   `www.phocuswright.com` (**novena**) y ahora `www.labeline.com` devuelven `curl` **000** con
   `connect_rejected, HTTP 403 — this session's network settings don't allow this host`. 🔑 **No es que
   no respondan: es que esta sesión los tiene prohibidos, y las dieciocho pasadas anteriores escribían
   las dos cosas igual.** **Decisión del dueño.**
8. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — CUADRAGÉSIMA SÉPTIMA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
9. ✅ **CERRADO, NO RE-NOMINAR:** la nominación 1 de la 118 (los 17 adaptadores uno a uno: **hecho, y
   la cifra era falsa**) · la 2 (`ASM` como compra: **hecho, USD 1.256 y tres capítulos en disputa**) ·
   la 4 (lista de familias abierta: **hecho, el lector ya no devuelve `None` nunca**) · la 5
   (descubribilidad segunda mitad: **hecho, existe y es MIT**) · la 6 (estrato `wallet`: **hecho, eran
   dos estratos**). **No re-nominar sin un fichero y un número de línea.**
"""

def append(rel, bloque):
    ruta = os.path.join(RAIZ, rel)
    previo = open(ruta, encoding='utf-8').read()
    assert bloque not in previo, f"ABORTA: el bloque de {rel} ya esta"
    nuevo = previo.rstrip("\n") + "\n" + bloque
    open(ruta, 'w', encoding='utf-8').write(nuevo)
    rel_txt = open(ruta, encoding='utf-8').read()
    assert rel_txt.count(bloque) == 1
    # 119-D4: con CONJUNTOS, no O(n^2)
    antes_set, despues_set = set(previo.splitlines()), set(rel_txt.splitlines())
    faltan = antes_set - despues_set
    assert not faltan, f"ABORTA: {len(faltan)} lineas previas desaparecieron en {rel}"
    return {"fichero": rel, "lineas_antes": len(previo.splitlines()),
            "lineas_despues": len(rel_txt.splitlines()), "borradas": 0}

res = [append("intel/market.md", PUNTERO),
       append("compose/patterns.md", PATRONES),
       append("intel/trends.md", TRENDS)]
# control de la serie de patrones tras el append
pat = open(os.path.join(RAIZ, "compose/patterns.md"), encoding='utf-8').read()
maximos = sorted({int(x) for x in re.findall(r'Patr.{0,4}n\s+(\d+)', pat)})
res.append({"patron_maximo_tras_el_append": maximos[-1],
            "recetas_P119": len(re.findall(r'^## Receta P119-\d', pat, re.M))})
json.dump(res, open(os.path.join(RAIZ, "compose/pasada119_insercion_final.json"), "w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
