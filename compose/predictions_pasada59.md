---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 59 de `travel`

**Sellado ANTES de la primera `WebSearch` y ANTES de la primera llamada a `search/repositories`.**
Copia fuera del repositorio, re-verificada byte-idéntica con `cmp`. Se publica el **par de hashes**
(blob íntegro / cuerpo sin salto final), obligación 5 heredada de la pasada 58.

## 0. El plano, y por qué éste

🎯 **La nominación de la 58 nombró la LEY, no el ejemplo:** *un solo plano, un solo permiso de contenido
con atribución obligatoria, y DOS poblaciones de artefactos que entregan ese contenido a una persona —
(i) VERBATIM y (ii) TRANSFORMADO por un modelo o un resumen automático— y censar por separado cuántos de
cada población propagan autoría y licencia HASTA LA SALIDA.*

**Plano elegido: el contenido de OpenStreetMap bajo `ODbL-1.0` y su atribución obligatoria
«© OpenStreetMap contributors».** Honra la ley y **cambia el ejemplo**: la 58 midió contenido de guía bajo
**compartir-igual CC BY-SA**; ésta mide un permiso **de BASE DE DATOS**, que es un régimen distinto y
mejor para la pregunta, porque la `ODbL` es el único permiso de este sector que **nombra explícitamente la
salida transformada**: su §4.3 ata la atribución a la *Produced Work*, es decir **a lo que el usuario ve, no
a la base**. ⇒ **Jurídicamente las dos poblaciones deben citar. La pregunta es si la práctica lo hace.**
🥇 **Y si no lo hace, el hueco no es de interpretación: es de implementación, que es lo que se vende.**

⛔ **Comprobación de virginidad hecha ANTES de elegir** (grep sobre los 16 `.md` del repo):
`openstreetmap` 6 · `nominatim` 9 · `overpass` 2 · `odbl` 32 apariciones — **todas como licencia
OBSERVADA en una fila o como motor de ruteo citado, ninguna como PLANO DE DEBER medido.** No está en la
lista ⛔ de la 58. **La propagación de la atribución de OSM no la ha medido ninguna de las 58 pasadas.**

## 1. Regla de clasificación, escrita ANTES de mirar nada (obligación 4, `R58-3`)

**Por ÁRBOL (`git ls-tree`), nunca por descripción.** Un artefacto entra en el censo sólo si entrega
contenido de OSM **a una persona**. Tres estratos, decididos en este orden:

- **V — VERBATIM:** el nombre, la etiqueta o la geometría de OSM llegan al ojo **sin reescritura
  semántica** (visor de mapa, navegador de POI, exportador que embarca datos, buscador que lista
  resultados de `Nominatim`).
- **T — TRANSFORMADO:** entre el dato y el ojo hay **un modelo de lenguaje o un resumen automático** que
  **redacta** la salida (planificador de itinerarios con LLM, chat sobre lugares, «pregunta a tu mapa»).
- **S — SERVIDOR (estrato aparte, NO entra en el 2×2):** su destinatario es **otro programa** (servidor
  MCP, biblioteca, API). **Es la rama (b) pre-declarada de la nominación**, y va separada porque
  mezclarla destruiría el aislamiento.

**«Propaga» = el permiso o la autoría aparecen EN LA SALIDA** (cadena en la interfaz, campo en la
respuesta, pie del mapa). **No cuenta** el `README`, ni el badge, ni el fichero `LICENSE` del repositorio:
eso lo midió la 58 y aquí es otra pregunta. **Lo que se busca es la cadena que ve el usuario.**

## 2. Umbral de decidibilidad, fijado POR POTENCIA antes de contar (obligación 6)

🔴 **La 58 se salvó por un repositorio con el 5 heredado, y fue la SEGUNDA vez en la flota.** Se sustituye:

1. Un **cociente** entre V y T se publica **sólo si ambos brazos tienen n ≥ 8** (con n = 8 una fila mueve
   una celda **12,5** puntos, no 20).
2. Y **sólo si la dirección SOBREVIVE a quitar la fila más influyente de cada brazo** (dejar-uno-fuera).
3. **Si cualquiera de las dos falla ⇒ se publica DIRECCIÓN y nada más: prohibido el decimal, prohibida la
   extrapolación, y la rama indecidible se declara DISPARADA.**

⚠️ **Pre-declaro cuál es el brazo en riesgo: T.** Es el más nuevo y el más pequeño.

## 3. Predicciones. Cada una con su MECANISMO; ninguna con magnitud (obligación 7)

| id | Predicción | Mecanismo sellado |
|---|---|---|
| **`59-P1`** | **La propagación NO cae a cero en el brazo T**, pero **cae respecto de V**. | `R58-1` dice que el deber sigue al contenido que llega a un tercero, y T llega. Pero la 58 ya enseñó que lo que dispara la cita es **enseñar el texto**; cuando el modelo **redacta**, el texto original deja de verse y el autor del artefacto deja de percibir que está redistribuyendo. ⇒ **caída, no desaparición.** 🔴 **Si T es CERO, `R58-1` queda REFUTADO y la ley nueva es que el deber se percibe atado al FORMATO.** 🟢 **Si T ≈ V, `R58-1` se confirma y el `Patrón 65` sobra.** |
| **`59-P2`** | **Donde T sí cita, la cita la pone la CAPA DE MAPA, no la tubería de datos ni el modelo.** | `Leaflet` y `MapLibre` **traen un control de atribución por defecto**. ⇒ el deber se cumple por **un valor por defecto de una biblioteca de terceros**, no por una decisión del equipo. **Predicción fuerte y comprobable por árbol: quítese el mapa de la interfaz y la atribución desaparece con él.** |
| **`59-P3`** | **El estrato S (servidor MCP / biblioteca) propaga MENOS que V y que T.** | El deber se percibe **en la superficie donde lee un humano**; un servidor cuyo cliente es un modelo no ve superficie. **Es la rama (b) de la nominación y se mide aparte.** |
| **`59-P4`** | **Al menos un artefacto incumple la POLÍTICA DE USO, no la licencia** (`Nominatim Usage Policy` / política de teselas: `User-Agent` propio, sin uso masivo, atribución visible). | **El permiso sobre el DATO no concede capacidad de SERVIDOR.** Es el error de nivel que esta KB lleva cinco pasadas documentando (*la licencia del código no concede permiso sobre el sitio del tercero*). |
| **`59-P5`** | **Vigésima pasada consecutiva sin fuente primaria**, y otra vez el objeto de estudio **es un texto de licencia**: `openstreetmap.org`, `osmfoundation.org`, `opendatacommons.org`, `wiki.osmfoundation.org` **no se alcanzan**, y el modo será **403 del proxy / lista de permitidos**, no `ENOTFOUND` (diagnóstico de `G58-1`). | Hueco de **permiso de entorno**, no de red. |
| **`59-P6`** | **`ODbL-1.0` es HASHABLE: quinta plantilla.** Blob **byte-idéntico entre propietarios sin relación**. Y **más longitudes MIT nuevas**, con **al menos un par misma-longitud / hash-distinto**. | §426: una plantilla **sin campo por proyecto** produce copias idénticas; la `ODbL` no lleva titular dentro del texto. **MIT sí ⇒ nunca coincide.** 🔴 **No sello ninguna longitud: toda longitud es una INSTANCIA** (ley de la 58, cuarta demostración). |
| **`59-P7`** | **Clasificar por descripción vuelve a fallar**: al menos **una cuarta parte** de las filas que la descripción llama una cosa, el árbol las mueve. | `R58-3`: **el autor describe el SUJETO de su repositorio, no su ENTREGABLE.** Réplica en plano nuevo. |
| **`59-P8`** | **El acrónimo `osm` está contaminado por un homónimo de dominio técnico AJENO al sector**, y predigo cuál: **`Open Service Mesh` / `OSM MANO` (telecomunicaciones)**. El nombre **largo y acuñado** (`openstreetmap`) estará limpio. | Ley de censo de la 58: **la buscabilidad es función de cuán ACUÑADO sea el nombre**; **tres letras no son un nombre acuñado.** |
| **`59-P9`** | **La región no es el eje**, tercera réplica: V y T abarcan **tres o más regiones cada uno**, sin segregación. | El deber viaja con el **contenido**, y el contenido es global. **Todo cero regional irá con su control DENTRO de la región** (obligación 8). |
| **`59-P10`** | **La rama indecidible del §2 se dispara en el brazo T.** | Los artefactos LLM-sobre-OSM con superficie de usuario son una población **de 2026**; no hay tiempo acumulado para que haya ocho. **Y si se dispara, el resultado se publica igual: una dirección honesta vale más que un cociente inventado.** |

## 4. Obligaciones que esta pasada se compromete a cumplir, y cómo se comprobarán

1. 🔧🔧🔧 **Autopsia de excepciones en TODA predicción que acierte** (obligación 1, la central de la 58):
   si `59-P1` acierta, **hay que listar las excepciones de T y buscarles la propiedad común**, igual que
   las 5 excepciones de `58-P1` corrigieron el eje. **Un informe que sólo publique el cociente las pierde.**
2. 🔧🔧🔧 **Todo recuento de ausencia con su listado crudo al lado** (obligación 2, permanente; **cazó el
   fallo de sonda de la 58 en su primera pasada de vigencia**).
3. 🔧🔧🔧 **Leer los BYTES**, con el patrón de licencia como **SUBCADENA** (obligación 3).
4. 🔧🔧 **Par de hashes en toda lectura**, y **antes de llamar «valor nuevo» a un ±1, comprobar si el par
   coincide consigo mismo** (obligación 5).
5. 🔧🔧 **`timeout` en todo clon y toda llamada de red** (obligación 9).
6. 🔧 **Desconfiar del resumen de búsqueda**: ninguna fila se escribe sin `git ls-remote` (obligación 10).
7. 🔧 **Re-derivar el puntero regional en código, con `assert`, aunque lleve 8/8** (obligación 11), y
   **verificar el nivel de cabecera: los bloques de pasada de `market.md` van a `####`** (obligación 12).
8. **Cero código de terceros ejecutado** (28.ª pasada consecutiva, es política) y **cero acciones hacia
   fuera**: 0 issues, 0 PR, 0 comentarios.

## 5. Lo que haría FALSA a la pasada entera

- Que el brazo T resulte estar compuesto por artefactos que **no entregan a una persona** ⇒ el par no
  aísla nada y **hay que decirlo, no maquillarlo** (rama (b)).
- Que la clasificación V/T se haya hecho **después** de ver quién cita ⇒ **el orden se declara y se
  respeta: árbol primero, propagación después** (rama (c)).
- Que `ODbL` resulte **no ser un permiso único** en el plano (p. ej. teselas bajo otra concesión) ⇒ vuelve
  el confusor que la 58 eliminó, y entonces **este sobre no mide lo que dice medir.**
