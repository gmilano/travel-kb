#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Appendea al EOF de `intel/trends.md` el bloque de la pasada 111. CERO RED.
Convencion MEDIDA: `## Added YYYY-MM-DD (pasada NN) -- titular` con subsecciones `###`
numeradas y, AL FINAL DEL TODO, las nominaciones para la pasada siguiente."""
RUTA = "intel/trends.md"
antes = open(RUTA, encoding="utf-8").read()

BLOQUE = r"""
## Added 2026-12-29 (pasada 111) — el filtro que gobierna la admisión de esta KB dice que sí al 57,9 % de un corpus que no es de viaje, y la rama que once pasadas afinaron admite 1 ficha de 420

> **Serie de ruido #51** — publicación canónica en `agents/trending.md` (aquí va como referencia cruzada,
> nunca como segunda publicación: la puerta de la 110 cerró un commit justo por eso).
> Agujas de esta pasada: `otp` `h3` `crs` `rms` `ota` `pms` `gds` `visa` `bsp` `dtc` `mrz` `sca` `pci` `pix`.

### 1. 🥇🥇🥇 **Las dos mitades de la receta de admisión fallan en direcciones OPUESTAS, y la publicada es su `OR`** — 2026-12-29, pasada 111

La receta que gobierna hoy la admisión de los ocho ficheros de contenido es
`compuesto(s,d) = pertenece_v2(s,d) OR capa_de(s,d)`. Medida sobre **420 fichas** de 14 agujas de sigla,
etiquetadas a mano (obligación 135):

| Rama | Admite de 420 | Positivos reales que recupera | Precisión |
|---|---|---|---|
| `pertenece_v2(11)` — la que once pasadas afinaron | **1** (0,24 %) | — | — |
| `capa_de()` — la rama `OR` | **243** (57,9 %) | 38 de 40 | **≈ 20 %** |
| **positivos de viaje reales** | — | **40** (9,5 %) | — |

🔑 **El `OR` hereda entero el 57,9 % de la segunda rama.** Y la consecuencia que no es obvia: **cuando la
rama barata mide FN out-of-sample sale 0,0370 y parece excelente** — pero un filtro que dice que sí al 58 %
de cualquier cosa **tiene FN bajo por construcción**. 🔴 **Medir el FN de un filtro permisivo no mide nada;
es la familia de `89-D1`/`110-P1a` de `retail`: una cota que no podía fallar.**

📌 **Y el saldo honesto del esfuerzo: once pasadas de esta KB afinaron `pertenece_v2`, la rama que aporta
1 ficha de 420.** La rama que decide de verdad **nunca se midió contra un corpus ajeno a su vocabulario.**

### 2. 🥇🥇🥇 **Una sigla de 2–4 letras en un vocabulario de dominio pertenece a otra industria, y la poda sale GRATIS** — 2026-12-29, pasada 111

Al leer `CAPAS` apareció el motivo del 57,9 %: **13 de las 14 agujas de esta pasada SON términos del
vocabulario** (`ota`, `gds`, `pms`, `crs`, `rms` en `pms_ota_gds`; `bsp`, `pci`, `pix`, `sca` en `pago`;
`dtc`, `mrz`, `visa` en `documento`; `otp` en `ruteo`; `h3` en `geo`). **La nominación 2 escogió, sin saberlo,
el vocabulario** — así que lo medido no fue el dominio: fue el vocabulario.

**Ocho términos tienen precisión < 10 % y seis de ellos exactamente 0,0 %:** `ota` → actualización de firmware;
`otp` → contraseña de un solo uso y Erlang/OTP; `gds` → GDSII y GDScript; `rms` → *root mean square*;
`bsp` → *board support package*; `sca` → Scala; `dtc` → *device tree compiler*; `crs` → OWASP Core Rule Set.
**Los dos que pagan son palabras, no siglas: `mrz` 96,3 % y `visa` 57,1 %.**

✅ **Contrafactual medido de la poda:** quitar los ocho baja las admisiones de **242 → 114** sobre las 420
(**128 falsas admisiones menos**) **con coste 0 en recuperación** (38 → 38) y **sin mover `DOMINIO_sí` sobre
los 16 positivos** (9 → 9). 🔑 **Es el arreglo más barato que esta KB ha medido: 128 falsas admisiones por
cero.** ⇒ `Patrón 177`. 📌 Nótese que `otp graph` **ya existe** en la misma capa: el `otp` desnudo no aportaba
siquiera cobertura.

### 3. 🥇🥇🥇 **Mi propio arreglo de la receta TAMBIÉN se degrada fuera de muestra, y se selló que lo haría** — 2026-12-29, pasada 111

La obligación **138**, estrenada en esta pasada, exige **afinar contra un conjunto y validar contra otro**,
obtenido después y por una aguja distinta. Sometido el arreglo a su propia obligación:

| | FN sobre los 16 positivos de AFINADO (`TRIAS`+`OJP`) | FN sobre los positivos de VALIDACIÓN (`mrz`, 27 · `visa`, 11) |
|---|---|---|
| `pertenece_v2(11)` publicada por la 109 | **0,8125** (13/16) | — |
| **+ capa de planificación LIMPIA (4 términos)** | **0,5000** (8/16) | 🔴 **1,0000 en las DOS agujas** |
| + capa CONTAMINADA (6, con `ojp` y `trias`) | **0,0000** | — (no se cobra: contaminada) |

- **`111-P1a` REFUTADA**: el parche limpio **baja el FN de 0,8125 a 0,5000** pero el falsador era 0,20.
  **Mi arreglo no llegó a su propia barra**, y se escribe así.
- **`111-P1d` ACIERTO, y es el dato**: **FN 1,0000 sobre las dos agujas de validación** — el parche de
  planificación **no recupera ni uno** de los 38 positivos de documento de viaje. ⇒ `Patrón 171` confirmado en
  cabeza propia.
- **`111-P1b` ACIERTO**: contaminar con los nombres de aguja lleva el FN a 0,0000 **y paga 11 FP sobre los 26
  negativos de `TRIAS` y otros 11 sobre los 18 de `OJP`**. 🔑 **La 110 midió sólo el coste en `trias` (11); el
  coste real de la contaminación es 22 FP sobre dos clases.**

🥇 **La lección, y vale más que el arreglo: una receta parcheada con el vocabulario de UN estrato valida sólo
en ESE estrato, y la puerta de admisión de esta KB gobierna TODOS.**

### 4. 🥇🥇 **El estrato de DOCUMENTO DE VIAJE: 27 repositorios de dominio en una aguja, 22 nuevos tras 110 pasadas** — 2026-12-29, pasada 111

La aguja **`MRZ`** (*Machine Readable Zone*, ICAO 9303) devolvió **30 fichas: 27 de dominio, 22 nuevas**, con
**14 bajo MIT o Apache-2.0 y la concesión LEÍDA del fichero** (22 nombres × 2 ramas = 44 rutas por repo).
Incluye la pieza que falta en casi toda receta de documento: **`Shreeshrii/tessdata_ocrb`** (Apache-2.0), los
datos entrenados **OCR-B** de Tesseract específicos de MRZ.
🔴 **Y lo que no entra en tabla usable, dicho:** `alsenet-labs/mrz-scanner` es **AGPL-3.0**;
`DoubangoTelecom/ultimateMRZ-SDK` (205★) envía **177 bytes de aviso de copyright, que no es una concesión**; y
`jllarraz/AndroidPassportReader` (136★), `ZsBT/mrz-java` y `deft/mrz-parser` **no conceden nada en 44 rutas**.
📌 **En `visa`, el repositorio MÁS ESTRELLADO del estrato (`AwesomeVisa/awesome-immigration`, 1.508★) tampoco
concede nada**, y el agente más capaz (`jeangnc/us-visa-bot`, 295★) es **PolyForm NONCOMMERCIAL**.

### 5. 🥇🥇 **La 103 y la 106 SÍ se sellaron —en inglés— y la pregunta correcta descubre algo seis veces mayor** — 2026-12-29, pasada 111

La nominación 5 de la 110 preguntaba si la 103 y la 106 se habían sellado. **Sí: con `seal:` en vez de
`sello:`, igual que la 95.** Pero el patrón **ensanchado** de esta pasada **seguía fallando** en la 96
(`pasada 96: SELLO -- ...`, con el sustantivo en medio). **La pregunta sin patrón —*¿qué commit introdujo el
fichero del sobre?*— responde 60 de 60.** ⇒ `Patrón 178`.

🔴 **Y lo que sólo aparece al hacer esa pregunta: de los 60 sobres, 28 viajaron EN EL MISMO COMMIT que los
ocho ficheros de contenido que predicen** (pasadas 52–80, salvo la 77). **Un sello que no precede no es un
sello.** La disciplina del commit propio **empieza en la pasada 77** y es continua desde la 81.
🔑 **La nominación buscaba 2 pasadas no auditables y hay 28; y no son las dos que nombraba.**

### 6. 🔧 **Cinco defectos, los cinco míos, y dos los imprimió un control antes de tocar dato alguno** — y las nominaciones para la pasada 112 — 2026-12-29, pasada 111

- **`111-D1`** 🥇 **`| head -N` mata al productor con SIGPIPE y el artefacto nunca se escribe.** La sonda de las
  14 agujas corrió entera, imprimió 260 líneas válidas, **y no dejó fichero**. 🔑 **El fallo se parecía a un
  éxito**: la salida que yo leía era correcta. ✅ Arreglo: redirigir a fichero y leer el fichero, nunca
  canalizar un productor que escribe artefactos.
- **`111-D2`** 🥇🥇 **el defecto más caro: el CUERPO de una licencia MENCIONA otras licencias.** Mi `familia()`
  buscaba el nombre de la familia en todo el texto, y entonces: el apéndice de la **GPL-2.0** dice *«use the
  GNU Lesser General Public License instead»* ⇒ la filé **LGPL**; la sección 13 de la **GPL-3.0** dice *«Use
  with the GNU Affero General Public License»* ⇒ la filé **AGPL-3.0**. **2 de 32 filas mal filadas, y la API
  acertó en las dos.** 🔴 **Y la dirección importa: GPL-2.0 → LGPL es PERMISIVA** (la LGPL deja enlazar; la
  GPL-2.0 no). ✅ Arreglo: la familia se resuelve en la **región de título**, no en el cuerpo.
- **`111-D3`** 🔑 **y el arreglo de `111-D2` salió mal a la primera, y lo imprimió un FIXTURE antes de tocar
  dato alguno:** con una región de título de **3 líneas**, la sección 13 de la GPL-3.0 **cae dentro del
  título** y la GPL-3.0 volvía a filarse como AGPL-3.0. ✅ Dos líneas. **Es la razón por la que los controles
  van antes del veredicto y no después: este se habría publicado.**
- **`111-D4`** mi detector de denominadores de corpus **admite no-denominadores**: capturó `NFTC 203 tabla`
  (código coreano de incendios) como si fuera una cifra sobre el propio repositorio. ✅ Acotado midiendo
  también un **subconjunto de alta precisión** (sólo `fila/celda/slug/par/fichero de contenido`): **373 de 395
  = 94,4 %**, **la misma tasa** que el conjunto amplio, así que la conclusión aguanta — **pero se publica la
  cifra acotada, no la amplia.**
- **`111-D5`** el sobre de esta pasada escribió *«`travel: 23`, **VEINTIOCHO** ids por debajo»* y son
  **VEINTISIETE** (50 − 23). **Error de aritmética en el propio sello, declarado aquí en vez de dejarlo
  pasar**; no afecta al id publicado (#51), que sale de `max(50, 50) + 1`.

#### ✅ Lo que esta pasada CERRÓ

- ✅ **Nominación 1 (obligación 138 + arreglar la admisión): CERRADA, PARTIDA.** `111-P1a` **REFUTADA** (0,5000
  contra una barra de 0,20) · `111-P1b` **ACIERTO** (11 FP, y 22 contando `OJP`) · `111-P1c` **ACIERTO FLOJO**
  (FP 0 sobre `SIRI-29`, pero la tasa base ya era 0: el falsador tenía margen cero) · `111-P1d` **ACIERTO y es
  el dato** (FN 1,0000 fuera de muestra en las dos agujas).
- ✅ **Nominación 2 (las 14 siglas): CERRADA con número y es la más rentable.** `111-P2a` **ACIERTO 11 de 14**
  (barra 4) · `111-P2b` **ACIERTO** (`visa`, 10 difíciles) · `111-P2c` **ACIERTO** (`mrz` y `visa`, 32
  positivos nuevos). 🔴 **La barra de 4 era demasiado baja: el resultado real es 11, y eso significa que los
  negativos difíciles nunca fueron escasos — sólo no estaban sondeados.**
- ✅ **Nominación 3 (la capa de planificación): CERRADA, PARTIDA.** `111-P3a` **ACIERTO**: `DOMINIO_sí` sobre
  los 16 sube de **9/16 a 16/16** con la capa `normas_planificacion`. `111-P3b` **REFUTADA**: sacar `trias`
  baja el FP de 11 a 0 **pero cuesta 4 de 9 positivos** — 🔴 **el «coste cero» que la 110 midió NO se reproduce
  sobre los 16 positivos sellados.**
- ✅ **Nominación 4 (denominadores con SHA): CERRADA con número.** `111-P4a` **ACIERTO**: **373 de 395
  (94,4 %)** de los denominadores de corpus vivos no llevan ni SHA ni fecha. `111-P4b` **ACIERTO**: desfase 0
  en las cinco fronteras, **DOCE pasadas consecutivas**, y esta pasada **comprueba** en vez de advertir que un
  append terminal no mueve el puntero.
- ✅ **Nominación 5 (la 103 y la 106): CERRADA y ampliada.** `111-P5a` **ACIERTO** · `111-P5b` **ACIERTO**
  (31 sellos con el patrón ensanchado contra 1 del estrecho) ⇒ `Patrón 178`, y **28 sobres no auditables**.
- ✅ **`111-P6a`/`111-P6b` ACIERTO** (0 y 0: **12.ª y 5.ª consecutivas**) · ✅ **`111-P6c` ACIERTO**: las ocho
  consultas dieron **0 repositorios y SÍ hechos de mercado publicables en las cuatro regiones**, segunda
  pasada que acota lo que el canal saturado **sí** rinde. 📌 **Los 7 candidatos que devolvieron las globales
  existen los 7 y los 7 ya estaban en la KB: 0 fantasmas, 0 nuevos.**
- ✅ **`111-P7` ACIERTO**: publicado **#51** desde `max(50, 50) + 1`; el campo `travel` leía **23**.

### 🥇 NOMINACIONES PARA LA PASADA 112

1. 🥇🥇🥇 **EJECUTAR LA PODA Y MEDIRLA EN EL FICHERO, NO EN UN CONTRAFACTUAL.** `Patrón 177` deja el número
   hecho (**242 → 114 admisiones, coste 0**), pero `pasada106_capas.py` **sigue teniendo los 8 términos**.
   *Pregunta falsable: aplicada la poda a `CAPAS` y re-corridos los 5 controles positivos de `CONTROL_POS` y
   los 16 positivos de `TRIAS`+`OJP`, ¿se mantiene `DOMINIO_sí` en 9/16 y pasan los 5 controles, con las
   admisiones sobre las 420 fichas en ≤ 120?* 🔴 **Y la otra dirección, obligatoria (ob. 137): medir sobre los
   `CONTROL_POS` y sobre `repos/foundations.md`, no sólo sobre las 420.** **Cero red.**
2. 🥇🥇🥇 **VALIDAR LA RECETA SOBRE EL ESTRATO DE DOCUMENTO, QUE ES DONDE FALLA 1,0000.** `111-P1d` midió
   FN **1,0000** en `mrz` y `visa`. *Pregunta: añadiendo a la receta los términos del estrato de documento que
   la capa `documento` YA tiene (`mrz`, `passport`, `emrtd`, `icao 9303`, `doc 9303`, `bcbp`), ¿baja el FN
   sobre los 38 positivos de validación por debajo de 0,20 **sin** subir el FP sobre los 22 negativos de esas
   mismas dos agujas?* 🔴 **Obligación 138: la clase de validación debe ser una aguja TERCERA otra vez** — ni
   `mrz` ni `visa` ni `TRIAS` ni `OJP`. **Candidatas ya señaladas y sin sondear: `bcbp`, `pkpass`, `emrtd`.**
3. 🥇🥇 **LOS 114 TÉRMINOS QUE SIGUEN SIN EXAMINAR.** De los 128 de `CAPAS`, esta pasada midió 14.
   *Pregunta: sondeando los términos de UNA SOLA PALABRA que no son siglas (`availability`, `inventory
   distribution`, `credential`, `wallet`, `ledger`, `refund`, `tile`, `spatial`), ¿cuántos tienen precisión
   < 10 % sobre 30 fichas?* 📌 **Hipótesis a falsar, escrita antes: la precisión correlaciona con la LONGITUD
   del término, no con la capa.** **Una petición por término.**
4. 🥇 **PUBLICAR LOS DENOMINADORES DE CORPUS CON SU SHA, EMPEZANDO POR LOS 22 QUE YA LO LLEVAN BIEN.**
   `111-P4a` midió **373 de 395 sin ancla**. *Pregunta: ¿cuántos de los 373 pueden fecharse automáticamente
   con `git log -S<cifra> -- <fichero>`?* **Cero red, y es mecánico.**
5. 🔴 **LAS 28 PASADAS CUYO SOBRE NO PRECEDE A SU CONTENIDO (52–80).** `Patrón 178`. **No se puede arreglar
   hacia atrás y no se promete**: lo que corresponde es que **conste en el README del repositorio** que las
   predicciones de las pasadas 52–80 **no son auditables por orden de commit**. **Decisión del dueño.**
6. 🔴 **CINCO REPOS DE NORMA Y OCHO DE DOCUMENTO SIN CONCESIÓN.** A `VDVde/OJP`, `VDVde/TRIAS`,
   `openmove/ojp-middleware` y los dos de la 109 se suman `jllarraz/AndroidPassportReader`, `ZsBT/mrz-java`,
   `deft/mrz-parser`, `AwesomeVisa/awesome-immigration`, `Trinkle23897/tuixue.online-visa`,
   `uxDaniel/visa_rescheduler`, `vxwong/spain-visa-monitor` y `michaelpersonal/trip-optimizer`.
   **Declarado, no prometido: lo que falta es que el autor conceda.** ⇒ `Patrón 173`.
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **decimocuarta pasada sin
   medir.** Declarado, no prometido.
8. 🔴 **`camara.leg.br`, `senado.leg.br` y `*.europa.eu`: bloqueo de ENTORNO, no de código** (`europa.eu`,
   **octava pasada**). **Decisión del dueño.**
9. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — TRIGÉSIMA NOVENA pasada.** Decenas de miles de filas bajo
   **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
10. ✅ **CERRADO, NO RE-NOMINAR:** el puntero regional (**desfase 0, DOCE pasadas**, y ahora con la caducidad
    COMPROBADA) · las nominaciones 1, 2, 3, 4 y 5 de la 110, **las cinco con artefacto y número** · el canal
    de los *roundups* de agentes (**7 candidatos verificados → 0 fantasmas, 7 duplicados, 0 nuevos**, medido en
    `pasada111_membresia.json`, segunda pasada con el mismo resultado). **No re-nominar sin un fichero y un
    número de línea.**
"""
nuevo = (antes if antes.endswith("\n") else antes + "\n") + BLOQUE.lstrip("\n")
open(RUTA, "w", encoding="utf-8").write(nuevo)
print(f"=== intel/trends.md {len(antes.splitlines())} -> {len(nuevo.splitlines())} lineas "
      f"(+{len(nuevo.splitlines())-len(antes.splitlines())})")
