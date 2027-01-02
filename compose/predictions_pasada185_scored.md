# Cuaderno de puntuación — pasada 185 (`travel`) — 2027-01-02

> Sobre sellado en **`8064a4e`**, antes de la primera `WebSearch`. **No anotado**: verificado con
> `git diff 8064a4e -- compose/predictions_pasada185.md` = **vacío**.
> Contenido en **`277df6d`**. Este cuaderno va en **su propio commit**, después de la medición.

## Resultado: **3 ACIERTO / 3 REFUTADA**

| Cota | Veredicto | Cifra |
|---|---|---|
| `185-P1` — ¿la deriva por anteposición generaliza? | 🔴 **REFUTADA** | **1 de 6** (y la población real era **3**) |
| `185-P2` — versión para GNU/EUPL/BSD | 🔴 **REFUTADA** | degradaciones **24 → 0** ✅, exactos **71 → 63** ❌ |
| `185-P3` — grafías rotas | ✅ **ACIERTO** | **9** grafías distintas, **84** celdas (pedía ≥ 3) |
| `185-P4` — 14.ª saturación global | 🔴 **REFUTADA** | **2 de 26** nuevos (pedía 0) |
| `185-P5` — **comparativa** regulatoria | ✅ **ACIERTO** | **3 de 3** regiones (pedía ≥ 2 de 4) |
| `185-P6` — ¿censo sólo desplazado? | ✅ **ACIERTO** | **172 = 172**, multiconjunto idéntico |

🔑 **3 de 6 no es una mala pasada aquí, y el reparto importa más que el recuento: las dos cotas más
caras salieron REFUTADAS y las dos refutaciones son el entregable.** `185-P2` se perdió por **mi
puntuador**, no por el arreglo; `185-P1` se perdió porque **mi cota contó 6 instrumentos donde la
población válida era 3**. Las dos acusan al sobre, no al mundo.

## Lo que se midió en cada una

### `185-P2` — REFUTADA, y el arreglo funcionó del todo
Control de fidelidad (`183-D1`) **pasado antes de puntuar**: 88 cuerpos, **71** exactos, **24**
`E_MAS_BASTO` — las cifras de la 184.

| | Brazo E | Brazo F | Δ |
|---|---:|---:|---:|
| `IGUAL` | 68 | **91** | **+23** |
| `E_MAS_PRECISO` | 2 | 3 | +1 |
| `E_MAS_BASTO` | **24** | **0** | **−24** |
| `FAMILIA_DISTINTA` | 6 | 6 | 0 |
| exactos | 71 | 63 | −8 |
| **jerárquicos (`184-P4`)** | **77** | **77** | **0** |

Los 8 «rotos» son los 8 refinamientos, con `refina(F, oro) = True` impreso uno por uno.
⚠️ **Límite declarado:** `normaliza()` colapsa `BSD-N-Clause` → `BSD` **en los dos lados**, así que
`F3` (recuento de cláusulas) **no puede puntuar**; se emite sin atribuirle mejora.

### `185-P5` — ACIERTO, la comparativa
Canal A (consulta mandada) vs canal B (país + instrumento), mismas 4 regiones.
**A da 0 norma propia nombrable en North America, APAC y LATAM; B nombra instrumento en las 3.**
`SB 26-189` · `Korea AI Framework Act` + `DPDP Rules 2025` · `PL 2338/2023` + `PL 6.237/2025`.
⚠️ Todo de trackers y despachos; **los textos promulgados no se leyeron**.

### `185-P1` — REFUTADA, y la refutación destapó un defecto mayor
`flechas_crudas178.tsv` reproduce la firma exacta (**0/31** vs **67/0**). Los otros cinco, no:
**3 no eran población válida** (columna `sujeto` = etiqueta, no cita) y `cambios184.tsv` **no cita
ninguno de los dos `trending.md`**. Auditarlo destapó el **`Patrón 464`** (el guion bajo borrado:
**0 de 317 filas**, radio **119 de 2.157 slugs**).

### `185-P4` — REFUTADA, con cero cosecha
**24 de 26 ya en censo (92,3 %).** Los 2 nuevos, verificados: `raahi` (MIT leída del cuerpo, **7★,
21 meses**) y `travel-bot` (**sin concesión en 22 sondas**; README: *«Suggested `LICENSE`: MIT»*).
**Ninguno entra en `agents/top.md`.** ⇒ **`Patrón 463`.**

### `185-P6` — ACIERTO, con un matiz que no lo contradice
Re-censo de hoy: **172 celdas, multiconjunto de valores idéntico** ⇒ defecto puramente posicional.
🔑 **Pero `185-P3` muestra que el patrón del censo no casa `CC BY` (con espacio): la población
verdadera es 174.** **`P6` acierta para la definición del instrumento; la definición tiene un punto
ciego. Las dos son verdad.**

## Cinco defectos, y tres los imprimió un control antes de tocar dato

- **`185-D1`** 🔑 **EL QUE MÁS CARO HABRÍA SALIDO.** Mi prueba asumió que la columna `sujeto` de todo
  instrumento es una **cita textual** de la línea citada. En **3 de 6** es una **etiqueta de
  adjudicación** (`North America`) y la línea dice *«la única región donde…»*. Sin auditarlo habría
  publicado *«los instrumentos de adjudicación fallan ~45 % de sus localizaciones»*: **un defecto
  FABRICADO, en lenguaje seguro y con tabla.** ⇒ **antes de contar una población de instrumentos,
  comprobar que la columna que vas a comparar SIGNIFICA lo mismo en todos.**
- **`185-D2`** El control de fidelidad aseveró *«la 184 publicó 138 celdas comparables»*. **Nunca lo
  publicó**: correr `celdas184c.py` **sin tocar** hoy devuelve **100**. Un control que compara contra
  un número **recordado** es `184-D1` en otra grafía, y casi imprime un desvío inexistente.
- **`185-D3`** La cota sellada contra **igualdad exacta** una pasada después de que esta KB publicara
  que la igualdad exacta **castiga la precisión** (`Patrón 456`, métrica de `184-P4`). ⇒ **`Patrón 465`.**
- **`185-D4`** `grep -c '^### Global'` imprimió **`0` y salió con código 1**, cortando la cadena `&&`
  del control de vocabulario. **`89-D1` de `retail`, 17.ª pasada de la familia**; aquí sólo costó un
  re-run porque el `0` era el resultado buscado.
- **`185-D5`** El primer localizador usó «ocurrencia más cercana» y devolvió deltas **38/39/64/63/−11**,
  que se leen como *«el desfase varía»*. **Artefacto del localizador.** Con desfase constante:
  **39 de 39**. **`184-D3` lo salvó.**

## 🔴 La recursión, y cómo se cerró

**Esta pasada también antepone**, así que el desfase fijado a mano (+40 / +65) quedó caduco en cuanto
se escribió la sección de la 185 — **el propio aviso de `Receta P185-1`, disparado contra su autor**.
`repara185.py` se reescribió para **DESCUBRIR y VERIFICAR** el desfase en vez de fijarlo, y se corrió
**después** de la anteposición: redescubrió **+67** (= 40 + 27) y **+125** (= 65 + 60) y validó
**39 de 39**. **Para la 186, los puntos de inserción siguen siendo la línea 17 (`agents/trending.md`)
y la 16 (`repos/trending.md`); los desfases hay que volver a descubrirlos, no heredarlos.**

## Serie de ruido

**Cabeza viva antes: `#406`** (`grep -rIohE 'Serie de ruido #[0-9]+' --include=*.md`, 364 apariciones).
**Consumidos `#407`–`#414`**, uno por fichero en orden de fichero. **Cabeza viva ahora: `#414`.**
🔴 **El campo `travel` de `rotation.json` leía `23`, 383 ids por debajo** ⇒ leerlo solo habría
re-emitido 383 ids en uso. **`noise_series_next` (515, escrito por `retail`) NO entra en el `max`**:
aplicarlo habría abierto un hueco de 101 ids. **Décima industria-pasada que encuentra la trampa.**

## Higiene

- **8 ficheros de contenido + 13 instrumentos, +1.759 líneas y CERO borrados en los ocho.**
- **Las 8 consultas mandadas corridas** (4 globales + 4 regionales) **y escrito su resultado, el cero
  incluido.** 🔑 **Por primera vez en 5 pasadas una mandada SÍ puntuó — y en contra (`185-P4`).**
- **Toda URL de repositorio verificada con `git ls-remote` antes de escribirla: 13 de 14 resuelven.**
  `szabadkaiadam/GDHCN_Hungary` **no resuelve** y se declaró en el texto en vez de publicarse como
  enlace. **`curl -sI` sigue siendo 403 — 17.ª pasada.**
- **Control de cabeceras:** las 8 filas nuevas con palabra de cabecera **tienen fila separadora
  debajo** ⇒ son cabeceras reales, **ninguna compilaría como dato**.
- **Vocabulario de región:** `grep -c '^### Global' intel/market.md` = **0**; cuatro `###` y sólo
  cuatro.
- **Una cota RETIRADA antes de sellar** (nominación 1: sólo **5 de 79** celdas tienen cuerpo legible)
  y **una clase casi-universal tachada** (`CC0`, 50 de 79, una sola versión en su historia).
