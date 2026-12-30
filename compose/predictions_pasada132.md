# Sobre sellado — pasada 132 (`travel`)

**Commiteado ANTES de la primera búsqueda.** No se anota después (se verifica con
`git diff <este commit> -- compose/predictions_pasada132.md` = vacío).

## Convenciones MEDIDAS EN CÓDIGO esta pasada (no heredadas de `retail` ni de `media`)

Medidas sobre el árbol clonado, no copiadas del traspaso de flota. Idioma **castellano**; unidad
**`pasada NN`** (la 131 cerró en `cab4058`). **CINCO ficheros APPEND AL EOF** (`agents/top.md`,
`repos/foundations.md`, `verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); **los
DOS `trending.md` PREPEND** en la primera cabecera `## 2026-`, **medidas hoy en 17 y 16** (son
distintas entre sí y por eso **no se publican como control**); **`intel/market.md` lleva bloque al
EOF**. 🔴 **Las anclas NO son control reproducible** (`128-D3`): se vuelven a medir inmediatamente
antes de escribir y sólo se publican en la higiene.

Ids: **`132-Pn`** (cotas), **`132-Dn`** (defectos), **`132-Mn`** (mediciones). 🔴 **En `travel` NO
existen `NN-Gn` ni `NN-Fn` ni `NN-Rn`** (ésos son de `media` y `retail`). `Patrón` es **secuencia
GLOBAL** (la 131 cerró en **264**, medido con `grep` ⇒ ésta abre en **265**); las recetas son
**`### 🧪 Receta P132-n`, por pasada**. **`travel` NO tiene `Makefile`: `make gate` / `make accuse`
serían un control FABRICADO** (comprobado: `ls Makefile` → no existe).

**Serie de ruido: `#72`**, desde `max(campo de flota 23, máximo local LEÍDO 71) + 1`. **El campo va
48 ids POR DEBAJO — decimoctava pasada consecutiva.** 🔴 **Y la trampa de esta serie ya está
documentada y se evita a propósito: `grep` de `#NN` en los ocho ficheros devuelve una banda
`#198`–`#241` que NO es esta serie, sino la numeración ABANDONADA que `94-D3` identificó.** Leer el
máximo crudo habría publicado `#242` y roto la serie viva. **UN id por PASADA.**

## `132-M1` — LA POBLACIÓN DE LA NOMINACIÓN 2 NO ES 81, ES 9; Y 2 DE ESAS 9 SON EL CONJUNTO DE VALIDACIÓN

La nominación 2 ordena aplicar `familia_v5()` al corpus y advierte, con razón, que *«el denominador
honesto son los 81 cuerpos cacheados de 63 repositorios, NO las 97 celdas de ausencia»*. **Contado
antes de sellar, con `compose/pasada132_censo.py`, cero red:**

| magnitud | medida |
|---|---|
| cuerpos cacheados en `pasada128_cuerpos/` | **81**, de **63** repositorios |
| de ésos, con `familia = None` bajo el lector de producción `v4` | **9** (de **8** repositorios) |
| de esas 9, las que YA conceden | **2** |
| de esas 9, las que NO conceden | **7** |
| textos canónicos en `pasada130_spdx/` | **24** |

🔴 **El denominador de la nominación sigue siendo demasiado grande: `familia_v5()` sólo puede mover
una celda que hoy diga `None`, y ésas son 9 de 81, no 81.** Pero el hallazgo que decide el sello es
otro: **2 de esas 9 son `spdx_license-list-data__main__text_BSD-3-Clause.txt` y
`…text_Unlicense.txt` — es decir, DOS DE LOS TRES TEXTOS CANÓNICOS SOBRE LOS QUE `131-P2` VALIDÓ
`familia_v5()`, cacheados también como cuerpos.** 🔑 **Medir el delta de `v5` con esas dos dentro de
la población es puntuar un instrumento contra su propio conjunto de validación, y habría dado «2 de
9» con apariencia de hallazgo.** ⇒ **la población FUERA DE MUESTRA son las 7 restantes**, y es
contra ésas que se sella `132-P2`:

- **cuatro `README.md`** — `GIScience/openrouteservice`, `Project-OSRM/osrm-backend`,
  `motis-project/motis`, `opentripplanner/OpenTripPlanner`
- **dos `LICENSE` de HL7** — `HL7/davinci-pas`, `HL7/fhir-ips`
- **un `COPYRIGHT`** — `odoo/odoo@20.0`

## `132-M2` — `ODbL-1.0` NO ESTÁ MAL CLASIFICADA: ESTÁ EN SILENCIO

Premisa de la nominación 1, medida antes de sellar:

| magnitud | medida |
|---|---|
| `familia()` sobre `ODbL-1.0.txt` | **`ODbL`, vía `TITULO`** ✅ |
| `concede()` | **`false`** |
| verbos de `VERBO_OTORGA` que disparan | **0 de 13** |
| punteros que disparan | **0** |
| negaciones que disparan | **0** |

🔑 **Los tres canales callan a la vez.** No es que un puntero le reste ni que una negación la tumbe:
**ningún patrón de los 13 toca el texto.** La familia se reconoce por el título y la concesión no se
ve en absoluto. **Eso hace la pregunta de la nominación 1 respondible y la respuesta publicable.**

## `132-M3` — LA NOMINACIÓN 3 SE CIERRA EN 1 DE 98, Y EL FILTRO DE FORMA NO DESCARTA NADA

`131-M2` encontró `GPL/LGPL` dentro de `POBLACION` y preguntó cuántos hermanos tenía.
**Medido sobre las 98 entradas de `pasada130_poblacion.json`:**

| prueba | resultado |
|---|---|
| entradas que casan `^[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$` | **98 de 98** |
| entradas que son par `FAMILIA/FAMILIA` por **VOCABULARIO SPDX** | **1** (`GPL/LGPL`) |

🔴 **La prueba de forma admite el 100 % de la población: como filtro no descarta ni una entrada.**
Y el vocabulario encuentra exactamente la que ya se conocía: **no hay hermanos** (`MIT/X11`,
`AGPL/Commercial`, `BSD/MIT` **no aparecen**). ⇒ **Nominación 3 CERRADA en 1 de 98, por vocabulario
y no por patrón, tal como pedía.** Se publica, no se puntúa.

## `132-M4` — ESTA KB YA TIENE DOS `## Opportunities by region`, Y LA REGLA DE FLOTA PIDE UNA

Medido con `grep -n` antes de escribir nada:

| magnitud | medida |
|---|---|
| cabeceras `## Opportunities by region` | **2** (líneas **560** y **28064**) |
| cabeceras `### <Región>` del vocabulario cerrado | **12**, en **3 grupos de 4** |
| `### Global` | **0** ✅ |
| variantes FUERA del vocabulario (`Latam`, `Europe`, `Brazil`…) | **0** ✅ |

🔑 **El vocabulario cerrado se respeta al 100 %; lo que se ha duplicado es la CABECERA CONTENEDORA.**
Y se ha duplicado **por construcción**: un fichero que se escribe al EOF cada pasada no puede
agrupar bajo una cabecera que quedó 27.500 líneas más arriba. 🔴 **Las dos reglas chocan: la de
flota pide UNA cabecera; la de `travel` pide APPEND AL EOF y CERO BORRADOS.** Consolidar exige
BORRAR, y esta KB lleva 131 pasadas sin borrar una línea de contenido. **Esta pasada NO consolida y
NO disimula: escribe su bloque al EOF como la 130 y la 131, deja constancia de que será la tercera
cabecera, y NOMINA la consolidación como lo que es — una decisión de romper la regla de cero
borrados, que no se toma sin dueño.**

---

# LAS COTAS

## `132-P1` — EL VERBO OPERATIVO DE `ODbL-1.0`, SIN FALSO POSITIVO SOBRE LAS OTRAS 23

Nominación 1. `132-M2` deja medido que los 13 patrones callan sobre un texto de ~25.000 caracteres
que SÍ concede.

**Bar: un patrón nuevo en `VERBO_OTORGA` hace que `ODbL-1.0.txt` devuelva `CONCEDE = true`, y
dispara sobre 0 de los otros 23 textos canónicos; y el `--autotest` del lector sigue imprimiendo
PASAN.**

🔴 **Dónde puede caer, dicho antes de medir: `ODbL-1.0` es una licencia de DATO descendiente del
mundo Creative Commons, y su concesión muy probablemente diga algo del tipo «grants you a
worldwide, royalty-free, non-exclusive licence».** Eso es **casi literalmente** el patrón que ya
existe para CC (`Licensor hereby grants You a worldwide, royalty-free`) y para EUPL. **Si el patrón
nuevo dispara también sobre `CC-BY-4.0`, `CC-BY-SA-4.0`, `EUPL-1.2` u `OSL-3.0`, el veredicto
honesto es «colisión NOMBRADA», no un patrón estrechado a mano hasta que pase.** Un patrón ajustado
hasta no colisionar es un patrón ajustado al conjunto de prueba.

## `132-P2` — `familia_v5()` FUERA DE MUESTRA, CON CONTROL POSITIVO AL LADO

Nominación 2, sellada contra la población de `132-M1` y **no** contra las 81.

**Bar: `familia_v5()` nombra familia para ≥ 1 de los 7 cuerpos FUERA DE MUESTRA.**
**Control positivo, obligatorio: los 2 cuerpos EN MUESTRA (`BSD-3-Clause`, `Unlicense`) sí reciben
nombre.** 🔴 **Si el control positivo no pasa, la medición entera es nula y no se publica cifra**
(`131-D2`: *una aserción negativa sólo es control si algo positivo pasa a su lado*).

🔴 **La predicción que hago y que espero que caiga: saldrá 0 de 7.** Cuatro de los siete son
`README.md` y los otros tres son avisos de HL7 y de Odoo; **ninguno es el texto verbatim de un BSD
ni de un Unlicense, que es lo único que `v5` recupera.** **Si sale 0, el enunciado publicable no es
«`v5` no sirve» — `131-P2` ya la midió en 3 de 3 — sino que ES LA SEGUNDA PASADA SEGUIDA en que un
arreglo correcto del lector no encuentra trabajo en este corpus, y entonces lo que hay que cambiar
es el PLAN, no el lector.**

## `132-P3` — EL RESIDUO SIN FAMILIA ES UN PROBLEMA DE PERTENENCIA AL CORPUS, NO DE CLASIFICACIÓN

La lección que `retail` compró en su pasada 89 (*21 de 38 miembros del residuo no eran concesiones*)
aplicada aquí: de las 9 celdas `familia = None`, cuatro son `README.md` y una es un `COPYRIGHT`.

**Bar: ≥ 4 de los 9 cuerpos NO CONTIENEN concesión alguna — determinado LEYENDO EL CUERPO, no
deduciéndolo del nombre del fichero.**

🔴 **Dónde puede caer, y es un filo real: un `README.md` de proyecto open source MUY a menudo trae
el texto íntegro de su licencia pegado dentro, y de hecho `132-M1` ya midió que 2 de los 9 SÍ
conceden.** Si al leerlos resulta que los cuatro README llevan concesión, **la cota cae y el
enunciado se invierte: el residuo sí es clasificable y el problema vuelve a ser del lector.**
🔑 **El nombre del fichero no decide esto. Se abre cada uno.**

## `132-P4` — EL CANAL GLOBAL SIGUE SIN AGOTARSE

**Bar: las búsquedas GLOBALES obligadas devuelven ≥ 2 repositorios de viaje NUEVOS para esta KB,
con la concesión LEÍDA DEL FICHERO** (no del badge, no del campo `license` de la API, que
`131` volvió a medir fallando en ambos sentidos).

🔴 **Condición de honestidad declarada antes de buscar (heredada de `retail` `89-P5` y aplicada en
`131-P4`): un repositorio que no es de viaje NO CUENTA, aunque traiga licencia verificada.** Si las
consultas devuelven *frameworks* de agentes genéricos, **se nombran en la prosa y NO se escriben
como fila de `agents/top.md`: rellenar con una licencia verificada sigue siendo rellenar.**

## `132-P5` — CHILE: RESUELTO CONTRA LA FUENTE LEGAL, O DECLARADO INALCANZABLE

Nominación 5. La 131 dejó la Ley 21.719 **INDETERMINADA** porque la prensa se contradice.

**Bar: el estado de vigencia de la Ley 21.719 queda resuelto a una fecha definida (vigente desde X,
o postergada a Y) citando `bcn.cl` / LeyChile — fuente legal, NO prensa.**

🔴 **El modo de fallo que anticipo no es jurídico sino de entorno: `bcn.cl` puede estar fuera de la
lista de permitidos de esta sesión, igual que los dominios oficiales de la UE llevan nueve pasadas
estándolo.** Si no se alcanza, **la cota se declara REFUTADA y el enunciado publicable es que el
bloqueo es del CANAL y no de la ley** — y entonces `travel` debe dejar de reintentarlo cada pasada.
**Lo que NO se hará es cerrar Chile citando un periódico.**

## `132-P6` — CONTROL: EL CANAL REGIONAL

**Bar: 0 repositorios NUEVOS por el canal REGIONAL.** Sería la decimoctava saturación consecutiva.
⬜ **Es un CONTROL y se EXCLUYE del marcador.** Se declara para que, si alguna vez devuelve algo, se
sepa que el canal cambió y no que esta KB dejó de mirar.

---

## Lo que esta pasada NO promete

- **NO** promete la nominación 4 (normalizar las 15 celdas con prefijo de 12 hex). 🔴 **Y la razón
  es un choque de reglas que se declara aquí, no se descubre al final: normalizar celdas YA
  PUBLICADAS es REESCRIBIR, y `travel` lleva 131 pasadas con CERO BORRADOS en los ocho ficheros de
  contenido.** Lo que esta pasada sí hace es **decidir la pregunta que la nominación 4 dejó
  abierta** — cómo llamar a 12 caracteres hex — y dejarlo escrito como convención.
- **NO** promete la nominación 3 de la 130 (contar `LICENSES/` clonando 97 repositorios): **el coste
  se dice antes de gastarlo y no se gasta** — 97 clones por un canal medido en 0 de 97.
- **NO** promete la nominación 7 de la 101 (ceguera de la API sobre los 236 de `99-M3`):
  **trigésima octava pasada sin medir. Declarado, no prometido.**
- **NO** promete tocar los dominios oficiales de la UE (bloqueo de la lista de permitidos de la
  sesión, **no «la UE»**).
- **NO** reescribe ninguna celda antes de medir el delta (`128-P1`).

## Controles obligatorios que corren ANTES de publicar cifra

1. El `--autotest` del lector (MIT íntegro **CONCEDE**, `NOTICE` de Apache **NO CONCEDE**) imprime
   **PASAN** o no se publica nada. **Ya corrido una vez hoy: PASAN.**
2. Todo patrón nuevo de `132-P1` se prueba contra los **23** textos restantes ANTES de aceptarse, y
   el autotest se repite DESPUÉS de tocar `VERBO_OTORGA`.
3. Toda URL se verifica con `curl -s -o /dev/null -w '%{http_code}'` — **`curl -sI` da 403 en esta
   sesión** (decimoctava pasada). 🔴 **Y no se usa `curl` a `github.com/<slug>` como prueba de
   existencia: `131-D2` midió que da `403` para TODOS los slugs, existan o no.** `000` es el proxy
   rechazando el CONNECT, **no un 404** (`129-D7`); `git ls-remote` devuelve `could not read
   Username` para inexistente **y** para privado, que **no es un 404** (`130-D5`).
4. La higiene se prueba con el **test de multiplicidad de líneas**, no con `--numstat` solo
   (`127-D8`, `128-D6`).
5. 🔴 **Ningún rótulo de salida se redacta antes de ver la salida** (`131-D1`, el defecto más barato
   y más grave de la pasada anterior).
