## 2026-12-30 — pasada 136: 🥇🥇🥇 **Encender `re.I` acredita a nueve licencias que PROHÍBEN FACTURAR el articulado de una licencia aprobada por la OSI, y el campo `license` de la API devuelve `NOASSERTION` para las once**

> **Serie de ruido #76.** Publicada desde `max(campo de flota 23, máximo local LEÍDO 75) + 1`.
> 🔴 **El campo `travel` de `rotation.json` dice 23 y el máximo local publicado es 75: va 52 ids
> por debajo, VIGÉSIMA SEGUNDA pasada consecutiva.**
> 🔑 Comprobado otra vez antes de publicar: un `grep -o 'ruido #[0-9]*'` ingenuo devuelve **241**
> (`Censo de ruido`, serie distinta con la misma forma tipográfica) y habría saltado la serie viva
> **166 ids**. `obligación 124`, tercera medición y segunda vez *antes* del daño.

### 1. 🥇🥇🥇 El arreglo que pedía la nominación 1 era, él solo, un error hacia lo permisivo

La 135 midió que `concede()` busca **sin `re.I`** y `familia()` **con `re.I`**, y que por esa
diferencia de caja **9 cuerpos source-available salían como «sin concesión localizable»**. Su
nominación 1 pedía encender `re.I` y ampliar el vocabulario «nunca por separado».

Medido al abrir esta pasada, **antes de escribir una línea de `v8`**: los 9 no sólo pasan a
conceder, **los 9 disparan EL MISMO verbo y es el equivocado**.

| | medido |
|---|---|
| verbo que disparan los 9 con `re.I` a secas | `OSL/AFL: «Licensor (hereby) grants You»` |
| qué es OSL-3.0 / AFL-3.0 | licencias **aprobadas por la OSI**, sin restricción comercial |
| qué son los 9 | 5 `PolyForm-Noncommercial-1.0.0`, 2 `Elastic-2.0`, 1 `Sustainable-Use`, 1 propia |
| por qué casa | PolyForm/Elastic/SUL dicen *«**the** licensor grants you»*; OSL/AFL dice *«Licensor **hereby** grants You»*. **Con `re.I` la caja ya no distingue** |

⇒ 🔴 **Mover de cajón sin ampliar el vocabulario no deja el dato incompleto: lo deja FALSO, y en
la dirección permisiva**, que es en la que esta flota ya se equivocó antes. El distinguidor no
puede ser la caja; es **léxico**: `hereby`.

`v8` exige `hereby` para OSL/AFL y añade el verbo propio de la familia source-available.
**Resultado sobre los 405 cuerpos: 9 de 9 con familia nombrada, 0 de 9 atribuyendo OSL/AFL,
**0 regresiones** de familia, 12 refinamientos (`Elastic` → `Elastic-2.0`).**
**20 controles pasan** (6 de `v6` + 14 de `v8`), uno positivo y uno negativo por familia nueva.

### 2. 🥇🥇 El campo `license` de la API no tiene ruido: para esta clase tiene un CERO sistemático

La 135 concluyó que el campo `license` de `gh api search/repositories` «no tiene sesgo, tiene
ruido bidireccional». Medido sobre los 11 repositorios de esta pasada:

| repo | estrellas | licencia LEÍDA del fichero | campo `license` de la API |
|------|-----------|----------------------------|---------------------------|
| [`n8n-io/n8n`](https://github.com/n8n-io/n8n) | 216.049 | `Sustainable Use License` | **`NOASSERTION`** |
| [`Jxck-S/plane-notify`](https://github.com/Jxck-S/plane-notify) | 2.556 | propia, source-available | **`NOASSERTION`** |
| [`mater1996/travel-planning`](https://github.com/mater1996/travel-planning) | 354 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`jeangnc/us-visa-bot`](https://github.com/jeangnc/us-visa-bot) | 295 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`MikkoParkkola/trvl`](https://github.com/MikkoParkkola/trvl) | 107 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`abenassi/argentina-data-mcp`](https://github.com/abenassi/argentina-data-mcp) | 9 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`cotletdev/omio-api-mcp-server`](https://github.com/cotletdev/omio-api-mcp-server) | 5 | `Elastic License 2.0` | **`NOASSERTION`** |
| [`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053) | 3 | `Apache-2.0 OR MIT` (dual) | **`NOASSERTION`** |
| [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) | 2 | AGPL-3.0 (código) + CC0-1.0 (docs) | **`null`** |
| [`CarregaErvilhas/nap-dashboard`](https://github.com/CarregaErvilhas/nap-dashboard) | 1 | `PolyForm-Noncommercial-1.0.0` | **`NOASSERTION`** |
| [`SauloCruz/TipPool`](https://github.com/SauloCruz/TipPool) | 0 | `Elastic License 2.0` | **`NOASSERTION`** |

**11 de 11 en blanco: 10 `NOASSERTION` y 1 `null`.** No es ruido, es un **cero sistemático** sobre
toda licencia que no esté en la lista corta de SPDX: source-available, no comercial, **dual** y
**de doble alcance**.

🔑 **Y es exactamente la distinción que le cuesta dinero a un estudio:** `NOASSERTION` se lee como
«desconocido», y lo que hay detrás es **«prohibido facturar»**. Son respuestas opuestas archivadas
en el mismo hueco. ⇒ `Patrón 277`.

### 3. 🥇 Un cuarto canal, el más barato que existe, y se puede sobre-leer en una línea

`v8` cablea `SPDX-License-Identifier:`. Medido: **9 de 405 cuerpos** lo llevan, **2** sólo lo
nombra ese canal, y **2 discrepan del título**. Pero el caso que discrepa enseña el límite:

- [`noi-techpark/transmodel-api`](https://github.com/noi-techpark/transmodel-api) `README.md`
  **línea 4**: `SPDX-License-Identifier: CC0-1.0`, dentro de un comentario HTML.
  **Línea 9** del mismo fichero: insignia **REUSE Compliance**.
  **Línea 93** del mismo fichero: *«The code in this project is licensed under the GNU AFFERO
  GENERAL PUBLIC LICENSE Version 3 license.»*

⇒ **No es una contradicción: es la especificación REUSE.** Una cabecera `SPDX` dentro de un fichero
declara **ese fichero** — aquí, el `README.md`, o sea la documentación. **CC0-1.0 = docs,
AGPL-3.0 = código.** El propio repositorio anuncia la convención con la insignia, cuatro líneas
debajo de la cabecera. ⇒ **Nominación 3 de la 135, caso 1: RESUELTO con fichero y línea.**

🔴 **Corolario que corrige a `v8` mismo:** el canal SPDX es de ámbito **de fichero**, no de
repositorio, y leerlo como repositorio es el error más barato de cometer de los cuatro.

### 4. Caso 2 de la nominación 3, también cerrado: una licencia dual es MÁS permisiva, no ambigua

[`sebastienrousseau/camt053`](https://github.com/sebastienrousseau/camt053): `LICENSE` **línea 1**
*«This project is dual-licensed under either of:»* (Apache-2.0 **o** MIT); `README.md` **línea 1**
`<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->` y **línea 462** lo repite en prosa.
**Los tres canales coinciden.** Publicarla como licencia simple fue el error: en un `OR` **elige
quien recibe**, así que para un estudio es más permisiva que cualquiera de las dos por separado.
La celda debe decir `Apache-2.0 OR MIT`, no una de ellas.

### 5. 🔴 Dos defectos propios, los dos cazados por un control antes de tocar un dato

| id | qué | cómo se cazó |
|----|-----|--------------|
| **`136-D1`** | la fixture `CTRL_SSPL` nació **RECORTADA**: cortaba antes del articulado, así que la SSPL salía «sin conceder». Es **`135-D2` exactamente** — fixture escrita para otra pregunta usada como control de ésta — y **lo arreglado fue la FIXTURE, no el instrumento** | el control positivo de la familia nueva falló; los datos no se habían tocado |
| **`136-D2`** | `familia()` nombraba a `Jxck-S/plane-notify` como **`Elastic`** (y el primer `v8` como `Elastic-2.0`) por su **frase de procedencia**: *«Portions of its text are adapted from the PolyForm Shield License 1.0.0 … and the Elastic License 2.0»*. **El fichero se titula «Plane Notify Source-Available License 1.0» en su línea 1.** Una licencia que dice de quién copió su texto **no se convierte en esa licencia** | leer la cabecera real del cuerpo, no la celda publicada |

Además, **dos expectativas mías estaban mal y el control las devolvió**: la `Commons Clause`
**no concede** (restringe una concesión ajena — `CONCEDE=False` es la respuesta correcta), y la
fixture de reserva cualificada **no se autodesigna** PolyForm, así que `familia=None` era correcto.
🔑 **Tres de los cinco hallazgos de este bloque los imprimió un control, no los datos.**
