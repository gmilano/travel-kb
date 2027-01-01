# Marcador — pasada 173 (`travel`) — 2027-01-01

Commit propio, **posterior** al de contenido. El sobre (`predictions_pasada173.md`) **no se anotó**
— verificado con `git diff dfc19f0 b52e53b -- compose/predictions_pasada173.md` = **vacío**.

## Resultado: **2 ACIERTO / 2 REFUTADA**

| Id | Cota sellada | Medido | Veredicto |
|----|--------------|--------|-----------|
| `173-P1` | ≥ 1 instrumento nombrado y fechado aplicable al viaje desde consultas **nacionales** por EE. UU., Canadá y México | **NY GBL § 349-a** (en vigor 2025-11-10) y la **regla de la FTC sobre reseñas falsas**; Canadá: **Ley 25 de Quebec** | **ACIERTO** |
| `173-P2` | ≥ 1 repositorio de **dominio travel** no citado ya, concesión leída del fichero, desde las 4 consultas globales | **0 de 18** — los 18 slugs ya estaban citados (recuento con frontera) | **REFUTADA** |
| `173-P3` | ≥ 3 de 4 regiones con instrumento nombrado y fechado **Y** ≥ 1 región con CERO | **4 de 4 devuelven al menos uno; ninguna da cero** | **REFUTADA** |
| `173-P4` | ≥ 1 fila de `agents/top.md` publicada como viva con > 12 meses sin push | **21 de 78 filas `OK`** (26,9 %); la peor **150,3 meses** | **ACIERTO** |

## 🔑 Por qué 2 de 4 no es un mal resultado, y dónde estuvo el valor

**El acierto de `173-P1` es el hallazgo más grave de la pasada, y no por acertar.** Los
instrumentos que la consulta nacional «encontró» **ya estaban publicados en esta KB**, con más
detalle del que devolvió la búsqueda: `intel/market.md:1561` (§ 349-a con fecha de vigencia, frase
literal exigida, sanción, exenciones y estado de apelación) y `intel/market.md:1291` (Canadá sin
estatuto federal, Ley 25 de Quebec, cinco leyes estatales, TRAIGA, México sin ley general).
⇒ **Tres pasadas declararon un hueco externo mientras el fichero al que apilaban la sección
contenía la respuesta.** La nominación 5 esperaba que una **refutación** confirmara que el vacío
era del territorio; lo que ocurrió es más barato de arreglar y más caro de haber ignorado: **el
vacío era de la memoria.**

**Las dos refutaciones hicieron trabajo real:**

- **`173-P2`** cierra la discusión sobre el canal global con una **segunda medición consecutiva**:
  0 de 18. No es que falten repositorios — es que **esta KB ya los tiene**. Y lo mismo con la
  inteligencia regional: PROMPERÚ (121 citas), Peru.travel (158), Mincetur (107), Mindtrip (32).
  ⇒ **Lo que esta KB necesita es corrección, no descubrimiento.** Las dos correcciones de esta
  pasada (el slug de OFBiz y la fecha del Anexo III) valen más que cualquier fila que no vino.
- **`173-P3`** **jubila la pregunta**, que es más útil que responderla: «¿qué regiones tienen
  regulación nombrada?» ya no discrimina nada. La que discrimina es **«¿en vigor o proyecto?»**,
  y bajo esa sí hay asimetría: NA, EMEA y APAC operan bajo obligación vigente; **LATAM bajo un
  proyecto parado en la Cámara desde 2025-03-17**.

## ⚠️ Límites de los instrumentos, declarados

1. **`173-P4` se midió sobre una muestra ALFABÉTICAMENTE PRIMERA, no aleatoria**: los 80 primeros
   de los 1.094 slugs en filas de tabla. Sobre-representa nombres que empiezan por dígito o
   mayúscula (proyectos pequeños). **El 26,9 % NO se proyecta al corpus.** Muestreo aleatorio con
   semilla sellada ⇒ nominación 3 de la 174.
2. **El barrido lleva columna de estado y el error NO vota**: 78 `OK`, 1 `NO_INDEXADO`,
   1 `API_ERROR`, y los dos últimos quedan fuera del denominador (lección de la tendencia 44).
3. **El campo `license` del API es una aserción de terceros** y se usó sólo como columna marcada
   «sin verificar»: **31 de 78 (39,7 %)** devuelven `NOASSERTION` o nada. Las tres concesiones que
   esta pasada **afirma** (`apache/ofbiz-framework`, `TelivityAI/otaip`,
   `Azure-Samples/azure-ai-travel-agents`) se leyeron **del fichero**, con ruta, rama y bytes.
4. **Fuente primaria de regulación sigue inalcanzable** (`168-G2`, BLOQUEADA): todo el material
   regulatorio viene de prensa sectorial y firmas de abogados coincidentes, **no del DOUE, del
   Gazette de India ni del Diário Oficial**. Lo de fuente única va marcado `[sin verificar]`.

## Defectos de esta pasada

| Id | Defecto | Cómo se detectó |
|----|---------|-----------------|
| `173-D1` | Contar citas con `grep -F` infló `apache/ofbiz` de **148 a 234** (36,8 %): es **prefijo** de `apache/ofbiz-framework`. 7 de 18 slugs inflados | Control de frontera de palabra, antes de publicar |
| `173-D2` | `compose/patterns.md:690` difería el **Anexo III al `2026-12-02`** — fecha **ya pasada** — dentro de la fila que desmiente *«hay tiempo»*. Correcto: **2027-12-02**. Era 1 de 7 apariciones | Auditoría de la fecha tras medir el Omnibus |
| `173-D3` | **`pydevcasts/travelai` NO EXISTE** (raw 404 ×6, `search` 422, `ls-remote` falla, `user:` ⇒ 0) y esta KB **lo cita 130 veces**. Lo devolvió una consulta de 2027 vía agregador | Control de URL sobre los 39 slugs nuevos, **antes** del commit |
| `173-D4` | **«Se marca, no se borra» re-dispara el verificador por `grep`**: la anotación de corrección cita la fecha mala textualmente, así que el detector seguía devolviendo 1 | Al verificar la propia corrección de `173-D2` |

🔑 **`173-D3` es el que más cerca estuvo de publicarse**: la fila ya estaba escrita con su enlace
markdown cuando el control de URL la tumbó. **Un 404 no es un hallazgo**, y sin ese control esta
pasada habría añadido un enlace muerto a las 130 citas que la KB ya tiene.

🔑 **`173-D4` tiene alcance retroactivo**: esta KB lleva muchas pasadas marcando correcciones sin
borrar, y **cada marca deja la cadena errónea en el fichero**. ⇒ **Cualquier recuento histórico de
«errores residuales» hecho con `grep` desnudo está inflado por sus propias correcciones.**

## Higiene verificada

- **Serie de ruido #311–#318**, una por fichero de contenido en orden de fichero, **cada una
  exactamente una vez** (medido). Publicada desde `max(23, 310) + 1`: el campo
  `noise_series_by_industry.travel` leía **23** frente a una cabeza real de **#310** en los
  ficheros ⇒ **287 ids por debajo**. **Octava medición de la trampa.**
- **Cero filas de cabecera o de ejemplo** como dato (medido sobre el diff).
- **Cero borrados** en los ocho ficheros de contenido, salvo **1** línea: la celda de `173-D2`,
  corregida en sitio.
- **Los dos `trending.md` ANTEPUSIERON** (líneas 17 y 16) y conservan **175** secciones fechadas.
- **`intel/market.md`: cuatro `###` regionales, `### Global` = 0** (medido).
- **38 de 39 URLs nuevas verificadas con `git ls-remote`**; la que falló se publica **sin enlace y
  marcada**.
- **Push verificado**: `git ls-remote origin refs/heads/main` == `git rev-parse HEAD` == `b52e53b`.
