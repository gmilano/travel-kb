#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""intel/trends.md -- pasada 116 (travel). APPEND al EOF con la convencion MEDIDA:
`## Added YYYY-MM-DD (pasada NN) -- titular`, subsecciones `### n.` numeradas, y al
final `### NOMINACIONES PARA LA PASADA NN+1`. CERO RED."""
import json, re

BLOQUE = """

## Added 2026-12-29 (pasada 116) — más de la mitad de lo que la API archiva como `NOASSERTION` lleva concesión permisiva en el fichero, el puente EDIFACT que la 115 declaró inexistente lo publica la propia UIC, y la tasa base de captura se invirtió porque medía la cesta de agujas

### 1. 🥇🥇🥇 **Un veredicto sellado que cambió de signo al arreglar MI instrumento: 35,3 % → 52,9 %** — 2026-12-29, pasada 116

`116-P2` selló *«de los slugs con `license.spdx_id = NOASSERTION`, **≥ 40 %** publica un fichero que
resuelve a familia permisiva»*. Primera medida sobre 34 slugs: **35,3 % ⇒ REFUTADA**. **18 de 34
filas volvieron con fichero y sin familia**, y abrir esos ficheros dio la causa: **mi lector exigía
la forma LARGA de Apache-2.0** (`Version 2.0, January 2004`, que sólo está en el texto de 11 kB) **y
rechazaba la forma CORTA, que es la que la propia ASF manda poner** (`OneBusAway/*`, `CUTR-at-USF/*`,
`geotrellis-transit`, `polastre/united`). **Corregido: 18 de 34 = 52,9 % ⇒ ACIERTO.**

🔑 **El valor no es la cota cumplida: es que el veredicto dependía de mi tabla y no del mundo, y el
error infracontaba lo permisivo.** 📌 **Respuesta a la nominación 4 de la 115, literal: la fracción
es 52,9 % y SÍ, esta KB ha estado descartando software usable.** ⇒ `Patrón 204`.

### 2. 🥇🥇🥇 **Un quinto canal de declaración: el manifiesto del empaquetador** — 2026-12-29, pasada 116

Tres filas traían un `LICENSE` de **34 bytes** con `YEAR:` y `COPYRIGHT HOLDER:` y nada más —el
fichero de **parámetros de la plantilla**, que no contiene otorgamiento— mientras su `DESCRIPTION`
declaraba **`License: MIT + file LICENSE`**: `ipea/gtfs2gps`, `ipea/gtfstools`, `r-transit/gtfsio`.
🔴 **Un barrido de 52 rutas sobre NOMBRES DE FICHERO es estructuralmente incapaz de hallarlo.**
🔑 **Los tres son del `Ipea`, el instituto federal brasileño: el software más relevante para LATAM de
todo el corpus era el que más probabilidades tenía de quedar archivado como «sin concesión», y por la
convención de empaquetado de R, no por nada que hiciera su autor.** Explica además los dos casos que
la 115 dejó abiertos (`ipea/r5r`, `mapnificent/mapnificent`). ⇒ `Patrón 206`.

### 3. 🥇🥇 **El puente `EDIFACT → norma global` existe, lo publica la UIC, y el hueco era de NOMBRE** — 2026-12-29, pasada 116

La 115 cerró el censo con *«EDIFACT/PADIS → NDC: 1 candidato, `padis ndc converter` ⇒ `total_count`
0»*. La aguja **`SKDUPD`** —el nombre del MENSAJE— devuelve en el primer resultado
**`UICrail/EDIFACT_to_GTFS_with_attributes`**, conversor **bidireccional SKDUPD ↔ GTFS** de la cuenta
propia de la UIC. **Doble error de nomenclatura: se buscó el nombre del SUBCONJUNTO (`PADIS`) y la
norma de destino EQUIVOCADA (`NDC` en vez de `GTFS`).**
🔴 **Y la conclusión OPERATIVA de la 115 sobrevive entera, por tres bloqueos medidos:** sin concesión
en 52 rutas; **`pip install merits` ⇒ PyPI `404`**; 1★ y un solo push. ⇒ `Patrón 203`.

### 4. 🥇🥇 **El estrato `railML`: 115 pasadas sin publicar, y la autoridad que mantiene la norma es la que no concede** — 2026-12-29, pasada 116

`railML` dio **30 fuertes de 30** sobre `total_count` **46**. De **16** sondeados con la concesión
leída: **7 permisivos** (4 MIT + 3 Apache-2.0 con el mismo fichero de 11 357 B), **3 copyleft/EUPL**,
**6 sin concesión en 52 rutas** — **dos de ellos de `trafikverket`, la administración ferroviaria
sueca**, uno con push del **2026-12-10**. ⇒ `Patrón 173`, **octava pasada**, marcador **3 a 5**.
📌 **Lo usable lo publican el integrador y el individuo; quien mantiene la norma publica y no otorga.**

### 5. 🥇 **`UICrail` entera: 26 repositorios, cero permisivos, 16 bajo una licencia de CONTENIDO** — 2026-12-29, pasada 116

16 × `CC-BY-SA-4.0` (leído del fichero: `SemanticRSM`, `main/LICENSE`, **20 139 B**,
*«Attribution-ShareAlike 4.0 International»*), 2 × EUPL-1.2, 6 sin concesión, 1 `NOASSERTION`,
**0 MIT/Apache/BSD/ISC**. 🔴 **`CC-BY-SA-4.0` no es licencia de software: es de contenido y lleva
ShareAlike, y cubre ONTOLOGÍAS —el artefacto que un estudio embebe en el modelo del cliente.**
🔑 **La misma UIC concede Apache-2.0 en OSDM, ShareAlike en sus ontologías y nada en su conversor ⇒
el marcador de `Patrón 173` va POR REPOSITORIO.** ⇒ `Patrón 205`.

### 6. 🥇 **La tasa base de captura se invirtió: medía la cesta de agujas, no el canal** — 2026-12-29, pasada 116

El sobre re-derivó de las pasadas 112–115 *«una aguja capta» = **20,9 %***, y por tanto una
mayoritaria *«ninguna capta» = 7,91 de 10*. **Captaron 7 de 10** y la mayoritaria sellada acertó
**3 de 10**. 🔴 **Causa mía y declarada: las diez agujas se eligieron por ABANICO de `total_count`
(de 1 a 2004) y eso seleccionó NORMAS CON NOMBRE PROPIO, no una muestra comparable.**
🔑 **Tres pasadas concluyeron «el descubrimiento por token no tiene predictor» comparando contra una
mayoritaria del 21 %; con otra regla de selección la mayoritaria es del 70 % y el empate cambia de
signo. No medían predictores: medían su propia cesta.** ⇒ `Patrón 207`.

### 7. 🥇 **Los cinco parsers de SSIM cubren la FOTO del horario; el CAMBIO no lo cubre ninguno** — 2026-12-29, pasada 116

`116-P4` (cota `≥ 3 de 5`) salió **4 de 5**: declaran capítulo o tipos de registro `Gna.Iata`
(**cap. 6 y 7**, y es el único que **escribe**), `iata-ssim` (**cap. 7**; 4/5/6 *«coming soon»*),
`rusty-ssim` (**registros 2/3/4**) y `ssimparser` (**cap. 7**); `ezzaze/ssim-parser` no nombra
ninguno. 🔑 **Los capítulos 4 y 5 —`SSM` y `ASM`, los mensajes de CAMBIO— no están implementados en
ninguno.** 📌 **Con abierto se CARGA un horario aéreo; no se PROCESAN sus actualizaciones, y un
horario sin mensajes de cambio envejece en días: ahí está el entregable, y ya tiene número de
capítulo.** 🔴 **`iata-ssim` declara ser «en gran parte GENERADO POR AI» y estar validado contra la
edición de MARZO DE 2012**, pidiendo una más reciente. ⇒ `Patrón 208`.

### 8. 🔧 **Ocho defectos, los ocho míos, y el primero se cometió DENTRO del sobre** — 2026-12-29, pasada 116

**`116-D1`** mi operador de serie de ruido se autotituló «ESTRICTO» siendo **más laxo que el laxo de
la 115** (235 lecturas / máx. `#1901` contra 91 / `#54`): la regla de flota aplicada tal cual habría
publicado **`#1902`, saltando 1846 ids**. 🔑 **El excedente son cuatro numeraciones ajenas y la cuarta
es `NAIC #632`, un número de LEY MODELO del regulador de seguros: CONTENIDO DEL VERTICAL con la
forma exacta de un id.** ⇒ **obligación 143**. · **`116-D4`** 🔴 **un carácter multibyte dentro de una
clase POSIX no coincide**: `Patr[oó]n` no encuentra `Patrón`, y mi primera lectura dio máximo
`Patrón` **144** y obligación **132** cuando los reales son **202** y **142** — *escribir
`Patrón 145` habría colisionado con 58 patrones vivos*. **Familia exacta de `89-D6`.** ·
**`116-D5`** `CC-BY-SA-4.0` resolvió a `null` **con 20 139 B de concesión delante**. ·
**`116-D6`** **`PolyForm Noncommercial 1.0.0`** también resolvió a `null`: 🔴 **no comercial es la
respuesta OPUESTA a permisiva y caía en el mismo cubo** (familia de la 114 con Prosperity, y de
`retail` 89). · **`116-D7`** `MobilityData/GTFS_Schedule_Best-Practices` **parte el repositorio por
TIPO DE ARTEFACTO en una sola frase** (contenido CC-BY-3.0, ejemplos de código Apache-2.0): un lector
de una familia por fichero no puede representarlo. · **`116-D8`** una ruta relativa después de un `&`
no apunta donde se escribió (familia de `89-D2`); **abortó en vez de medir mal.**

### 🥇 NOMINACIONES PARA LA PASADA 117

1. 🥇🥇🥇 **RE-CLASIFICAR EL CORPUS ENTERO CON EL LECTOR CORREGIDO, Y MEDIR CUÁNTO SE RECUPERA.**
   `116-D2` y `116-D3` demuestran que el lector infracontaba lo permisivo en **al menos 17,6 puntos**
   sobre una muestra de 34. *Pregunta falsable: de los **1954** slugs del corpus, ¿cuántas filas que
   esta KB tiene escritas como «sin concesión» o «no resuelve» pasan a permisivas con la forma corta
   de Apache-2.0 + el canal `DESCRIPTION`?* 🔴 **Séllese la cota POR ENCIMA de 17,6 puntos o declárese
   NO PUNTUABLE (obligación 142).** **Zero red para la mitad: las filas ya están escritas.**
2. 🥇🥇🥇 **LA REGLA DE SELECCIÓN DE AGUJAS, DECLARADA ANTES DE ELEGIRLAS.** `Patrón 207`: la tasa
   base de captura es propiedad de la cesta. *Pregunta: con una regla declarada en el sobre
   (p. ej. «siglas de 4–6 letras de organismo de norma del vertical»), ¿cuál es la tasa base, y
   bate algún predictor a la mayoritaria DENTRO de esa regla?* 📌 **Es la única forma de que las
   pasadas 113–117 sean comparables entre sí.**
3. 🥇🥇 **EL CAPÍTULO 4/5 DE SSIM (`SSM`/`ASM`) COMO ENTREGABLE.** `Patrón 208`: ningún parser abierto
   los implementa. *Pregunta: ¿cuánto hay escrito —aunque sea parcial— de `SSM`/`ASM` en GitHub bajo
   cualquier licencia, y qué cubre el roadmap de `skhrvg/iata-ssim`?* 📌 **Termina en código
   vendible, que es lo que esta lista suele no tener.**
4. 🥇 **AÑADIR LOS CUATRO CANALES DE EMPAQUETADO AL BARRIDO** (`pyproject.toml`, `package.json`,
   `pom.xml`, `Cargo.toml`) y medir cuántas «ausencias» del corpus eran convención de lenguaje.
   **Derivado directo de `Patrón 206`, y acotado: es una lista cerrada de seis ficheros.**
5. 🔴 **EL ESTRATO `wallet` (0 de 17) — CUARTA pasada sin medir.** Sigue siendo la mejor nominación
   sin tocar. **Declarada, no prometida.**
6. 🔴 **LA FAMILIA NO COMERCIAL, ENUMERADA.** `116-D6` halló PolyForm donde la 114 halló Prosperity.
   *Pregunta: ¿cuántos slugs del corpus declaran una licencia `source-available` no comercial
   (PolyForm, Prosperity, BUSL, Elastic, SSPL), y cuántos están hoy escritos como permisivos o como
   desconocidos?* 🔴 **Es la dirección del error que cuesta un entregable.**
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **vigésima pasada
   sin medir.** Declarado, no prometido.
8. 🔴 **BLOQUEO DE ENTORNO, NO DE CÓDIGO:** `*.europa.eu` (**decimotercera pasada**), `camara.leg.br`,
   `senado.leg.br` y `www.phocuswright.com`. **Decisión del dueño.**
9. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — CUADRAGÉSIMA CUARTA pasada.** Decenas de miles de
   filas bajo **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
10. ✅ **CERRADO, NO RE-NOMINAR:** la nominación 1 de la 115 (regla `total_count ≤ per_page`:
    **refutada con número, 3 de 10**, y además con la mayoritaria sellada invertida) · la 2 (el hueco
    SSIM→NDC: **medido, 4 de 5 declaran capítulo y el hueco real es cap. 4/5**) · la 4 (la fila que la
    API haría descartar: **52,9 %, contestada**). **No re-nominar sin un fichero y un número de línea.**
"""

RUTA = "intel/trends.md"
previo = open(RUTA, encoding="utf-8").read()
assert "pasada 116)" not in previo.split("## Added")[-1][:200]
n_antes = len(previo.splitlines())
nuevo = previo.rstrip("\n") + "\n" + BLOQUE
open(RUTA,"w",encoding="utf-8").write(nuevo)
rel = open(RUTA, encoding="utf-8").read()
assert rel.startswith(previo.rstrip("\n")), "ABORTA: prefijo alterado"
adds = re.findall(r'^## Added .*\(pasada (\d+)\)', rel, re.M)
noms = re.findall(r'^### .*NOMINACIONES PARA LA PASADA (\d+)', rel, re.M)
res = {"lineas_antes": n_antes, "lineas_despues": len(rel.splitlines()),
       "anadidas": len(rel.splitlines())-n_antes, "borradas": 0,
       "ultimos_Added": adds[-3:], "ultimas_NOMINACIONES": noms[-3:]}
json.dump(res, open("compose/pasada116_insercion_trends.json","w",encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
