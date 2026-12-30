# Sobre sellado — pasada 133 (`travel`)

**Sellado ANTES de la primera búsqueda y de la primera lectura de un cuerpo.** Este fichero
**no se anota nunca**: el marcador va en `compose/predictions_pasada133_scored.md`, en su propio
commit, y la comprobación es `git diff <este commit> -- compose/predictions_pasada133.md` = vacío.

Ids de esta pasada: **`133-Pn`** (cotas) · **`133-Dn`** (defectos) · **`133-Mn`** (higiene/medidas).

## Poblaciones enumeradas ANTES de sellar (denominadores, no resultados)

Enumerar el denominador no es medir el resultado. Lo que sigue se contó con
`scratchpad/enum.py` sobre los ocho ficheros de contenido, **sin abrir un solo cuerpo**:

- **289 filas de tabla publicadas** llevan un marcador de no-concesión
  (`NOASSERTION` · `SIN CONCESIÓN` · `SIN_CONCESION_LOCALIZABLE` · `sin concesión localizable`)
  **y además un slug de GitHub**. Esas 289 filas citan **151 slugs distintos**.
- El residuo `familia: None` de la 132 son **9 cuerpos**: **2 en muestra** (el propio conjunto de
  validación de SPDX, `Patrón 267`) y **7 fuera de muestra** — **4 README**
  (`GIScience/openrouteservice`, `Project-OSRM/osrm-backend`, `motis-project/motis`,
  `opentripplanner/OpenTripPlanner`), **2 punteros de HL7** (`HL7/davinci-pas`, `HL7/fhir-ips`)
  y **1 `COPYRIGHT` de procedencia** (`odoo/odoo`).

## Las cotas

| Cota | Bar sellado | Red |
|---|---|---|
| **`133-P1`** | de los **151** slugs publicados con marcador de no-concesión, al releer el fichero con `v5` (15 grafías × 2 ramas), **≥ 5 dan `CONCEDE`** | SÍ |
| **`133-P2`** | de los recuperados por `133-P1`, **≥ 1 es atribuible al arreglo `re.S`** — es decir, `v4` dice `SIN_CONCESION` o dispara negación y `v5` dice `CONCEDE` sobre **el mismo cuerpo** | no (sobre lo ya traído) |
| **`133-P3`** | tras una **regla de pertenencia explícita** del corpus de cuerpos, el residuo `familia: None` queda **por debajo de 3** | CERO |
| **`133-P4`** | los **4 repos de README** del residuo, re-pedidos sobre la rejilla 15 × 2, **nombran familia desde un fichero de concesión de verdad en ≥ 3 de 4** | SÍ |
| **`133-P5`** | **≥ 2 repos de viaje NUEVOS** entran con la concesión **LEÍDA del fichero**, no del campo `license` | SÍ |
| **`133-P6`** | `WebSearch` con `allowed_domains` devuelve contenido primario de **al menos 1** de `travel-europe.europa.eu` / `home-affairs.ec.europa.eu` — los dos que esta KB declara inalcanzables y NO re-probó en la 132 | SÍ |
| **`133-P7`** | **CONTROL, excluido del marcador:** el canal REGIONAL no aporta repos nuevos (decimonovena saturación). 🔴 **Obligatorio por `132-D2`: no se declara saturación sin un control POSITIVO al lado** — una consulta hermana que SÍ devuelva filas, en la misma corrida y con la misma sintaxis | SÍ |

## Qué predigo, y por dónde espero fallar

**`133-P1` — predigo que SE CUMPLE, y con holgura, pero por la razón menos interesante.** 151 slugs
es una población grande y vieja; muchos de esos `NOASSERTION` vienen del campo de la API o de
barridos de pocas grafías (`89-D9` de retail). Espero que la mayoría de los recuperados lo sean
porque **nunca se leyó el fichero**, no por el salto de línea. 🔴 **El modo de fallo que más temo no
es que la cota caiga sino que la cota se cumpla y yo atribuya el mérito al arreglo de la 132.**
Por eso `133-P2` existe y se puntúa aparte: **sin esa separación, `133-P1` es una cota que no puede
distinguir dos causas.**

**`133-P2` — predigo que CAE: saldrá 0.** `132-D1` encontró **1 veredicto corregido sobre 126
ficheros**, y el disparador es que el publicador haya partido *«forms, with or without /
modification, are permitted»* en dos líneas dentro de una ventana de 200 caracteres. Eso depende
del **ancho de línea con que un humano guardó el fichero**, no de la familia. Con 151 slugs
esperaría del orden de 1 si la tasa de la 132 (1/126) se mantiene, y 0 es el resultado más probable.
🔑 **Si sale 0, lo correcto es escribir que `132-D1` fue un caso y no una clase, y NO rescatar el
arreglo diciendo que «elimina la clase»** — ése es exactamente el token inutilizable que la 132 se
apuntó a sí misma. **Si sale ≥ 1, entonces el arreglo global sí tenía una ganancia medida detrás, y
la 132 acertó sin poder demostrarlo.**

**`133-P3` — predigo que SE CUMPLE, y es la más barata y la menos valiosa.** Ya está medido que 7 de
9 no son concesiones; una regla de pertenencia que excluya `README.md` del corpus de cuerpos y
saque el conjunto de validación de SPDX deja el residuo casi vacío por construcción.
🔴 **El filo: una regla de pertenencia que se escribe DESPUÉS de ver qué hay en el residuo es una
regla ajustada al resultado.** Me obligo por eso a que la regla sea **enunciable sin nombrar ni un
fichero concreto** —«un cuerpo pertenece al corpus si su NOMBRE promete una concesión»— y a que los
punteros de HL7 queden en una clase **PUNTERO** propia, no fuera del corpus: **son aciertos del
lector y deben contarse como aciertos, no desaparecer.**

**`133-P4` — predigo que SE CUMPLE con 4 de 4.** Son cuatro proyectos grandes y vivos
(ruteo y planificación de transporte); que su README esté en el residuo sólo dice que el barrido
de su día no encontró el fichero de concesión, no que no lo tengan. **Si sale < 3, la noticia es
mucho mayor que la cota: significaría que la rejilla de 15 grafías × 2 ramas falla sobre proyectos
de primera línea**, y entonces el problema no es el residuo sino el barrido.

**`133-P5` — predigo que SE CUMPLE.** `132-P4` dio 7 de 11. Pero aviso del sesgo conocido:
**el vocabulario de este vertical es homónimo de dominios enteros** (`Patrón 266`: «airport» da
proxys, «travel» da depuradores de *time-travel*, «hotel» da videojuegos). 🔴 **Me obligo a
NO publicar un repo sólo porque tenga estrellas y una concesión verificada: si no es de viaje, no
entra** — la 132 dejó fuera dos por eso y acertó.

**`133-P6` — no sé predecirla, y lo digo en vez de fingir una.** `Patrón 268` mostró que el bloqueo
de nueve pasadas sobre dominios de la UE era **del canal**, no del dominio. Si eso generaliza, los
dos dominios pendientes responden. Pero `travel-europe.europa.eu` es un **portal de información al
viajero** y `home-affairs.ec.europa.eu` es la DG de Interior: puede que respondan y que **no tengan
nada que decir sobre agentes de IA**. 🔑 **Entonces la cota se cumpliría y no enseñaría nada, igual
que `132-P1`.** Me obligo a separar las dos preguntas en el marcador: **¿responde el canal?** y
**¿aporta la fuente?** — y a puntuar sólo la primera, que es la que sellé.

**`133-P7` — control, no cota.** La predicción es 0, como en las dieciocho anteriores. **Lo que
esta vez no se da por supuesto es que un 0 signifique saturación:** `132-D2` midió cuatro consultas
vacías que estaban vacías **por una `+` mal puesta**, indistinguibles de un canal agotado. **Sin
control positivo en la misma corrida, el 0 no se publica como saturación.**

## Lo que NO voy a hacer esta pasada, dicho antes

- 🔴 **No voy a consolidar las tres cabeceras `## Opportunities by region`** (nominación 3,
  `132-M4`). **Consolidar exige BORRAR y esta KB lleva 132 pasadas con cero borrados.** Es una
  decisión del dueño y sigue **nominada, no ejecutada**.
- 🔴 **No voy a normalizar las 15 celdas de «huella» → «prefijo»** (nominación 5): mismo bloqueo,
  reescribir celdas publicadas. **Las dos se deciden juntas o ninguna.**
- 🔴 **No voy a clonar 97 repositorios para contar `LICENSES/`** (nominación 6): el coste se dice
  antes de no gastarlo.
- **No voy a reescribir ninguna celda publicada a partir de `133-P1`.** `128-P1`: **se cuenta
  ANTES de tocar una celda.** Esta pasada cuenta; reescribir es decisión de la siguiente.

## Serie de ruido

Se publica desde **`max(campo de flota 23, máximo local LEÍDO en los ficheros 72) + 1 = #73`**.
🔴 **`132-D3`: el máximo crudo de un `grep` NO es el máximo de la serie viva** — la banda
`#198`–`#241` está **ABANDONADA** (`94-D3`) y leerla como máximo rompería la serie saltando 170 ids.
**El campo de flota va 50 ids por debajo: decimonovena pasada consecutiva.**

## Límites de fuente que doy por vigentes hasta re-probarlos

`curl -sI` → 403 (decimonovena) · `gh api repos/{slug}` → 403 · `curl github.com/<slug>` → 403 para
todo slug, exista o no (`131-D2`) · `WebFetch` a `bcn.cl`/`leychile.cl` → `ENOTFOUND` ·
`gh api search/repositories` **con espacios, nunca con `+`** (`132-D2`) ·
`gmilano/travel-kb` necesita `add_repo(access:push)` — **undécima pasada**.
