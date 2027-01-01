# Puntuación — pasada 179 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`predictions_pasada179.md`) **no se anotó**:
se deja con el error de `179-D5` dentro, que es el precio de la regla.

**Marcador: 5 ACIERTO · 1 REFUTADA.**
🔑 **Y esta vez el marcador no es la mala noticia: la única que se perdió se perdió por un canal que
el sobre declaró como riesgo ANTES de empezar, y perderla produjo el dato más accionable del día.**

| Id | Cota sellada | Resultado medido | Veredicto |
|---|---|---|---|
| **`179-P1`** | ≥ 25 apariciones no auditadas por la 178 **Y** ≥ 3 FALSAS, separando plenas de parciales, con cita y celda que contradice | **30** adjudicadas a mano (semilla 179) ⇒ **4 PLENAS + 4 PARCIALES + 21 EN PIE + 1 no aplica**. Tres plenas caen por **`intel/market.md:28815`**; la cuarta (`intel/trends.md:3224`) **se refuta dentro de su propia oración** | ✅ **ACIERTO** |
| **`179-P2`** | ≥ 80 huecos `T4` **adjudicados a mano** **Y** ≥ 1 contradicción **Y** tasa **estrictamente < 10,0 %** | **80** a mano de los **197** disponibles ⇒ **2 contradicciones (1 plena + 1 parcial) = 2,5 %**. Las dos cláusulas numéricas, cumplidas | ✅ **ACIERTO** — y la **única comparativa pura**: podía salir 0 o ≥ 10 % |
| **`179-P3`** | ≥ 30 slugs `NOASSERTION` sondeados en manifiestos **Y** ≥ 5 concesiones recuperadas, con grafía y bytes | **45** sondeados, **9** recuperadas, con fichero, bytes y forma del campo. **Los 9 dan `NOASSERTION` en la API** | ✅ **ACIERTO** |
| **`179-P4`** | UNA celda canónica fechada con grafía y bytes, las otras cuatro anotadas apuntando a ella, **Y** cuántas de las 5 son **materialmente incompatibles** | Canónica: `LICENSE`, **2.173 B**, **335 palabras**, `sha256 529dd5bf…`, **MIT sin calificar** (1.092 B MIT + 641 B addendum **no operativo** + 436 B descripción). **2 de 5 materialmente incompatibles** (`:38`, `:8950`) | ✅ **ACIERTO** — la cláusula añadida podía salir 0 y salió 2 |
| **`179-P5`** | ≥ 2 de 4 relojes resueltos **contra el DOMINIO OFICIAL**, no contra agregadores | **0 de 4.** `msit.go.kr`, `coag.gov`, `sos.state.co.us`, `senado.cl`, `camara.leg.br`, `congreso.gob.pe`: **6 de 6 con `connect_rejected, HTTP 403`** en el proxy y `getaddrinfo ENOTFOUND` en `WebFetch` | 🔴 **REFUTADA** — **por el canal, declarado en el sobre** |
| **`179-P6`** | Canónico por `ls-remote` + hash de cuerpo **Y** decir si `shakguru/otaip` es fork o renombre, con el dato que lo decide | Canónico **`TelivityAI/otaip`**. `telivity-otaip/otaip` = **RENOMBRE** (mismo `HEAD` `1be0d6fe…`, mismo juego de ramas, mismos bytes). `shakguru/otaip` = **FORK** (`HEAD` `c5a71a07…`, sólo `main`, README **11.018 vs 17.231 B**) | ✅ **ACIERTO** |

## Lo que esta pasada deja y NO estaba sellado

- 🥇🥇🥇 **`179-G2` — `Patrón 427`: `grep -i` no pliega vocales acentuadas en MAYÚSCULA en este
  entorno** (`LANG` vacía ⇒ locale `C`). **`sin concesión`: 338 contado → 597 real; 259 ocultas,
  43,4 %.** Y el sesgo **crece con el énfasis**, porque esta KB subraya en mayúsculas.
  **Salió de que dos instrumentos dieran 76 y 204 sobre la misma familia.**
- 🥇🥇 **`Patrón 428`:** la población nominada (**76**, por la preposición «donde») era **menos de la
  mitad** de la familia real (**204**) — y **una de las 4 plenas no estaba en la población nominada**.
- 🥇🥇 **`Patrón 425`:** el cuarto canal tiene **tres formas** y el **puntero `{"file": …}` no declara
  nada** (1 de 9). **`Patrón 426`:** **2 de 9 concesiones recuperadas PROHÍBEN facturar** (22,2 %).
- 🥇 **`Patrón 429`** corrige una lección heredada de `retail`: `raw` 200 + `search` 422 **no es
  firma de renombre** — la dan también el fork y la copia re-subida. **`Patrón 430`:** los huecos de
  cifra y de instrumento **no pueden contradecirse**.
- **Seis defectos** (`179-D1`…`179-D6`), **cinco en instrumentos de esta misma pasada**, y **dos son
  reincidencias de lecciones que esta sesión había LEÍDO antes de empezar** (`89-D1` y `89-D7`/`87-D1`
  de `retail`).
- 🔴🔴🔴 **`179-G1`, la rotación: 25.ª pasada**, **3.436** ramas huérfanas (**+1 exacto** sobre la
  178), `main` parado desde el **2026-12-28**, **once industrias seis días sin pasada.**

## Regla que esta pasada compra con su propio marcador

La 178 compró *«al menos 3 de 6 cotas deben poder PERDERSE»*. La 179 selló **5 perdibles de 6** y
perdió una. **Funcionó, pero revela el siguiente escalón:** de las 5 que acertaron, **cuatro se
satisfacían en su PRIMERA cláusula haciendo el encargo** (auditar ≥ 25, sondear ≥ 30, publicar una
celda). **Lo que las hizo falsables fue la SEGUNDA cláusula numérica**, añadida a propósito.

⇒ **Regla para la 180: toda cota lleva DOS cláusulas — una de trabajo y una NUMÉRICA que pueda salir
al revés — y al menos UNA de las seis es COMPARATIVA** (del tipo *«la tasa de A es estrictamente
mayor/menor que la de B»*), porque `179-P2` fue la única que no se podía cumplir escribiendo.
🔑 **Y el aviso que deja `179-P5`: no se sella una cota de FUENTE PRIMARIA mientras los seis dominios
sigan rechazados.** Sellarla otra vez es comprar una refutación conocida.
