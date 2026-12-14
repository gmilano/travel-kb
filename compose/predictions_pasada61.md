---
industry: travel
region: EMEA
updated: 2026-12-14
---

# 🔒 Sobre sellado — pasada 61

**Sellado antes de la primera `WebSearch` y antes de la primera llamada a `search/repositories`.**
Copia fuera del repositorio en el directorio de trabajo temporal; se re-verifica con `cmp` después
de escribir. Ninguna predicción se edita después de sellar: los fallos se publican como fallos.

## 0. La nominación que hereda esta pasada

La pasada 60 nominó la LEY, no el ejemplo: *un solo plano, un solo deber, un solo regulador, y DOS
DISEÑOS DE CONTROL sobre la misma población — (i) una puerta que acepta cualquier valor no vacío y
(ii) una puerta que VALIDA el valor contra un registro o un formato— midiendo en cada una la CALIDAD
del valor entregado, no su presencia.* `R60-1` predice que la calidad sigue al DISEÑO DE LA PUERTA y
no al tamaño de la sanción.

## 1. El plano elegido, y por qué separa lo que `R60-1` dejaba confundido

**Plano:** el **registro documental y la comunicación de datos de viajeros en España** —
**Real Decreto 933/2021**, aplicable desde el **2024-12-02**, ejecutado contra el servicio web
**SES.HOSPEDAJES** de la **Secretaría de Estado de Seguridad (Ministerio del Interior)**.

**Por qué este plano y no otro:** el confusor que `R60-1` deja abierto es *diseño de la puerta*
contra *tamaño del castigo*. Aquí **el castigo está fijado POR CONSTRUCCIÓN**: las dos puertas viven
en **el mismo real decreto, el mismo servicio, el mismo envío y el mismo régimen sancionador**
(LO 4/2015, infracción grave). Mismo obligado, mismo registro, misma transacción, mismo idioma,
mismo mercado. **Si la calidad difiere entre las dos puertas, no puede ser la sanción: la sanción es
literalmente la misma línea de la misma norma.** Eso es lo que la rama (b) de la nominación exigía
comprobar — aquí no hay que comprobarlo, está garantizado por el diseño.

**Puerta V (VALIDA el valor):** `tipoDocumento` + `numeroDocumento` + país/nacionalidad. El DNI y el
NIE españoles llevan **letra de control mod-23**; los tipos de documento, el país y el sexo son
**listas cerradas de códigos**. Un valor no vacío pero mal formado **es rechazable**.

**Puerta P (sólo comprueba PRESENCIA):** los campos de identidad y contacto en texto libre —
`nombre`, `apellido1`, `direccion`, `telefono`, `correo`. No existe registro contra el que
contrastarlos: cualquier cadena no vacía los satisface.

## 2. «Calidad del valor», definida ANTES de mirar (rama (c) de la nominación)

Unidad de medida: **el PAR (artefacto × clase de campo)** — obligación 1 de la pasada 60. Para cada
repositorio y para cada una de las dos clases de campo se anota **el control MÁS FUERTE que aplica el
código propio del implementador**, leído por bytes:

- **Nivel 2 — VALIDEZ** (puede rechazar un valor NO VACÍO pero equivocado). Ejemplos positivos
  escritos antes de mirar: la tabla de letras `TRWAGMYFPDXBNJZSQVHLCKE` o el módulo 23; una expresión
  regular **anclada** al formato oficial (`^[0-9]{8}[A-Z]$`, `^[XYZ][0-9]{7}[A-Z]$`); una lista
  cerrada de códigos embebida **con prueba de pertenencia**; cualquier dígito o letra de control
  calculada.
- **Nivel 1 — PRESENCIA** (sólo rechaza el vacío). Ejemplos negativos escritos antes de mirar:
  `required`, `if not x`, `NOT NULL`, `@NotNull`, `maxLength`, `minLength`, `.strip()`, coerción de
  tipo, `Optional[str]`, un `xs:string` con longitud máxima heredado del XSD.
- **Nivel 0 — NADA**: el valor se traslada tal cual al envío.

**Regla anti-acomodo:** un control que vive en el **XSD del regulador** y no en el código del
implementador **no cuenta como nivel 2 del implementador**; se anota aparte. Una expresión regular
**sin anclas** cuenta como nivel 1, no como nivel 2.

## 3. Umbrales por POTENCIA, escritos antes de contar (rama (a))

- **Potencia:** el plano debe rendir **n ≥ 8 repositorios** cuyo código construya realmente el envío
  del deber, leídos por bytes. **Si n < 8 se dispara la rama (a): se publica el LISTADO CRUDO, sin
  tasa, y `R60-1` se declara NO MEDIDO sobre este plano.** No se rellena con el estrato basal.
- **Efecto mínimo para afirmar algo:** **≥ 30 pp** de diferencia en la proporción que alcanza nivel 2
  entre Puerta V y Puerta P.
- **Rama (d), pre-declarada:** si al leer la documentación del propio regulador resulta que la Puerta
  V **no valida** (es decir, que el servicio acepta cualquier cadena también ahí), el diseño se
  declara **IRREALIZABLE** y **no se sustituye por dos reguladores distintos**. Se publicará como
  irrealizable, no como hallazgo.

## 4. Las predicciones

| # | Predicción | Criterio de acierto escrito antes de medir |
|---|---|---|
| `61-P1` | El plano rinde **n ≥ 8** repositorios que construyen el envío | n contado sobre árboles leídos por bytes |
| `61-P2` | **`R60-1` se sostiene**: nivel 2 en Puerta V supera a Puerta P en **≥30 pp** | diferencia de proporciones sobre los mismos repos |
| `61-P3` | **Puerta P alcanza nivel 2 en ≤10 %** de los repos | la cadena más barata que satisface |
| `61-P4` | **≥3 repos disocian DENTRO de sí mismos**: nivel 2 en V y nivel 0 ó 1 en P | conteo de pares dentro del mismo árbol |
| `61-P5` | El nombre del deber devuelve casi nada: `SES.HOSPEDAJES` + `parte de viajeros` **< 15** repos, y `hospedajes` sale **contaminado** por el sustantivo común | `search/repositories` |
| `61-P6` | **≥1 repo embebe la tabla `TRWAGMYFPDXBNJZSQVHLCKE`** literal | `search/code` o lectura del árbol |
| `61-P7` | **Cero regional pre-dicho**: APAC y LATAM devuelven **0** repos que contesten a ESTE deber | con listado crudo y control dentro del mismo regulador |
| `61-P8` | El brazo de **arrendamiento de vehículos** del MISMO real decreto rinde **menos** repos que el de hospedaje | mismo regulador, misma norma, otra población |
| `61-P9` | **≥6 longitudes MIT distintas** entre los ficheros leídos, y **ningún par MIT byte-idéntico entre propietarios distintos** | ley de plantilla de `retail` 54: MIT lleva el titular dentro |

## 5. Obligaciones de método que esta pasada se compromete a cumplir

1. Unidad del censo = **PAR (artefacto × obligación)**; si se publica por artefacto, se dice en la
   misma tabla.
2. Si varias predicciones fallan, **buscar el supuesto compartido antes de escribir las correcciones**.
3. **Todo recuento de ausencia con su listado crudo al lado.**
4. **Todo defecto de sonda se publica con su efecto medido sobre el recuento.**
5. **No citar un `total_count` de `search/code` sin comprobar si es estimación.**
6. **No clasificar por descripción ni sólo por árbol**; las filas adjudicadas a mano se declaran.
7. **Publicar el par (longitud, hash) de cada licencia** y compararlo contra pasadas anteriores.
8. **Umbral por potencia escrito antes de contar** — hecho en §3.
9. **Nombrar el estatuto al que contesta cada brazo antes de citar una razón.**
10. **Fronteras de palabra en todo token corto; publicar total Y cabeza.**
11. **Leer el blob siempre** y comprobar si `LICENSE` es un enlace simbólico.
12. **Re-derivar el puntero regional con `assert`** y verificar el nivel de cabecera `####`.
13. **`timeout` en todo clon y toda llamada de red.**
14. **Cero código de terceros ejecutado** (30.ª pasada consecutiva) y **cero acciones hacia fuera**.
15. **La compuerta de marcadores de posición se ejecuta COMO CÓDIGO, con sus controles positivos y
    negativos afirmados ANTES de barrer el corpus** (lección de `retail` 54, §15).
