
## Pasada 131 (2026-12-30) — patrones 261-264 y recetas P131-1..3

> **Serie de ruido #71.** Todos los repos citados fueron verificados esta pasada por
> `ls-remote --symref` + lectura del fichero de concesión en 15 grafías.

### Patrón 261 — un arreglo de clasificador probado sobre textos canónicos no dice nada del corpus

`131-P1`: la bandera `re.I` recupera **3 de 4 familias** sobre los 24 textos canónicos de SPDX y
**0 de 63 repositorios** del corpus real. **Las dos cifras son correctas y miden cosas distintas.**
⇒ **Antes de invertir otra pasada en el lector, cuéntese cuántas filas del corpus están en la clase
que el arreglo toca.** Cinco pasadas de esta KB arreglaron un fallo que su propio corpus no ejercita.

### Patrón 262 — un prefijo de 12 hex no es una huella, aunque verifique

Las celdas de esta KB publican `6d489af62926`. **Casa** con
`sha256(CC0-1.0 menos el salto final)`. **Pero 0 de 20 celdas publican el digest completo y los ocho
ficheros de contenido no contienen ni una sola huella de 64 hex.** ⇒ **Decídase y dígase: o se
escribe el `sha256` entero, o se le llama «prefijo» y se dice de qué.** Un patrón laxo
(`[0-9a-f]{12,64}`) hace pasar lo segundo por lo primero (`131-D3`).

### Patrón 263 — priorícese por frecuencia en el corpus, no por número de familias tocadas

De las 4 familias que no concedían, el arreglo toca 3 (`EPL-2.0`, `BUSL-1.1`, `Elastic-2.0`) y deja
la cuarta: **`ODbL-1.0`, que es la licencia del dato de OpenStreetMap** — la capa sobre la que se
apoyan `graphhopper`, `photon`, `valhalla`, `motis` y `openrouteservice` en `repos/foundations.md`.
⇒ **«3 de 4» suena a casi resuelto y deja sin resolver el 100 % de lo que esta KB usa.**

### Patrón 264 — una cadena con forma de slug no es evidencia de un slug

`GPL/LGPL` casa `[A-Za-z0-9._-]+/[A-Za-z0-9._-]+` perfectamente y entró en la población de ausencia
desde **prosa** (`repos/foundations.md:5466`). **Un par de familias de licencia con barra
(`GPL/LGPL`, `MIT/X11`, `AGPL/Commercial`) es tipográficamente idéntico a `owner/repo`.**
⇒ **Exclúyase por VOCABULARIO (lista de identificadores SPDX), nunca por patrón, e imprímase el
superviviente ambiguo para auditoría** — un repositorio puede legítimamente llamarse así.

---

### 🧪 Receta P131-1 — nombrar la familia por el verbo, y desambiguar BSD por la tercera cláusula

**Problema:** `BSD-2-Clause`, `BSD-3-Clause` y `Unlicense` **no contienen su propio nombre**, así que
`familia()` devuelve `None` y esta KB lo archiva como *«sin concesión localizable»* (`Patrón 257`).

**Piezas:** `compose/lector_concesion_v4.py` (el lector en producción) +
`compose/pasada131_familia_verbo.py` (el arreglo, medido) + `compose/pasada130_spdx/` (los 24 textos).

**Cómo se enchufa** — `familia_v5()` llama primero a `familia()` de v4 y **sólo si devuelve `None`**
resuelve por verbo:

```python
NO_ENDOSO = (r'[Nn]either the name of .{0,120}?nor the names of its contributors '
             r'may be used to endorse')
VERBO_FAMILIA = [
 ("Unlicense", r'free and unencumbered software released into the public domain'),
 ("BSD",       r'Redistribution and use in source and binary forms.{0,200}?are permitted'),
]
def familia_por_verbo(txt):
    for nom, pat in VERBO_FAMILIA:
        if re.search(pat, txt, re.S | re.I):
            if nom == "BSD":                      # 🔴 el verbo NO distingue 2 de 3 clausulas
                return ("BSD-3" if re.search(NO_ENDOSO, txt, re.S) else "BSD-2"), "VERBO"
            return nom, "VERBO"
    return None, "NINGUNO"
```

🔴 **El paso que no se puede saltar:** `BSD-2` y `BSD-3` **comparten el verbo palabra por palabra**.
Si se resuelve sólo por verbo se obtiene una familia ambigua y el bar se cumple a medias.
**El discriminante es la cláusula de no-endoso.**

**Medido:** 3 de 3 recuperadas · **0 falsos positivos sobre los otros 21** · `familia_v5()` no
devuelve `None` para ninguno de los 24. **Cero red.**
**Control obligatorio antes de aceptar cualquier verbo nuevo:** correrlo contra los 24 y exigir que
**no pise ninguna familia que v4 ya resolvía** (`FALSOS_POSITIVOS_sobre_las_que_v4_ya_resolvia` = 0).

---

### 🧪 Receta P131-2 — el agente que puede devolver la decisión a un humano, y por qué sirve para cuatro regiones a la vez

**Problema:** cuatro regiones exigen lo mismo con cuatro nombres distintos — **transparencia**
(UE, art. 50 del Reglamento 2024/1689, **exigible desde el 2026-08-02**, multa hasta el **3 %** de
facturación global), **revisión** (Brasil, **art. 20 LGPD**), **oposición** (México, **art. 26
fr. II LFPDPPP**, en vigor desde el **2025-03-21**) y **explicabilidad** (Corea, `AI Basic Act`).
**Ninguna pide explicar el modelo. Todas piden que la decisión automática tenga salida humana.**

**Las tres piezas, y son tres y no más:**

1. **Declaración en el turno de habla.** El agente dice que es un agente **en el mensaje en que
   habla**, no en los términos del servicio. Es requisito de **producto**, no de legal.
2. **Traza de qué decidió solo.** Por cada decisión: entrada, regla o modelo aplicado, salida, y
   **si hubo intervención humana**. 🔴 **El campo que decide el cumplimiento es booleano
   — `intervencion_humana: true|false` —** porque tanto el art. 20 brasileño como el art. 26 fr. II
   mexicano muerden **sólo** sobre decisiones tomadas **únicamente** por la máquina.
3. **Ruta de escalado.** Un camino real a una persona, con la traza adjunta.

**Dónde se enchufa en el stack ya publicado por esta KB:** entre la **plataforma vertical que ya
opera** ([`Kamra-PMS/kamra-pms`](https://github.com/Kamra-PMS/kamra-pms), Apache-2.0, rama
`develop`) y el **agente de cara al viajero**. La traza es un libro de eventos: para eso esta KB ya
midió que **los motores de libro embebibles son permisivos 6/6**, encabezados por
[`tigerbeetle/tigerbeetle`](https://github.com/tigerbeetle/tigerbeetle) (Apache-2.0) — **y la regla
sigue siendo *embebé un motor permisivo, no forkees la aplicación*.**

🔴 **Lo que NO conviene prometer:** que esto «cumple el AI Act». El art. 50 es **transparencia**, y
hay más artículos. **Lo que sí se puede afirmar y defender: el agente revela su naturaleza, registra
las decisiones que tomó sin humano, y sabe entregárselas a una persona.**

---

### 🧪 Receta P131-3 — leer una concesión sin creerle a ningún badge

**El orden importa y cada paso evita un error que esta KB ya cometió:**

1. **Resolver la rama por defecto** con `git ls-remote --symref <url> HEAD` **ANTES** de pedir
   fichero (`Receta P123-2`). **`aiconec/garp-hotel` da AGPL-3.0 en `main` y Apache-2.0 en
   `develop`: una licencia sin rama no es una licencia.**
2. **Barrer 15 grafías**, no 4: `LICENSE`, `LICENSE.md`, `LICENSE.txt`, **`LICENCE`** (británica),
   `LICENCE.md`, `LICENCE.txt`, **`COPYING`**, `COPYING.txt`, `LICENSE-MIT`, `LICENSE-APACHE`,
   y las variantes en minúscula. **Esta pasada la tercera grafía salvó a
   `ran-net/hotel-booking-assistant`, que sirve `LICENSE.txt`.**
3. **Leer el FICHERO ENTERO**, no la cabecera. **`letsfg/LetsFG` trae MIT íntegro + un
   `COMMERCIAL USE ADDENDUM` que pide el 1 % de cada reserva** (`Patrón 259`); **`open-mercato`
   trae core MIT y cuatro módulos con licencia comercial.** 🔑 **Éste es el único paso no
   automatizable.**
4. **Si no hay fichero, probar el README** — es un **cuarto canal de declaración** real.
   **Esta pasada lo probó sobre `FloatTrip` (85★) y `nbellocam/travel-agent`: los dos READMEs se
   sirven y ninguno menciona licencia ⇒ ausencia MEDIDA en los dos canales.**
5. **No usar `curl` contra `github.com/<slug>` para nada:** devuelve **403 para todo** desde esta
   sesión (`131-D2`). **No distingue vivo de inexistente.**
6. **No creerle al campo `license` de la API:** falló sobre un MIT íntegro (`NOASSERTION`) y sobre un
   repositorio REUSE (`null`). **Es aserción de tercero.**

**Control de cierre, siempre:** `python3 compose/lector_concesion_v4.py --autotest` debe imprimir
**PASAN** (MIT íntegro **CONCEDE**; `NOTICE` de Apache **NO CONCEDE**) **o no se publica una cifra.**
