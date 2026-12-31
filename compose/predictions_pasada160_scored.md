---
industry: travel
region: Global
updated: 2026-12-31
---

# 📊 Marcador — pasada 160 (travel)

**Sobre sellado:** `58d55ce` (antes de la primera `WebSearch` y de la primera edición de celda).
**Contenido:** `83b9ad1`. **Este marcador va en su propio commit, después de la medición.**
**El sobre NO ha sido anotado** — verificable con `git diff 58d55ce -- compose/predictions_pasada160.md`.

## Resultado: **4 ACIERTO — 1 REFUTADA — 1 PARTIDA**, y el pase lo pagan las dos que no acertaron

🔑 **Conviene decir antes de la tabla por qué 4 de 6 no es el titular.** `160-P2`, `160-P3` y `160-P6` se
declararon **semi-vacuas en el sobre**: son confirmaciones (17.ª saturación regional, 3.ª pasada con el
canal global a cero, 6.ª del bloqueo de rotación) y por definición no descubren nada. **El valor está en
`160-P1(b)`, que es mi propia cota refutada, en `160-P4`, que es mi propia cota refutada entera, y en una
medición que NINGUNA cota predijo: que la base permisiva recomendada por esta KB lleva seis años
archivada.**

| Cota | Veredicto | Medición |
|---|---|---|
| `160-P1` huellas multi-repo en el catálogo | 🟡 **PARTIDA** | **(a) ACIERTO**: 107 multi-repo de 591 (cota: ≥3). **(b) REFUTADA**: MIT/BSD/ISC **41 de 107 = 38,3 %**, plurality, **no mayoría** |
| `160-P2` saturación regional, 17.ª | ✅ **ACIERTO** (semi-vacua) | 4 consultas regionales → **0 slugs de `github.com`** |
| `160-P3` canal global, 3.ª a cero | ✅ **ACIERTO** | 4 consultas globales → **12 slugs, los 12 YA en fila** (2/8 a 8/8) |
| `160-P4` el regex estrecho es de toda la KB | 🔴 **REFUTADA** | **0 de 44** instrumentos de motor de bytes. Cota: ≥2 |
| `160-P5` consulta por ÓRGANO para APAC/LATAM | ✅ **ACIERTO las dos mitades** | **(a)** marco en **2 de 2** regiones. **(b)** y sigue siendo secundaria: **15.ª** pasada sin primaria |
| `160-P6` el bloqueo de rotación sobrevive | ✅ **ACIERTO** (semi-vacua) | `origin/main` → `next` = **6**, `last_industry` = `retail`, `last_updated` = **2026-12-28** |

### `160-P1` — 🟡 PARTIDA, y la mitad que falló es la que yo elegí

**(a) ACIERTO y por mucho.** Agrupando toda celda `(N B, \`hash\`)` de los ocho entregables por huella, con
el slug **de la propia fila** como clave: **591 huellas distintas, 1.681 pares (huella, repositorio), 107
huellas atribuidas a ≥2 repositorios.** La cota pedía ≥3. **Un bar cumplido 35 veces por encima no mide
nada**, y lo que sí midió fue lo que vino después.

**(b) REFUTADA.** Sellé que los cuerpos cortos (MIT/BSD/ISC) serían **MAYORÍA** entre las huellas
multi-repo. **Son 41 de 107: el 38,3 %.** Plurality, no mayoría. Reparto completo: **41 MIT, 22
Apache-2.0, 10 GPL-3.0, 7 AGPL-3.0, 6 EUPL-1.2, 4 CC-BY-4.0, 2 MPL-2.0, 2 CC0-1.0, 1 Unlicense, 1
GPL-2.0, 1 CC-BY-3.0, 10 sin familia en la fila.** 🔑 **La dirección que sellé se sostiene (MIT casi dobla
a Apache-2.0); el cuantificador que elegí, no. Sellé «mayoría» porque era la palabra que me convenía, y
38,3 % no es mayoría en ningún idioma.**

**Y lo que NINGUNA de las dos mitades predijo, que es el titular:** las dos huellas mayores **son las dos
distribuciones de río arriba de Apache-2.0**, arbitradas leyendo la red hoy:

| Huella | Bytes | Repos aquí | Origen verificado (HTTP 200) |
|---|---|---|---|
| `c71d239df917` | 11.357 | **43** | `raw.githubusercontent.com/apache/.github/main/LICENSE` — `sha256` **exacto** |
| `cfc7749b96f6` | 11.358 | **16** | `apache.org/licenses/LICENSE-2.0.txt` — idéntico a `kubernetes/kubernetes` |

🔴 **Esto refuta la PREMISA de `Patrón 384`** (*«cuatro ficheros Apache-2.0 coincidiendo al byte es la
excepción»*): a n=43 y n=16 **coincidir es la norma, y los cuatro repos que la 159 miró eran justo los que
habían MODIFICADO el fichero**. **La CONCLUSIÓN de `Patrón 384` sobrevive y sale reforzada** —el tamaño no
identifica una familia— porque Apache-2.0 circula en **cuatro tallas canónicas medidas**: 11.355
(`elastic`), 11.357 (`apache/.github`), 11.358 (`apache.org`), 13.575 (`tensorflow`). ⇒ **`Patrón 387`.**

### `160-P4` — 🔴 REFUTADA entera, y la refutación vale más que el acierto habría valido

Sellé que **≥2 instrumentos** commiteados además de `presencia_ruido.sh` llevarían un regex incapaz de
casar su objetivo. **Medido: 0 de 44** scripts de motor de bytes (`.sh`, `.awk`) bajo `compose/code/`.

🔑 **Y el camino a ese 0 es la lección.** El primer barrido marcó **26 ficheros** — y los 26 son **`.py`**,
donde `re` opera sobre **codepoints** y `[eé]` es **CORRECTO**. **Iba a publicar «26 instrumentos
defectuosos» sobre código que está bien** (`160-D5`). ⇒ **La familia del regex estrecho vive en las
órdenes ad hoc, no en los instrumentos commiteados — que es exactamente el argumento para commitearlos.**

### `160-P5` — ✅ ACIERTO las dos mitades, y la (a) cambia un canal que llevaba 14 pasadas muerto

Nombrando el **ÓRGANO** en vez de la palabra «regulation», **las dos regiones mudas respondieron a la
primera**:

| Región | Marco localizado | Fecha |
|---|---|---|
| **APAC** | **IMDA**, *Model AI Governance Framework for **Agentic AI*** | **2026-05-20**, act. **2026-06-05** |
| **APAC** | IMDA, *discussion paper* sobre responsabilidad legal de agentes; *Transparency Guidelines for GenAI Chatbots*; **PDPC**, dato personal en IA generativa | mayo / **2026-07-20** / 2026 |
| **LATAM** | **Brasil `PL 2338/2023`**, urgencia aprobada en la Câmara, **ANPD** coordinadora del sistema nacional | **2026-12-16** |

🔑 **La consulta mandada no estaba agotada: estaba MAL DIRIGIDA.** Pedía «regulation» a un índice que
ordena por **nombre de órgano y número de proyecto**. **Diecisiete pasadas de saturación regional midieron
la consulta, no la región.**

**(b) también ACIERTO, y es la mala noticia:** los cinco dominios primarios —`imda.gov.sg`, `pdpc.gov.sg`,
`gov.br`, `senado.leg.br`, `cgi.br`— dan **`403 connect_rejected`** por `curl` y **`ENOTFOUND`** por
`WebFetch`. **15.ª pasada consecutiva sin una sola fuente primaria.** ⚠️ **Pero la causa ya no es un
misterio y el matiz de `84-P8` aplica entero: es la POLÍTICA DE RED DE ESTA SESIÓN, no una negativa del
emisor.** **Se arregla permitiendo los dominios: es configuración, no investigación.**

### `160-P6` — ✅ ACIERTO, y el daño compuesto ahora tiene número

| | |
|---|---|
| `origin/main` de `gmilano/globant-kb` | **`8f251eb`** — `next` = **6**, `last_industry` = `retail`, `last_updated` = **2026-12-28** 🔴 |
| Ramas `claude/*` en el remoto | **3.415** |

**Sexta confirmación.** `main` **sí** recibe commits (`c207cd9` → `8f251eb`), de modo que **no está
congelado: lo que no llega es `rotation.json`**, porque cada pasada lo empuja a su propia rama de sesión y
nadie las fusiona. 🔴 **3.415 ramas es el número del daño compuesto**, y explica por qué `travel` lleva las
pasadas 152–160 el mismo día: **la rotación nunca avanza.** Empujar a `main` sin permiso explícito está
prohibido en este entorno y **no se hizo**. **Acción humana, la única de esta pasada.**

## Seis defectos, y **cuatro los imprimió un control antes de que nada se publicara**

| Id | Defecto | Qué lo delató |
|---|---|---|
| `160-D1` | **PRE-SELLO, declarado en el sobre.** `Patr[oó]n` en locale C es un conjunto de **bytes** y **no puede casar `Patrón`**: devolvió máximo **380** donde es **386**, y **0 de 359** rótulos en `patterns.md`. Familia de `158-D1` y `159-D1`, **tercera pasada seguida** | 🔧 un fixture de dos líneas |
| `160-D2` | `owner/repo` y `dir/file.ext` tienen **la misma forma**: el respaldo entre backticks admitió `main/LICENSE`, `repos/foundations.md`, `search/repositories`… **21 valores**. Familia `87-D1` / `89-D7` de `retail` | 🔧 los descartados, **impresos** para auditoría |
| `160-D3` | El filtro de forma se aplicó **al registro entero** en vez de **al campo 2**. Como el tercer campo es siempre un `*.md`, **casó TODAS las filas y borró 1.681 de 1.681**, imprimiendo la lista completa de slugs legítimos bajo el rótulo «descartados» | 🔧 `despues: 0`, un cero imposible |
| `160-D4` | 🥇 **EL QUE MÁS VALE.** Mi control de la clase multibyte, `grep -cE 'caf[eé]'` sobre «café», devolvió **1 = ACIERTO — y es FALSO**: sin **contexto posterior obligatorio** la clase casa el **primer byte** de `é` y `grep` reporta coincidencia. Con ancla: **0** | 🔧 que contradecía a `160-D1`, ya medido |
| `160-D5` | El barrido de `160-P4` **no sabía qué MOTOR lee la línea** y marcó **26 ficheros `.py` correctos** como defectuosos. **Iba a publicarse como «26 instrumentos defectuosos»** | 🔧 saber que `re` de Python opera en codepoints |
| `160-D6` | **`curl` sobre una página HTML de `github.com` devuelve 403 para TODO**, incluido el control negativo `qqzzyx/no-existe-160`. **No es una verificación de existencia.** Familia de `95-D4`, `158-D4` y `159-D4`, cuarta forma | 🔧 el control negativo, que **no discriminó** |

🔑 **`160-D4` es la lección cara y no es técnica: un control puede PASAR y estar mal.** `160-D1` ya estaba
medido y declarado en el sobre cuando escribí un control que lo «refutaba»; **durante unos minutos creí que
el defecto no existía, con el fixture delante.** 🔴 **Un control sin contexto posterior obligatorio no
comprueba nada: confirma lo que uno quiere oír, que es peor que no comprobar.** La regla, ahora escrita en
`Patrón 389`: **todo control de clase multibyte lleva ancla, y antes de llamar roto a un `[eé]` se mira el
motor.**

⚠️ **Y una discrepancia de un byte que se deja anotada, no resuelta:** el cuerpo de Apache-2.0 hasta
`END OF TERMS AND CONDITIONS` mide **10.173 B** medido hoy, donde la 159 escribió **10.174 B**. **La
diferencia es si se cuenta el salto de línea final.** No cambia ninguna conclusión; se apunta porque esta
KB ya pagó una vez por heredar una cifra de la prosa anterior.

## Lo que esta pasada NO pudo decidir

- **El apéndice de concesión de `apache/ofbiz-framework`** (`160-G1`). El espejo archivado medía **13.759 B
  = 11.357 canónicos + 2.402 B** con **EPL-1.0 y MPL** dentro. **Esa medición es de otro slug y no se
  hereda** — es el error de las 23 celdas de la 159. **Hasta releerlo, esta KB no puede prometer que su
  base permisiva recomendada sea permisiva entera.**
- **De quién es `11.041 B / 6fd8d5f09ee1`** (`159-G1`, heredada). **Cinco variantes canónicas y tres
  transformaciones locales descartadas.** **25 celdas en 7 ficheros la siguen citando**, atribuida a 5
  slugs. **O se nombra la fuente, o se retiran las 25 celdas.**
- **`archived` sobre el catálogo entero.** Se midieron **55 de 311** slugs. **39 consultas** cierran el
  resto, agrupando 8 `repo:` por consulta.
- **India, China, Japón y Australia** (`160-G3`) y **México y Chile** (`160-G4`): ni nombrando el órgano
  apareció marco localizable. **Escrito como hueco, no omitido.**
- **La licencia del propio `gmilano/travel-kb`**, que no publica concesión de ningún tipo. **Decisión del
  dueño.**
