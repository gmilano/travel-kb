---
industry: travel
region: Global
updated: 2026-12-14
---

# Sobre sellado — pasada 63 (2026-12-14)

**Sellado ANTES de la primera `WebSearch` y ANTES de la primera llamada a `search/repositories`.**
Copia fuera del repositorio. Se re-verifica byte-idéntico con `cmp` después de escribir.

## Nominación que se honra

La pasada 62 nominó la LEY, no el ejemplo: *un solo plano, una sola puerta, y **dos poblaciones que se
distinguen por si el valor que entregan es LEÍDO POR OTRA MÁQUINA O POR UNA PERSONA**, midiendo la
conformidad del valor entregado en cada una.*

`R62-1` dice que la ambición del artefacto no cambia cuántas veces se equivoca un integrador, cambia
**dónde se le permite vivir al error**. De ahí la predicción que esta pasada pone a prueba: **cuando no hay
cuarentena posible —cuando todo lo que el artefacto produce va directo a un consumidor de máquina— la
brecha de AMBICIÓN entre poblaciones se ESTRECHA**, porque el lector castiga igual al descuidado y al
ambicioso. **Si la brecha NO se estrecha, `R62-1` es falso** y lo que la ambición mide es la COMPETENCIA
del integrador y no el destino del error: entonces se vende formación, no arquitectura.

## Plano elegido (virgen, verificado por grep sobre las 62 pasadas ANTES de elegir)

**El FICHERO DE PLAN DE VUELO de la aviación civil.** Recuento en el corpus de este KB antes de empezar:
`flight plan` **0**, `plan de vuelo` **0**, `doc 4444` **0**, `route string` **0**, `simbrief` **0**,
`cifp` **0**, `navdata` **0**, `navigraph` **0**, `x-plane` **0**, `xplane` **0**, `field 15` **0**,
`arinc` **1** (una mención de pasada, dentro de `pkg/typeb`). **Plano virgen.**

🔴 **DESVIACIÓN DECLARADA POR ADELANTADO, por segunda pasada consecutiva y por la misma causa:** este plano
**NO TIENE REGULADOR** del fichero. La puerta la fija el **lector**: el FMS del simulador o del aviónico
carga el plan o lo rechaza. **Ninguna afirmación de esta pasada dirá «regulador» ni «sanción» sobre el
fichero.** Se elige igualmente porque la rama (d) exige que la PUERTA sea la misma para las dos
poblaciones, y aquí lo es **por construcción**: un solo formato, un solo cargador, una sola consecuencia.

## La puerta: UNA, y declarada antes de contar (rama (d))

**Puerta primaria = formato de plan de vuelo de X-Plane, `.fms` versión 3 (X-Plane 11/12).** Seis
comprobaciones, todas sobre el fichero entregado:

1. Primera línea es el byte de plataforma (`I` o `A`).
2. Segunda línea casa `^[0-9]+ *[Vv]ersion$` (`3 version`, `1100 Version` y equivalentes).
3. Existe una línea `CYCLE <dígitos>`.
4. Existen origen **y** destino (`ADEP`/`DEP` y `ADES`/`DES`, y equivalentes).
5. Existe `NUMENR <n>` **y** `n` == número de registros de waypoint que le siguen.
6. Todo registro de waypoint trae ≥5 campos; el 3.º numérico (altitud) y el 4.º/5.º numéricos y dentro de
   rango (`lat` ∈ [−90, 90], `lon` ∈ [−180, 180]).

**Conformidad = 6/6.** Se publica además el desglose por comprobación.

**Regla de respaldo, declarada antes de contar (rama (a)):** si la puerta primaria da **< 8 árboles** con
≥1 instancia, la puerta pasa a ser **`.pln` (FlightPlan XML de FSX/MSFS)** — *una sola puerta igualmente*,
nunca dos a la vez. **Si las dos quedan por debajo de 8, el diseño se declara IRREALIZABLE** y esta pasada
publica únicamente el censo, sin veredicto sobre `R62-1`.

## Extracción: por CONTENEDOR, nunca por la gramática medida (obligación 1, la lección cara de la 62)

**El criterio de extracción es la EXTENSIÓN DEL FICHERO** (`*.fms`), que es una propiedad del contenedor.
**No se filtra por ningún patrón de contenido**: ni por `NUMENR`, ni por el byte de plataforma, ni por
`CYCLE`. Las seis comprobaciones son la VARIABLE DEPENDIENTE y por eso **ninguna de ellas puede aparecer en
el filtro de selección**. Esto se afirma aquí y se comprueba en código antes de barrer el corpus.

**Controles de la regla de extracción, afirmados ANTES del barrido (obligación 2):**

- **POS-1** — `.fms` sintético válido escrito por mí ⇒ debe extraerse y dar **6/6**.
- **POS-2** — `.fms` sintético con `NUMENR` desfasado en 1 ⇒ debe extraerse y fallar **sólo** la 5.
- **NEG-1** — binario ELF renombrado a `.fms` ⇒ debe caer en el filtro de binarios (obligación 3).
- **NEG-2** — `.fms` de texto que no es de X-Plane (homónimo: FileMaker y equivalentes) ⇒ se extrae, da
  **0/6** y se adjudica **FUERA DE PUERTA**: sale del denominador y **la exclusión se cuenta y se publica**.
- **NEG-3** — fichero vacío ⇒ excluido y contado.

## Asignación de población — por EVIDENCIA ESTRUCTURAL, nunca por la descripción (obligación 8, con «y equivalentes» por la 9)

- **DESTINO MÁQUINA** = en el propio árbol hay un **consumidor automático** del valor entregado: un test de
  ida y vuelta sobre la instancia, un parser propio que la relee, un esquema que la valida, una llamada de
  CI que la comprueba, o equivalente.
- **DESTINO PERSONA** = lo que el árbol produce con la instancia termina en pantalla, impresión o
  documento (tabla, mapa, PDF, interfaz) y **nada en el árbol la vuelve a leer automáticamente**.
- **AMBICIÓN** (eje heredado de la 62, para la interacción): **BIBLIOTECA** = manifiesto publicable con
  nombre, versión y API exportada; **TRANSPORTE** = aplicación/CLI/colección de un solo uso.
- **Toda fila adjudicada a mano se declara, con su número.**

## Predicciones

| # | Predicción | Umbral y alcance |
|---|---|---|
| `63-P1` | La puerta primaria es realizable | **≥ 8 árboles** con ≥1 instancia `.fms` |
| `63-P2` | El corpus da potencia | **≥ 60 instancias** en total y **≥ 15** en el brazo de destino más pequeño |
| `63-P3` | **Efecto principal:** conformidad 6/6 **destino máquina ≥ destino persona + 20 pp**, *pooled* | pp sobre instancias, con mediana por repo al lado (obligación 6) |
| `63-P4` | **INTERACCIÓN, la prueba real:** la brecha de ambición (biblioteca − transporte) **dentro del brazo máquina es ≥ 10 pp MENOR** que dentro del brazo persona | si no lo es, **`R62-1` queda refutado en la dirección que importa** |
| `63-P5` | La inconsistencia interna existe y se concentra: **≥1 instancia con `NUMENR` ≠ recuento**, y **≥ 60 %** de ellas en destino persona | sobre instancias extraídas y dentro de puerta |
| `63-P6` | **Patología de token:** `flightplan` desnudo tiene **≥6 de los 10 primeros fuera del plano**, con la cabeza ocupada por la herramienta de despliegue por SSH de Node | token desnudo + cabeza (obligación 12) |
| `63-P7` | **El token institucional no es el token de la oferta:** `doc 4444`, `arinc 424` e `icao flight plan` devuelven cada uno **≤ 15 repos** y **≤ 2/10 en plano** | réplica de #168 y de `retail` 54 |
| `63-P8` | **Región:** NA+EMEA **≥ 60 %** de los árboles y **LATAM ≤ 2**, con **listado crudo** y **control intra-región** (`plan de vuelo` > 0 repos que construyen aviación y **ninguno** que entregue instancia conforme) | obligación 11 |
| `63-P9` | **Licencias:** **≥5 longitudes MIT distintas**, **0 pares byte-idénticos entre dueños distintos**, y **≥1** licencia que no es un fichero (manifiesto) **o** **≥1** `NOASSERTION` con cuerpo permisivo | longitud cruda **y** normalizada a LF (obligación 10) |
| `63-P10` | **≥1 disociación** entre lo que el repositorio dice ser y lo que su código o su manifiesto dice que es | sexta consecutiva (obligación 8) |

**`G63-1` NO ES UNA PREDICCIÓN, ES UN CONTROL DE ENTORNO, y se declara así por la obligación 7:** que 0 de
4 hosts de fuente primaria (`www.icao.int`, `www.faa.gov`, `www.eurocontrol.int`, `aip.dfs.de`) resuelvan
es, tras veinte pasadas seguidas, algo que **no puede fallar en la práctica**. Se mide y se publica, pero
**no se apunta como acierto**. Esta es la obligación 7 honrada en la dirección difícil: el sobre leído
**contra** el instrumento, que es lo que la 62 no hizo.

## Ramas indecidibles PRE-DECLARADAS

- **(a) Potencia:** umbrales fijados arriba **antes de contar**. Si el corpus queda por debajo, se publican
  intervalos y no se canta dirección.
- **(b) Destino:** por evidencia estructural **y equivalentes**, nunca por descripción.
- **(c) Extracción:** declarada arriba y comprobada en código que **no** se deriva de la especificación
  medida.
- **(d) Puerta única:** si los dos brazos no comparten la MISMA puerta, se declara **irrealizable** y
  **no** se sustituye por dos puertas distintas.
- **(e) Brazo pequeño < 15 instancias** ⇒ se publican intervalos y **no** se canta dirección.
- **(f) 🔴 COLINEALIDAD, la que puede romper esta pasada entera:** si **≥ 85 %** de los árboles de destino
  máquina son además BIBLIOTECA, el eje destino y el eje ambición **no son separables** y la interacción de
  `63-P4` es **INIDENTIFICABLE**. En ese caso se dice exactamente eso y **no se publica la brecha**. Se
  escribe aquí porque es el fallo más probable del diseño y no quiero poder negarlo después.
