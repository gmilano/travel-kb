# Marcador — pasada 116 (`travel`)

**5 ACIERTO · 1 REFUTADA · 3 NO PUNTUABLES (las tres declaradas NO PUNTUABLES *en el propio sobre*)**

🔑 **Y el 5-a-1 es el número menos interesante de esta pasada.** Los cinco aciertos no produjeron el
hallazgo: lo produjeron **los nueve defectos**, y uno de ellos **le dio la vuelta a un veredicto ya
escrito**. Un marcador que se lea sólo por el 5-a-1 habría archivado esta pasada como rutina.

---

## 🔴 Lo primero, porque condiciona todo lo demás: un veredicto que cambió de signo por MI instrumento

`116-P2` se midió **dos veces sobre los mismos 34 slugs** y dio **dos veredictos opuestos**:

| Medida | Fracción permisiva | Veredicto contra la cota `≥ 40 %` |
|---|---|---|
| Con el lector tal como se selló | **35,3 %** (12 de 34) | **REFUTADA** |
| Con el lector **corregido** (`116-D2` + `116-D3`) | **52,9 %** (18 de 34) | **ACIERTO** |

**Lo que cambió no fue el dato: fueron 18 filas que volvieron con fichero y sin familia y que NO se
aceptaron como ausencia.** Abrirlas dio dos causas, las dos mías:

- **`116-D2`** — el lector exigía la forma **LARGA** de Apache-2.0 (`Version 2.0, January 2004`, que
  sólo aparece en el texto completo de 11 kB) **y devolvía `null` sobre la forma CORTA**, que es
  justamente el aviso que **la propia ASF manda poner** (`OneBusAway/*` ×3, `CUTR-at-USF/*` ×3,
  `geotrellis-transit`, `polastre/united` — **ocho repos con concesión Apache-2.0 válida**).
- **`116-D3`** — **quinto canal de declaración**: en un paquete de **R** la concesión vive en
  `DESCRIPTION` y el `LICENSE` son **34 bytes de parámetros de plantilla**. **Tres recuperados.**

🔑 **Se cobra el ACIERTO, y se cobra declarando que el veredicto dependía de mi tabla y no del mundo,
y que el error iba en dirección de INFRACONTAR lo permisivo.** 📌 **Si esta pasada hubiera publicado
el 35,3 % —que es lo que un lector sin sospecha habría hecho— habría escrito «la API acierta más de
lo que creíamos» cuando lo cierto es lo contrario.**

---

## Las cotas, una por una

### `116-P1` — ¿predice el «estrato que cabe entero» (`total_count ≤ 30`)? ⇒ 🔴 **REFUTADA, 3 de 10**

- **`116-P1a` (control negativo del operador, obligación 140): ✅ PASÓ, y ANTES de leer el dato.**
  `gtfs` ⇒ `total_count` **7864** (no cabe) **y capta** (25 fuertes) ⇒ el operador **sí puede**
  devolver el valor que falsa la cota. **La cota era puntuable.**
- **La regla acertó 3 de 10.** Cota sellada **≥ 9** ⇒ **REFUTADA**, y por margen amplio.
- 🔴 **`116-P1b` — Y AQUÍ ESTÁ EL HALLAZGO, QUE NO ESTABA SELLADO: la clase mayoritaria sellada
  también sacó 3 de 10.** El sobre re-derivó de las pasadas 112–115 *«una aguja capta» = 20,9 %* y
  por tanto *«ninguna capta» = 7,91 de 10*. **Captaron 7 de 10.** **La tasa base no se trasladó: se
  invirtió.** ⇒ **la comparación TAL COMO SE SELLÓ es NO PUNTUABLE**, porque su clase mayoritaria era
  falsa para este conjunto.
- 🔴 **Causa, mía y declarada:** elegí las diez agujas buscando un **abanico de `total_count`** (de 1
  a 2004) y al hacerlo elegí **normas con nombre propio**, no una muestra comparable con la cesta de
  palabras comunes y homónimos de las pasadas anteriores. ⇒ `Patrón 207`.
- **`116-P1c` (`Patrón 193`, declarado por anticipado): se cumplió y resultó necesario.** Se publicó
  el `total_count` de cada aguja. **De los 3 aciertos de la regla, uno es `SKDUPD` con
  `total_count` = 1 y otro `IATCI` con 2: «precisión» sobre estratos de 1 y 2 no es precisión.**
  📌 **Sin esta columna el 3 de 10 habría parecido mejor de lo que es.**

🔑 **Tres pasadas (113, 114, 115) concluyeron «el descubrimiento por token no tiene predictor»
comparando contra una mayoritaria del 21 %. Con otra regla de selección la mayoritaria es del 70 % y
el empate cambia de signo. No estaban midiendo predictores: estaban midiendo su propia cesta.**

### `116-P2` — la fila que la API haría descartar ⇒ ✅ **ACIERTO, 52,9 %** (con la declaración de arriba)

- Denominador **34 ≥ 10** ⇒ **PUNTUABLE**, como exigía el sello.
- **`116-P2a`: ✅ cumplido** — ruta y bytes publicados de cada fichero leído (`main/LICENSE` · 385 B,
  `master/LICENSE` · 32 892 B, etc.), **y las dos direcciones del error en la misma tabla**:
  `pedrordgs/RailML-Utilities` (API `None` / fichero **MIT**) y `SebAlbert/osm2railML`
  (API `NOASSERTION` / fichero **GPL-3.0**). ⇒ `Patrón 204`.
- 📌 **Respuesta literal a la nominación 4 de la 115 —«si la fracción es alta, esta KB ha estado
  descartando software usable»—: la fracción es 52,9 % y SÍ.**

### `116-P3` — el canal obligado, decimosexta pasada ⇒ ⬜ **NO PUNTUABLE (declarado en el sobre)**

- **Las 4 consultas regionales devolvieron 0 repositorios nuevos verificados: decimosexta
  consecutiva.** **Tasa base 15 de 15 ⇒ margen cero ⇒ no se cobra**, tal como se selló (obligación
  139/142). **Se midió igual, porque un hueco declarado es información y el silencio se parece
  demasiado a la cobertura.**
- **`116-P3a` — la mitad puntuable: ✅ ACIERTO.** Las consultas **GLOBALES** sí devolvieron
  repositorios nuevos verificados: **`alibaba-flyai/flyai-skill`** (MIT leído, 1322 ★),
  **`Trunks820/Yuntu`** (MIT, 54 ★) y **`zero-to-mastery/travel-guide`** (MIT, 120 ★), más
  **`michaelpersonal/trip-optimizer`** publicado **con su ausencia de concesión al lado**.
  🔑 **Primera vez que esta KB mide las dos mitades del canal por separado: la regional está agotada,
  la global NO.**
- 📌 **Y la lección de `retail` 89 aplicada en vez de citada:** las consultas globales también
  devolvieron agentes de propósito general con licencia verificada (OpenHands, browser-use, CrewAI,
  Agno). **No son de viaje y NO se escribieron en las tablas.**

### `116-P4` — qué cubren los cinco parsers de SSIM ⇒ ✅ **ACIERTO, 4 de 5** (cota `≥ 3`)

Declaran capítulo o tipos de registro **leídos del README**: `Gna.Iata` (**cap. 6 y 7**, y el único
que **escribe**), `iata-ssim` (**cap. 7**, con 4/5/6 *«coming soon»* en tabla de estado),
`rusty-ssim` (**registros 2/3/4**) y `ssimparser` (**cap. 7**). `ezzaze/ssim-parser` no nombra ninguno.

- **`116-P4a`: 0 de 5 emite NDC ⇒ confirmado, y NO PUNTUABLE**, declarado así en el sobre por margen
  negativo. **Se midió para dejarlo con ruta y línea.**
- 🥇 **El hallazgo que no estaba en la cota: los capítulos 4 y 5 —`SSM` y `ASM`, los mensajes de
  CAMBIO— no están implementados en NINGUNO.** 📌 **Con abierto se CARGA un horario aéreo; no se
  PROCESAN sus actualizaciones.** ⇒ `Patrón 208`.
- 🔴 **Y la reserva que hay que leerle al cliente, del propio autor:** `iata-ssim` declara ser **«en
  gran parte GENERADO POR AI»** y estar validado contra la edición de **marzo de 2012**.

### `116-P5` — el puntero regional ⇒ ✅ **ACIERTO, desfase `[0,0,0,0,0]`**

Verificado contra **`git show HEAD:intel/market.md`** —el fichero ANTES de tocarlo— y no contra mi
propio fichero a medio escribir (`115-D7`). **562 · 4417 · 9197 · 13480 · 18205**, exactamente lo que
la 115 publicó. ⇒ **la racha honesta de desfase cero llega a 16.**

- **`116-P5a`: ✅ ACIERTO.** Tras el append: **UNA** `## Opportunities by region`, **cuatro** `###`,
  **cero** `### Global`, **cuatro** bloques `#### Añadido pasada 116`, cada uno bajo su región.
  **Contado con regex anclada a línea sobre el fichero releído**, no afirmado de palabra (`115-D8`).

---

## Nueve defectos, los nueve míos, y dos los imprimió un control antes de tocar dato nuevo

| id | Qué | Por qué importa más que el acierto de al lado |
|---|---|---|
| **`116-D1`** | mi operador de serie de ruido se autotituló «ESTRICTO» siendo **más laxo que el laxo de la 115**: 235 lecturas / máx. `#1901` contra 91 / `#54` | **La regla de flota aplicada tal cual habría publicado `#1902`, saltando 1846 ids.** El excedente son **cuatro numeraciones ajenas**, y la cuarta es **`NAIC #632`**, un número de **ley modelo del regulador de seguros**: contenido del vertical con la forma exacta de un id ⇒ **obligación 143** |
| **`116-D2`** | forma **corta** de Apache-2.0 rechazada | **Le dio la vuelta a un veredicto sellado**, en dirección de infracontar lo permisivo |
| **`116-D3`** | **quinto canal**: `DESCRIPTION` de R; el `LICENSE` son 34 B de parámetros | **Un barrido de 52 rutas sobre NOMBRES es estructuralmente ciego.** Los tres son del **`Ipea` federal brasileño** |
| **`116-D4`** | `Patr[oó]n` **no coincide** con `Patrón`: un multibyte en una clase POSIX ocupa un hueco de un byte | Mi primera lectura dio máx. **144 / 132**; los reales son **202 / 142**. **Escribir `Patrón 145` habría colisionado con 58 patrones vivos.** Familia exacta de `89-D6` |
| **`116-D5`** | `CC-BY-SA-4.0` ⇒ `familia: null` **con 20 139 B de concesión delante** | «No nombrable» archivado al lado de «ausente» |
| **`116-D6`** | `PolyForm Noncommercial 1.0.0` ⇒ `null` | 🔴 **No comercial es la respuesta OPUESTA a permisiva, en el mismo cubo.** Familia de la 114 (Prosperity) con **otra** familia no comercial |
| **`116-D7`** | `MobilityData` parte el repo **por TIPO DE ARTEFACTO** en una frase (prosa CC-BY-3.0 / código Apache-2.0) | Un lector de **una familia por fichero** no puede representarlo |
| **`116-D8`** | ruta relativa después de un `&` | Abortó en vez de medir mal. Familia de `89-D2` |
| **`116-D9`** | el verificador regional **LOCALIZABA** con regex anclada a línea y **COMPROBABA** con subcadena | La subcadena coincide con **13 menciones en prosa**: **habría contado 14 donde hay 1.** Abortó en vez de pasar mal, pero **habría impedido una publicación correcta.** Misma raíz que `116-D1` |

🔑 **Cuatro de los nueve (`D2`, `D3`, `D5`, `D6`) son la MISMA familia: `null` del lector leído como
«no hay concesión».** En los cuatro casos había una concesión real delante —larga, en otro fichero,
de contenido o no comercial— y en **dos** la respuesta correcta era **opuesta** a la archivada.
📌 **La regla que esta pasada deja: `null` no es un valor, es una pregunta sin responder.**

---

## Lo que esta pasada deja medido para la siguiente

- ✅ **`NOASSERTION` ⇒ 52,9 % permisivo** sobre 34, con el lector corregido. **Nominación 4 de la 115:
  CONTESTADA.** ⇒ `Patrón 204`.
- ✅ **Quinto canal de declaración identificado y con receta por lenguaje** (6 ficheros). ⇒ `Patrón 206`.
- ✅ **El puente `EDIFACT SKDUPD → GTFS` existe**, lo publica `UICrail`, y **no se puede usar**: sin
  concesión en 52 rutas, `pip install merits` ⇒ **PyPI 404**, 1 ★. ⇒ `Patrón 203`.
- ✅ **Estrato `railML` publicado**: 16 sondeados, **7 permisivos con la concesión leída**, 3
  copyleft/EUPL, **6 sin concesión** — dos de ellos de **Trafikverket**. ⇒ `Patrón 173`, **octava
  pasada**, marcador **3 a 5**.
- ✅ **`UICrail` entera: 26 repos, 0 permisivos, 16 `CC-BY-SA-4.0`** sobre **ontologías**. ⇒ `Patrón 205`.
- 🔴 **La tasa base de captura es propiedad de la CESTA, no del canal.** ⇒ `Patrón 207`, y **nominación
  2 de la 117: declarar la regla de selección ANTES de elegir las agujas.**
- 🔴 **`Patrón 198` (ningún predictor bate a la mayoritaria) queda EN SUSPENSO, no cerrado:** sus tres
  medidas se hicieron contra una mayoritaria que esta pasada demuestra dependiente de la muestra.
- ✅ **Racha honesta de desfase cero del puntero regional: 16.**
- 🔴 **La licencia propia de `gmilano/travel-kb`: CUADRAGÉSIMA CUARTA pasada sin concesión.**

**El sello de esta pasada NO fue anotado:** `git diff 915a814 -- compose/predictions_pasada116.md`
entre su commit y `HEAD` sale **vacío**, verificado antes de este marcador.
