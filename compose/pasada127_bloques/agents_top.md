
---

## Pasada 127 (2026-12-30) — 🥇🥇🥇 La regla que esta KB mandó implementar declaró NO CONCEDE la primera OSL que tocó, y el culpable es la palabra «hereby»

`Patrón 243` (pasada 126) dejó la regla **enunciada y sin implementar**: *una concesión se
reconoce por el **verbo que otorga**, no por el título ni por el tamaño*. La nominación 1 de esta
pasada ordenó implementarla y re-enumerar. Está implementada en
**`compose/lector_concesion_v3.py`**, con los **dos controles obligatorios dentro del propio
instrumento** (un MIT íntegro CONCEDE · un `NOTICE` de Apache NO CONCEDE), que se imprimen en cada
ejecución y abortan la medición si fallan.

### 🥇🥇🥇 El resultado, y el defecto que venía dentro de él

El barrido crudo devolvió **4 de 29** filas que «dejan de conceder». **Leerlas devolvió 3.**

| Fila | Bytes | Barrido crudo | Tras LEERLA | Qué es en realidad |
|---|---|---|---|---|
| [`Qloapps/QloApps`](https://github.com/Qloapps/QloApps) `LICENSE.md` | 10.365 | 🔴 NO concede | ✅ **sí concede** | **OSL-3.0 íntegra.** Dice *«Licensor **grants** You a worldwide, royalty-free…»* — **sin «hereby»** |
| [`TelivityAI/haip`](https://github.com/TelivityAI/haip) `THIRD_PARTY_LICENSES` | 1.274 | 🔴 NO concede | 🔴 **NO concede** | Atribuciones de **pesos de modelo** (Gemma, Qwen). No otorga nada de `haip` |
| [`OneBusAway/onebusaway-application-modules`](https://github.com/OneBusAway/onebusaway-application-modules) `LICENSE.txt` | 547 | 🔴 NO concede | 🔴 **NO concede** | Boilerplate de Apache **con el marcador `COPYRIGHT_SECTION` sin rellenar** |
| [`opentripplanner/OpenTripPlanner`](https://github.com/opentripplanner/OpenTripPlanner) `LICENSE` | 2.195 | 🔴 NO concede | 🔴 **NO concede** *(el fichero)* | Cabecera de aviso LGPL que **remite** al texto; el texto no está en el fichero |

🔴 **`127-D1`: mi lista de verbos codificó «hereby» como si fuera parte del verbo.** No lo es: es
un intensificador. **La OSL-3.0 y la AFL-3.0 otorgan con «Licensor grants You», sin «hereby»**, y
el lector declaró NO CONCEDE **la primera OSL que tocó**. 🔑 **Y nótese la DIRECCIÓN: el error de
la pasada 126 era PERMISIVO (publicar Apache-2.0 sobre un repo LGPL); el mío es RESTRICTIVO
(negar una concesión real). Esta KB ya tiene una de cada, en dos pasadas seguidas, y las dos
salieron de la misma pretensión de arreglar la anterior.** ⇒ `Patrón 246`.

⚠️ **Sobre `OpenTripPlanner`: el fichero no contiene la concesión, pero el proyecto ES LGPL.**
La cabecera que publica es **exactamente la que la FSF prescribe**. Para un estudio esto NO es una
duda de licencia: es una fila que no se puede verificar leyendo un solo fichero. **No se cambia la
celda publicada; se anota el canal.**

### 🔴 `127-D2` — el verbo citado puede ser de OTRO: Adobe dentro de la Apache de `mustangproject`

[`ZUGFeRD/mustangproject`](https://github.com/ZUGFeRD/mustangproject) `LICENSE` son **18.096 B**:
la Apache-2.0 íntegra **más concesiones de terceros de Adobe Systems**. El veredicto
(`CONCEDE = sí`) es correcto, pero el instrumento citó como prueba *«Permission is hereby
granted»* — **la cláusula de Adobe para un fichero de documentación**, porque `concede()` devolvía
el **primer** verbo de la lista y el de MIT va antes que el §2 de Apache.
🔑 **Es la misma ley de «primer match gana» que `122-M2` midió para `familia()`, que esta KB
arregló allí y no aplicó a los verbos.** Arreglado: `concede()` devuelve **todos** los verbos y
marca `AGREGA_terceros`.

### ✅ Las 5 que la 125/126 rechazaron, re-leídas con la regla del verbo

**Conceden 1 de 5** — y esto **no se predijo, se declaró contado** en el sobre antes de poner
ningún bar (`127-M1`):

| Fichero | Familia que NOMBRA | ¿Concede? | Por qué |
|---|---|---|---|
| `TaskarCenterAtUW/workspaces-backend` `LICENSE.template` | MIT | ✅ **sí** | *«Permission is hereby granted»* — MIT íntegra |
| `ZUGFeRD/mustangproject` `NOTICE` | Apache-2.0 | 🔴 no | *«You may obtain a copy… except in compliance»* — **puntero** |
| `GIScience/openrouteservice` `NOTICE.md` | Apache-2.0 | 🔴 no | *«is licensed under the…»* — **puntero** |
| `liketrek/TREK` `NOTICE.md` | **ODbL** | 🔴 no | **atribución de DATOS**, no concesión de código |
| `odoo/odoo` `COPYRIGHT` | — | 🔴 no | ni verbo ni puntero: aviso de copyright desnudo |

🔑 **La regla del verbo y la PROSA de la pasada 126 coinciden en 1 de 5. El BAR de `126-P3` decía
2.** ⇒ **`126-P3` se ganó contando mal, y la pasada 127 lo liquida con un instrumento, no con una
opinión.**

### 🥇🥇🥇 La nominación 2 pedía arreglar algo que ya estaba bien

Nominación 2, puntuada 🥇🥇🥇: *«hacer `familia()` insensible a caja»*. **`127-P2`: 0 de 9 cuerpos
cambian de familia al plegar la caja** (`familia(t)` vs `familia(t.lower())` vs
`familia(t.upper())`), y `por_titulo` y `por_cuerpo` de `lector_concesion_v2.py` **usan `re.I`
desde la pasada 122**. 🔑 **La frase «hoy la caja de una letra es lo único que lo impide» describe
a `compose/pasada126_caja.sh` —un control de usar y tirar que compara con `case` de bash— y NO al
lector de producción.** Una pasada que hubiera obedecido la orden habría «arreglado» lo correcto y
publicado un 0 como éxito. ⇒ `Patrón 247`.

### ⬜ Agentes nuevos: 4 verificados leyendo el fichero, y sólo 1 merece fila

| Agente | Repo | Licencia (LEÍDA) | Stars | Último push | Nota |
|---|---|---|---|---|---|
| Tripper | [`embabel/tripper`](https://github.com/embabel/tripper) | **Apache-2.0** (11.357 B, §2 otorga) | 154 | 2026-03-14 | Planificador de viaje de referencia sobre **Embabel**, framework de agentes para la JVM. **La pieza JVM que a este vertical le faltaba** |
| Agentic Travel Planner | [`Fieldy76/Agentic-Travel-Planner`](https://github.com/Fieldy76/Agentic-Travel-Planner) | **MIT** (1.056 B, verbo presente) | 11 | 2026-05-17 | Planificador multi-agente. Pequeño pero íntegro |

🔴 **Y dos que NO se escriben como fila, declarados:** `lesterppo/hermes-travel-cli` (MIT leída,
**1 estrella**) y `AKADONG8/youxia-travel-agent` (MIT leída, **0 estrellas**). **Existen, viven y
su licencia está verificada — y rellenar con eso sigue siendo rellenar.** Se dejan nombrados aquí
para que la pasada 128 no los «descubra» otra vez.
🔴 **`zhuohanl/multi-agent-travel-planner-a2a-interop` (9★): `LICENSE` devuelve 404 en `main` y la
API dice `None` ⇒ SIN CONCESIÓN, no utilizable por el estudio.**

> **Serie de ruido #67** — ver `agents/trending.md`, publicación canónica.
