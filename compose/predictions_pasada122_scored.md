# Marcador — pasada 122 (`travel`)

**5 ACIERTO / 2 REFUTADA.** 🔑 **Y el 5-a-2 es, otra vez, el número menos interesante de la pasada:
dos de los cinco aciertos (`122-P5a` y `122-P6`) miden saturaciones o confirman un patrón ya escrito,
y el hallazgo que ordena todo lo demás no salió de ninguna cota — salió de `122-D5`, un defecto MÍO
que me paró a una línea de publicar cuatro errores inexistentes.**

| Cota | Sellada | Medida | Veredicto |
|---|---|---|---|
| `122-P1` sombreado real y mayoritario | ≥ 12 de 20 contradicen su línea de título | **8 de 18** | 🔴 **REFUTADA** |
| `122-P2` el arreglo corrige sin romper | ≥ 16 de 20 correctos **y** 0 regresiones | **16 de 18**, **0 regresiones reales** | ✅ **ACIERTO** |
| `122-P3` denominador inflado | real ≤ 20 de 41 | **exactamente 20** (16 nombres distintos) | ✅ **ACIERTO** |
| `122-P4` fallan en dirección permisiva | ≥ 2 equivocadas, ≥ 1 permisiva | **0 de 5** | 🔴 **REFUTADA** |
| `122-P5a` canal regional | 0 repos nuevos verificados | **0 de 4 consultas** | ✅ **ACIERTO** (8.ª saturación) |
| `122-P5b` canal global | ≥ 1 repo nuevo verificado | **5** | ✅ **ACIERTO** |
| `122-P6` `Patrón 228` al estrato | ≥ 2 NUEVOS sin `main` ni `master` | **4 filas / 3 repos distintos de 71** | ✅ **ACIERTO** |

## Por qué las dos refutaciones valen más que los cinco aciertos

**`122-P1` REFUTADA en 8 de 18, y el sobre había escrito la razón exacta de su propio fallo.** El
sello decía: *«`EUPL` es el grupo más grande (6 de 20) y `familia()` trunca a 8.000 caracteres, así
que si el apéndice de la EUPL cae MÁS ALLÁ del byte 8.000, los seis se clasifican BIEN y la cota se
queda en ~6 de 20. Esa es la razón exacta por la que la cota se sella en 12 y no en 6.»*
**Los seis EUPL se clasificaron BIEN.** 🔑 **Una cota que predice su propio modo de fallo y luego
falla por él es la forma más barata de aprender que hay: el sombreado es REAL (EPL→GPL-2.0 medido en
`hcengineering/platform`) pero NO es mayoritario, y las cuatro familias SIN ENTRADA —que devuelven
`None`, no un pariente— son el problema más grande que la clase de sombreado.**

**`122-P4` REFUTADA en 0 de 5, y refuta la premisa de la nominación que la originó.** Dolibarr
(GPL-3.0), Krayin (MIT), ERPNext (GPL-3.0), ONE-Record (MIT) y MapLibre GL JS (BSD-3-Clause) **están
todas BIEN**. 🔑 **La nominación 1 de la 121 esperaba un iceberg porque leyó `Huly (Apache-2.0)` como
una afirmación de esta KB, y esa línea es su TABLA DE CORRECCIÓN: `Apache-2.0` es el valor que la KB
ya había tachado. La cota no encontró errores porque las afirmaciones sin URL sobre proyectos reales
no los tienen.**
🔴 **Y MapLibre se contó como correcta sólo después de leer el fichero: mi lector devolvió `MIT`
porque su `LICENSE.txt` AGREGA concesiones de terceros. La KB acertaba y mi instrumento no — tercera
vez en esta pasada.**

## Qué aciertos están huecos, dicho sin adorno

- **`122-P5a`** es una saturación: una cota que lleva ocho pasadas acertando **no puede fallar** y no
  informa. Se mantiene sólo porque su mitad gemela (`122-P5b`) sí puede, y esta vez divergieron.
- **`122-P6`** confirma `Patrón 228`, que la 121 ya había escrito. **Lo que NO estaba escrito, y es
  lo que vale, es CUÁL repositorio: `QloApps`, la fila insignia de 14.500★.**
- **`122-P3`** acertó **en el límite exacto de la cota** (20 ≤ 20). Un acierto por el canto es un
  acierto, pero el número que importa no es el 20: es que **2 de esos 20 son líneas de corrección**,
  que la cota no preguntaba.
- **`122-P2`** es el único acierto que produjo una herramienta — y aun así **necesitó que un humano
  leyera el flag de regresión** (`122-D3`), porque el detector marcaba `LGPL`→`LGPL-3.0` como
  regresión siendo un refinamiento.

## Los siete defectos, los siete míos

| id | Qué pasó | Por qué vale |
|---|---|---|
| **`122-D1`** | El control **POSITIVO** afirmaba `main` sobre `graphhopper`, que usa `master` ⇒ devolvió `false` | 🔑 **En la pasada cuyo tema ES que la rama no es binaria.** El instrumento estaba bien; **el control codificaba mi suposición.** `89-D2` dijo que un negativo solo no es control: **falta la otra mitad** |
| **`122-D2`** | La regla de línea de título, derrotada por un **salto de línea** en `clj-transmodel` | Es el fichero **EPL** que motivó la regla |
| **`122-D3`** | Detector de regresiones: marcó un **refinamiento** como regresión | **Habría bloqueado el arreglo correcto** |
| **`122-D4`** | 26 grafías **sensibles a la caja** y sin `.LESSER` | `LICENSE.TXT` = 200 en un motor de 8.300★ archivado como «sin fichero» |
| **`122-D5`** | 🥇 El estrato atado **sin ROL**: 11,3 % contaminado | **Me paró a una línea de publicar cuatro errores que no existen** |
| **`122-D6`** | Tomar el fichero **más grande** invierte la convención GNU | `LICENSE.LESSER` es el que concede |
| **`122-D7`** | La regla de título es ciega a **BSD/ISC/MIT sin cabecera** | Por eso el respaldo de cuerpo **no se elimina** |

🔑 **`122-D4` y `122-D6` tienen la misma firma y es la peor de todas: las dos lecciones ya estaban
escritas en `agents/top.md:7913` y en `repos/foundations.md:8033`, y el MÓDULO nunca las recibió.
`Patrón 224` dice que explicar una corrección no la aplica — y esta pasada lo pagó dos veces en el
mismo fichero.**

## La obligación que esta pasada NO cumplió, y por qué

El sobre se obligó a **ejecutar** la nominación 3 (reescribir «ausente en 62 rutas» con la N
correcta) y **no se ejecutó**. **Censo medido: 62 líneas mencionan «62 rutas» o «52 rutas»; 23
AFIRMAN ausencia.** 🔴 **`122-D4` invalidó la N de reemplazo en esta misma pasada: 26 grafías son
ciegas a la caja y al `.LESSER`, así que reescribir 62→26 habría publicado un número nuevo y también
falso.** ⇒ **se arregló el instrumento en lugar de reescribir 23 prosas hacia una cifra recién
desmentida. Es una decisión declarada, no un olvido, y la nominación vuelve con la N del v2.**

## Higiene

- **Ritmo de tres commits respetado:** `sello:` (`ce0ebd7`, **antes de la primera búsqueda**) →
  `ingest:` (`55f96b7`) → `marcador:` (este). **El sello NO se anotó** tras abrirse.
- **Los ocho ficheros: +637 líneas y CERO borrados.** Frontmatter al día en los 8, `region` dentro
  del vocabulario cerrado, las cuatro cabeceras regionales siguen siendo **una** cada una.
- **`122-M1`: puntero regional con desfase CERO — racha honesta 22.** Control `116-D9` por novena
  vez: subcadena `### EMEA` **25**, cabecera anclada **1**.
- **Las 14 URLs nuevas verificadas por `git ls-remote` antes de publicarse.** Cero filas de ejemplo,
  cero cabeceras como dato.
- **Serie de ruido `#62`**, desde `max(23, 61) + 1`. Una pasada, un id.
