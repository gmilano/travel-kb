# Marcador — pasada 138 (`travel`)

**Medido DESPUÉS, en su propio commit.** El sobre (`compose/predictions_pasada138.md`) no se anotó:
`git diff dd38242 -- compose/predictions_pasada138.md` = **vacío** (comprobado dos veces, antes y
después del commit de contenido).

## Las seis cotas

| cota | bar sellada | medido | veredicto |
|------|-------------|--------|-----------|
| `138-P1` | predicción **2 de 8** con fichero de concesión en su rama real; ACIERTO en **[0,4]**, REFUTADA si ≥ 5 · ≥ 18 grafías · rama de `--symref` · celdas que cambien nombradas | **1 de 8** (`komoot/photon`) · 18 grafías × 8 repos · **2 celdas confirmadas y nombradas**, 6 declaradas «sólo README» | **ACIERTO** |
| `138-P2` | predicción **28 de 31** byte-idénticos a la rama real; ACIERTO en **[24,31]** | **21 de 31** (14 concesiones idénticas, 8 READMEs divergentes, 1 ausente) | 🔴 **REFUTADA por 3** |
| `138-P3` | predicción **2 de 25** cambian de familia; ACIERTO en **[1,6]**, **REFUTADA en 0 y en ≥ 7** | **3 de 25** · los 25 leídos de su propia rama · **22 confirman** | **ACIERTO** |
| `138-P4` | las **4 fixtures de articulado ÍNTEGRO** dan 0 marcas **Y** el recuento limpio se mantiene en **11 ± 2** | fixtures **0 de 4 fallan** ✅ · recuento **14** ❌ (bar `[9,13]`) | 🔴 **REFUTADA por 1** |
| `138-P5` | **≥ 5 normas citables NUEVAS** por el canal de dominio oficial | **5** (de las cuales **sólo 2 vinculantes**) | **ACIERTO** |
| `138-P6` | un `git push --dry-run` de un commit de rotación a `origin/main` es **ACEPTADO** | **ACEPTADO**, `dcd1f68..5c94651  HEAD -> main`, exit 0, con control positivo al lado | **ACIERTO** |

**4 ACIERTO — 2 REFUTADA.**

## 🔑 Lo que de verdad pasó en esta pasada: `obligación 145` se puso cara y se pagó

La 137 escribió `obligación 145` —*cuando un arreglo del instrumento mueve el resultado hacia la
predicción, el número nuevo se publica SIN PUNTUAR y la cota conserva su veredicto original*— en una
pasada en la que le salía barato. **Esta pasada la activó dos veces, y la segunda duele:**

| cota | instrumento de la cota | instrumento arreglado **después** | qué se hizo |
|------|------------------------|-----------------------------------|-------------|
| `138-P1` | **1 de 8** | **2 de 8**, *el número sellado exacto* (al añadir 12 rutas REUSE) | **ACIERTO por el 1.** El 2 se publica sin puntuar |
| `138-P4` | **14** | **11**, *el centro exacto de `11 ± 2`* (al descontar sintaxis Markdown) | 🔴 **REFUTADA se queda.** El 11 se publica sin puntuar |

**La tentación en `138-P4` era exacta y escrita:** la bar decía `11 ± 2`, el instrumento limpio
devuelve **11 clavado**, y bastaba con decir *«la predicción era buena, el instrumento estaba
sucio»*. **Se rechaza por la misma razón que la 137 rechazó su propio caso:** el descuento de
`](http` se escribió **después** de leer el 14, así que la medición ya no es independiente de la
predicción. Puntuarla sería `89-D5` de `retail` y convertiría `obligación 145` en una regla que sólo
se aplica cuando no cuesta nada.

## 🔑 Y las dos refutaciones valen más que tres de los cuatro aciertos

- **`138-P2` (REFUTADA en 21)** produjo la regla de reparación entera (`Patrón 282`): **8 de las 9
  divergencias son READMEs**, las concesiones aguantan 14 de 16, **y por eso la reparación se parte
  por tipo de fichero y no por rama**. Sin esa refutación, `138-M3` habría renombrado 31 cuerpos
  afirmando de 9 de ellos algo que su rama no dice.
- **`138-P4` (REFUTADA en 14)** produjo `Patrón 283`: la marca de ruta **disparaba sobre
  `](https://github.com/owner/repo`**. La 137 descontó el articulado de las licencias y **dejó en pie
  la sintaxis de enlace**; las cuatro fixtures de articulado íntegro **no podían cazarlo porque
  ninguna contiene Markdown**. Y aun así las fixtures hicieron su trabajo: **tres de las cuatro
  disparan `excluding` a secas**, lo que confirma contra textos completos la regla que la 137 sólo
  había probado contra recortes.

## 🥇🥇🥇 `138-P6`: el acierto que tenía que llegar hace siete pasadas

`obligación 128` llevaba siete pasadas declarada «no falsable desde aquí». **Lo era: un
`--dry-run` no escribe nada y responde en una llamada.** El servidor **acepta** el empuje a `main`;
el diagnóstico de la 137 (*«esta sesión no tiene permiso sobre `main`»*) queda **refutado por
medición**, y la evidencia que lo hacía predecible estaba sin leer en la historia del propio
repositorio: **todos los commits `rotation:` de `main` son de un solo padre, no merges.**

🔴 **El dato que convierte esto en el hallazgo de la pasada:** `git log --all | grep rotation`
devuelve commits de gaming, legal, financial, healthcare, media, retail… **y ninguno de `travel`.
Siete pasadas, cero rotaciones, once industrias esperando turno.**

⇒ El bloqueo se **reclasifica de capacidad a política** y el remedio cabe en una línea, para el
dueño. ⇒ `Patrón 285`, `obligación 148`.

## 🔴 La cota que hay que mirar con desconfianza: `138-P5`

**Cumple la bar como está escrita (5 ≥ 5) y se puntúa ACIERTO.** Pero de los cinco instrumentos,
**sólo dos son normas vinculantes** (Decreto 13.197/2026 de Brasil, y el corrigendum del Reglamento
(UE) 2024/1028); los otros tres son **guía** (観光庁/MLIT), **estándar auto-impuesto** (AI Kokkok de
la KTO) e **informe** (OECD Tourism Trends and Policies 2026). Con lectura estricta serían 2 y sería
REFUTADA. **Se puntúa como se selló y se deja escrito que la bar era mala:** ⇒ `obligación 149`,
**definir «norma» antes de volver a usar esta bar**. Una bar cuya palabra clave se define después de
medir no distingue nada.

🔑 **Aun así deja un hallazgo que vale por sí solo:** esta KB cita el **Reglamento (UE) 2024/1028
dieciséis veces** y **nunca había notado que tiene corrigendum** (`32024R1028R(01)`, 2026-09-22).
**El canal que trae una norma no trae sus correcciones salvo que se le pregunte por ellas.**

## Siete defectos, dos de ellos impresos por un control antes de tocar un dato

| id | qué | dirección del daño |
|----|-----|--------------------|
| **`138-D1`** | **`curl -sI` ya no da 403 por este proxy: su primera línea es el CONNECT y vale `200` para un recurso 404** | 🔴 **permisiva** — no falla, miente |
| `138-D2` | mi fixture positiva de MIT era un recorte de una línea; el lector la rechazó con razón. **Se arregló la fixture, no el lector** | segura |
| `138-D3` | 18 grafías **en la raíz** no ven el layout REUSE — **y esta KB ya tenía publicado que `transmodel-api` es REUSE** | 🔴 permisiva (declara ausencia falsa) |
| `138-D4` | **la ausencia de un NOMBRE no es la ausencia de una CONCESIÓN**: `novu` no tiene `LICENSE` en `next` y tiene `LICENSE-MIT` | 🔴 declara ausencia falsa |
| `138-D5` | el instrumento comparó `OTRA` archivada con `OTRA` leída y escribió «igual». **Dos desconocidos comparados dan iguales** | 🔴 **confirmación falsa** |
| `138-D6` | la marca de ruta disparando sobre `](https://github.com/…` | infla el recuento |
| **`138-D7`** | 🔑 el reparto fantasma/única-copia se calcula **por entrada contra el corpus original** y **no pregunta si dos entradas CONVERGEN en el mismo destino**. La reparación **se negó a sobrescribir y lo imprimió** | lo habría perdido un cuerpo |

🔴 **Y una corrección a mi propio diagnóstico, escrita porque llegó a quedar en el instrumento:**
atribuí la colisión a **filas duplicadas en `mal_archivados`** y **es falso — los 65 triples son
distintos**. La colisión es **convergencia**, no duplicación, y sólo lo dijo mirar las dos entradas
de `etalab/transport-profil-netex-fr` una al lado de la otra.

## Lo que esta pasada deja medido y cerrado

- **Corpus reparado:** 405 → **367 nombres**, 419 → **380 ficheros**, directorios sellados 396 →
  **358**, fantasmas `main`/`master` **36 → 0**. Delta atribuido fichero a fichero (**34 + 3 + 1 = 38**),
  `denominadores.py` vuelve a **`CONSISTENCIA: OK`** contra `pasada138_denominador.json`, que
  conserva el de la 135 como historia.
- **Cinco nominaciones de la 137 cerradas por medición** (las 11 celdas, los 65 mal archivados, las
  16 ramas raras, el barrido de alcance y la rotación). **Ninguna se re-nomina sin fichero y línea
  nuevos.**
- **Una celda de entrega corregida:** `medusajs/medusa` deja de publicarse como MIT a secas en
  `repos/foundations.md` y `verticals/solutions.md`.
- **Tres celdas rescatadas del cajón «sin familia»:** los tres `openimis/*`, a `AGPL-3.0` **por
  PARÁFRASIS**, con el canal nombrado.
