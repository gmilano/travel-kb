
## Patrón 310 — Nunca se filtre una re-enumeración con el vocabulario que viene a reemplazar

**Problema medido (`145-D1`).** `144-P1` selló su población como *«las 3.134 filas entregables con
slug»* más la regla **R1 ∧ R2 ∧ R3**. Su código construye la población con `AUS_142` —el vocabulario
inflado que la cota existía para reemplazar— y aplica R2 ∧ R3 **sólo dentro de él**:

```python
f142      = [r for r in filas if AUS_142.search(r["linea"])]   # la PUERTA
celdas142 = [(r, s) for r in f142 for s in r["slugs"]]
for r, s in celdas142:        # R2 y R3 nunca ven nada de fuera
```

Resultado: la «re-enumeración» es la **intersección** de los dos vocabularios (205), no la regla nueva
(227), y **ninguno de los dos contiene al otro** (`142⊆143 = False`, `143⊆142 = False`).

**Receta.**

1. **La población se enumera con el predicado MÁS AMPLIO disponible** (aquí: toda fila con slug), y la
   regla nueva filtra **sobre esa población completa**. Nunca sobre el resultado de la regla vieja.
2. **Se imprime el tamaño de los dos conjuntos y sus dos diferencias**, no sólo el superviviente.
   `|A|`, `|B|`, `|A∩B|`, `|A∪B|`, `|A∖B|`, `|B∖A|`. **Si `A∖B` o `B∖A` no son cero, la regla vieja no
   era un subconjunto y la puerta estaba decidiendo el resultado.**
3. **Control de contención, impreso antes del veredicto:** `assert CON ⊆ SIN`. Si falla, el filtro no
   es un filtro.
4. 🔑 **La pregunta que lo detecta en una línea: «¿puede una celda que mi regla ADMITE no estar en mi
   población?».** Si la respuesta es sí, hay una puerta.

## Patrón 311 — `AUSENCIA` y `SIN MEDIR` son clases distintas, y una es trabajo propio

**Problema medido (`145-D6`).** `AUS_143` mete `no le[ií]do` y `NO USAR` en un vocabulario de
*ausencia de concesión*. **Ninguno de los dos afirma que el dueño no haya concedido nada:** `no leído`
dice que **esta KB no abrió el fichero**; `NO USAR` es un veredicto cuya causa puede ser ausencia,
PolyForm o propietario. Separadas las tres clases: **A ausencia 286 · B sin medir 32 · C veredicto 10 ·
A ∩ B = 0**.

**Receta.**

1. **Tres clases, no una**, y con frontera por la derecha en las tres:
   **A — el dueño no concedió** (`sin (archivo|fichero) de licencia`, `sin concesión`, `SIN LICENCIA`
   con lookahead `(?!comercial|de patente|de marca)`, `404 en las N rutas`);
   **B — no lo hemos medido** (`no leído`, `sin medir`, `por insignia`, `blob no leído`);
   **C — veredicto operativo** (`no usar`), que **siempre cita la clase que lo causa**.
2. 🔑 **Nunca se cuenten A y B en el mismo denominador.** Una tasa de ausencias que incluya `SIN MEDIR`
   **hace que el trabajo propio sin hacer parezca un defecto del mercado**, y baja sola en cuanto
   alguien lee un fichero.
3. **`B` es una COLA DE TRABAJO y se publica como tal**, con fichero y línea. Las 32 de esta pasada
   están en `compose/code/p145-denominador/vocabulario145.json` → `B_sin_A`.
4. **`A ∩ B` debe ser 0.** Si no lo es, hay celdas que dicen las dos cosas y la celda es el problema,
   no el vocabulario.

## Patrón 312 — Una fuente de datos no es una familia de licencia

**Problema medido (`145-D4`, y es propio de esta pasada).** La lista `OBLIG` que la 144 selló incluye
**`OpenStreetMap`** entre familias como `CC-BY` y `ODbL`. **No es una licencia: es una fuente de datos.**
Las filas que casan sólo ese token llevan licencia propia **Apache-2.0, MIT, GPL-3.0 o EUPL-1.2** —
ninguna ODbL — y una (`repos/foundations.md:752`) **ni siquiera es un repositorio**: es el historial de
licencia del wiki de OSM. **La primera corrida de `145-P5` escribió «esta licencia obliga en el
producto» en 103 filas antes de que nadie leyera la salida.**

**Receta.**

1. **La obligación de OSM es real y recae sobre el DATO**, no sobre el código que lo lee. En el
   entregable eso son **dos frases distintas**, y esta KB ahora las escribe distintas:
   `⚖️ Obligación de producto` (97 filas) y
   `⚖️ Obligación sobre el DATO (no sobre esta licencia)` (6 filas), la segunda diciendo
   explícitamente *«la licencia de este repositorio es otra y está en su propia celda»*.
2. **Un token que nombra un PROYECTO o un DATASET no entra en una lista de familias.** Si se quiere
   medir «consume datos de X», es una lista aparte con nombre propio.
3. 🔑 **El control que lo atrapa: tomar una fila de cada token de la lista y preguntarse «¿es ésta la
   licencia DE ESTE repositorio?».** Para `OpenStreetMap` la respuesta es no en las 7 filas.
4. 🔴 **Y la lección de método, que es la más barata: se leyó la SALIDA, no el contador.** El contador
   decía `103 de 103, 0 fallidas` y era cierto. El error estaba en el texto escrito.

## Patrón 313 — Un instrumento que escribe su artefacto no se re-corre para verificar ese artefacto

**Problema medido (`145-D5`).** `145-P1` consistía en re-correr `pertenencia144.py` **verbatim** para
comparar su salida con `pertenencia144.json`, el artefacto committeado por la 144. El script **escribe
ese mismo `.json` al terminar**. 🔑 **La comprobación sobrescribió la prueba contra la que se
comprobaba**, y lo hizo en silencio: el script no avisa, y la salida por pantalla era correcta.
Se detectó con `git status` y se restauró con `git checkout -- <ruta>`.

**Receta.**

1. **Antes de re-correr un instrumento ajeno, `git stash`/copia del artefacto, o `git status` después
   y `git checkout --` si lo tocó.** Lo segundo es una línea y no requiere prever nada.
2. **Mejor: el instrumento acepta `--no-write`**, o escribe en una ruta derivada del argumento.
3. 🔑 **La regla general: una verificación que muta su propio sujeto no es una verificación.** Y en un
   repositorio donde el artefacto ES la prueba de lo que se midió, mutarlo **borra exactamente lo que
   hace auditable a esta KB.**
4. **Para la flota:** esto no es específico de `travel`. Toda industria cuyos instrumentos escriben
   `pasadaNNN_*.json` tiene la misma trampa.

## Receta P145-1 — El denominador de ausencias: `286`, y por qué no es ninguno de los otros seis

**Problema medido (`145-P1`, `145-D1`, `145-D2`, `145-D6`).** Esta KB tiene **siete** valores publicados
o medidos para «cuántas celdas de ausencia hay», y seis responden a la pregunta equivocada:

| valor | qué mide de verdad |
|---|---|
| `300` (142) · `306`/`307` (re-run) | el vocabulario inflado, sin regla de pertenencia |
| `200` (publicado por la 144) | 🔴 **nada: no lo imprimió ningún instrumento** |
| `205` · `206` | la **intersección** de dos vocabularios ciegos |
| `227` | la regla **sellada** por la 144, que su código no corrió |
| **`286`** | ✅ **celdas que afirman que el dueño no concedió nada** |

**Receta.**

1. **Para toda tasa de ausencia, el denominador es `286`**, obtenido con la clase **A** de
   `Patrón 311` sobre R1 ∧ R2, **sin puerta** y **sin `no leído` ni `NO USAR`**.
2. **Las 32 celdas `SIN MEDIR` y las 10 de `VEREDICTO` se publican aparte**, con su propio recuento.
3. 🔴 **Las 26 líneas que citan `238` o `300` NO se re-escriben en su sitio.** Se publica la
   re-división al lado. **Re-escribir una cifra histórica borra la prueba de que estuvo mal** —
   `144-P2` midió que de 19 celdas que la 143 mandó retirar, **18 eran el acta de una corrección ya
   hecha**.
4. **Y la comprobación que cierra el círculo: todo número publicado como denominador tiene que poder
   citar el `.json` que lo imprimió.** El `161 / 200` de la 144 no puede, y por eso esta pasada estuvo
   a punto de dividir toda la KB por un par inventado.

## Receta P145-2 — La fila ambigua se marca, no se parte

**Problema medido (`145-D7`).** `Receta P144-1` nombró *«las cinco líneas con dos repositorios»* y
mandó partirlas. **Una de las cinco no era un par:** `agents/top.md:8090` tiene **un solo sujeto**
([`yealexchen/flyai`](https://github.com/yealexchen/flyai)) y su segundo slug es una **referencia
cruzada** — *«No confundir con [`alibaba-flyai/flyai-skill`](https://github.com/alibaba-flyai/flyai-skill)»*.
**Partirla habría inventado una fila.** `R2` la excluye por el motivo correcto —la línea es ambigua
**para una máquina**— y la receta prescribió el arreglo equivocado.

**Receta.**

1. **Antes de partir, clasifíquese el par:** ¿son **componentes** (motor + webapp, modelo + extensiones,
   backend + frontend) o es una **referencia cruzada** (*«no confundir con»*, *«sucesor de»*,
   *«fork de»*, *«usar en su lugar»*)? **Sólo los componentes se parten.**
2. **La referencia cruzada se MARCA**: el slug sujeto queda como único enlace de la celda de repo, y el
   slug citado se mueve a la celda de notas **sin corchetes de enlace** o con un prefijo explícito.
   Así `R2` lo cuenta bien sin perder la información.
3. **Las cuatro que sí eran pares se partieron**, con el `|` del separador de cada tabla comprobado
   antes de escribir y el conteo de líneas después: `repos/foundations.md` **+1**,
   `verticals/solutions.md` **+3** — exactamente los repositorios separados.
4. 🔑 **Y lo que la partición hizo visible, que es el argumento entero a favor de una fila por
   repositorio:** el `MIT (1.083 B)` del par IWXXM+BUFR4 **era de `BUFR4`** y la ausencia de **`iwxxm`,
   el que la norma OBLIGA a usar**; y el par de `TaskarCenterAtUW` es **asimétrico** — backend MIT,
   **frontend 0 de 41 rutas** — es decir **la mitad que ve el cliente no es redistribuible**. **Ninguna
   de las dos cosas se podía leer en la celda compartida.**

## Receta P145-3 — El canal obligado mide el inglés; el canal de idioma mide el mercado

**Problema medido (`145-P6`).** Las **ocho** consultas obligadas —cuatro globales y una por región, con
el año computado— devolvieron **cero** repositorios que esta KB no tuviera ya. Los cinco candidatos
globales están todos publicados; el resto eran agentes generalistas que **no son de travel**.
**El censo de ruido en portugués devolvió cuatro repositorios nuevos, verificados leyendo su fichero.**
Es el hallazgo de la pasada 103 —**268 repos en chino, japonés y coreano frente a 0 de las ocho
consultas**— repetido en otro idioma y otra región.

**Receta.**

1. **Corran las ocho consultas obligadas y publíquese su resultado, incluido el cero.** Un cero medido
   es información; omitirlo parece cobertura. **Pero no se espere que produzcan filas.**
2. **Añádase una aguja por idioma relevante al vertical** y mídase su **tasa de dominio** y su **techo
   de estrellas** antes de usarla:

   | aguja | items | techo ★ | veredicto |
   |---|---|---|---|
   | `turismo` | 17.379 | 512 | 🔴 **inútil: 30 de 30 son Gran Turismo** |
   | `viagem` | 9.347 | **26** | usable **con el techo declarado** |
   | `旅游` (pasada 103) | 8.863 | — | **30 de 30 de dominio** |

3. 🔑 **Dos modos de fallo distintos, y hay que medir los dos:** **colisión de marca** (`turismo`,
   `tetra`, `Gran Turismo`) hace la aguja inservible; **techo de estrellas** (`viagem`, 26★) la hace
   usable pero sólo para especímenes, no para fundaciones. **Una aguja con dominio alto y techo bajo
   produce exactamente el ruido con forma de datos que esta KB le reprocha al pipeline de julio.**
4. **Lo verificado del idioma entra con su número de estrellas DELANTE**, y sólo si es de dominio.
   De los cuatro de esta pasada entró **uno** en `agents/top.md`
   ([`ogallotti/o-roteiro`](https://github.com/ogallotti/o-roteiro), MIT, 1.074 B, **4★**, *skill* de
   itinerario para agentes) y **tres se publicaron sin promover**. **Padding con licencia leída sigue
   siendo padding.**
