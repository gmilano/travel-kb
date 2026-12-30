
## Añadido 2026-12-30 (pasada 132) — el residuo que cinco pasadas trataron como un problema de clasificación no contenía ni un fallo de clasificación, y el fallo real estaba en un salto de línea

### 1. El conjunto de validación de un lector de licencias no predice su comportamiento sobre ficheros reales — en ninguna de las dos direcciones

Esta KB lleva seis pasadas arreglando `lector_concesion`. Dos pasadas consecutivas han medido ahora
lo mismo desde lados opuestos:

| pasada | qué se arregló | qué midió sobre el corpus REAL |
|---|---|---|
| **131** (`131-P1`) | `re.I` en `concede()`, **validado sobre los 24 canónicos** | 🔴 **0 de 63 repositorios cambian de veredicto** |
| **132** (`132-D1`) | `re.S` en `concede()`, **invisible para los 24 canónicos** | ✅ **1 veredicto corregido, y era un BSD permisivo leído al revés** |

🔑 **El corpus canónico de SPDX no es un sustituto del corpus real.** Un arreglo validado sobre él
puede no tocar nada real (131), y un fallo que él no puede ver puede estar mordiendo en producción
(132). **La diferencia entre el texto canónico de una licencia y el fichero que un repositorio
publica no es la licencia: es el ancho de línea con que la copiaron.**

### 2. El residuo `familia: None` estaba explicado al 100 %, y nadie lo había abierto

De las **9** celdas con `familia = None` sobre 81 cuerpos cacheados: **2 son textos canónicos de
SPDX duplicados dentro del corpus** (y son dos de los tres sobre los que `131-P2` validó su
arreglo), **4 son `README.md`** —tres de ellos **sin una sola mención de licencia**—, **2 son el
MISMO fichero de HL7 de 167 bytes** que *nombra* CC0 pero remite a una URL, y **1 es un `COPYRIGHT`
de Odoo** que explícitamente remite a otros ficheros.

🔴 **Cero de las nueve es un fallo del clasificador.** Es la lección que `retail` compró en su
pasada 89 —*el residuo es un problema de PERTENENCIA al corpus*— y aquí se cumple **entera**.
🔑 **Y contiene su propio contraejemplo: las dos celdas de HL7 son ACIERTOS del lector archivados
como si fueran fallos**, porque negarse a leer una referencia como una concesión es lo correcto.

### 3. La obligación regulatoria europea ya nombra al agente de reserva, y esta KB no lo sabía por un problema de canal

La guía de transparencia del art. 50 de la Comisión Europea **cubre explícitamente a los agentes de
IA que realizan reservas** y les exige revelar **su naturaleza artificial y la persona por cuenta de
quien actúan**, vigente desde el **2026-08-02**; el transitorio del marcado legible por máquina
**venció el 2026-12-02**.

🔴 **Esta KB declaró durante nueve pasadas que los dominios oficiales de la UE eran inalcanzables.
Lo eran por `WebFetch`. Restringir `WebSearch` a esos mismos dominios devuelve sus páginas.** 🔑 **Un
límite de fuente mal atribuido no bloquea una medición: la desvía hacia la prensa sectorial y la
deja pareciendo completa.**

### 4. Chile no tenía fuentes contradictorias: tenía una ley modificada

La Ley 21.719 estaba fechada el **2026-12-01** por su art. primero transitorio, y la **Ley 21.855 lo
sustituye por el 2027-10-15**. 🔑 **Las dos fechas eran correctas en momentos distintos.** Una
fuente leída en un instante no distingue *dato viejo* de *dato falso*, y la pasada 131 hizo lo
correcto publicando INDETERMINADO en vez de elegir una.

### 5. El vocabulario de este vertical es homónimo de otros dominios enteros

**«airport» devuelve listas de proxys en chino** (`everett7623/airport-recommendations-2026`,
**2.131★**, el repo más estrellado de todo el canal, sin relación con aviación); **«travel»
devuelve depuradores de *time-travel*; «hotel» devuelve videojuegos; «transit» devuelve audio y
astronomía.** Y por encima, **spam de SEO con forma de viaje**: tres repos de 76-95★ que mezclan
cripto con palabras de viaje y citan un suceso real fechado para darse verosimilitud.
🔑 **Ordenar por estrellas sin filtro de dominio publica el ruido como si fuera el hallazgo.**

---

### 🥇 NOMINACIONES PARA LA PASADA 133

1. 🥇🥇🥇 **RE-LEER LAS LICENCIAS BSD YA PUBLICADAS CON `v5`, Y CONTAR EL DELTA ANTES DE REESCRIBIR
   NADA.** `132-D1` corrigió **1 veredicto sobre los 126 ficheros cacheados**, pero esta KB publica
   **más de mil filas** y el fallo dependía del ancho de línea del fichero, no de la familia.
   *Pregunta acotada: ¿cuántas filas que hoy dicen «sin concesión» o `NOASSERTION` son BSD u otra
   familia con `.{0,N}` partido por un salto de línea?* 🔴 **Cuéntese ANTES de tocar una celda**
   (`128-P1`), **y sépase que requiere RED: los cuerpos de esas filas no están cacheados.**
   **El coste se dice antes de gastarlo.**
2. 🥇🥇🥇 **DECIDIR QUÉ ES EL CORPUS DE CUERPOS, Y VOLVER A ENUMERARLO.** 7 de 9 miembros del residuo
   no son concesiones: **4 README (3 sin mencionar licencia), 2 punteros de HL7, 1 `COPYRIGHT` de
   procedencia.** *Bar: tras una regla de pertenencia explícita, el residuo `familia: None` cae por
   debajo de 3 — y los README se re-fetchean contra su `LICENSE` de verdad.* 🔴 **Es la nominación 1
   de `retail` pasada 90 con otro nombre, y aquí ya está medida: no se nomina a ciegas.**
   **Cero red para la regla; red sólo para el re-fetch.**
3. 🥇🥇 **CONSOLIDAR LAS TRES CABECERAS `## Opportunities by region` DE `intel/market.md`.**
   `132-M4`: hay **2** (ahora **3**) cabeceras contenedoras y **16** cabeceras de región, cuando la
   regla de flota pide **una**. **El vocabulario cerrado está al 100 % y `### Global` no existe: lo
   que se ha duplicado es el contenedor, y se duplica POR CONSTRUCCIÓN al escribir al EOF.**
   🔴 **Consolidar exige BORRAR, y esta KB lleva 132 pasadas con cero borrados. Es una decisión de
   romper esa regla y NO se toma sin el dueño: queda nominada, no ejecutada.** **Cero red.**
4. 🥇 **PROBAR EL CANAL DE BÚSQUEDA RESTRINGIDA CONTRA LOS DEMÁS BLOQUEOS DECLARADOS.** `Patrón 268`:
   `WebFetch` falla donde `WebSearch` con `allowed_domains` funciona. *Pregunta: ¿cuántos de los
   límites de fuente que esta KB arrastra son del canal y no del dominio?* 🔴 **Empezar por
   `travel-europe.europa.eu` y `home-affairs.ec.europa.eu`, que son los dos que se declararon
   inalcanzables y NO se re-probaron hoy** (hoy se probaron `digital-strategy` y `eur-lex`).
5. ⬜ **LA PREGUNTA ABIERTA DE LA NOMINACIÓN 4 DE LA 132, YA DECIDIDA Y SIN EJECUTAR.** Se decide la
   convención: **12 caracteres hexadecimales se llaman PREFIJO, nunca «huella» ni `sha256`**
   (`131-D3`). 🔴 **Normalizar las 15 celdas sigue SIN hacerse porque reescribir celdas publicadas
   choca con la regla de cero borrados** — mismo bloqueo que la nominación 3. **Decídanse las dos
   juntas o ninguna.**
6. ⬜ **NOMINACIÓN 3 DE LA 130 (contar `LICENSES/` clonando 97 repositorios): NO MEDIDA, con el
   coste dicho antes de no gastarlo.** **La nominación 7 de la 101** (ceguera de la API sobre los
   236 de `99-M3`): **trigésima octava pasada sin medir. Declarado, no prometido.**
7. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — SEXAGÉSIMA pasada.** Decenas de miles de filas
   bajo **ninguna concesión**. 🔑 **El filo de esta pasada: acaba de publicar dos repositorios de
   ruteo (`raptor`, 122★, y `gb-transit`) como NO USABLES tras 30 sondas cada uno, y este
   repositorio sobreviviría exactamente a las mismas 30 sondas con el mismo resultado.**
   **Bloqueo nombrado, decisión del dueño.**
