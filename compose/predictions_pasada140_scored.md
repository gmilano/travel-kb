# Marcador — pasada 140 (`travel`) — 2026-12-30

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada140.md`) **no se
anotó**: se comprueba con `git diff 0ce914e -- compose/predictions_pasada140.md` = **vacío**,
verificado antes y después del commit de contenido.

## Las siete cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `140-P1` | `familia_EFECTIVA == OTRA` en **6** de 10 cuerpos de recorte; ACIERTO `[3,8]`, REFUTADA en `0` y en `10` · obligación: columna «¿de quién es esa familia?» para cada no-residual · 12 controles de `v9` impresos antes | **4 de 10** · 12/12 controles · **columna publicada: de 6 familias no residuales, sólo 2 son la del repositorio** | **ACIERTO** |
| `140-P2` | el clasificador de forma coincide con la asignación a mano de la 139 en **7 de 8** repos; ACIERTO `[6,8]`, REFUTADA `≤4` · reglas escritas antes de correr | **3 de 8** · 10/10 controles (uno falló primero ⇒ `140-D1`) | 🔴 **REFUTADA por 3** |
| `140-P3` | **3** de las 22 celdas entregables cambian de VEREDICTO; ACIERTO `[1,6]`, REFUTADA `0` y `≥9` · obligación: fichero + línea + veredicto viejo + nuevo + forma · trampa declarada: convertir `HealthClawGuardrails` en «restringido» = fallo | **4** · las cinco cosas publicadas para las cuatro · **trampa NO pisada** | **ACIERTO** |
| `140-P4` (a) | *comprobación aritmética, DERIVADA:* **8** repos sobreviven al excluir el README por construcción; bar `[5,11]` | **5** (en el suelo) · 🔴 **y la derivación era falsa: caen 9, no 6** | **DENTRO del bar, puntuada APARTE — confirma una resta, y la resta estaba mal** |
| `140-P4` (b) | *la predicción:* **2** marcas en el fichero de concesión o en uno que la concesión NOMBRA; ACIERTO `[1,4]`, REFUTADA `0` y `≥7` | **7**, justo en el borde · 0 marcas en un tercer fichero no nombrado | 🔴 **REFUTADA** |
| `140-P5` | **0** cuerpos cambian de familia al añadir las 4 cadenas ES/PT; ACIERTO `[0,2]`, REFUTADA `≥3` · **obligación: publicar el denominador de cuerpos en ES/PT, y si es 0 decir que la medición no mide nada sobre el sesgo** | **0** · **denominador: 0 de 182 grants en ES/PT/IT; 21 de 21 no ingleses son README; las 9 formas disparan en 0 de 374** | **ACIERTO — y la obligación lo convierte en el cierre de la nominación** |
| `140-P6` | las consultas REGIONALES devuelven **0** repositorios verificados nuevos; `≥1` REFUTADA · 2 controles positivos + 2 negativos NUEVOS antes del veredicto | **0 de 0** — las 4 consultas no devolvieron **ni un repositorio** · 4/4 controles | **ACIERTO** (undécima saturación) |
| `140-P7` | las consultas GLOBALES devuelven **≥1** repositorio verificado nuevo; `0` REFUTADA | **0** · 11 slugs: 9 ya en fila, 1 inexistente, 2 que son alias de renombre y copia de 2 refs | 🔴 **REFUTADA** |

**4 ACIERTO — 3 REFUTADA**, más una comprobación aritmética puntuada aparte.

## 🔑 Lo que de verdad pasó en esta pasada

**El acierto más valioso es el que vale 0 y lo salva una obligación, y las dos refutaciones valen
más que dos de los aciertos.**

**`140-P5` ACIERTO en cero.** Un acierto en cero normalmente no dice nada: por eso el sobre obligó a
publicar el **denominador**. Y el denominador cierra una nominación que venía abierta desde `retail`
y que dos pasadas de `travel` habían arrastrado: **de los 182 ficheros de concesión del corpus,
CERO están en español, portugués o italiano, y los 21 cuerpos no ingleses son `README.md` los 21.**
No hay sesgo de vocabulario **porque no hay nada sobre lo que el vocabulario pueda disparar**. ⇒
`Patrón 293`. **Sin la obligación sellada, esta pasada habría apuntado «ACIERTO, 0 cambios» y habría
dejado la nominación viva otra vuelta.**

**`140-P2` REFUTADA, y es la que enseñó.** Cinco discrepancias, **cuatro causas, ninguna la
taxonomía**: el énfasis `**` de markdown parte la frase, el plural no casa el singular, el reparto de
licencia está en una **tabla** y no en una frase, y un **adjetivo** se mete entre el número y su
unidad. H1+H2+H3 llevaría a **6 de 8** y se publica **SIN PUNTUAR** (`obligación 145`). Es `137-P2`
otra vez: **predicción razonable, instrumento malo.**

**`140-P4` REFUTADA en las dos mitades y en la misma dirección — `140-D4`.** Sellé los dos bares
contra los números de la 139 (*«6 marcas espurias»*, *«2 marcas sanas»*) **sin comprobar que eran
sólo sobre las marcas `ruta`**. Caen **9 repositorios** y hay **7** marcas sanas. Es `139-D3` con
otra ropa, y peor: **la población sí estaba contada; lo que no comprobé fue QUÉ contaba.**

**`140-P1` ACIERTO, y el número es lo de menos.** Lo que importa es la columna obligada: `v9` pone
familia a 6 cuerpos y **sólo 2 son la familia del repositorio**. `medusa/ENTERPRISE-LICENSE.md` →
`MIT` porque el `not` está dos palabras a la izquierda. ⇒ `140-D2` + `Patrón 290` +
`lector_concesion_v10.py` (9/9), con **radio de daño medido en 0 de 389 cuerpos** — no supuesto.

## Cinco defectos, tres impresos por un control antes de tocar un dato

- **`140-D0`** — `compose/predictions_pasada139_scored.md` **no existía**. Reparado por
  transcripción, diciéndolo dentro del propio fichero.
- **`140-D1`** — la regla de la forma 6 casaba el **aviso de permiso de la MIT**
  (*«software and associated documentation files»*). **`137-D2` reencarnado**; lo paró un control
  NEGATIVO antes de abrir el primer cuerpo.
- **`140-D2`** — **`v9` no tiene canal de NEGACIÓN** y lee una prohibición como una concesión. El
  resultado no es `OTRA`: es **una familia permisiva con pinta de respuesta**. Cuarta vez que esta
  flota se equivoca hacia lo permisivo.
- **`140-D3`** — el control de idioma falló y **lo que estaba mal era mi EXPECTATIVA**: el fichero es
  **bilingüe** (IT=18, EN=17) y la regla de dominancia se negó a elegir, que es lo correcto. Se
  añadió la clase `BILINGUE`: **no se baja el umbral para que salga un idioma, se amplía la taxonomía
  para que quepa lo que hay.**
- **`140-D4`** — dos bares sellados contra números de la pasada anterior **sin comprobar su UNIDAD**.

## Fichas de control de esta pasada

| instrumento | controles | resultado |
|---|---|---|
| `lector_concesion_v9` | 12 | **12/12** antes del primer cuerpo |
| `lector_concesion_v10` (nuevo) | 9 | **9/9**, incluido uno que prueba que **`v9` sí se equivoca** |
| clasificador de forma `formas140.py` | 10 (6 POS + 4 NEG) | **10/10** tras `140-D1` |
| `alcance140.py` | 4 de marca + **2 de CONSTRUCCIÓN que CUENTAN los README excluidos** | 166 de 374 fuera, 0 entre los 208 devueltos |
| `idiomas140.py` | 7 | **7/7** tras `140-D3` |
| `sonda_concesion.sh` | 1 POS + 2 NEG | 2 ficheros / 0 / 0 |
| presencia en la KB (`grep -F`) | 2 POS + 2 NEG nuevos | 37 y 19 presentes / 0 y 0 |

## Lo que esta pasada NO hizo, y se dice

- **No añadió ni una fila de agente ni una fila fundacional.** Los dos canales de búsqueda del prompt
  están saturados a la vez por primera vez. Rellenar con los 9 que ya estaban habría falseado la
  señal que **es** el hallazgo (`89-P5` de `retail`).
- **No convirtió `HealthClawGuardrails` en «restringido»**, que era la trampa declarada en el sobre.
- **No re-puntuó `140-P2` con el instrumento arreglado**, aunque el número mejoraba de 3 a 6.
- **No tocó el sobre.**
