# Marcador — pasada 144 (`travel`) — 2026-12-31

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada144.md`, commit
**`3e7023a`**) **no se anotó**: comprobado con `git diff 3e7023a -- compose/predictions_pasada144.md`
= **vacío**, verificado antes y después del commit de contenido (**`9c0071b`**).

## Las ocho cotas

| cota | bar sellado | medido | veredicto |
|------|-------------|--------|-----------|
| `144-P1` | **255** de las 300 celdas pasan (a)+(b)+(c); ACIERTO `[245,275]` · obligación: desglose por condición y lista nominal · trampa: dos regex de ausencia distintas | **295** de **307** · (b) **8** · (c) **4** · control de reproducción **FALLÓ a la primera** (307≠300) · obligación **CUMPLIDA** (las 12 nominales publicadas) | 🔴 **REFUTADA** |
| `144-P2` | **exactamente 19** celdas de ausencia en los 9 slugs de clase B; cualquier otro valor REFUTADA · obligación: la tabla de las 19 con fichero:línea | **21** · reparto **12 afirmación · 7 cita · 2 no-sujeto** · obligación **CUMPLIDA** (las 21 publicadas) | 🔴 **REFUTADA** |
| `144-P3` | **19 de 19** retiradas, 0 filas con recuento de campos alterado, 0 tokens supervivientes · trampa declarada: `gbfs` sin familia citable | **1** retirada (sólo **1** era retirable) · campos **7 → 7** · tokens supervivientes **0** · trampa **NO se pisó**: `gbfs` sí tiene familia con el vocabulario ancho | 🔴 **REFUTADA** |
| `144-P4` | **0** filas enuncian la obligación de producto; `≥1` REFUTADA · obligación: publicar el DENOMINADOR o la cota no se puntúa | **33** las enuncian · denominador **352** · **319 (90,6 %) no la dicen** · obligación **CUMPLIDA** | 🔴 **REFUTADA** |
| `144-P5` | **4** celdas con `SIN CONCESIÓN` y `PROPIETARIO` juntos; ACIERTO `[1,12]` · obligación: la tabla de decisión de estudio en dos columnas | **9** (8 reales + **1 falso positivo declarado**) · obligación **CUMPLIDA** ⇒ `Patrón 312` | ✅ **ACIERTO** |
| `144-P6` | **12** celdas cambian de veredicto con ES y PT; ACIERTO `[3,40]` · obligación: cruzar con la región o se retira la nominación | **16** · de las 16, **1** iberoamericana confirmada ⇒ **el sesgo afirmado NO existe** · obligación **CUMPLIDA** | ✅ **ACIERTO** |
| `144-P7` | las 4 consultas REGIONALES devuelven **0** repos nuevos; declarado de antemano como acierto que no enseña · obligación: escribir los huecos regionales | **0** · las 4 devolvieron **0 resultados de `github.com`** · controles de presencia **4/4** · obligación **CUMPLIDA** (APAC y LATAM escritos con la consulta literal) | ✅ **ACIERTO** (15.ª saturación) |
| `144-P8` | las 4 consultas GLOBALES devuelven **0** repos nuevos Y de travel · obligación: el conteo de celdas de cada slug | **0** · **18 slugs, 17 ya en fila** (5 a 174 celdas) · **1 nuevo, `twentyhq/twenty`, NO de travel y `BSL-1.1`: declarado, sin fila** · obligación **CUMPLIDA** | ✅ **ACIERTO** |

**4 ACIERTO — 4 REFUTADA.**

## 🔑 Lo primero que hay que decir: 4-de-8 es MEJOR pase que el 6-de-6 de la 143

La 143 cerró con **6 ACIERTO — 0 REFUTADA** y escribió, con razón, que *«un pase en el que todas las
cotas aciertan es un pase con los bares anchos»*. **La 144 cierra 4-de-8 y las cuatro refutaciones
son todo el contenido del pase.** Desglose honesto, con el mismo rasero:

- **`144-P1`, `144-P2`, `144-P3` y `144-P4` REFUTADAS, y las cuatro refutan NOMINACIONES, no
  hipótesis mías.** Las cuatro llevaban entre tres y cuatro pasadas escritas con 🥇🥇🥇, con lista
  nominal y con `fichero:línea`. 🔑 **Una nominación con línea y medalla se lee como verificada, y
  ninguna de las cuatro lo estaba.**
- **`144-P5` y `144-P6` aciertan, y lo que enseñan salió de su OBLIGACIÓN, no de su veredicto.**
  El `9` de `P5` no contesta *«¿sinónimos u opuestos?»*; lo contesta la tabla de dos columnas. El
  `16` de `P6` no dice nada; lo dice el cruce con la región, que **refuta la causa de su propia
  nominación.**
- **`144-P7` y `144-P8` son dos aciertos de trámite y el sobre lo dijo antes de medirlos.** Su valor
  está en la obligación: **los dos huecos regionales escritos con la consulta literal.**
- 🔴 **Dos de los cuatro aciertos y las cuatro refutaciones se apoyan en poblaciones medidas sobre
  `HEAD` y no sobre un SHA sellado.** Es el defecto que `Patrón 308` nombra, cometido por esta misma
  pasada, y declarado en `compose/code/p144-retirada/LEEME.md`.

**Las zonas de ACIERTO y REFUTADA cubren la recta entera en las ocho cotas** (regla de la 142, de
`141-D1`): comprobado cota a cota; **ningún resultado cayó en un hueco.**

## 🔑 Lo que de verdad pasó

**El caso de estudio es `144-P3`: una nominación que, ejecutada como estaba escrita, habría borrado
información en 20 celdas.**
Cuatro pasadas describieron `Patrón 294` (*«una corrección publicada como apéndice no corrige,
DUPLICA»*) y la 143 entregó por fin la lista con fichero y línea. **La lista era correcta como lista
y falsa como población:** de las 21 celdas medidas hoy, **6 son la columna «antes» de una tabla de
corrección** —el campo que **prueba** que la corrección ocurrió—, **7 son citas de otra celda**, 2
son correcciones ya hechas, 2 tienen otro sujeto, 1 es el veredicto de la API y 1 es la ausencia de
otro repo. **Retirable: 1.** ⇒ `Patrón 309`.
✅ **Y esa 1 se retiró, que es la primera vez en 144 pasadas**: `verticals/solutions.md:2610`,
campos `|` **7 → 7**, cero tokens supervivientes, familia citada desde `agents/trending.md:66`.
⇒ `Receta P144-4`, con sus cuatro condiciones.

**La refutación de `144-P1` produjo lo único que la nominación 1 pedía de verdad: un denominador
auditable, y resultó ser un INTERVALO.**
La regla sellada acertó (b) **exacta en 8** y falló (c) **por un factor de 7**. Al buscar lo que
faltaba aparecieron cuatro condiciones más, y entonces **el arreglo rompió un control**: la versión
simétrica clasifica como «ya corregida» la única celda retirable, **porque su fila NIEGA la familia
que nombra** (`144-D4`). 🔑 **Dos reglas razonables discrepan en 27 filas, y la respuesta honesta es
`[229, 256]`, no cualquiera de los dos extremos.** ⇒ `Patrón 310`. **Las 27 quedan nominadas en
`disputa144.tsv`: la nominación 1 de la 145 ya no tiene que leer 300 filas, sino 27.**

**El hallazgo más barato es el control de reproducción, y falló en la primera línea de la primera
medición.**
`censo142.json` da **300 / 292 / 238 exacto en `8758f8e`** y **307 / 299 / 238 en `HEAD``**. El censo
es correcto; **lo que caduca es su validez sobre un corpus append-only** ⇒ `Patrón 308`. Y las 8 que
sobran **las escribió la 143**, y las 8 son **filas de auditoría que citan una celda de ausencia**
⇒ `Patrón 307`. 🔑 **6 de las 8 «celdas de ausencia» de `MobilityData/gbfs` eran sus propias citas:
encabezaba la clase B por ser el slug MÁS AUDITADO, no el más roto.**

**`144-P6` es el caso en que acertar el número y refutar la causa ocurren a la vez.**
La nominación 8, pedida **cuatro pasadas seguidas**, afirmaba un sesgo contra repos iberoamericanos.
**Cambian 16 celdas —dentro del bar— y exactamente 1 es iberoamericana.** Las otras 15 dicen
`PROPIETARIA` porque **esta KB trabaja en español y su vocabulario de familias está en inglés/SPDX**
⇒ `Patrón 311`. **El remedio pedido era correcto; la razón dada era falsa.**

## Nueve defectos (`144-D1`…`144-D9`)

`D1` el censo sellado no se reproduce sobre `HEAD`: **15 de 307 celdas son CITAS** ⇒ `Patrón 307` ·
`D2` el **campo** decide el significado: **43 de 299 filas no son afirmaciones** ⇒ `Patrón 309` ·
**`D3` mi clasificador miró la frontera por UN SOLO lado — `143-D5` cometido en la pasada que lo
audita, TERCERA vez en esta KB** · **`D4` el arreglo simétrico SOBRECORRIGE y puso en rojo un control
impreso antes del veredicto** ⇒ `Patrón 310` · `D5` dos escapes más por la derecha:
**`sin concesión de patente`** y **`sin licencia propietaria`**, el segundo con el significado
**contrario** · **`D6` `refs_ausencia` de `clase143.json` está INCOMPLETA: suma 19 y hoy se miden 21
para los mismos 9 slugs** (falta `repos/foundations.md:3557`) · `D7` la nominación 2 arrastró
**«slug» a «celda»** — `Patrón 301` dentro de una nominación · `D8` el vocabulario es ciego **al
idioma de la propia KB** ⇒ `Patrón 311` · `D9` **7 ficheros de instrumento sueltos en la raíz**,
copias truncadas o vacías, retirados tras comprobar que no se pierde una línea.

🔑 **Siete de los nueve se imprimieron antes de tocar un dato o salieron de un control que falló.
`D3` y `D4` son míos y están en el centro del pase: el instrumento con el que esta pasada audita
`143-D5` cometió `143-D5` dos veces, por los dos lados.**

## Lo que esta pasada NO hizo, como se declaró antes de empezar

- **Nominación 3 de la 142 (ancla con alcance de encabezado): NO se corrió, CUARTA pasada.** Esta
  eligió ejecutar cinco nominaciones cero-red. **Sigue ABIERTA con su bar intacto.**
- **Nominación 6 (cabecera SPDX como canal propio): NO se corrió**, por la razón que ya dio el sobre
  de la 143 — exige adivinar rutas de entrada y **la ausencia de una ruta adivinada no es la ausencia
  de una cabecera.**
- **Nominación 1 de la 140 (canal de negación sobre toda la flota): INEJECUTABLE.**
  `gh api repos/{slug}` → **403**, **sexta pasada** que lo declara.
- **Nominaciones de permiso de escritura (prompt de ingesta, licencia propia, bloqueo de rotación):
  no son medibles desde dentro de una pasada.** Se vuelven a declarar **con su medición al lado**:
  `origin/main` sigue en `next: 6`, **quinta pasada consecutiva**, y por eso la 141, 142, 143 y 144
  han procesado `travel`.
