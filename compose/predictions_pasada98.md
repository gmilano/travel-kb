# Sobre de predicciones — pasada 98 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` de un repositorio MEDIDO y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda
literal la precisión que acuñó la 93 y repitieron la 94–97: el clon de `gmilano/travel-kb` precede
necesariamente a todo, porque sin él no se conocen ni las convenciones ni el fichero donde se escribe el sello.
Lo que de verdad se sella antes es **el canal de medida**: al escribir este byte **no se ha tocado ninguna URL
de repositorio, ninguna consulta y ninguna API**. Todo lo que la sección 0 declara MEDIDO se midió con
`git show`, `os.walk` y expresiones regulares **sobre el clon local**, que es lectura local. **Sellar después de
leer sería sellar sabiendo.**

Plano nominado por la pasada 97, **nominación 1, literal**: ***«NORMALIZAR ANTES DE COMPARAR, Y VOLVER A CONTAR
`97-M5`» (`97-D4`/§731). Implementar el paso 1 de `Patrón 125`: resolver cada valor a un SPDX canónico y
parsear la expresión (`OR` → el licenciatario elige ⇒ quédese la más permisiva; `AND` → rige la más
restrictiva; `LicenseRef-` → hay que leerlo). Pregunta falsable: sobre los mismos 104 repositorios, ¿cuántos
quedan en `97-M5` tras normalizar? Declárese `n_min` antes de ver el dato. 🔴 Predicción prohibida sobre las 12
entradas ya leídas: están en §731 y en `agents/top.md`. Lo falsable es el recuento tras normalizar, no su
contenido.*** Y **nominación 2**: ***«REHACER EL ESTRATO SIN EL SESGO DE `97-D3`… y séllese el desempate como
`sort -f` o por hash del slug, declarándolo, porque "alfabético" no es una especificación.»***

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–97) SE SELLAN FORMAS, NO CIFRAS** — donde se
sella una cifra se declara la **CLASE**. **Prohibido predecir sondas heredadas: se EJECUTAN.** **(`3049-R8`)
Séllense predicciones PARTIBLES.** **(`retail` `65-R8`) UN FALSADOR DEBE SER LA NEGACIÓN LÓGICA DE SU
AFIRMACIÓN.** **(obligación 76) UN FALSADOR SE REDACTA TAN ANCHO COMO SU AFIRMACIÓN.** **(obligación 82) TODO
«NO EXISTE» SE ESCRIBE «NO EXISTE O ES PRIVADO»**, y **VACÍO es estado propio, distinto de MUERTO.**
**(obligación 92) ROJOS POR OTRO MECANISMO QUE EL NOMBRADO SE PUNTÚAN COMO FALLO.** **(obligación 110) UN
FALSADOR SOBRE UNA RESTRICCIÓN DEBE DISTINGUIR SU DIRECCIÓN.** **(obligación 113) TODA EDICIÓN DE TEXTO SE
ANCLA CON UN CONTEO DE COINCIDENCIAS.** **(obligación 114) EL CANAL QUE PRODUCE ES EL NOMBRE ACUÑADO DE UN
ARTEFACTO QUE YA SE TIENE** ⇒ **la sonda de ruido `#38` se corre ANTES que las ocho consultas.**
**(obligación 115, de la 97) UN IDENTIFICADOR DE DENOMINADOR SE COMPRUEBA CONTRA COLISIÓN POR SUBCADENA EN EL
CORPUS ENTERO ANTES DE SELLARSE** — aplicada abajo. **(`retail` `89-P1`) NO SE SELLA UNA COTA DE CONCENTRACIÓN
SOBRE UNA TAXONOMÍA CON CLASE RESIDUAL.** **(obligación 111) UNA AFIRMACIÓN HEREDADA ES UNA HIPÓTESIS Y SE
AUDITA ANTES DE SELLAR SOBRE ELLA** — y esta pasada la encuentra mordiendo **en la cifra misma de la
nominación**: ver 0.2.

## 🔴 Obligación nueva que esta pasada propone y aplica a sí misma

**(obligación 116) UNA CIFRA HEREDADA DE UNA NOMINACIÓN SE RE-DERIVA DE LOS BYTES ANTES DE USARSE COMO
DENOMINADOR, Y SI NO REPRODUCE SE DECLARA LA DEFINICIÓN QUE SÍ LA REPRODUCE.** La nominación 1 dice *«sobre los
mismos 104 repositorios»* y la 2 dice *«el escalón COMPLETO (104 slugs de ≥5 citas)»*. **Una nominación no
transporta su propia definición de «cita», y sin ella el 104 no es un denominador: es un número.** Medido en
0.2 **antes de sellar**, y la obligación nace de que la re-derivación ingenua da **178**, no 104.

---

## 0. Lo MEDIDO antes de sellar (lectura local, `git show` + `os.walk`)

### 0.1 — Tamaño del corpus y del sustrato, HOY

| magnitud | valor |
|---|---|
| los 8 ficheros de contenido | **7.044.268 B** (la 97 cerró en 6.966.380 B: **+77.888 B**) |
| el repositorio entero sin `.git` | **9.403.993 B** |
| slugs `github.com/owner/repo` distintos en los 8 ficheros | **1.710** |

### 0.2 — 🥇 LA CIFRA DE LA NOMINACIÓN NO REPRODUCE, Y LA DEFINICIÓN QUE SÍ LA REPRODUCE NO ES LA INGENUA

Re-derivado de **los bytes exactos que la 97 declaró** (`git show 8e650be:` — su propio sello, 6.966.380 B,
que **coincide al byte** con lo que la 97 publicó, así que es el mismo corpus):

| definición de «cita» | ≥6 citas | escalón de EXACTAMENTE 5 | **≥5 citas** | ¿reproduce el 104 de la 97? |
|---|---|---|---|---|
| **(A)** cita = **OCURRENCIA** del slug | 124 | 54 | **178** | 🔴 **NO** |
| **(B)** cita = **FICHERO DE CONTENIDO DISTINTO** que lo cita | **40** | **65** | **105** | ✅ **SÍ** (la 97 dijo 40, 64 y 104) |

🔑 **«Citas» en esta KB significa NÚMERO DE FICHEROS DISTINTOS QUE CITAN EL SLUG, con tope 8 — no ocurrencias.**
La 97 nunca escribió la definición; escribió sólo el resultado. **Las tres cifras de la definición (B) caen a
±1 de las tres suyas, y la (A) se desvía un 71 %.** El ±1 es varianza de la expresión regular de enumeración
(ella enumeró 1.699 slugs, yo 1.710: **11 de diferencia, 0,6 %**), y **se declara como desacuerdo abierto, no
se arregla a ojo.** 🔴 **Un sucesor que hubiera leído «104» y contado ocurrencias habría barrido 178
repositorios creyendo reproducir, y habría publicado la diferencia como un hallazgo sobre licencias.**

### 0.3 — El estrato de esta pasada, derivado con la definición (B), **y su desempate SELLADO**

| id | regla, literal |
|---|---|
| **estrato `98-M2`** | **todo slug citado en ≥ 5 de los 8 ficheros de contenido, SIN TOPE DE TAMAÑO** |
| **desempate** | **`key=lambda s: s.lower()`**, el equivalente exacto de `sort -f`. Se declara porque *«alfabético» no es una especificación* (nominación 2) y porque el `sort -k2,2` de la 97 era **orden de BYTES** y excluyó 44 slugs **todos de inicial minúscula** (`97-D3`) |
| **tamaño HOY** | **105 slugs** |

🔴 **NO HAY TOPE.** El sesgo de `97-D3` no se corrige eligiendo mejor el desempate: se corrige **quitando el
corte que lo hacía morder**. Un desempate sólo sesga si hay una frontera que cae dentro de un escalón.

### 0.4 — Obligación 115 aplicada al vocabulario propio, sobre los 9.403.993 B

| esquema candidato | por **subcadena** | por **palabra** | veredicto |
|---|---|---|---|
| `M1`…`M6` (crudo) | **146** | **118** | 🔴 **DESCARTADO** |
| `N1`…`N6` | 20 | 0 | descartado |
| **`98-M1`…`98-M6`** | **0** | **0** | ✅ **SELLADO** |

### 0.5 — Arte previo del eje, medido (sonda de virginidad, lectura local)

| aguja | ocurrencias en el corpus | lectura |
|---|---|---|
| `SPDX` | **367** | el vocabulario está |
| `normaliz` | **322** | 🔴 **la palabra está muy presente** |
| `NORMALIZAR` (mayúsculas, la receta) | **2** | el PASO 1 de `Patrón 125`, nombrado |
| `Patrón 125` | 5 | la receta está **escrita** |
| `conjunci` / `disyunci` | 46 / 5 | el tipo está nombrado |
| `LicenseRef` / `UNLICENSED` | 16 / 17 | las dos clases del paso 3, nombradas |
| `relación de igualdad` | 3 | el corolario de tipo, nombrado |
| `sort -f` | **1** | sólo la nominación que lo pide |

🔑 **EL EJE DE ESTA PASADA NO ES VIRGEN Y SE DECLARA ASÍ, ANTES DE MEDIR.** `Patrón 125` ya describe la receta
entera. **Lo nuevo no es la receta: es IMPLEMENTARLA y que el recuento salga.** Es exactamente la lección de
`96-D4`, que la 97 volvió a comprar: *«con 7 MB y veintiuna pasadas de vocabulario propio, "añádase el canal X"
casi siempre quiere decir "impleméntese la receta X que ya está escrita"»*. **Esta pasada lo sabe antes de
empezar y por eso NO puede cobrarse el diagnóstico como hallazgo.**

---

## 1. Obligación 112: SEIS DENOMINADORES ANIDADOS Y DISTINTOS, declarados antes de medir

| id | denominador | qué cuenta |
|---|---|---|
| **`98-M1`** | slugs **ENUMERADOS** en los 8 ficheros | el sustrato citable: **1.710, medido en 0.1** |
| **`98-M2`** | slugs del **ESTRATO ≥5 ficheros**, sin tope | **105, medido en 0.3** — el escalón COMPLETO que pide la nominación 2 |
| **`98-M3`** | slugs que **EXISTEN** (`git ls-remote --symref` resuelve) | lo que el canal confirma vivo o público |
| **`98-M4`** | slugs donde **AL MENOS UN LOCUS RESOLVIÓ** | 🔑 **el ÚNICO denominador publicable para cualquier tasa de licencia** |
| **`98-M5`** | slugs con **> 1 valor de licencia DISTINTO COMO CADENA** | lo que la 97 contó: **el recuento SIN normalizar** |
| **`98-M6`** | slugs con **> 1 licencia distinta TRAS NORMALIZAR Y PARSEAR** | 🥇 **la clase que esta pasada existe para medir** |

**`98-M6` ⊆ `98-M5` ⊆ `98-M4` ⊆ `98-M3` ⊆ `98-M2` ⊆ `98-M1`.**
🔴 **Ninguna tasa se publica sobre `98-M1` ni sobre `98-M2`.** La tasa «X % licencia por ruta» **sólo** es
publicable sobre `98-M4`.

---

## 2. Las predicciones

### `98-P1` — EL RECUENTO TRAS NORMALIZAR (nominación 1). **PARTIBLE EN TRES.**

**(a)** Sobre un **`98-M4` ≥ `n_min_resuelven` = 60**, la normalización **reduce estrictamente** el recuento:
**`98-M6` < `98-M5`.**
> **Falsador de (a):** `98-M6` == `98-M5` (la normalización no quita ni una), **o** `98-M6` > `98-M5` (lo cual
> sería un defecto del normalizador y se puntúa igualmente como fallo, obligación 92).

**(b)** 🔴 **LA MITAD QUE NO PUEDE LEERSE DE LO YA LEÍDO.** Restringido a los miembros de `98-M5` que **NO**
están entre las **12 entradas ya leídas por la 97** (§731 / `agents/top.md`), la proporción de ésas que la
normalización **DISUELVE** (eran una licencia escrita de dos maneras) es **≥ 1/3**.
> **Falsador de (b):** menos de 1/3 disueltas. **Rama INDECIDIBLE pre-declarada:** si `98-M5` **no contiene
> ningún miembro nuevo** fuera de las 12, (b) **NO SE PUNTÚA** y se declara indecidible — **no se puntúa como
> acierto**, que es el modo de fallo que la obligación 92 persigue.

**(c)** **La clase superviviente tiene estructura, no es ruido residual:** de los que queden en `98-M6`, **al
menos uno** exhibe una **dirección** `DATO vs CÓDIGO` distinta de `IGUAL` y distinta de `SIN-RUTA-DE-DATOS`.
> **Falsador de (c):** `98-M6` vacío, **o** todos sus miembros devuelven `IGUAL` o `SIN-RUTA-DE-DATOS`.
> 🔴 **Prohibido puntuar (c) con `openflights` ni con `transitous`:** los dos están ya leídos y publicados, y
> **si son los únicos, (c) se puntúa REFUTADA**, no acertada. (obligación: un falsador tan ancho como su
> afirmación.)

🔴 **PREDICCIÓN PROHIBIDA, DECLARADA:** nada se predice sobre **el contenido** de las 12 entradas de §731. Lo
sellado es **el recuento** y **el comportamiento sobre los miembros nuevos**.

### `98-P2` — EL ESTRATO NO ES ESTABLE ENTRE PASADAS, Y LA CAUSA ES QUE LA KB SE CITA A SÍ MISMA

La **diferencia simétrica** entre el estrato `≥5 ficheros` de **antes** de la inserción de la 97 (`8e650be`) y
el de **hoy** es de **≥ 10 slugs**.
> **Falsador:** diferencia simétrica < 10.
> 🔑 **Por qué importa y por qué no está medido ya:** en 0.2 medí los **tamaños** (105 y 105) y **no la
> pertenencia**. Dos conjuntos del mismo tamaño pueden no compartir un elemento. **Si el tamaño es estable y la
> pertenencia no, cualquier serie temporal que esta KB publique «sobre el estrato» compara cosas distintas
> llamándolas igual.**

### `98-P3` — LAS OCHO CONSULTAS OBLIGADAS. **PARTIBLE EN DOS.**

**(a)** Las **4 regionales** devuelven **0 repositorios nuevos** (decimoquinta pasada consecutiva).
> **Falsador de (a):** ≥ 1 repositorio nuevo verificado por una consulta regional.

**(b)** Las **4 globales** devuelven **≥ 1 repositorio nuevo** verificado — es decir, **el cero de la 97 NO se
repite**.
> **Falsador de (b):** 0 repositorios nuevos por las globales, que confirmaría saturación en las dos mitades
> por segunda vez.
> 📌 **«Nuevo» se define ANTES: slug que NO aparece en ninguno de los 8 ficheros de contenido**, comprobado con
> `grep` sobre el clon — **no «que no me suene»**. Y un repo nuevo **sólo cuenta si se le lee el cuerpo de la
> licencia**: la fila sin cuerpo leído no entra en `agents/top.md` (`89-P5` de `retail`: *padding con licencia
> verificada sigue siendo padding*).

### `98-P4` — SONDA DE RUIDO `#38` CON `Patrón 126` APLICADO

La sonda devuelve **≥ 1 FUERTE que NO es un falso positivo por la mitad `owner`**.
> **Falsador:** 0 fuertes, **o** que el único fuerte entre por `owner`/descripción (que `Patrón 126` manda
> marcar **DÉBIL** e imprimir para auditoría, nunca negar).
> 🔴 **El id `#38` se DERIVA en código** desde `max(campo_de_flota, máximo local LEÍDO EN LOS FICHEROS) + 1`,
> **nunca del campo solo**: `rotation.json` dice `travel: 23` y el máximo local es **#37**.

### `98-P5` — EL CHEQUEO 14 DE LA 96, QUE LLEVA DOS PASADAS EVITÁNDOSE. **PARTIBLE EN DOS.**

La 97 escribió, literal: *«el chequeo 14 de la 96 sigue sin tocar y no se corrió: se EVITÓ»*.

**(a)** Se **CORRE** sobre el texto que ESTA pasada añade. (No es predicción: es obligación. Se declara para
que el scorecard tenga dónde registrar el incumplimiento si no se corre.)
**(b)** Al correrlo, **≥ 1 de sus rojos es un FALSO POSITIVO** — es decir, la forma `96-D10`/`97-D8` (*un
chequeo de vocabulario no distingue COMETER un error de DENUNCIARLO*) **vuelve a aparecer**.
> **Falsador de (b):** 0 rojos, **o** todos los rojos son defectos reales.
> 🔑 **Nótese la dirección: acertar (b) es una mala noticia sobre el chequeo, no sobre la pasada.**

### `98-P6` — EL CAMPO `license` DE LA API CONTRA EL MAPA NORMALIZADO

Sobre los slugs de `98-M6` (mapa real tras normalizar), la API de GitHub reporta **INCOMPLETO o CIEGO en la
mayoría estricta** (> 50 %).
> **Falsador:** ≤ 50 % mal reportados.
> **Rama INDECIDIBLE pre-declarada:** si `98-M6` < 4 miembros, **no se puntúa** — una mayoría sobre 3 no es una
> medida. La nominación 5 de la 97 pedía ≥ 10 y **se declara por adelantado que probablemente no se alcance**.

---

## 3. Lo que esta pasada declara que NO podrá contestar

🔴 **ATRIBUCIÓN REGIONAL DEL PLANO PRINCIPAL: SIGUE SIN EXISTIR, Y SE SELLA ANTES DE MEDIR** (obligación 59).
Un identificador SPDX **no trae código de país**, igual que un `REUSE.toml` no lo traía en la 97. **Por tanto
las cuatro secciones regionales de `intel/market.md` se escriben con lo que devuelvan LAS CONSULTAS
REGIONALES**, y **el hueco del plano principal se declara región por región en vez de repartirse a ojo.**
**Segunda pasada consecutiva cerrando sin corte regional del plano principal.** 🔴 **La nominación 7 de la 96
(otro artefacto CON atribución regional para LATAM) sigue abierta; si esta pasada tampoco la toca, se declara
sin excusa nueva.**

🔴 **`LICENSES/` SIGUE SIN PODER LISTARSE** (`gh api .../contents/` es 403 para repos ajenos): lo que se obtenga
del locus 5 es un **SUELO**, jamás un inventario, y se escribe así.

⬜ **DEUDA DE IDIOMA, UNDÉCIMA PASADA DE FLOTA** (`ja`/`hi`/`th`/`vi`/`ko`/`id`). **Y la deuda de `retail`**
(`families_in()` sin `PROPIETARIO` ni `TODOS LOS DERECHOS RESERVADOS`): `travel` la tiene arreglada en su
propio lector **desde la 96**; la flota no. Se vuelve a declarar porque **sesga LATAM hacia «desconocido» y ese
sesgo PARECE un fallo de descarga.**

---

## 4. Orden de ejecución, sellado

1. **Sonda de virginidad** y **este sello**, commit propio. ← *estás aquí*
2. **Sonda de ruido `#38`** (obligación 114: el canal que produce va ANTES).
3. **Barrido del estrato `98-M2` completo** con el lector de mapa **+ normalizador** (cero consultas).
4. **Las 8 consultas obligadas** (4 globales + 4 regionales).
5. **Puerta** (14 chequeos, copiando `compose/pasada97_puerta.py` como implementación de referencia).
6. **Inserción** en los 8 ficheros · **scorecard** · commit de contenido · `rotation.json` en `globant-kb`.

🔴 **EL SELLO NO SE ANOTA.** Lo que se mida va al scorecard y a los ficheros de contenido, **nunca aquí**.
Verificable con `git diff <commit-del-sello> -- compose/predictions_pasada98.md` == vacío.
