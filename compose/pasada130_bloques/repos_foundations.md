
## Pasada 130 (2026-12-30) — `transitous` corregido en firme: son ONCE licencias, no dos, y quien enlace su código hereda `AGPL-3.0-or-later`

La 129 publicó que `public-transport/transitous` *«concede por REUSE — datos CC0 y código AGPL»*.
**Medido esta pasada sobre un clon `--depth 1` (`bb06ab3`, 2026-12-30T01:39+01:00, 460 ficheros
versionados), la fila se queda corta en todo lo que importa.**

| Lo que la 129 publicó | Lo que mide el clon | Consecuencia |
|---|---|---|
| «datos CC0 y código AGPL» — **2 licencias** | **`LICENSES/` contiene 11 ficheros**: `AGPL-3.0-only`, `AGPL-3.0-or-later`, `Apache-2.0`, `BSD-2-Clause`, `CC-BY-NC-ND-4.0`, `CC-BY-SA-4.0`, `CC0-1.0`, `GPL-2.0-or-later`, `GPL-3.0-or-later`, `LGPL-2.0-or-later`, `MIT` | 🔴 **Hay un `CC-BY-NC-ND-4.0` dentro — NO COMERCIAL y SIN DERIVADAS.** Un estudio que clone el repo entero se lleva ese fichero |
| AGPL, sin variante | **160 de 163 cabeceras `SPDX-License-Identifier` que nombran AGPL dicen `-or-later`** (98,2 %); **3 dicen `-only`** | **Quien enlace el código hereda `AGPL-3.0-or-later`**: puede cumplir con la AGPL-3.0 **o con cualquier versión posterior** |
| — | **Las 3 de `-only` son `website/static/images/apps/{cartes,traewelling,transportia}.svg.license` y `.png.license`** | 🥇 **No es código: son los ficheros «sidecar» de los LOGOS de tres apps de terceros.** La variante estricta no afecta a una sola línea de software |

🔑 **La nominación 4 de la 129 preguntaba *«el directorio publica una variante y las cabeceras dicen
la otra»*, y la premisa estaba cambiada: el directorio publica LAS DOS, que bajo REUSE es exactamente
lo correcto, porque tres ficheros son de verdad `-only`.** `130-P4`: **ACIERTO** (bar: > 50 % dicen
`-or-later`; medido 98,2 %). **Nominación 4 CERRADA.**

🔴 **`130-D6`, cazado antes de publicar la cifra: contar «cabeceras AGPL» sin separar código de
activos habría sacado una conclusión sobre la licencia del CÓDIGO a partir de metadatos de IMÁGENES.**
Son 3 de 163 — bastaba para escribir *«hay ficheros bajo la variante estricta»* y dejar al lector
creyendo que afectan al software. **Y un token espurio (`CC0-1.0\n\n')`) demostró que un `grep` de
identificadores SPDX también admite CADENAS DENTRO DEL CÓDIGO FUENTE, no sólo cabeceras.**

### 🔴 El canal REUSE, barrido sobre toda la KB: `transitous` está SOLO

`130-P2` (nominación 2) barrió los **97 repositorios** que esta KB publica con celda de ausencia
(«sin fichero», «sin concesión localizable», `familia: None`, `UNKNOWN`, «404 en las N grafías»)
contra **`REUSE.toml` · `.reuse/dep5` · 4 rutas de `LICENSES/`, en `main` y en `master`**:
**1.158 peticiones, 97 repositorios, y exactamente UN repositorio con artefacto REUSE — `transitous`,
el ya declarado.** **REFUTADA. La nominación 2 estaba sobredimensionada.**
🔑 **Y se publica con el denominador delante, porque un cero con denominador es un hallazgo y un
«no se encontró» sin denominador es silencio disfrazado de cobertura.**

🔴 **`130-D3` — y el barrido se midió a sí mismo mal, en la pasada que medía un canal de DIRECTORIO.**
El barrido probó **4 nombres** bajo `LICENSES/` y encontró 4 en `transitous`; **el clon enseñó que
hay 11**. **Una lista fija de nombres de fichero NO es una enumeración de un directorio**, y `raw` no
sabe listar: la única forma de contar los 11 fue clonar. ⇒ `Patrón 258`. **La cifra de `130-P2` (0
nuevos de 97) NO cambia** —ninguno de los 97 sirvió ni `REUSE.toml` ni `.reuse/dep5`, que son el
manifiesto y no dependen de la lista— **pero cualquier repo que tuviera sólo `LICENSES/ISC.txt` se
habría contado como ausencia.** Queda nominado.

### Un matiz del manifiesto que la 129 no separó

`REUSE.toml` de `transitous` mide **807 B** y el lector devuelve **`familia: None, CONCEDE: false`**
sobre él. **Es correcto: el manifiesto NO es una concesión** — reparte rutas a identificadores
(`feeds/**.json` → `CC0-1.0`, `website/data/*.json` → `CC0-1.0`, …). **Quien concede son los 11
ficheros de `LICENSES/`.** 🔑 **Por eso el campo `license` de la API devuelve `null` aquí y no miente:
no hay un fichero de concesión en la raíz que mirar. No ve el canal.**
