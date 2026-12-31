
## Patrón 314 — Para saber qué cuenta una tasa, léase el CENSO que produjo su denominador, no la prosa que rodea al numerador

**Problema medido (pasada 146, `146-D1`).** La nominación 1 de la 145 mandaba re-dividir «las tasas»
por `286`. Para saber si `286` era conmensurable había que saber qué cuenta cada numerador. Tres canales,
medidos sobre las **mismas 24** candidatas:

| canal | resuelve | deja sin resolver |
|---|---|---|
| sustantivo en la MISMA línea | 3 de 24 | **21** (`SIN_SUSTANTIVO`) |
| ventana de párrafo (±6 líneas) | 12 de 24 | **12**, y **7 ambiguas** (slug y celda en la ventana) |
| ✅ **identidad del DENOMINADOR** | **24 de 24** | **0** |

**Por qué el tercero gana:** `144-P1` ya había publicado que **`161` y `238` cuentan SLUGS** y **`200` y
`300` cuentan CELDAS**. **La unidad no es una propiedad del texto: es una propiedad del censo que produjo
el número**, y ese censo está en un `.json`, no en la prosa.

**Regla.**
1. Antes de dividir, **identifique el denominador**, no el numerador.
2. Busque el censo que lo produjo. Si no hay censo, **no hay unidad y no hay tasa**.
3. **No ensanche la ventana de texto.** Ensancharla es el `classify7` de `retail 89`: cinco pasadas de
   filtros ajustables que atendieron **1 cuerpo de 44**. Aquí la ventana de párrafo recupera 9 de 21 y
   **añade 7 ambigüedades nuevas**.

🔑 **Corolario para las nominaciones, y es la deuda de tres pasadas:** la regla de la 139 —*«contar la
población ANTES de sellar el bar es parte del sello»*— **se venía aplicando al BAR y nunca a la
NOMINACIÓN que lo propone**. 144, 145 y 146 perdieron su nominación estrella en el paso de población.

## Patrón 315 — Un par de números no es una tasa: dos puertas antes de dividir

**Problema medido (pasada 146, `146-D2`).** Un extractor de la forma `N de M` / `N/M` sobre los ocho
ficheros, con `M` restringido a los denominadores en disputa (`238`, `300`, `161`, `200`, `286`), devolvió
**24 candidatas**. La aritmética las dividió todas e imprimió **805 %**, **562,9 %** y **150,5 %**
**sin quejarse**. Con dos puertas:

| puerta | qué hace | caen |
|---|---|---|
| **cordura aritmética** | exige `0 ≤ pct ≤ 100` | 3 |
| **contexto de dominio** | exige vocabulario de licencia **en la propia línea** | 20 |
| contaminantes **nombrados** (no clase residual) | `bytes` · `ciudades` · `escala_de_mapa` · `cubo_de_estrellas` | 6 |
| | ✅ **sobreviven** | **2 de 24** |

**Los contaminantes reales, con su línea, porque nombrarlos es la mitad del patrón:**
`1/200` es **la escala de un mapa** · `6 de 200–999★` es **un cubo de estrellas** · `59 de 200` son
**ciudades alemanas del Steuerzahlerbund** · `270/300 = 90 %` es **la validación del campo `correo`**.

**Regla.** `200`, `238`, `300`, `161` son **números redondos pequeños**: aparecen en cualquier prosa.
**No se puede identificar «las tasas sobre el denominador viejo» por coincidencia de texto.** Antes de
publicar cualquier división: (1) cordura aritmética, (2) contexto de dominio, (3) **lea la salida, no el
contador** — que es como se atrapó esta y como se atrapó `145-D4`.

## Patrón 316 — La ausencia de fichero de concesión en la RAÍZ no es ausencia de concesión: `LICENSES/` de REUSE es un quinto canal

**Problema medido (pasada 146, `146-P2`).** `KDE/itinerary`, **rama real `master`**, devuelve **0 en 20
grafías de raíz**. Y sin embargo sirve `LICENSES/Apache-2.0.txt`, `LICENSES/CC0-1.0.txt`,
`LICENSES/BSD-3-Clause.txt` y un `REUSE.toml` con `SPDX-PackageName = "KDE Itinerary"`.

**Los cinco canales de declaración que esta KB tiene medidos, en orden de descubrimiento:**

| # | canal | caso que lo nombró |
|---|---|---|
| 1 | fichero de concesión en la raíz | el canal por defecto |
| 2 | **insignia del README** | `nexscope-ai/...` (`retail 89`) · `camunda/camunda`, `opentraveldata` (146) |
| 3 | **`package.json`** | `michaelpersonal/trip-optimizer` (`118-P2`) |
| 4 | **título de alcance recortado** | *«MIT License (code only)»* (`retail 89`) |
| 5 | ✅ **directorio `LICENSES/` + `REUSE.toml`** | **`KDE/itinerary` (pasada 146)** |

**Regla.** Todo barrido de concesión añade **dos sondas**: `REUSE.toml` y `LICENSES/<SPDX-ID>.txt`.
🔑 **KDE es el adoptante canónico de REUSE: el fallo no es raro, y se ve exactamente igual que una
ausencia en todo proyecto KDE, FSFE o Linux Foundation.** **Y la consecuencia grave: un falso negativo
de concesión hace que un estudio DESCARTE una base que sí podía usar.**

## Patrón 317 — El texto de la licencia BSD no contiene la palabra «BSD»

**Problema medido (pasada 146, `146-D4`).** Un clasificador de familia por token del nombre
(`*BSD*`, `*MIT*`, `*Apache*`…) devolvió `??? REVISAR` para `nabeelio/phpvms`, cuyo cuerpo de **1.508 B**
es **BSD-3-Clause canónico**. El texto dice *«Redistribution and use in source and binary forms…»* y
*«Neither the name of the copyright holder nor the names of its contributors may be used to endorse or
promote products derived from this software»*. **No dice «BSD» ni una vez.**

**Regla.** Resuélvase la familia por **frase canónica**, no por sigla:

| familia | frase que SÍ está en el cuerpo |
|---|---|
| BSD-3-Clause | *«Neither the name of the copyright holder nor the names of its contributors may be used to endorse»* |
| BSD-2-Clause | *«Redistribution and use in source and binary forms»* **sin** la cláusula de no-endoso |
| MIT | *«Permission is hereby granted, free of charge»* |
| Apache-2.0 | *«Apache License» + «Version 2.0»* |
| WTFPL | *«DO WHAT THE FUCK YOU WANT TO PUBLIC LICENSE»* |

🔑 **Una familia que no se nombra a sí misma es invisible para un clasificador por nombre, por
construcción** — y el síntoma es un `UNKNOWN`, que es el bucket que un lector menos cuestiona. Es
`retail 89-D3` por el otro lado: allí un aviso BSD *«All rights reserved»* se leyó como PROPIETARIO.

## Receta P146-1 — Resolver la rama por defecto ANTES de barrer grafías, siempre, en toda la flota

**Problema medido.** Barrer `main` y `master` da un cero que **no se distingue de una ausencia**.
De **26** repositorios sondeados esta pasada, **6 no viven en la rama adivinada** y usan **cuatro** ramas
distintas:

| rama por defecto real | repositorios |
|---|---|
| **`trunk`** | `apache/ofbiz` |
| **`2.2`** | `krayin/laravel-crm` — **una VERSIÓN como rama por defecto** |
| **`develop`** | `openscope/openscope` · `gmb-eudi/go-eudi-rpcert` |
| **`dev`** | `hove-io/navitia` · `darkrei08/cron-alloggiati-web` |

**La receta, literal:**
```bash
rama=$(git ls-remote --symref "https://github.com/$slug" HEAD \
        | awk '/^ref:/{print $2}' | sed 's|refs/heads/||')
# y SOLO entonces:
curl -s -o cuerpo -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$rama/$g"
```
**Cuesta una llamada por repositorio.** Convirtió **6 ceros ambiguos en 6 lecturas** y de paso probó la
existencia de los 26 sin gastar `gh api repos/{slug}`, que **devuelve 403** en esta sesión.
🔴 **Y `navitia` lo pide dos veces: rama `dev` Y grafía `COPYING`.** Esta KB ya publicaba `navitia` con
rama `dev` y volvió a olvidarlo en la 145 (`145-D8`).

## Receta P146-2 — La fila ambigua puede ser un TRÍO, y entonces ni se parte ni se marca «el» sujeto

**Problema medido (pasada 146, `146-P3`).** `Receta P144-1` manda *«partir en dos la fila que lleva dos
repositorios»* y `Receta P145-2` la corrige a *«marcar el sujeto, no partir»*. **Ninguna de las dos sirve
para `repos/foundations.md:1750`**, que lleva **tres**:

`fabianodin23-lab/senapred-monitor` + `ranieto/archivo-senapred` + `avclqyz/visor-chile-alerta`

**Es el único residuo no nombrado nunca** de la clase que `Receta P144-1` abrió: de **234** filas de
ausencia, **3** llevan ≥ 2 slugs, **2** ya estaban nombradas por la 144, y **esta es la que queda**.

**Regla.**
1. **Cuente la cardinalidad antes de elegir la operación.** «Partir en dos» presupone 2 y falla en
   silencio con 3.
2. Con `n ≥ 3`, **ni partir ni marcar**: hay que **leer la celda** y decidir si afirma ausencia de uno,
   de todos, o del ecosistema — y las tres respuestas son distintas.
3. 🔑 **Escríbase como DEUDA con su cardinalidad delante** (*«fila de 3 slugs, sujeto sin resolver»*), no
   como fila resuelta. **Es `Patrón 283` otra vez: un repositorio del que esta KB afirma algo y que no
   tiene fila propia es una deuda, no un dato.**
