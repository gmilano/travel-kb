# Sobre de predicciones — pasada 108 (`travel`)

**Sellado ANTES de la primera búsqueda web, ANTES de la primera llamada a la API de GitHub, ANTES del primer
`git ls-remote` y ANTES del primer byte de `raw.githubusercontent.com`.** Se hereda literal la precisión de la
93–107: el clon de `gmilano/travel-kb` precede necesariamente a todo, porque sin él no se conocen ni las
convenciones ni el fichero donde se escribe el sello.

🔴 **LO QUE SÍ SE HIZO ANTES DE SELLAR, Y SE DECLARA EN VEZ DE QUE LO DESCUBRA EL MARCADOR:** se **LEYERON**
(con `cat` y `json.load`, sin ejecutar ningún instrumento nuevo) seis artefactos de la 107 para conocer los
denominadores que la **obligación 133** exige. **Leer un artefacto no es ejecutar una sonda**, y la distinción
importa porque la 106 sí ejecutó la obligación 130 antes de sellar y tuvo que degradarla a `106-M1`. Aquí no se
ejecutó nada: cero red y cero sondas. **Los cinco denominadores de abajo salen de esa lectura y los cinco se
RE-DERIVAN en código antes de puntuar (obligación 116).**

## 🥇🥇🥇 LA TRAMPA QUE ESTA PASADA EVITA AL SELLAR, Y ES LA RAZÓN DE QUE EL SOBRE SE ESCRIBA ASÍ

La **nominación 1 de la 107** pide medir `pertenece()` sobre *«los 34 repositorios NUEVOS que las agujas
trajeron, **con veredicto humano ya escrito fila a fila**»*. **Al abrir el artefacto, ese veredicto humano NO
EXISTE.** Lo que `compose/pasada107_ruido_resultado.json` guarda es el reparto en `si` / `no` **producido por
`pertenece()` mismo**, con su campo `motivo`.

🔑 **Medir `pertenece()` contra el reparto de `pertenece()` da 1,0000 de acierto por construcción y no mide
nada.** Es exactamente la familia de `89-P1` de `retail` (una cota que no puede fallar) y del aviso de la 103
(*«la nominación mejor puntuada de la 102 pedía medir contra un conjunto de prueba que NO EXISTE»*).
⇒ **OBLIGACIÓN 135, estrenada aquí: antes de sellar una cota contra un «conjunto de prueba heredado», ÁBRASE el
artefacto y compruébese QUIÉN escribió las etiquetas. Si las escribió el instrumento que se va a juzgar, no es
un conjunto de prueba: es un espejo.**

**Por eso `108-P1` no mide contra el artefacto heredado, sino contra un ORO QUE ESTA PASADA CONSTRUYE A CIEGAS**,
con el procedimiento sellado abajo.

---

## Denominadores conocidos AL SELLAR (obligación 133)

| Denominador | Valor al sellar | Fuente (artefacto, leído) |
|---|---|---|
| Filas devueltas por las dos agujas de dominio de la 107 (`TransXChange` 28 + `IATA NDC` 30) | **58** | `pasada107_ruido_resultado.json: sondas[].si + .no` |
| Celdas con recuento de bytes en el corpus | **649** | `pasada107_bytes_celda.json: 107-P2a.denominador_celdas` |
| Celdas que citan **35.149 B** como huella GPL-3.0 | **103** | `pasada107_huella_empirica.json: gpl_discrepancia.celdas` |
| Huella GPL-3.0 que la KB arrastra sellada | **32.607 B** | `pasada107_huella_empirica.json: gpl_discrepancia.sellada` |
| Filas con DOBLE concesión | **14** | `pasada106_cc_filas.json` |

Reglas de sellado vigentes, heredadas: **(53, reconfirmada 79–107) SE SELLAN FORMAS, NO CIFRAS**; desde la
**133**, cota como **FRACCIÓN** si el denominador se conoce al sellar, y **clase de DOS LADOS** si no se conoce.
**(114)** prohibido predecir sondas heredadas: se EJECUTAN. **(`3049-R8`)** séllense predicciones PARTIBLES.
**(`retail` `65-R8`)** un falsador debe ser la NEGACIÓN LÓGICA de su predicción. **(110)** toda comparación de
filtros exige las DOS direcciones. **(82)** lo que no se alcanza no existe o es privado, y se dice. **(124)** el
id de ruido sale del ARTEFACTO anterior, nunca del campo de `rotation.json`. **(116)** el denominador se
RE-DERIVA. **(132)** una clase negativa debe ser independiente del INSTRUMENTO. **(134)** y además DIFÍCIL.
**(135)** y sus etiquetas no las puede haber escrito el instrumento juzgado.

---

## `108-P1` — Nominación 1: el filtro de ADMISIÓN, contra un oro CONSTRUIDO A CIEGAS

**Procedimiento sellado, y se sella el PROCEDIMIENTO porque es lo único que impide el espejo:**
1. Extraer de `pasada107_ruido_resultado.json` **sólo** `(slug, desc, estrellas)` de las **58** filas de las dos
   agujas de dominio, **descartando en código los campos `motivo` y la pertenencia a `si`/`no`**.
2. Etiquetar las 58 a mano como **ARTEFACTO DE VIAJE / NO**, viendo únicamente ese triplete.
3. **Sólo entonces** unir con el veredicto de `pertenece()` y puntuar.

- **`108-P1a`** — los positivos de oro entre las 58 caen en **[0,30 , 0,80]** de 58 (**18 a 46 filas**).
  **Falsador: < 0,30 (≤ 17) o > 0,80 (≥ 47).** Clase de DOS LADOS porque el denominador de positivos **no se
  conoce al sellar**.
- **`108-P1b`** — la tasa de **FALSO NEGATIVO** de `pertenece()` sobre esos positivos de oro es **≥ 0,25**.
  **Falsador: < 0,25.** No es regalado: la 107 publicó `bustimes/bustimes.org` (149★) como falso negativo
  **conocido**, pero uno solo de 58 es 0,017 — el bar exige que el fallo sea **estructural, no anecdótico**.
- **`108-P1c`** — un filtro de **CAPA aplicado a la descripción** tiene una tasa de falso negativo
  **ESTRICTAMENTE MENOR** que `pertenece()` sobre los mismos positivos de oro.
  **Falsador: igual o mayor.** 🔴 **Y la obligación 110 obliga a las DOS direcciones: se publica también su
  falso POSITIVO sobre los negativos de oro, aunque gane en falso negativo.**
- **`108-P1d`** — **GATE de la obligación 134, en código y antes de leer el veredicto:** la clase negativa de
  oro es **DIFÍCIL**, operacionalizado como *«≥ 0,50 de los negativos de oro comparten ≥ 1 token con el
  vocabulario de capa»*. **Falsador: < 0,50 ⇒ la clase es trivial y `108-P1c` no se cobra**, exactamente como
  `107-P1b` no se cobró.

## `108-P2` — Nominación 3: las seis normas de transporte que faltan

Agujas: **`ATOC CIF`**, **`SIRI`**, **`TransModel`**, **`DATEX II`**, **`IATA ONE Order`**, **`EDIFACT PNR`**.
Denominador **no conocido al sellar** ⇒ clases de DOS LADOS.

- **`108-P2a`** — repositorios **de dominio** sumados por las seis: clase **DECENAS (10–99)**.
  **Falsador: ≤ 9 o ≥ 100.**
- **`108-P2b`** — repositorios **NUEVOS para la KB**: **≥ 5**. **Falsador: ≤ 4.** La 107 sacó 34 con dos agujas,
  pero éstas son normas más estrechas; 5 con seis agujas es el bar bajo el cual el canal deja de ser productivo.
- **`108-P2c`** — **entre 1 y 4** de las seis devuelven **menos de 5** repositorios de dominio.
  **Falsador: 0, o bien 5–6.** 🔑 **Predice que el canal de agujas es HETEROGÉNEO, no uniformemente rico:
  es la predicción que más fácil se rompe por los dos lados.**

## `108-P3` — Nominación 5: el locus 7, el mapa que apunta fuera del repositorio. **CERO RED**

Denominador re-derivado: las **649** celdas con recuento de bytes.

- **`108-P3a`** — celdas que registran **< 500 B**: fracción de 649 en **[0,01 , 0,15]** (**7 a 97**).
  **Falsador: < 0,01 (≤ 6) o > 0,15 (≥ 98).**
- **`108-P3b`** — de esas celdas pequeñas, las que su propio texto de fila acompaña de una **URL**: **≥ 0,20**.
  **Falsador: < 0,20.** 🔑 **Si se cumple, el locus 7 deja de ser una anécdota de dos filas de HL7 y pasa a ser
  una CLASE con denominador, que es lo que doce pasadas no consiguieron.**

## `108-P4` — Nominación 6: re-calibrar la huella de `GPL-3.0`. **CERO RED**

- **`108-P4a`** — celdas que citan **32.607 B**: fracción de las **103** que citan 35.149 B, en **[0,02 , 0,60]**
  (**2 a 62**). **Falsador: fuera del intervalo.**
- **`108-P4b`** — de las celdas que citan 32.607 B, **≥ 0,50 NO son `GPL-3.0`** sino otra familia.
  **Falsador: < 0,50.** 📌 **La 107 dejó escrito que `swlines/CIFReader` publica un `LICENCE` de 32.607 B que es
  un reparto doble, no una GPL-3.0 limpia. Si la mayoría de las citas de 32.607 B son ese caso, la «huella
  GPL-3.0» de esta KB nunca fue una huella de GPL-3.0.**

## `108-P5` — Las ocho consultas obligadas

- **`108-P5a`** — las **4 consultas regionales** devuelven **0** repositorios nuevos de dominio (**novena
  consecutiva**). **Falsador: ≥ 1.**
- **`108-P5b`** — las **4 consultas globales** devuelven **0** nuevos (**segunda consecutiva**).
  **Falsador: ≥ 1.** 🔴 **Ésta sí es una predicción y no un trámite: hasta la 106 el canal global SÍ producía, y
  la 107 fue la PRIMERA en darlo a cero. Una golondrina no hace verano y el sobre lo dice antes de medir.**

🔴 **Y esta pasada NO sella ninguna predicción declarada vacía.** La 107 tuvo que escribir `107-P5c` como
⚠️ VACÍA en su propio sobre. **Si una predicción se sabe vacía al sellar, no se sella: se omite.**
