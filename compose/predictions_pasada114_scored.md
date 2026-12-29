# Marcador — pasada 114 (`travel`)

**3 ACIERTO (uno FLOJO, declarado) · 5 REFUTADAS · 1 NO MEDIBLE · 2 NO PUNTUABLES confirmadas.**

🔑 **Y 3-de-9 no es un mal resultado aquí: las cinco refutaciones mataron un predictor que la pasada
anterior dejó nominado, reinterpretaron un patrón que esta KB publicó hace una pasada y cerraron una
nominación que se había etiquetado «la corrección con efecto legal más directo de esta KB». Las dos
cosas que esta pasada *acertó* valen menos que las cinco que refutó.**

| Id | Cota sellada | Medido | Veredicto |
|---|---|---|---|
| `114-P1a` | `total_count ≤ 100` acierta **≥ 8 de 10** fuera de muestra | **5 de 10** | **REFUTADA** *(sellada NO PUNTUABLE: margen +0,2 sobre la clase mayoritaria. No se cobra)* |
| `114-P1b` | acierta **estrictamente más** que `largo ≥ 5` | **5 contra 5 — EMPATE** | **REFUTADA** |
| `114-P1c` | acierta **estrictamente más** que la clase mayoritaria | **5 contra 8** | 🔴 **REFUTADA, y en la dirección contraria: la mayoritaria GANA por 3** |
| `114-P1d` | **≥ 8 filas nuevas** con la concesión LEÍDA | **37 de 62** | ✅ **ACIERTO — FLOJO y declarado** (la 113 publicó 44 y la 112, 26: la cota de 8 estaba por debajo de la tasa base y se selló así) |
| `114-P2a` | recall agregado **≤ 20 %** | **42 de 91 = 46,2 %** | 🔴 **REFUTADA, en la dirección contraria a lo sellado** |
| `114-P2b` | **≥ 1 aguja** con recall > 50 % | **6** (`mrz` 13/13 · `pkpass` 2/2 · `pix` 1/1 · `emrtd` 5/6 · `visa` 7/9 · `bcbp` 8/11) | ✅ **ACIERTO** |
| `114-P3a` | **≥ 10 %** de ≥ 30 slugs `GPL-*` son `LGPL-*` | **0 de 85** | **REFUTADA** |
| `114-P3b` | todas las correcciones LIBERAN | **cero correcciones** | **NO MEDIBLE** *(el falsador no puede firar sin numerador)* |
| `114-P4a` | las 4 búsquedas REGIONALES no aportan repositorio nuevo | **0 repositorios**, decimocuarta pasada | **NO PUNTUABLE, confirmada** |
| `114-P4b` | las 4 búsquedas GLOBALES aportan dato de mercado citable | **sí** (763 M$ de multa a Trip.com; 79 %/97 % APAC; 89 % LATAM) | **NO PUNTUABLE, confirmada** |
| `114-P5a` | **≥ 1 nominación** para la 115 con el denominador alterado por otro hallazgo de ESTA pasada | **1: la nominación 4** | ✅ **ACIERTO** |

---

## Los dos controles de operador, y los dos PASARON antes de leer el dato

**`114-P1` (obligación 140).** El umbral **debía poder fallar** sobre su propia muestra de ajuste:
clasifica **mal `OSDM`** (1 de 12) ⇒ **CONTROL NEGATIVO PASA**. Y **debía reproducir** el 11 de 12
que midió la 113: lo reprodujo exactamente ⇒ **CONTROL POSITIVO PASA**.
🔴 **Y el control imprimió, antes de cualquier dato nuevo, el número que hundió la predicción: sobre
esas mismas 12 agujas la clase mayoritaria saca 10. El «11 de 12» de la 113 valía +1.**

**`114-P2` (obligación 140).** Un slug **fabricado** devuelve 0 en las 25 agujas ⇒ **NEGATIVO PASA**.
`li0ard/vds` aparece entre las fichas de `emrtd`, la aguja por la que la 112 lo trajo ⇒ **POSITIVO
PASA**, y eso es lo que permite afirmar que **el recall que se mide es del CANAL y no del LECTOR** —
la confusión que `113-D5` dejó abierta.

**`114-P3` (obligación 140).** `marcplouhinec/opentravelmate` devolvió **`COPYING` 35 147 B → GPL-3.0
y `COPYING.LESSER` 7651 B → LGPL-3.0**, la disyunción de `113-D3` byte a byte ⇒ **POSITIVO PASA**.
`public-transport/hafas-client` devolvió **una sola familia** (`ISC`, `license.md`, 727 B) ⇒
**NEGATIVO PASA**: el barrido no fabrica disyunciones. **Por eso el 0 de 85 es un cero real.**

---

## La obligación 141, estrenada, y lo que se cobró con ella

⇒ **OBLIGACIÓN 141: COINCIDIR NO VALIDA.** Toda comprobación apoyada en que dos lecturas coinciden
asevera e **imprime los RECUENTOS INTERMEDIOS** de cada una.

**Se cobró tres veces en esta pasada:**
1. **`114-D1`, antes de cerrar el sobre.** Dos operadores de la serie de ruido: el laxo con **102
   lecturas y máximo 238**, el estricto con **88 y máximo 53**. **Desacuerdo de cardinal: 14.** El
   laxo capturaba *«la serie de ruido salió `#238` y es de una numeración ABANDONADA»* — el propio
   `94-D3`. **Habría publicado `#239`, 185 ids por encima.** ⇒ `Patrón 189`.
2. **`114-P1b` salió EMPATE 5-5 — y los dos clasificadores discrepan en 4 de 10 agujas.** Sin la
   lista de discrepancias, un empate de totales se lee como acuerdo. **Es exactamente el error de
   `113-D1`**, donde dos lecturas distintas dieron los mismos 4 choques por casualidad.
3. **`114-P2`: 9 de 25 agujas tienen estrato VACÍO.** Un recall de 0 con denominador 0 no es un
   recall, y contarlas como ceros es la explicación más probable del *0 de 25* de la 113.
   ⇒ `Patrón 193`.

---

## Cinco defectos, los cinco míos, y dos los imprimió un control antes de publicar nada

- **`114-D1`** 🥇 **el operador de la serie de ruido leyó la frase con la que `94-D3` declara muerta
  una numeración y se la creyó.** Lo atrapó `assert serie == 54`, no una revisión a ojo.
- **`114-D2`** 🔴 **el sobre selló `114-P1a` sabiendo que no valía** — y sólo lo supo porque la
  obligación 137 le obligó a calcular la otra dirección. Con tasa base de 21,7 %, *«≥ 8 de 10»* se
  cumple sin predecir nada. **La 113 publicó su 11 de 12 sin esa cuenta.** ⇒ `Patrón 191`.
- **`114-D3`** 🔧 **tecleé un recuento que el propio instrumento medía**: la nota decía *«discrepan en
  6 de 10»* cuando el dato eran **4**. Corregido a `% len(disc["tc_vs_largo"])`.
- **`114-D4`** 🔧 **dos recuentos míos del mismo corpus difieren en 5**: 1910 sensible a caja, 1905
  en minúsculas. **Cinco slugs difieren sólo en la caja.** Declarado: las filas usan 1910, el recall
  usa minúsculas porque compara contra fichas de la API que no preservan caja.
- **`114-D5`** 🥇 **mi propia puerta declaró muertos 35 repositorios vivos.** `https://github.com/<slug>`
  dio **403 en los 35**, `hafas-client` (374★) incluido. **Un 403 uniforme es firma del CANAL.**
  Reparado con `git ls-remote` **y con control de operador**: fabricado `rc=128`, conocido `VIVO`,
  y entonces los 35 **VIVO**. 📌 **Lo salvó que la puerta ABORTE en vez de avisar.**

---

## Lo que esta pasada deja medido para la siguiente

- 🔴 **`total_count` como predictor: CERRADO.** No se re-nomina. 5 de 10 contra 8 de la mayoritaria.
- 🔴 **`Patrón 185` REINTERPRETADO:** no es propiedad del canal, es del token. 46,2 % agregado.
- 🔴 **`COPYING.LESSER` sobre el corpus: CERRADO.** 0 de 85, clase de un solo miembro.
- ✅ **Nuevo y sin cerrar:** la pila HAFAS/VDV (ISC/MIT), la clase `CONCESIÓN POR REFERENCIA`, y los
  nombres de fichero que ocultan un núcleo no comercial.
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA SEGUNDA pasada sin concesión.**

**El sello de esta pasada NO fue anotado:** `git diff` sobre `compose/predictions_pasada114.md`
entre su commit y HEAD debe salir vacío.
