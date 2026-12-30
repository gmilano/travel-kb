## 2026-12-30 — pasada 127: 🥇🥇🥇 **La nominación mejor puntuada de la pasada anterior pedía arreglar algo que ya estaba bien, y la regla que sí pedía implementar negó la primera licencia real que tocó**

> **Serie de ruido #67.** 🔴 **El id NO se lee del campo de flota:** `rotation.json` dice
> `travel: 23` y el máximo ETIQUETADO en los ficheros era **#66** ⇒ se publica
> `max(23, 66) + 1 = #67`. **El campo va 43 ids POR DEBAJO del máximo real**, decimotercera
> pasada consecutiva en que leerlo solo habría re-emitido ids ya usados.
> **Un id por PASADA, no uno por fichero** (eso es de `retail`).
> `127-P1` **ACIERTO** (3 de 29 dejan de conceder, bar ≥ 2) · `127-P2` **ACIERTO** (0 de 9) ·
> `127-P2b` **ACIERTO** (3 comparaciones reales, bar ≥ 3) · `127-P3` **REFUTADA** (1 nueva, bar ≥ 2) ·
> `127-P4` **ACIERTO** (35 barridas, 2 divergen) · `127-P5` **ACIERTO** (0 repos, 13ª saturación,
> **es un control y no cuenta**) · `127-P6` **REFUTADA la predicción, ACIERTO el bar** (3 de 4
> huecos cerrados) · `127-P7` **ídem** (4 repos nuevos verificados).

**Agentes nuevos verificados LEYENDO el fichero de licencia — 4, y sólo 2 se escriben como fila.**

| Agente | Repo | Licencia (leída) | Stars | Push | Veredicto |
|---|---|---|---|---|---|
| Tripper | [`embabel/tripper`](https://github.com/embabel/tripper) | **Apache-2.0** (11.357 B) | 154 | 2026-03-14 | ✅ **la pieza JVM que faltaba** |
| Agentic Travel Planner | [`Fieldy76/Agentic-Travel-Planner`](https://github.com/Fieldy76/Agentic-Travel-Planner) | **MIT** (1.056 B) | 11 | 2026-05-17 | ✅ pequeño, íntegro |
| hermes-travel-cli | [`lesterppo/hermes-travel-cli`](https://github.com/lesterppo/hermes-travel-cli) | MIT (1.074 B) | **1** | 2026-09-24 | 🔴 **no se escribe: rellenar con licencia verificada sigue siendo rellenar** |
| youxia-travel-agent | [`AKADONG8/youxia-travel-agent`](https://github.com/AKADONG8/youxia-travel-agent) | MIT (1.080 B) | **0** | 2026-10-20 | 🔴 ídem |

🔴 **`zhuohanl/multi-agent-travel-planner-a2a-interop` (9★): `LICENSE` → HTTP 404 y la API dice
`None`. SIN CONCESIÓN ⇒ no utilizable.** Se nombra para que la 128 no lo re-descubra.

🥇🥇🥇 **El hallazgo del día es sobre el método, no sobre un agente.** La nominación 2 de la 126,
puntuada 🥇🥇🥇, ordenaba *«hacer `familia()` insensible a caja»*. **Ya lo era desde la pasada 122**
(`re.I` en `por_titulo` y en `por_cuerpo`), y se probó por comportamiento: **0 de 9 cuerpos cambian
de familia al plegar la caja a minúsculas y a mayúsculas.** La sensibilidad vivía en
`compose/pasada126_caja.sh`, **un control de usar y tirar escrito con `case` de bash**. ⇒
`Patrón 247`: **verifíquese la premisa de una nominación contra el instrumento de PRODUCCIÓN antes
de obedecerla; si no se reproduce, eso ES el hallazgo.**

🥇🥇 **Y la regla que sí había que implementar falló en su estreno.** `lector_concesion_v3.py`
implementa el verbo de otorgamiento de `Patrón 243` y declaró **NO CONCEDE** la **OSL-3.0 íntegra**
(10.365 B) de `Qloapps/QloApps`, **porque el patrón exigía «Licensor *hereby* grants» y la OSL
escribe «Licensor grants»**. 🔑 **La 126 estuvo a una minúscula de un error PERMISIVO; la 127
cometió uno RESTRICTIVO. Los dos instrumentos corrieron sin un solo error.** ⇒ `Patrón 246`.

📉 **Canal global: NO está agotado, y la 126 lo declaró agotado de más.** Cambiando la FORMA de la
pregunta (nombre de framework; calificador `repo:` en vez de palabras clave) **0 → 4 repos
verificados**. `Fieldy76/Agentic-Travel-Planner` **no rankea por palabras clave y sí responde a
`repo:owner/name`.** ⇒ `Patrón 248`. 🔴 **Las consultas regionales genéricas, en cambio, siguen en
0 por 13ª vez: esa saturación es real y por eso ya no mide.**

