#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""APPEND al EOF de `intel/trends.md`. Convencion MEDIDA: `## Added YYYY-MM-DD (pasada NN) -- titular`
con subsecciones `###` numeradas y, al final, `### NOMINACIONES PARA LA PASADA NN+1`."""
import os, re
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUTA = "intel/trends.md"
previo = open(RUTA, encoding="utf-8").read()
añadidos = re.findall(r'^## Added \d{4}-\d\d-\d\d \(pasada (\d+)\)', previo, re.M)
assert añadidos[-1] == "113", f"ABORTA: la ultima seccion Added es de la pasada {añadidos[-1]}"
print(f"=== ultima seccion Added: pasada {añadidos[-1]} ({len(añadidos)} secciones) => se añade la 114")

BLOQUE = """
## Added 2026-12-29 (pasada 114) — el umbral que la pasada anterior dejó nominado con un 11 de 12 pierde contra «di siempre que no» en cuanto sale de su muestra, y la conclusión de que el canal no recupera era propiedad del TOKEN, no del canal

> Diez artefactos del vertical **nunca sondeados**, intersección con las 40 agujas anteriores
> **comprobada en código** (cardinal 0): **295 fichas etiquetadas a mano, 75 positivos de dominio
> (25,4 %), 62 slugs nuevos y 37 con la concesión leída del fichero.** Serie de ruido `#54`.
> **Esta pasada estrena la obligación 141** y **cinco de sus nueve mitades puntuables salieron
> REFUTADAS** — dos de ellas en la dirección contraria a lo sellado, que es donde está el valor.

### 1. 🥇🥇🥇 **Un `total_count` bajo nunca dijo «esto es de viaje»: dijo «este token es raro»** — 2026-12-29, pasada 114

La 113 ajustó **en muestra** el umbral `total_count ≤ 100` (11 de 12) y tuvo el acierto de **no
cobrarlo**. Medido sobre diez agujas nuevas: **5 de 10**, contra **8 de 10** de la clase mayoritaria
(«ninguna capta») y **empate** con el criterio del largo que debía batir.

| Clasificador | En muestra (12 de la 113) | **Fuera de muestra (10 de la 114)** |
|---|---|---|
| `total_count ≤ 100` | 11 de 12 | **5 de 10** |
| `largo ≥ 5` | 9 de 12 | **5 de 10** |
| **«ninguna capta»** | **10 de 12** | **8 de 10** |
| **margen del umbral** | **+1** | **−3** |

🔑 **El mecanismo, medido y no narrado:** las dos agujas que captan tienen `total_count` **muy por
encima** del umbral (`HAFAS` 232 → 100,0 % de precisión; `VDV` 1012 → 60,0 %) y las tres que el
umbral eligió son homonimia pura (`IFOPT` 25 → solvers no lineales; `ATPCO` 30 → ATP Cookie;
`HTNG` 64 → apellidos vietnamitas). ⇒ `Patrón 190`.
📌 **El caso más caro: `HTNG` es una sigla AUTÉNTICA del vertical hotelero y aun así devuelve 4
positivos en 30. Ser del dominio no basta; hay que ser mayoritario en el índice.**

### 2. 🥇🥇🥇 **`Patrón 185` no era propiedad del canal: medido sobre 25 agujas en vez de 4, el recall es 46,2 %, no 0 %** — 2026-12-29, pasada 114

La 113 concluyó, desde **4** agujas y un recall de **0 de 25 miembros**, que *«para un token corto y
homónimo `search/repositories` no es un canal de descubrimiento»*. Esta pasada lo midió sobre las
**25** agujas de las pasadas 111 y 112 contra los 1910 slugs del corpus, **con los crudos ya
guardados y cero red**:

| | |
|---|---|
| Recall agregado | **42 de 91 = 46,2 %** (cota sellada: ≤ 20 % ⇒ **REFUTADA**) |
| Agujas con recall > 50 % | **6**: `mrz` 13/13 · `pkpass` 2/2 · `pix` 1/1 · `emrtd` 5/6 · `visa` 7/9 · `bcbp` 8/11 |
| Agujas con recall 0 y estrato NO vacío | 7, y el peor es `wallet` **0 de 17** |
| Agujas **NO MEDIBLES** (estrato vacío) | **9 de 25** |

🔑 **Las seis que recuperan por encima del 50 % son todas nombres de OBJETO del vertical; las que
recuperan cero son palabras genéricas.** Es `Patrón 180` otra vez, no un hecho nuevo sobre la API.
⇒ `Patrón 192`. 🔴 **Y la mitad del mecanismo que explica el 0 de la 113: 9 de 25 agujas tienen
estrato VACÍO, y contarlas como ceros convierte un «no medible» en un «0 %».** ⇒ `Patrón 193`.

### 3. 🥇🥇 **El estrato HAFAS/VDV: la pila del transporte público europeo está entera en abierto, y su núcleo es ISC** — 2026-12-29, pasada 114

**62 slugs nuevos, 37 con la concesión leída del fichero.** `HAFAS` devolvió **30 de 30 fichas de
dominio (100,0 %)**, la precisión más alta de las 25 agujas que esta KB ha sondeado — por encima de
`TransXChange` (28 de 28) y `OpenTravel` (23 de 30).

- **El cliente de referencia y cinco clientes de operador colgando de él son los seis ISC**
  (`hafas-client` 374★, `db-hafas`, `vbb-hafas`, `oebb-hafas`, `nahsh-hafas`, `cached-hafas-client`),
  más `hafas-rest-api` y `db-hafas-stations`. **Primer estrato de esta KB donde el ecosistema entero
  comparte una licencia permisiva y un mantenedor de hecho.**
- **La familia VDV cubre de la norma al vehículo sin hueco**: VDV 301 (bus a bordo), 451/452
  (horario), 453/454 (tiempo real), 462 (padrón), 736 (aviso), KA (billete) — **y dos de sus piezas
  emiten GTFS-RT**: la norma nacional es formato de ENTRADA y la global es la de trabajo.
- 📌 **Consecuencia comercial directa, y contradice la receta por defecto de esta KB:** para hotel y
  agencia se parte de *una plataforma que ya opera* (QloApps, Odoo). **Para transporte público
  europeo no hay QloApps y no hace falta: el operador ya expone API normalizada y lo que falta es la
  capa tipada encima.** ⇒ `Receta P114-1` y `Receta P114-2`.

### 4. 🔴 **El fichero de licencia con el nombre permisivo puede ser el secundario, y aquí cuesta un entregable de cliente** — 2026-12-29, pasada 114

[`derhuerst/hafas-gtfs-rt-feed`](https://github.com/derhuerst/hafas-gtfs-rt-feed) publica
`LICENSE-APACHE` (10 777 B, Apache-2.0) **que cubre sólo las contribuciones**; su `LICENSE` de 385 B
declara que el software está bajo **License Zero Prosperity 3.0.0** — *«noncommercial purposes for
free … commercial purposes for thirty days»* (`LICENSE-PROSPERITY.md`, 3056 B, HTTP 200, **nombre que
NO estaba en mis 27**). La API dice `NOASSERTION`. ⇒ `Patrón 194`.
🔑 **Lo salvó la detección de disyunción, no la lista de nombres.**

### 5. 🔧 **Dos formas de declaración nuevas, y son respuestas OPUESTAS en el mismo cubo** — 2026-12-29, pasada 114

- `Artens/datex2xml`: su `LICENSE` de 2096 B **es un paquete de metadatos Adobe XMP**, no una
  licencia. No hay nada que clasificar: es RDF.
- `derf/Travel-Status-DE-HAFAS`: su `COPYING` de 155 B dice *«the same terms as **Perl itself**»* —
  Artistic-1.0 OR GPL-1.0-or-later, **pero la concesión no está en el repositorio.**

🔑 **Las dos dan `DESCONOCIDA` y para un estudio son opuestas**: la primera es un bloqueo, la segunda
un dual permisivo usable. ⇒ `Patrón 195`: hace falta una clase **`CONCESIÓN POR REFERENCIA`**.

### 6. 🔧 **La corrección «de más efecto legal» de la 113 tiene un solo miembro: 0 de 85** — 2026-12-29, pasada 114

Re-barridos **85 de los 104** slugs que este corpus publica como `GPL-*` con `COPYING.LESSER`,
`COPYING.LIB`, `LICENSE.LESSER`, `LICENSE.LGPL` y `COPYING.LGPL`: **cero resultan ser `LGPL-*`**
(cota sellada: ≥ 10 % ⇒ **REFUTADA**). El control positivo reprodujo la disyunción conocida byte a
byte antes de leer los 104, **así que el cero no es del lector**. ⇒ `Patrón 196`.
📌 **Una corrección verdadera no implica una clase que corregir.**

### 7. 🔴 **`Patrón 173`, sexta pasada, con dos organismos de norma nuevos — y ya hay dos de cada** — 2026-12-29, pasada 114

**No conceden nada en 54 rutas** los tres repositorios de la cuenta oficial de **HTNG**
(`htng-express`, `Lightweight-Messaging`, `OpenAPI`) ni los tres de la cuenta oficial del **VDV**
alemán (`VDV301`, `VDV463`, `VDV-435-IoM`). **Pero la UIC sí concedió** (OSDM, Apache-2.0, pasada
113) **y `IATA-Cargo/ONE-Record` es MIT.** 🔑 **El vertical se parte en organismos que conceden y
organismos que no, y el patrón ya no es universal: es una proporción, y de momento va 2 a 2.**

### 8. 🔧 **Cuatro defectos, los cuatro míos, y el primero lo imprimió una aserción antes de publicar nada** — 2026-12-29, pasada 114

- **`114-D1`** 🥇 **mi operador de la serie de ruido leyó la frase con la que `94-D3` declara muerta
  una numeración, y se la creyó.** Con `[^0-9#]{0,30}` entre el lema y el número capturó
  *«la serie de ruido salió `#238` y es de una numeración ABANDONADA (pasada 77)»* y propuso publicar
  **`#239`, 185 ids por encima** del correcto. Operador estricto (sólo marcado, nunca letras): 88
  lecturas, máximo **53** ⇒ `#54`. **Desacuerdo de cardinal entre los dos operadores: 14 lecturas.**
  🔑 **Lo atrapó `assert serie == 54`, no una revisión a ojo.** ⇒ `Patrón 189`.
- **`114-D2`** 🔴 **el sobre selló `114-P1a` sabiendo que no valía, y lo escribió — pero sólo porque
  la obligación 137 le obligó a calcular la otra dirección.** Con tasa base de 21,7 %, la clase
  mayoritaria acierta ~7,8 de 10 **por construcción**, así que la cota *«≥ 8 de 10»* se cumple sin
  predecir nada. **La 113 publicó su 11 de 12 sin esa cuenta.** ⇒ `Patrón 191`.
- **`114-D3`** 🔧 **escribí a mano, en el instrumento, un recuento que el propio instrumento mide**:
  la nota de `114-P1b` decía *«discrepan en 6 de 10 agujas»* cuando el dato eran **4**. Corregido a
  `disc["nota"] % len(disc["tc_vs_largo"])` — **el número se imprime del dato, no se teclea.**
  🔑 Familia de `111-D1`: una cifra tecleada junto a la medida que la contradice.
- **`114-D4`** 🔧 **dos recuentos del mismo corpus difieren en 5 y los dos son míos**: 1910 slugs
  contando con mayúsculas y **1905** contando en minúsculas. **Cinco slugs de este corpus difieren
  sólo en la caja** (p. ej. `AccessMap/accessmap` y `TaskarCenterAtUW/AccessMap`). Se declara: las
  filas de esta pasada usan **1910** (sensible a caja) y el recall de `114-P2` usa **minúsculas**,
  porque compara contra fichas de la API que no preservan caja.

### 🥇 NOMINACIONES PARA LA PASADA 115

1. 🥇🥇🥇 **QUÉ HACE QUE EL VERTICAL HAYA GANADO UN TOKEN** (`Patrón 190`). Ni la rareza
   (`total_count`) ni el largo predicen; `HAFAS` (232) y `VDV` (1012) captan y `IFOPT` (25) no.
   *Pregunta falsable: sobre diez agujas nuevas, ¿predice mejor que la clase mayoritaria la regla
   «el token es un acrónimo cuyo expansor es una ORGANIZACIÓN del vertical con cuenta propia en
   GitHub»?* 🔴 **Séllese con la clase mayoritaria medida sobre el MISMO conjunto, o no se cobra.**
2. 🥇🥇🥇 **EL ESTRATO `wallet`: 0 de 17** (`Patrón 192`). Es el peor recall medido y el estrato más
   grande sin recuperar. *Pregunta: ¿se recuperan esos 17 sondeando el token del OBJETO
   (`pkpass`, `pass`, `aztec`, `barcode`) en vez de la palabra genérica, y a qué coste en fichas?*
   **Cero red** si se usan los crudos de la 112. Es la `nominación 3 de la 113` con un denominador
   que ahora sí está medido.
3. 🥇🥇 **LA CLASE `CONCESIÓN POR REFERENCIA`** (`Patrón 195`). *Pregunta: sobre los ~1910 slugs del
   corpus, ¿cuántos ficheros de concesión apuntan a OTRO proyecto («same terms as Perl», «see
   LICENSE of X») en vez de conceder, y cuántos están hoy en el cubo `DESCONOCIDA` junto a los que no
   conceden nada?* 🔴 **Son respuestas opuestas para un estudio y comparten cubo.**
4. 🥇🥇 **LOS NOMBRES QUE OCULTAN UN NÚCLEO NO COMERCIAL** (`Patrón 194`). `LICENSE-PROSPERITY.md`,
   `LICENSE-NC*`, `LICENSE-COMMERCIAL*` no están en la lista. *Pregunta: sobre los slugs del corpus
   que hoy se publican como permisivos **y tienen más de un fichero de licencia**, ¿cuántos tienen el
   núcleo bajo una licencia no comercial?* 🔴 **DENOMINADOR ALTERADO POR OTRO HALLAZGO DE ESTA MISMA
   PASADA, y se declara en el acto (obligación 141 / `Patrón 184` / `114-P5a`): `Patrón 196` acaba de
   medir que ampliar la lista de nombres rindió 0 de 85. La tasa base de «ampliar la lista paga» ya
   no es desconocida: es 0 %.** Séllese con esa tasa base al lado o no se cobra.
5. 🥇 **EL PUENTE NORMA NACIONAL → GTFS-RT, CONVERTIDO EN CENSO.** `VDV 454` y `VDV 736` emiten
   GTFS-RT; `TransXChange` convierte a GTFS. *Pregunta: de las normas nacionales que esta KB publica
   (NeTEx, TransXChange, VDV, TRIAS/OJP, SSIM), ¿cuántas tienen un conversor a la norma global con
   concesión leída, y cuál es el hueco?* **Es la pregunta que un encargo europeo hace primero.**
6. 🔴 **`traines-source/db-hafas-gtfs-stops-mapping` SIN CONCESIÓN** (8★): mapea los IDs de parada de
   DB-HAFAS a los del GTFS nacional alemán. **Es exactamente la pieza que resuelve el choque de
   padrones de la `Receta P114-1` y no se puede usar.** Declarado, no prometido: falta que el autor
   conceda.
7. ⬜ **LA NOMINACIÓN 5 DE LA 101** (ceguera de la API sobre los 236 de `99-M3`): **decimoséptima
   pasada sin medir.** Declarado, no prometido.
8. 🔴 **BLOQUEO DE ENTORNO, NO DE CÓDIGO:** `*.europa.eu` (**undécima pasada**), `camara.leg.br`,
   `senado.leg.br` y `www.phocuswright.com` —fuente de cinco de las diez cifras de adopción de
   `intel/market.md`—. **Decisión del dueño.**
9. 🔴 **LA LICENCIA PROPIA DE `gmilano/travel-kb` — CUADRAGÉSIMA SEGUNDA pasada.** Decenas de miles
   de filas bajo **ninguna concesión**. **Bloqueo nombrado, decisión del dueño.**
10. ✅ **CERRADO, NO RE-NOMINAR:** la nominación 1 de la 113 (`total_count` fuera de muestra:
    **refutada con número**, 5 de 10 contra 8 de la mayoritaria) · la 2 (recall de toda aguja pasada:
    **medido en 25 agujas, 46,2 %, y la conclusión de la 113 reinterpretada**) · la 4
    (`COPYING.LESSER` sobre el corpus: **0 de 85, clase de un solo miembro**). **No re-nominar sin un
    fichero y un número de línea.**
"""
open(RUTA, "a", encoding="utf-8").write(BLOQUE)
nuevo = open(RUTA, encoding="utf-8").read()
assert nuevo.startswith(previo), "ABORTA: intel/trends.md no conserva su texto previo byte a byte"
a2 = re.findall(r'^## Added \d{4}-\d\d-\d\d \(pasada (\d+)\)', nuevo, re.M)
assert a2[-1] == "114", f"ABORTA: la ultima Added es {a2[-1]}"
print(f"  {RUTA}: APPEND al EOF, {len(previo.splitlines())} -> {len(nuevo.splitlines())} lineas; "
      f"secciones Added {len(añadidos)} -> {len(a2)}, 0 borradas")
