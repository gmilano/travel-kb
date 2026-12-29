#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Patrones 209-212 de la pasada 117 (travel) -> compose/patterns.md (APPEND al EOF). CERO RED.
Serie medida en codigo: maximo 208 => el siguiente es 209 (116-D4: `Patr[oó]n` NO coincide
con `Patrón`; el operador correcto es `Patr.{0,4}n`)."""
import json, re, os
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA = os.path.join(RAIZ, "compose/patterns.md")

BLOQUE = """

## Patrón 209 — `UNLICENSED` no es `Unlicense`: la convención del empaquetador INVIERTE el significado

**Qué pasó, y es un defecto propio medido en la pasada 117 (`117-D1`):** un lector de concesiones
resolvía la cadena **`UNLICENSED`** de un manifiesto a la familia **`Unlicense`**, porque la regex
`r'Unlicense|CC0|public domain'` casa la subcadena.

| Cadena declarada | Qué significa de verdad | A qué resolvía mi lector |
|---|---|---|
| `"license": "UNLICENSED"` (npm) · `license = "UNLICENSED"` (Cargo) | 🔴 **NINGUNA CONCESIÓN. Es la marca convencional de «propietario, no lo uses».** | ✅ `Unlicense` |
| `Unlicense` / `UNLICENSE` (fichero) | ✅ **Dedicación al dominio público: permiso MÁXIMO.** | ✅ `Unlicense` |

🔑 **Son respuestas OPUESTAS y el error va en dirección PERMISIVA, que es la que cuesta un
entregable.** Caso real: `contextsprite/plugin-transitous`, `main/Cargo.toml:5` ⇒
`license = "UNLICENSED"`, contado como recuperación permisiva hasta que se abrió el fichero.

**La receta, y es de tres líneas:**

```python
# MAL: la subcadena gana antes de que la cadena exacta tenga ocasión
if re.search(r'Unlicense|CC0|public domain', d, re.I): return "Unlicense"

# BIEN: resolver la cadena EXACTA de "no concede" ANTES que cualquier familia
if re.fullmatch(r'UNLICENSED', d, re.I):          return "SIN CONCESION (UNLICENSED)"
if re.search(r'\\bUnlicense\\b|CC0|public domain', d, re.I): return "Unlicense"
```

1. **En un manifiesto, resuelve primero las cadenas que NIEGAN**: `UNLICENSED`, `SEE LICENSE IN ...`,
   `proprietary`, `""`. Sólo después busca familias.
2. **Usa `fullmatch` o `\\b...\\b` para toda familia cuyo nombre sea subcadena de otra cosa.**
   `Unlicense` ⊂ `UNLICENSED`, `GPL` ⊂ `LGPL` ⊂ `AGPL`, `MIT` ⊂ `MIT-0` y ⊂ `SUBMITTED`.
3. **Control del operador en los DOS sentidos, con la pareja completa**: `UNLICENSED` debe dar «no
   concede» y `Unlicense` debe dar «dominio público», **en la misma tabla de pruebas**. Un control
   que sólo prueba el positivo no ve esta clase de error.

📌 **Y la regla de publicación: cuando el arreglo cambia un número ya medido, se publican los DOS
números y se dice si el veredicto cambia.** En la 117: **9 → 8 recuperados, 13,8 % → 12,3 %, y el
veredicto NO cambió (REFUTADA las dos veces)** — decirlo es lo que distingue un arreglo de un ajuste.

## Patrón 210 — El canal de empaquetado se mide POR LENGUAJE, nunca en bloque

**Medido en la 117 sobre un censo CERRADO de 65 slugs, 62 rutas cada uno (4030 rutas, 0 errores de
transporte):** de los cinco canales de manifiesto añadidos, **sólo dos produjeron una familia**.

| Canal | Lenguaje | Recuperaciones | Lectura |
|---|---|---|---|
| `package.json` | JS / TS | **3** | el que más rinde: la clave `license` es obligatoria de facto en npm |
| `pyproject.toml` | Python | **2** | rinde, pero la forma varía (`"MIT"`, `{ text = "MIT" }`, `{ file = ... }`) y hay que parsear las tres |
| `DESCRIPTION` | R | **0** | 🔴 **cero — y es el canal que la pasada anterior hizo titular** |
| `pom.xml` | Java | **0** | cero |
| `Cargo.toml` | Rust | **0 permisivas** | **1 declaración, y era `UNLICENSED`** ⇒ `Patrón 209` |

🔑 **La lección no es «añade canales»: es que el rendimiento de un canal es una propiedad del
LENGUAJE del repositorio, y un hallazgo en una muestra de tres paquetes de R no predice nada sobre un
censo mayoritariamente JS.** 📌 **Antes de añadir un canal, mira la distribución de lenguajes del
conjunto; si no la miras, estás pagando 2 rutas por slug por cada lenguaje que tu conjunto no tiene.**

**La receta:**

```
1. Agrupa el conjunto por `language` (viene gratis en search/repositories).
2. Sondea el manifiesto del lenguaje de CADA grupo, no los cinco a todos.
3. Publica el rendimiento POR CANAL, no el agregado: «5 canales, 12,3 %» esconde que
   dos canales hicieron el 100 % del trabajo y tres no hicieron nada.
```

🔴 **Y el corolario que corrige a la pasada anterior: el fichero de PARÁMETROS DE PLANTILLA
(`YEAR:` / `COPYRIGHT HOLDER:`) apareció CERO veces en los 65.** Era real en los tres paquetes de R
donde se halló y **no es una clase del corpus**. **Un patrón confirmado en una muestra y refutado en
el censo sigue sirviendo para esa muestra y deja de ser una regla.**

## Patrón 211 — Tres canales, tres respuestas a «¿existe este repositorio?», y el 422 MIENTE

**Medido en la 117, con el control del operador corrido antes del juicio** (slug fabricado ⇒ falla;
slug conocido ⇒ pasa):

| Slug | `search/repositories` | `git ls-remote` | `raw.githubusercontent.com` | Verdad |
|---|---|---|---|---|
| `yealexchen/flyai` | 🔴 **422** *«the resources do not exist»* | ✅ vivo | ✅ 200 | **EXISTE** |
| `danatoku/travelcrm-suite` | 🔴 **422** *«do not exist»* | ✅ vivo | ✅ 200 | **EXISTE** |
| `pydevcasts/travelai` | 🔴 **422** | 🔴 falla | — | **NO existe** |

🔑 **El mismo código 422, con el mismo texto «no existen», cubre los dos casos opuestos.** El índice
de búsqueda no sigue todos los repositorios; `ls-remote` pregunta al repositorio.

**La receta, por orden de coste:**

```
1. ¿Existe?        -> git ls-remote https://github.com/<slug> HEAD     (NUNCA https://github.com/<slug>,
                                                                        que da 403 uniforme y parece muerto)
2. ¿Qué contiene?  -> raw.githubusercontent.com/<slug>/<rama>/<fichero>
3. Metadatos       -> search/repositories  <- ÚLTIMO, y su silencio NO es evidencia
```

📌 **Regla de redacción: «`search/repositories` no lo devuelve» NO se escribe como «no existe».**
Se escribe como **«no está en el índice de búsqueda»**, y se resuelve con una línea de `ls-remote`.
🔴 **Y al revés: que una búsqueda WEB devuelva un enlace a `github.com/<slug>` tampoco prueba que
exista** — `pydevcasts/travelai` llegó así y falla en `ls-remote`. **Ningún canal basta solo.**

## Patrón 212 — El hueco se busca por la CLASE DE ARTEFACTO, no sólo por el nombre del mensaje

**`Patrón 203` enseñó a buscar por el nombre del MENSAJE y no por el de la familia. La 117 encuentra
el límite de esa regla: acertar el nombre no basta si se busca en la clase de artefacto equivocada.**

**Qué pasó:** cinco pasadas buscaron los capítulos 4 y 5 de SSIM (`SSM`/`ASM`, los mensajes de
CAMBIO) **dentro de los parsers de SSIM** y concluyeron, correctamente, que **ninguno los
implementa** (`Patrón 208`). La 117 preguntó por la aguja `IATA SSM message` y los encontró —
**en un lector de mensajes Type B de teletipo**, que no es un parser de SSIM:

```
CLASE BUSCADA (5 pasadas):  "parser de SSIM"  -> lee el FICHERO de horario (cap. 6/7)   => 0 de 5 implementan SSM
CLASE REAL:                 "lector Type B"   -> lee el MENSAJE de teletipo (SSM, MVT)  => felixsastre/typeb-reader (MIT)
```

🔑 **La foto y el cambio del horario viven en artefactos distintos porque viajan por canales
distintos: el horario es un FICHERO que se carga; el cambio es un MENSAJE que se recibe.** Ningún
parser de ficheros iba a implementar nunca un lector de mensajes, por bien nombrada que estuviera la
consulta.

**La receta, que se suma a la de `Patrón 203`:**

1. **Nombra el MENSAJE** (`Patrón 203`) — `SSM`, `ASM`, `SKDUPD`, `MVT`.
2. 🥇 **Y nombra también el TRANSPORTE o el FORMATO del artefacto que lo lleva**: *teletipo*,
   *Type B*, *EDIFACT*, *fichero plano*, *webhook*. **Un hueco que sobrevive a dos nombres de mensaje
   suele ser un error de CLASE, no de nombre.**
3. **Antes de escribir «no existe», pregúntate por qué canal llega el dato.** Si la respuesta es «por
   un canal distinto del que estoy buscando», la búsqueda está mal planteada aunque la palabra sea
   correcta.

**Y el entregable que sale de aplicarlo, con la reserva del propio autor al lado:**

```
[SSM / ASM]  mensajes de CAMBIO de horario aéreo  (teletipo Type B)
      ↓   ✅ EXISTE, MIT, gramática en ficheros HCL
   felixsastre/typeb-reader (Go) · felixsastre/typeb-reader-ex (Elixir)
      ↓   🔴 RESERVA 1: "prueba de concepto, no preparada para producción" (del README)
      ↓   🔴 RESERVA 2: validado SÓLO con mensajes inventados; 0 ★
      ↓   ✅ VENTAJA: añadir un tipo de mensaje = añadir un fichero de gramática
   [horario vivo, con sus cambios aplicados]
      ↓
   Gna.Iata / iata-ssim (cap. 6/7, la FOTO)  <- aquí ya es terreno conocido de esta KB
```

📌 **Cómo se dice en la propuesta:** *«la gramática del mensaje de cambio ya está escrita y es MIT; lo
que el estudio entrega no es implementarla, es endurecerla y certificarla contra tráfico real.»*
🔑 **Eso convierte un hueco de cinco pasadas en una partida de trabajo con alcance acotado, que es lo
que un hueco bien medido debe producir.**
"""

previo = open(RUTA, encoding="utf-8").read()
RE_PAT = re.compile(r'Patr.{0,4}n\s+(\d+)')
maximo = max(int(x) for x in RE_PAT.findall(previo))
print(f"=== serie de patrones en patterns.md: máximo {maximo} ⇒ el siguiente es {maximo+1}")
assert maximo == 208, f"ABORTA: se esperaba máximo 208, hay {maximo}"
assert BLOQUE not in previo, "ABORTA: el bloque ya está"
for n in (209, 210, 211, 212):
    assert not re.search(r'^## Patrón %d\b' % n, previo, re.M), f"ABORTA: Patrón {n} ya existe"
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
rel = open(RUTA, encoding="utf-8").read()
assert rel.startswith(previo), "ABORTA: no es append puro"
nuevas = [n for n in (209,210,211,212) if re.search(r'^## Patrón %d\b' % n, rel, re.M)]
res = {"maximo_antes": maximo, "patrones_nuevos": nuevas,
       "maximo_despues": max(int(x) for x in RE_PAT.findall(rel)),
       "lineas_antes": len(previo.splitlines()), "lineas_despues": len(rel.splitlines()),
       "append_puro": True}
assert nuevas == [209,210,211,212], f"ABORTA: faltan patrones: {nuevas}"
json.dump(res, open(os.path.join(RAIZ,"compose/pasada117_insercion_patrones.json"),"w",
                    encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
