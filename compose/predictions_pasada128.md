# Sobre sellado — pasada 128 (`travel`)

**Commiteado ANTES de la primera búsqueda.** No se anota después (se verifica con
`git diff <este commit> -- compose/predictions_pasada128.md` = vacío).

## Convenciones MEDIDAS EN CÓDIGO esta pasada (no heredadas de `retail`)

Medidas sobre el árbol, no copiadas. Idioma **castellano**; unidad **`pasada NN`** (la 127 cerró en
`74ddee9`). **CINCO ficheros APPEND AL EOF** (`agents/top.md`, `repos/foundations.md`,
`verticals/solutions.md`, `compose/patterns.md`, `intel/trends.md`); **los DOS `trending.md`
PREPEND** en la primera cabecera `## 2026-` (**medido: línea 17 en `agents/`, línea 16 en
`repos/`**); **`intel/market.md` lleva un bloque tras CADA UNA de las cuatro cabeceras
`### <Región>`** bajo `## Opportunities by region` **MÁS un bloque al EOF**.

🔴 **Las cuatro anclas regionales NO son las que la pasada 127 dejó escritas.** La 127 publicó
*«562 / 4732 / 9898 / 14546»* y hoy `grep` devuelve **562 / 4784 / 10006 / 14715**: la propia 127
insertó en North America y EMEA y **corrió sus tres anclas posteriores**. **Las coordenadas de la
higiene de una pasada son PRE-inserción y caducan al escribirlas.** `## Opportunities by region` en
**560** y `## Posicionamiento Globant` en **19927** (la 127 dijo 19695, mismo desfase).
**`### Global` sigue sin existir: `grep -c '^### Global' = 0`.**

Ids: **`128-Pn`** (cotas), **`128-Dn`** (defectos), **`128-Mn`** (mediciones). 🔴 **En `travel` NO
existen `NN-Gn` ni `NN-Fn` ni `NN-Rn`** (son de `retail` y de `media`). `Patrón` es **secuencia
GLOBAL** (la 127 cerró en **248** ⇒ ésta abre en **249**); las recetas son **`Receta P128-n`, por
pasada**. **`travel` NO tiene `Makefile`: `make gate` / `make accuse` serían un control
FABRICADO.** Serie de ruido: **#68**, desde `max(campo 23, máximo local LEÍDO 67) + 1` — **el campo
de flota va 44 ids POR DEBAJO**, decimocuarta pasada consecutiva. **UN id por PASADA** (uno por
fichero es de `retail`).

## Lo que YA está contado y por tanto NO se predice (`128-M1`, censo de estilos)

La nominación 1 ordena *«séllese el bar tras contar cuántos estilos hay representados en el corpus,
no antes»*. Hecho en `compose/pasada128_estilos.py` sobre las **34 filas** de
`pasada125_cardinalidad.tsv` (29 `CONCESION` + 5 `NO_CONCESION`), **leyendo los 34 cuerpos por
`raw.githubusercontent.com`, 0 fallos de red**, y **sin re-juzgar ninguna**:

- **E1 permiso impersonal (MIT/ISC/BSD): 9 filas — REPRESENTADO**
- **E2 concesión del licenciante (Apache/OSL/CC/MPL/EUPL): 7 filas — REPRESENTADO**
- **E3 articulado numerado (GPL/AGPL/LGPL): 18 filas — REPRESENTADO**
- 🔴 **E4 dedicación al dominio público (Unlicense/CC0): 0 filas — AUSENTE**
- Filas con **más de un verbo: 6**.

🔑 **Esto NO se predice, se declara: ya está contado.** Poner un bar sobre «cuántos estilos hay» o
sobre «cuántas filas tienen más de un verbo» sería puntuar un número que ya conozco — el error que
`127-D4` cometió con un bar de «≥ 30 filas» sobre un TSV de 29 que ya había leído.

🔴 **El censo deja la condición de `127-D1` en pie y con nombre: el patrón `E4` de
`lector_concesion_v3.py` NUNCA HA DISPARADO SOBRE UN DATO REAL.** Un estilo ausente del corpus es
un patrón sin validar, y un patrón sin validar falla **idéntico** a un fichero que no concede.

## Las cotas

**`128-P1` — los controles positivos NO re-juzgan.** Con un control positivo por estilo en la misma
tabla, **0 de las 26 filas que hoy conceden dejan de conceder y 0 de las 3 que no conceden pasan.**
**Bar: exactamente 0 y 0.** Un control valida el instrumento; no lo muta. **Si sale distinto de 0,
he confundido el control con el instrumento** y el hallazgo es ése, no el número.

**`128-P1b` — y al menos un control positivo FALLA.** De los 4 textos canónicos (uno por estilo),
**al menos 1 es declarado NO CONCEDE por `lector_concesion_v3.py`**, y **predigo que es el de E4**.
**Bar: ≥ 1 de 4 falla.** 🔴 **Predicción nombrada para que se pueda refutar: el `CC0-1.0` íntegro
falla porque no contiene *«free and unencumbered»* — su verbo es *«Affirmer hereby overtly…
waives»*— mientras que el `Unlicense` íntegro pasa. Si pasan los cuatro, `E4` estaba bien y la
nominación 1 descansaba sobre una ausencia inofensiva.**

**`128-P2` — el inventario B sale vacío porque la obligación no está en el repo que la hereda.**
Sobre los repos de ruteo/mapa ya publicados por esta KB (`valhalla`, `photon`, `osrm-backend`,
`motis`, `navitia`, `openrouteservice`, `headway`, `OpenTripPlanner`), leyendo README y docs:
**≥ 5 de 8 nombran DE QUÉ EXTRACTO se alimentan (OSM/Geofabrik/planet) y ≤ 2 nombran la LICENCIA de
ese extracto.** **Bar: ≥ 5 nombran el extracto Y ≤ 2 nombran su licencia.** 🔑 **Predigo asimetría,
no ausencia: el dato se cita siempre y su concesión casi nunca.**

**`128-P3` — el verbo ajeno no es de un tercero, es de OTRA FAMILIA, y lo fabrica el propio
patrón.** De las **6** filas con más de un verbo, **≥ 4 deben su segundo verbo a un FALSO POSITIVO
del patrón de otra familia y no a una agregación real de terceros.** **Bar: ≥ 4 de 6.**
🔴 **Predicción nombrada: el patrón `E3` de `v3` incluye la alternativa `TERMS AND CONDITIONS\s*$`,
y la Apache-2.0 ÍNTEGRA lleva esa misma línea como cabecera de sección ⇒ toda Apache del corpus
declara un verbo GPL que no existe.** Si es así, `127-D2` se arregló en la dirección equivocada: se
ordenó por autoridad un verbo que **no debía estar en la lista**.

**`128-P4` — los huecos regionales restantes, con la pregunta ya calibrada (`Patrón 248`).**
Cuatro acotados por la 127: (a) norma DOT/FTC sobre precios algorítmicos en aviación; (b) primera
resolución sancionadora del AI Act contra plataforma de viaje; (c) India y Corea del Sur;
(d) México, iniciativa de IA con número. **Bar: ≥ 2 de 4 cerrados con un hecho citable y fechado.**

**`128-P5` — CONTROL, no cuenta para el marcador.** Las 8 consultas regionales **genéricas**
obligadas devuelven **0 repositorios nuevos verificables**: decimocuarta saturación.
**Bar: 0.** 🔴 **Se corre porque el encargo las manda, no porque se espere algo de ellas.**

**`128-P6` — el texto primario del Digital Omnibus.** *¿Se alcanza
`Reglamento (UE) 2026/1744` —o la referencia que sea— desde este entorno?* **Bar: o se alcanza un
dominio oficial (`eur-lex.europa.eu`, `data.europa.eu`, `digital-strategy.ec.europa.eu`) y se cita
el texto, o se declara inalcanzable CON EL CÓDIGO HTTP EN LA MANO.** 🔴 **«No se pudo» sin un
código es exactamente el token que esta KB tiene prohibido.**

**`128-P7` — repos y agentes nuevos.** **≥ 2 filas nuevas verificadas LEYENDO el fichero de
concesión** (no el badge, no el campo `license` de la API). **Bar: ≥ 2.** 🔴 **Los ya nombrados por
la 127 (`lesterppo/hermes-travel-cli`, `AKADONG8/youxia-travel-agent`,
`zhuohanl/multi-agent-travel-planner-a2a-interop`) NO cuentan: ya están declarados.**

## Lo que esta pasada NO promete

No promete tocar la **nominación 5 de la 101** (ceguera de la API sobre los 236 de `99-M3`):
**trigésima cuarta pasada sin medir, declarada y no prometida.** No promete resolver la **licencia
propia de `gmilano/travel-kb`** (**quincuagésima sexta pasada**): es decisión del dueño, no de un
corredor. No promete `make` nada: **no hay `Makefile`**.

## Límites de fuente que espero reencontrar

`curl` contra `github.com` **403 en HEAD y en GET** (decimoctava pasada; **un 403 no es un 404**) ·
dominios oficiales de la UE **inalcanzables** (y por eso existe `128-P6`) ·
`gmilano/travel-kb` necesita **`add_repo(access:push)`** antes del push (**sexta pasada
consecutiva** — hecho ya, al principio) · el campo `license` de la API **no es instrumento**:
se lee el fichero.
