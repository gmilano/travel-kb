# Marcador — pasada 157 (`travel`) — 2026-12-31

**Sobre sellado:** `1b877ab`, commiteado **ANTES** de la primera búsqueda y de la primera sonda de red de
contenido. **NO anotado:** `git diff 1b877ab -- compose/predictions_pasada157.md` = **vacío**, verificado
antes del commit de contenido y otra vez al escribir este marcador.

## Veredictos: **2 ACIERTO · 4 REFUTADA**

| Cota | Veredicto | Medida |
|---|---|---|
| `157-P1` el arreglo de rotación de la 156 tampoco existe | ✅ **ACIERTO** | `git log --oneline -- rotation.json` en `gmilano/globant-kb`: la última entrada sigue siendo **`9e0ee1d rotation: processed retail (pass 89), next is travel`**. **Ningún commit de la 156.** Campos: `travel` = **23**, `next` = **6**, `last_industry` = **`retail`**. **TERCERA pasada seguida** cuyo arreglo no aterrizó |
| `157-P2` ≥ 3 filas que afirman una ausencia desmentida | ❌ **REFUTADA** | **2**, no ≥ 3 (`repos/foundations.md:11297` y **`repos/trending.md:51`**, que la nominación no nombraba). **Las dos corregidas; re-medido = 0 genuinas.** 🔴 **La cota estaba mal contada por mí: conté FILAS y la unidad real es AFIRMACIONES — era UNA afirmación en DOS ficheros** |
| `157-P3` una sola afirmación de canonicidad para OTAIP | ✅ **ACIERTO** | Contradicciones = **0**, y **la premisa era falsa**: `repos/trending.md:885` no menciona OTAIP (es una fila de control de la 140 sobre `MikkoParkkola/trvl`); la frase está en `:908` y es **la KB citando a la búsqueda para refutarla**. Canónica = `TelivityAI/otaip` (202 refs, indexada, `fork=false`); `telivity-otaip/otaip` = alias de renombre (202 refs); **`shakguru/otaip` REGISTRADA** (2 refs) |
| `157-P4` ≥ 2 concesiones donde la KB publica ausencia | ❌ **REFUTADA** | **0 de 135 sondas** (15 slugs × 9 grafías), con **15/15 alcanzados** y **4 controles vivos**. 🔑 **El canal de grafías queda MEDIDO como agotado: la 156 añadió 1 y ganó 1; la 157 añadió 4 y ganó 0** |
| `157-P5` ≥ 3 filas planas que resultan ACOTADAS | ❌ **REFUTADA** | **2** (`apache/ofbiz`, EPL-1.0+MIT empaquetadas; `arielff3/br-health-kit`, el dato excluido). De las 4 acotaciones que el canal nuevo encuentra, **esta KB ya publicaba 2, incluida la más difícil** (el 1 % por reserva de `LetsFG`) |
| `157-P6` regional saturado **y** ≥ 2 globales del vertical | ❌ **REFUTADA** | **(a) ACIERTO**: 0 repos de las 4 regionales — **decimoctava** vez — y **las 4 dieron inteligencia**. **(b) FALLA a 1 de 2**: sólo `anthropics/commerce-agents` es nuevo, verificado en bytes **y** del vertical. 🔴 **No se rellenó con `corteza` ni `idurar`, que estaban verificados y a mano** |

🔑 **2-de-6, y los dos ACIERTO son los que menos enseñan.** `P1` quedó decidido al leer un `git log`;
`P3` al leer un párrafo. **El valor entero está en las cuatro refutaciones:** `P4` **cierra un canal**
que llevaba cinco pasadas consumiendo sondas, `P5` descubre que **las celdas de licencia estaban mejor de
lo que la nominación suponía**, `P2` encuentra **una tercera grafía** y **un segundo fichero** que nadie
había nombrado, y `P6` **se negó a comprar su propia mitad con padding verificado**.

🔴 **Y una cota mal construida por mí:** `157-P2` fijó su bar en *filas* cuando el objeto natural es
*afirmaciones*. **Con la otra unidad habría ACERTADO. Elegí la que falla, y queda escrito que el
veredicto depende de una decisión que tomé al sellar, no de lo que había en el corpus.**

## Ocho defectos, cinco míos, y dos son el MISMO cero con dos causas distintas

- **`157-D1`** 🥇🥇🥇 **DECLARADO EN EL SOBRE, PRE-SELLO.** La prosa del sobre de la 156 decía *«máximo
  local **371** ⇒ esta pasada abre en 372»*. **El máximo local hoy es `375`** porque la 156 publicó
  `372`–`375`. **Copiar la cifra de la prosa anterior en vez de re-medirla habría RE-EMITIDO cuatro ids
  de patrón ya usados** — la trampa de la serie de ruido, en otro contador. **Re-medido antes de sellar;
  esta pasada abrió en `376`.**
- **`157-D2`** 🥇🥇🥇 **UN CERO QUE ERA DEL INSTRUMENTO.** La sonda de `157-P4` imprimió **0 filas**:
  `git ls-remote` y `curl` **consumen el `stdin` del `while read`** y el bucle **no procesó ni un slug**.
  **El cero era indistinguible del resultado que la cota medía.** Arreglado con `3<&0` y `</dev/null`;
  **lo cazó el control positivo, no una relectura.** ⇒ `Patrón 377`.
- **`157-D3`** 🥇🥇 **TRES PATRONES DE DIECISÉIS DISPARAN DENTRO DEL TEXTO VERBATIM**: `excluding` (×3
  Apache), `applies only to` (×1 Apache), `limited to the` (×1 MIT) ⇒ **97 de 468 falsos**. Un **cuarto**
  (`does not apply`) **sólo apareció al ampliar los controles de DOS familias a SEIS**, y **CC y ODbL
  sólo al leer los aciertos**. 🔑 **El defecto no era la lista de patrones: era el juego de controles.**
  ⇒ `Patrón 379`.
- **`157-D4`** 🥇🥇 **EL SEGUNDO CERO DE LA MISMA PASADA, otra causa.** `censo157.py` v1 devolvió **0
  filas** porque la fila conocida está escrita en la **tercera grafía** (slug desnudo). **Dos ceros
  falsos en una hora, los dos cazados por el mismo método: exigir que un positivo conocido pase en la
  misma corrida.**
- **`157-D5`** 🥇🥇 **ESCRIBÍ LA TRAMPA QUE ESTABA DOCUMENTANDO, OTRA VEZ.** Al redactar `Patrón 380`
  introduje **~12 instancias nuevas** de la plantilla **en el texto que explica que esa forma se cuenta
  como entidad**. Es `d2b826a` de la 156 **en vivo**. Neutralizadas dentro de la pasada, junto con las 14
  heredadas, las 2 de sintaxis markdown y **las 8 en MAYÚSCULAS dentro de bloques de código**.
  **Autoridad: 2.087 → 2.086, sin ninguna plantilla.**
- **`157-D6`** 🥇 **LA MISMA FRASE TIENE DOS SENTIDOS EN ESTA KB.** Mi regex marcó
  `compose/patterns.md:698`, donde *«Ningún entregable»* significa *«ningún entregable aborda esta
  cuestión»* y no *«ningún entregable publica este slug»*. **Falso positivo, y de los que no se arreglan
  con otro patrón: se arreglan leyendo.**
- **`157-D7`** **LA AUTORIDAD CONTAMINADA POR SU PROPIO METALENGUAJE.** La plantilla estaba en ella
  porque el corpus describe el FORMATO del censo en ≥ 12 sitios ⇒ falso positivo en
  `intel/trends.md:30880`. 🔑 **Y la parte que `154-D3` no podía resolver: nombró la plantilla en
  MAYÚSCULAS y en minúsculas como no-slugs, pero toda autoridad NORMALIZA A MINÚSCULA y ahí las dos
  colapsan. El aviso llevaba tres pasadas escrito y era inaplicable por construcción.**
- **`157-D8`** **MI COMPROBADOR DE TABLAS NO SALTA LOS BLOQUES DE CÓDIGO.** Acusó a tres tablas de
  `compose/patterns.md` (`:18219`, `:18287`, `:18344`) de no llevar separador `|---|`. **Las tres están
  dentro de ``` y un compilador markdown no las parsea como tablas.** **Falso positivo mío; no hay
  defecto que arreglar, y casi publico «tres tablas rotas» que no lo están.**

## Fuentes y límites, medidos hoy

- **PRIMARIO (resuelve y se midió):** `github.com` (`140.82.112.4`) y `raw.githubusercontent.com`
  (`185.199.108.133`). **11 repositorios tocados por red**; licencias **leídas de los bytes** con tamaño
  y `sha256`; **15/15 ausencias con alcance probado**; **el árbol de `commerce-agents` enumerado** (5
  peticiones) para zanjar qué fuentes secundarias se contradecían.
- 🔴 **NO RESUELVEN** (`getaddrinfo`): `travel-europe.europa.eu`, `home-affairs.ec.europa.eu`,
  `digital-strategy.ec.europa.eu`, `www.icao.int`, `www.bsi.bund.de` — **novena pasada** — **y por
  primera vez medido, `www.phocuswright.com`**, que es la fuente de las cifras insignia de esta KB.
  **Todo lo de mercado es SECUNDARIO y así se marca.**
- **`gh api repos/{slug}`** sigue dando **403**; **`gh api search/repositories`** funciona. **`curl -sI`
  sigue dando 403 — 17ª pasada** — se usa `curl -s -o /dev/null -w '%{http_code}'`.
- **`gmilano/travel-kb` hubo que adjuntarlo con `add_repo(access:push)`** antes de poder empujar.

## Tokens inutilizables que esta pasada añade al inventario

Una cifra de convención copiada de la prosa del sobre anterior · un `while read` que hace red sin
blindarse el `stdin` · un cero sin control positivo en la misma corrida · un detector de alcance
controlado contra dos familias de licencia · una autoridad de slugs sin limpiar el metalenguaje · una
plantilla en MAYÚSCULAS dada por distinta de la misma en minúscula · un comprobador de tablas que no
salta los bloques de código · **y una cota cuya unidad de medida se elige al sellar y decide el
veredicto.**
