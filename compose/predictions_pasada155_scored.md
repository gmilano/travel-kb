# Marcador — pasada 155 (`travel`) — 2026-12-31

**Sobre sellado:** `b190139`, commiteado **ANTES** de la primera búsqueda y de la primera sonda de red.
**NO anotado:** `git diff b190139 -- compose/predictions_pasada155.md` = **vacío**, verificado antes del
commit de contenido (`f7422a5`) y otra vez al escribir este marcador.

## Veredictos: **3 ACIERTO · 2 REFUTADA · 1 PARTIDA**

| Cota | Veredicto | Medida |
|---|---|---|
| `155-P1` plegado por caja | ⚖️ **PARTIDA** | **catálogo −5 EXACTO** (2.041 → 2.036) ✅; **fundacional REFUTADA**: la cota decía 1.084 → 1.080 y el censo real es **1.062 → 1.059 (−3)** |
| `155-P2` cabecera autoritativa (v4.2) | ✅ **ACIERTO** | `nvda` → **`GPL-2.0-or-later`**; **1 de 415** cuerpos cambia; **0 regresiones**; controles + y − OK |
| `155-P3` canal de empaquetado | ✅ **ACIERTO** | **1 de 19** ausencias cae: `polachok/atpco-types`, `Cargo.toml:6` → `license = "MIT"` |
| `155-P4` concesión en subdirectorio | ❌ **REFUTADA** | **0 de 456** sondas; **control positivo VE `OpenCPN/data/license.txt` (29.486 B)** en la misma corrida |
| `155-P5` saturación regional | ✅ **ACIERTO** | **0 slugs nuevos** de las 4 regionales — **decimosexta** vez; control: las 4 **sí** dieron inteligencia |
| `155-P6` árbitro sensible a la caja | ❌ **REFUTADA** | **0 de 9** muertos reviven; **pero el control reprodujo `154-D5`**: `nvda` `readme.md` **200** / `README.md` **404** |

🔑 **3-de-6 no es el resumen de esta pasada.** El valor salió de **la mitad REFUTADA de `155-P1`**, que
obligó a preguntar de dónde venía el 1.084 — y de ahí salieron los dos hallazgos grandes. **Las dos
refutaciones limpias (`P4`, `P6`) valen porque sus controles aguantaron: sin ellos, «0 de 456» y «0 de 9»
serían indistinguibles de dos instrumentos rotos.**

## Siete defectos, y el primero estaba publicado como virtud

- **`155-D1`** 🥇🥇🥇 **`poblacion154.txt` y `poblacion153.txt` son EL MISMO FICHERO** (`md5`
  `3ee3bddd…` los dos) bajo la frase *«re-censada esta pasada… **la misma cifra que la 153, así que es
  reproducible y no heredada**»*. **Coincidir consigo mismo es la definición de heredado.** ⇒ `Patrón 368`.
  **Esta pasada publica `poblacion155.txt` con `md5` `f5c648e9…` — distinto, y enumerado del fichero.**
- **`155-D2`** 🥇🥇 **18 de los 1.084 no aparecen en NINGUNO de los 8 entregables**, 2 viven en otro
  fichero, y **1 es la plantilla `owner/repo`** — la trampa que **`154-D3` escribió en su propio aviso**
  y no limpió del dato. ⇒ `Patrón 369`.
- **`155-D3`** 🔴 **La trampa, otra vez, en MI instrumento y antes de tocar el dato:** el primer extractor
  de «muertos» cosechó **`search/repositories`** como si fuera un slug. **`owner/repo` y
  `search/repositories` tienen la forma exacta de un slug.** Se corrigió leyendo los contextos en vez de
  cosechar por forma (`89-D7` de `retail`, tercera reaparición).
- **`155-D4`** 🥇 **Adivinar la caja canónica habría roto 2 de 5.** `opentripplanner/OpenTripPlanner` y
  `OpenTravel/opentravel-specifications` son canónicos **en minúscula**. **Un plegado sin autoridad no
  borra un duplicado: publica una URL que no resuelve.** ⇒ `Patrón 366`.
- **`155-D5`** **El corpus tiene 415 cuerpos, no 413**, que es lo que la 154 publicó dos veces. Contados
  con `find -type f` sobre los 6 directorios. **Diferencia pequeña, misma clase que `155-D1`: una cifra
  escrita y no contada** (`154-D2`).
- **`155-D6`** **`ausencias19.tsv` tiene 19 filas y la prosa de la 154 dice «20 ausencias publicables».**
  El sobre selló **la cifra del fichero**. **Cuando la prosa y el fichero discrepan, manda el fichero.**
- **`155-D7`** `column` no existe en este entorno (exit 127). Sin consecuencia sobre el dato; se formateó
  con `awk`. **Se anota porque un fallo de herramienta a mitad de un bucle de sondas sí tendría
  consecuencia.**

## Huecos abiertos

- **`155-G1`** 🔴 **Los 18 slugs fantasma NO están explicados.** No se sabe si son retiradas antiguas,
  cosecha de ficheros fuera de los 8, o error. **Es la nominación 1 de la 156 y es cero red.**
- **`155-G2`** 🔴 **18 de las 19 ausencias siguen sin conceder nada tras ≈ 49 canales.** Deja de parecer
  un problema de lectura y empieza a parecerse al de `retail`: **¿son siquiera miembros del corpus?**
- **`155-G3`** **`Patrón 367` tiene cobertura 1 de 415.** No hay ninguna prueba de que la cabecera
  autoritativa generalice. **Se publica con la reserva escrita al lado, no sin ella.**
- **`144-G1`**, **duodécima** pasada: la región vive en el **frontmatter** y no en la **fila**. Cambio de
  esquema del compilador.

## Límites de fuente, re-medidos

- **FUNCIONA:** `gh api search/repositories` (`full_name` ← **el canal de la GRAFÍA CANÓNICA, nuevo de
  esta pasada**, `stargazers_count`, `pushed_at`, `default_branch`), `raw.githubusercontent.com`,
  **`git ls-remote --symref`** (resolvió `yealexchen/flyai`, que la API da **422**: `154-G1` reproducido),
  `WebSearch` (las **8** obligadas).
- **NO FUNCIONA:** `gh api repos/{slug}` → **403**. `curl -sI` → se usó `-o /dev/null -w '%{http_code}'`.
- **`gmilano/travel-kb` necesitó `add_repo(access:push)`** otra vez — **3ª pasada consecutiva.
  Presupuestar el paso.**
- 🔴 **El campo `license` de la API, QUINTA medición y QUINTA dirección:** `NOASSERTION` sobre
  `mater1996/travel-planning`, cuyos bytes son **PolyForm Noncommercial 1.0.0**. **«No se sabe» tapando
  «no puedes» es la dirección más cara de las cinco.** Y un TERCERO (el buscador) presentó
  `yealexchen/flyai` como *«fully open source under the MIT license»*: **no tiene fichero de licencia en
  5 grafías.**

## Fichas de esta pasada

- **Sondas de red:** **114** (empaquetado, `155-P3`) + **456** (subdirectorios, `155-P4`) + **~96**
  (árbitro de README, `155-P6`) + **5** (controles de `P4`) + **~45** (licencias de candidatos) + **~13**
  (API) + **1** (`git ls-remote`) ≈ **730**.
- **CERO RED:** `155-P1` y `155-P2` enteras, sobre **415** cuerpos y los **8** entregables.
- **Patrones nuevos:** **366–371** (6). **Recetas:** `P155-1..3`. **Defectos:** 7. **Huecos:** 3 nuevos.
- **Filas nuevas publicadas: 4** (agentes) **+ 2** (verticales) **+ 1** (fundacional, `atpco-types`) = **7**,
  de **12** candidatos; **5 rechazos declarados con su motivo**, uno de ellos **con MIT limpia**
  (`zero-to-mastery/travel-guide`: tener la licencia buena no lo hace un hallazgo del vertical).
- **Ruido `#95`** presente en los **8** entregables, **un solo id** (no ocho).
- 🔴 **Esta es la PRIMERA pasada con DELETIONS en los ocho, y es por diseño:** el plegado por caja
  reescribe **24 líneas** publicadas. **Las 24 difieren únicamente en la caja**, verificado par a par con
  `a.lower() == b.lower()` → **0 líneas cambian algo más**.

```
git diff --numstat 566fe32 f7422a5 -- <los ocho>
 64  8  agents/top.md          40  4  agents/trending.md     97  6  repos/foundations.md
 59  3  repos/trending.md      35  2  verticals/solutions.md 128  0  intel/market.md
105  0  intel/trends.md       133  1  compose/patterns.md    => +661, -24
```

🔑 **Esta cifra se contó con `git diff --numstat` ANTES de escribirla, no después.** Es lo que `154-D2`
reprochaba al marcador de la 153 y lo que `155-D1` y `155-D5` vuelven a encontrar en el de la 154: **una
cifra escrita y no contada. Contarla cuesta un comando.**
