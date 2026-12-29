# Marcador — pasada 115 (`travel`)

**1 ACIERTO · 5 REFUTADAS · 1 NO MEDIBLE · 2 NO PUNTUABLES confirmadas · 1 pendiente de la lista.**

🔑 **Y 1-de-7 es el mejor resultado que esta pasada podía dar honestamente, porque las cinco
refutaciones no son fallos de puntería: son la obligación que esta pasada ESTRENA cobrándose a sí
misma. `115-P1c` se refuta porque la obligación 142 obligó a sellar la cota por encima del máximo
ya medido (44) en vez de por debajo (8, como hizo la 114 para «acertar» con 37). Con la cota de la
114, los mismos 9 habrían sido otro acierto.**

| Id | Cota sellada | Medido | Veredicto |
|---|---|---|---|
| `115-P1a` | la regla acierta **estrictamente más** que la clase mayoritaria | **8 contra 8 — EMPATE** | **REFUTADA** |
| `115-P1b` | acierta **estrictamente más** que `largo ≥ 5` **y** que `total_count ≤ 100` | **8 · 6 · 8** — gana a uno, **empata con el otro** | **REFUTADA** |
| `115-P1c` | **≥ 45 filas nuevas** con la concesión LEÍDA (obligación 142: máximo ya medido = 44) | **9 de 22** | **REFUTADA** *(y así es como `114-P1d` tendría que haberse sellado)* |
| `115-P2a` | **≥ 5 de 8** normas nacionales con puente y concesión leída | **4 de 8** | **REFUTADA** |
| `115-P2b` | **≥ 1 hueco** nombrado | **4**: `TRIAS/OJP`, `DATEX II`, `SSIM`, `EDIFACT/PADIS` | ✅ **ACIERTO** |
| `115-P3a` | **≥ 10 %** de una muestra de **≥ 30** slugs con fichero que no resuelve, REMITEN | denominador real **5**, y **0 remiten** | **NO MEDIBLE** *(la cota pedía ≥ 30; no se re-escribió para que cupiera)* |
| `115-P3b` | **≥ 1** slug multi-fichero con núcleo no comercial | **0** *(y el denominador honesto son **2** slugs, no 102)* | **REFUTADA** |
| `115-P4a` | las 4 búsquedas REGIONALES no aportan repositorio nuevo | **0 repositorios**, decimoquinta pasada | **NO PUNTUABLE, confirmada** |
| `115-P4b` | las 4 búsquedas GLOBALES aportan dato de mercado citable | **sí** (serie 18→29 % de Marriott; ×3 de Deloitte; 4 cifras APAC; `flyai`) | **NO PUNTUABLE, confirmada** |
| `115-P5a` | **≥ 1 nominación** para la 116 con el denominador alterado por otro hallazgo de ESTA pasada | **1: la nominación 3**, alterada por `115-D3` y declarada en el acto | ✅ **ACIERTO** |

---

## Los cuatro controles de operador, y los cuatro PASARON antes de leer el dato

**`115-P1` (obligación 140).** La regla **debía poder fallar** sobre etiquetas ajenas: aplicada a las
**10 agujas ya etiquetadas de la 114** acierta **4 de 10** y falla en seis (`ONE Record`, `DATEX`,
`HAFAS`, `TOMP`, `HTNG`, `MDS`) ⇒ **CONTROL NEGATIVO PASA**. Y **debía reproducir** las etiquetas de
la 114 leyendo su crudo: `HAFAS` y `VDV` captan, las otras ocho no ⇒ **CONTROL POSITIVO PASA**.
🔴 **Y el control imprimió, antes de cualquier dato nuevo, el número que hundió la predicción: sobre
esas mismas 10 la clase mayoritaria saca 8 y la regla 4. La regla llegaba PERDIENDO en muestra
ajena.**

**`115-P1`, verificador de cuentas.** Una cuenta **fabricada** (`xxtexnosuchorg99`) devuelve **0
repos** ⇒ **PASA**. Y descubrió `115-D1`: el login `FIXM` **no existe**.

**`115-P2` (obligación 140).** Una norma **fabricada** (`XXTEX`) devuelve **0 candidatos** ⇒
**NEGATIVO PASA**. `TransXChange`, cuyo conversor la 114 ya nombró, devuelve **14** ⇒ **POSITIVO
PASA**. **Por eso los cuatro huecos son ceros reales y no ceros del operador.**

**`115-P3` (obligación 140).** Un **MIT entero** se clasifica **CONCEDE**, nunca REMITE ⇒ **NEGATIVO
PASA** (si un MIT se leyera como referencia, el operador fabricaría la clase que busca). El `COPYING`
de **155 B** de `derf/Travel-Status-DE-HAFAS` se clasifica **REMITE** por el fragmento
*«same terms as Perl»* ⇒ **POSITIVO PASA**. Y `public-transport/hafas-client` devuelve **ISC, 727 B,
REMITE=False** ⇒ el lector no fabrica remisiones.

**La puerta (`114-D5`).** Slug **fabricado** ⇒ `rc≠0`; `public-transport/hafas-client` ⇒ **VIVO**;
entonces los **17 publicables** ⇒ **VIVO los 17**. 📌 **La vivencia se midió con `git ls-remote`
y NUNCA con `https://github.com/<slug>`, que en este entorno sigue dando 403 uniforme —
reproducido esta pasada.**

---

## La obligación 142, estrenada, y lo que se cobró con ella

⇒ **OBLIGACIÓN 142: una cota de VOLUMEN se sella POR ENCIMA del máximo volumen ya medido, o se
declara NO PUNTUABLE.** El margen de una cota de volumen es `cota − max(volúmenes ya medidos)`.

**Sale de `114-P1d`**, que selló *«≥ 8 filas»*, midió **37** y se puntuó ACIERTO con el propio
marcador llamándolo FLOJO — la 113 había publicado **44**. 🔑 **La obligación 136 se venía cumpliendo
para las cotas de EXACTITUD y saltándose para las de VOLUMEN, porque un volumen parece no tener clase
mayoritaria contra la que competir. La tiene: es «lo mismo que la vez pasada».**

**Se cobró inmediatamente:** `115-P1c` selló **≥ 45** (máximo medido 44, margen +1) y midió **9** ⇒
**REFUTADA**. ⇒ `Patrón 197`.

---

## Ocho defectos, los ocho míos

- **`115-D1`** 🔴 **sellé que `FIXM` tiene cuenta propia en GitHub y no la tiene** (el token es de
  `FixMatch` y `fixmyjs`). Lo imprimió la verificación **pre-registrada**. **La columna sellada no se
  reescribió: se publican las tres** (sellada 7, verificada 8, post-hoc 7).
- **`115-D2`** 🔴 **sellé que `ACRIS` no tiene organización con cuenta y `ACIWorld` existe — pero
  apareció en las FICHAS DE SALIDA, no en una consulta previa.** Publicado como **POST-HOC y no
  puntuado**: corregir un clasificador con su propio dato de salida es fuga. 🔑 **La corrección BAJA
  la regla de 8 a 7, así que no se está eligiendo la columna que conviene.**
- **`115-D3`** 🥇 **«más de un FICHERO» no es «más de una RUTA»: 102 contra 2.** Las otras 100 son
  `main/X` y `master/X`. **Habría inflado el denominador de `115-P3b` 51 veces.** ⇒ `Patrón 201`.
- **`115-D4`** 🔴 **el mismo defecto está en el artefacto de la 114: 65 «multi-fichero», sólo 6 con
  nombres distintos.** 📌 **La nominación 4 de la 114 se escribió sobre un denominador que nunca fue
  65** — y a diferencia de `Patrón 184`, aquí no lo alteró un hallazgo nuevo: **estaba mal al nacer.**
- **`115-D5`** 🔧 **los cuatro crudos de agujas no comparten esquema** (111: `agujas`; 112/113/114:
  `por_termino`) y mi lector reventó con `KeyError`. 🔑 **El fallo ruidoso fue SUERTE: un lector que
  devolviera 0 al no hallar su clave habría impreso «intersección vacía» y la disjunción habría
  parecido comprobada.**
- **`115-D6`** 🔧 **el instrumento de inserción abortó por el NOMBRE de un fichero de origen tras
  insertar 3 de 4 bloques.** 🔑 **Reparable sin daño porque los bloques van de ABAJO ARRIBA y cada
  frontera se RE-MIDE sobre el fichero releído (`103-D10`).**
- **`115-D7`** 🥇 **publiqué un desfase de puntero de `[0,0,34,71,102]` y era FALSO**: comparé el
  puntero heredado contra fronteras medidas **después** de mis propias inserciones. El real es
  **`[0,0,0,0,0]`**, verificado contra `git show HEAD:intel/market.md`. 🔴 **Habría roto una racha de
  14 intacta, acusando a la pasada anterior de un desfase que no cometió.** 🔑 **Obligación 141: una
  comparación sólo vale si los dos lados se miden sobre el MISMO estado.**
- **`115-D8`** 🔧 **mi viñeta de higiene afirmaba «bajo la ÚNICA `## Opportunities by region`»
  mientras mi append había creado una SEGUNDA cabecera idéntica.** Lo atrapó contar cabeceras con
  regex, no releer la viñeta. **Corregido antes de publicar.** 🔑 Familia de `114-D3`/`111-D1`.

---

## Lo que esta pasada deja medido para la siguiente

- 🔴 **La regla «organización del vertical con cuenta propia»: CERRADA.** Empate 8-8 con la
  mayoritaria. **Tercer predictor consecutivo que no la bate.** ⇒ `Patrón 198`.
- 🔴 **`CONCESIÓN POR REFERENCIA` (nominación 3 de la 114): la clase tiene 5 miembros en 150, y 0
  remiten.** El cubo de al lado —**sin ningún fichero, 28,7 %**— es **nueve veces mayor**. ⇒ `Patrón 200`.
- 🔴 **Nombres que ocultan núcleo no comercial (nominación 4): 0, sobre un denominador honesto de 2.**
- ✅ **El censo de puentes: 4 de 8, con los cuatro huecos NOMBRADOS** — y los cuatro son del plano
  aéreo o del vial. ⇒ `Patrón 199`.
- ✅ **Nuevo y sin cerrar:** `NeTEx` sin salida permisiva (`Patrón 202`), el hueco `SSIM`/`EDIFACT`→NDC
  convertido en entregable, y el 28,7 % sin concesión re-medido sobre el corpus entero.
- ✅ **Racha honesta de desfase cero del puntero regional: 15** (verificada contra `HEAD`, no contra
  mi propio fichero a medio escribir).
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA TERCERA pasada sin concesión.**

**El sello de esta pasada NO fue anotado:** `git diff` sobre `compose/predictions_pasada115.md`
entre su commit (`def8f97`) y HEAD debe salir vacío.
