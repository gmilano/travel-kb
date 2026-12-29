# Marcador — pasada 105 (`travel`)

**Sobre sellado en `cf5dbd0`, en su propio commit, ANTES de la primera búsqueda.** Verificado: el sello
**no se ha anotado** (`git diff cf5dbd0 -- compose/predictions_pasada105.md` = vacío).

## Marcador

| id | unidad | bar sellado | medido | veredicto |
|---|---|---|---|---|
| `105-P1a` | proporción de slugs | ≥ 0,30 (= 2 × 0,15) | **0,8131** (670 de 824) | ✅ **ACIERTO** ⚠️ *bar cumplido 2,7×* |
| `105-P1b` | diferencia de proporciones | ≥ 0,20 | **0,0910** | 🔴 **REFUTADA** |
| `105-P1c` | proporción de los rechazos | `ANTI` ≤ 0,10 | **0,0134** (9 de 670) | ✅ **ACIERTO** |
| `105-P2a` | proporción de concesiones | ≤ 0,043 | **0,0048** (2 de 414) | ✅ **ACIERTO** *(tras arreglar 2 defectos míos)* |
| `105-P2b` | proporción de los marcados | < 1,00 | **0,2857** | 🔴 **FALLO** *(obligación 92: mecanismo distinto)* |
| `105-P3a` | familias | ≥ 1 equivocada y no restrictiva | **1** (CC-BY-NC → `CC-BY`) | ✅ **ACIERTO** |
| `105-P3b` | filas | **0** cambian a no comercial | **1** (`apljacob/travel-agent`) | 🔴 **REFUTADA** 🥇🥇🥇 |
| `105-P4a` | repositorios | 0 | **0** | ✅ **ACIERTO** (22.ª consecutiva) |
| `105-P4b` | repositorios | 0 | **0** de 12 candidatos | ✅ **ACIERTO** |
| `105-P4c` | repositorios | ≥ 11 (= 0,25 × 45) | **86** | ✅ **ACIERTO** ⚠️ *bar cumplido 7,8×* |
| `105-P5a` | items | 0 de 3 | **0** | ✅ **ACIERTO** ⚠️ **VACÍO declarado de antemano** |
| `105-P5b` | items | ≤ 2 de 45 | **0** | ✅ **ACIERTO** |
| `105-P6a` | alcanzabilidad | 200 | **bloqueado en 2 canales** | 🔴 **REFUTADA** → **LÍMITE DE CANAL** |
| `105-P6b` | contradicción resuelta | sí | — | ⬜ **IMPUNTUABLE** (sin canal no hay ficha) |

**9 ACIERTO · 3 REFUTADA · 1 FALLO · 1 IMPUNTUABLE** sobre 14 mitades (13 puntuables).

🔴 **Y la lectura honesta del 9, que NO es «buena pasada»:** **cuatro de los nueve aciertos no miden nada.**
`105-P1a` se cumplió a 2,7× del bar, `105-P4c` a 7,8×, `105-P5a` iba marcada ⚠️ VACÍO **desde el sello** y
`105-P5b` midió **0** contra un bar de 2. **Es `104-D5` por tercera pasada seguida, ahora en mi propio sobre,
y el párrafo de apertura del sello decía que ésa era justo la lección que venía a corregir.**
🔑 **El valor de esta pasada está entero en sus TRES ROJOS** (`105-P1b`, `105-P3b`, `105-P2b`) **y en los dos
defectos que tuve que arreglar para poder puntuar `105-P2a`.** Un sobre cuyos aciertos sobran y cuyos fallos
enseñan está mal calibrado, no bien resuelto.

## Lo que cada rojo enseñó

- **`105-P3b` 🥇🥇🥇** — **Esta KB publicaba una licencia NO COMERCIAL como `CC-BY`.**
  `apljacob/travel-agent` (18★) figuraba en `agents/top.md:7476` con huella `e21da67392f1` y **1.607 B**; los
  bytes dicen `Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)`.
  **La fila se leyó, se le tomó huella, se le escribió un párrafo entero de análisis — y se etiquetó mal**,
  porque el regex `CC-BY` del lector casa `Creative Commons Attribution`, **prefijo del título real**.
  🔑 **La firma de tamaño estaba en la misma tabla desde antes: un CC-BY-4.0 de verdad mide 18.657 B
  (`9ba9550ad484`, re-medido DOS veces esta pasada). Nadie comparó 1.607 con 18.657.**
  ⛔ **Dirección del error: EMBARCAR.** Corregido en el artefacto (obligación 126), no sólo aquí.
- **`105-P1b` 🥇** — La descripción **no** es lo que hace trabajar al filtro: quitarla sube el rechazo sólo
  **9,1 puntos** (0,8131 → 0,9041), no los 20 sellados. ⇒ **`pertenece()` está dominado por el SLUG**, y como
  los slugs del canal de búsqueda contienen la palabra de la consulta por construcción, **el filtro mide si
  sobrevivió la palabra de la consulta, no si el repositorio es de viaje.** Lo confirma el contraste medido:
  rechaza **1 de 45** de lo que una aguja devuelve y **670 de 824** de lo que esta KB publica.
- **`105-P2b` 🔧** — Veredicto correcto por mecanismo equivocado ⇒ **FALLO por obligación 92.** Predije que la
  guardia marcaría **punteros**; midió **0 punteros**. Lo que la ensucia es otra cosa: **cifras de bytes que no
  son de la concesión** (README, `NOTICE`, cuerpo). Y `105-M2` se equivocó al suponer que `valhalla` saldría
  marcado: **la guardia no puede verlo**, porque sólo mira familias permisivas y **un puntero no tiene familia**.
- **`105-P6a`** — `camara.leg.br` y `senado.leg.br` **rechazados por la política de red en los dos canales**
  (`curl`: `connect_rejected 403`; fetch: `ENOTFOUND`). **No alcanzable desde este entorno**, no inexistente
  (obligación 82). **Idioma del canal medido: portugués** (obligación 127). La nominación 3 **sigue abierta**.

## Mis defectos de esta pasada

- **`105-D1`** — Mi ordenador de filas por estrellas leía **cualquier número de 3–6 cifras de la fila**, incluidos
  **recuentos de bytes**: imprimió `anomaddev/BoardingPassKit [78786★]`. **Sólo afectó al ORDEN de un listado,
  no a ningún veredicto**, y se dice en vez de callarlo.
- **`105-D2`** 🥇🔴 — **Mi extractor de bytes no admitía el ESPACIO como separador de millares.** El corpus usa
  **dos** (`.` 2.915 veces, ` ` 120 veces, censados **después** del fallo y **antes** del arreglo). `11 351 B`
  casaba como `351` ⇒ **65 filas inventadas bajo la guardia y una REFUTACIÓN de `105-P2a` que era mía.**
  🔑 **Un corpus escrito a mano por 105 pasadas tiene más de una convención tipográfica, y asumir una sola es
  una suposición, no una lectura.**
- **`105-D3`** 🥇🔴 — **Ligué `bs[0]` con `hs[0]`: eso es ligar POR POSICIÓN, y no es una ligadura.** Tres falsos
  positivos medidos, los tres míos: `agents/top.md:5122` dice *«142 B de `README.md` y 1.070 B de `LICENSE`»* y
  le até el tamaño del README a la huella de la licencia. Familia de `89-D7` de retail y de `104-D2`.
  🔴 **Y el arreglo por adyacencia perdió el ÚNICO verdadero positivo** (`Chinese-Muslim-Travel`, 45 B).
  ⇒ **Tres ligaduras, tres resultados, ninguna fiable como ENTRADA. No iteré una cuarta vez: audité la UNIÓN
  leyendo los bytes**, que es el único canal que decide. **Causa estructural, nombrada: UNA FILA DE ESTA KB NO
  ES UN REGISTRO** — publica varias cifras de bytes y varias huellas por fila.
- **`105-D4`** — **`105-M7` dijo que el denominador CC eran 3 filas**; medido en el fichero vivo son **≥ 25
  slugs** en líneas con etiqueta CC. **Conté con el extractor ESTRICTO una magnitud que vive en el ANCHO**, y de
  haber mantenido esa cifra habría marcado `105-P3b` ⚠️ VACÍO **y no habría buscado la fila que la refutó.**
- **`105-D5`** — **`105-M2` afirmó que `valhalla` saldría marcado por la guardia y es falso** (ver `105-P2b`).
  Declaré un conocimiento previo **sin comprobar que el instrumento pudiera usarlo.** Familia de `104-D6`.
- **`105-D8`** 🥇🔴 — **El defecto GEMELO del que abre esta pasada, y sobre la norma GBFS.**
  `MobilityData/gbfs` (**933★**) devolvía `SIN FAMILIA RECONOCIDA` **en los dos lectores**: un fichero **CC 3.0**
  abre `Creative Commons Legal Code` y pone el nombre de la licencia **en otra línea**, así que
  `Creative Commons Attribution` **no casa**. 🔑 **En `105-P3a` las palabras SOBRABAN (prefijo); aquí están
  SEPARADAS. El mismo regex, los dos fallos opuestos, el mismo día.** Arreglado con la variante NC por delante;
  **CC-BY-3.0 y CC-BY-NC-3.0 resueltos, cuatro controles negativos intactos.**
  🔴 **Y lo que dice de mi propio arreglo: escribí el lector extendido como si el hueco fuesen las familias que
  FALTABAN, y resultó que también falla la familia que YA ESTABA. Añadir entradas no audita las existentes.**
- **`105-D6`** — La KB publica el `LICENSE.md` de `valhalla` como **45 B**; medido hoy es **44 B**. Un byte, sin
  consecuencia de licencia (sigue siendo un puntero a `COPYING`), **pero es una cifra publicada que los bytes no
  confirman** y se deja escrito.

## Lo que esta pasada CERRÓ

- ✅ **Nominación 1: CERRADA con artefacto** (`pasada105_falso_negativo.json`). **670 de 824 = 0,8131**, reparto
  `sin_DOMINIO` 653 + `ANTI` 9 + `sin_VIAJE_PROPIO` 8 + aceptados 154 (**suma 824**).
- ✅ **Nominación 2: CERRADA** (`pasada105_union_auditada.json`). **2 de 414 = 0,0048.** El **4,3 %** de la 104
  era propiedad de **su estrato**, no del corpus, y la diferencia va en **dirección segura**.
- ✅ **Nominación 4: CERRADA y con consecuencia** — lector extendido con **10 familias nuevas**, **7 de 7**
  fixtures no comerciales reconocidos, **controles negativos intactos**, y **dos hallazgos vivos**:
  `apljacob/travel-agent` (CC-BY-NC, ya publicado mal) y `cotletdev/omio-api-mcp-server`
  (**Elastic License 2.0**, primera de esta familia en el corpus).
- ✅ **Nominación 5: CERRADA.** `ANTI` caza **0 de 45** fuera de muestra. **Generalización exactamente cero**,
  confirmando `104-P2a` contra un conjunto comprobadamente disjunto del oro (`105-M6`).
- ⬜ **Nominación 3: NO CERRADA, y por canal.** Bloqueo de red declarado, con los dos canales medidos.
