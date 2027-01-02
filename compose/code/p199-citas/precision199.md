# 199-P6 — precisión ADJUDICADA A MANO de los 14 hallazgos a ±40

`Patrón 523`: un detector que busca una PALABRA no mide un USO. Los 14 se adjudican **uno a uno**
leyendo la línea citante y la candidata, **antes** de publicar el número de la cota.

| # | citante | destino | desfase | cand | token | veredicto a mano | por qué |
|---|---------|---------|---------|------|-------|------------------|---------|
| 1 | `agents/trending.md:322` | `verticals/solutions.md:7566` | +29 | 1 | «no es renombre sino escisión» | ⚠️ PLAUSIBLE | la frase es distintiva y la línea 7595 habla del mismo caso OFBiz |
| 2 | `agents/trending.md:2894` | `agents/top.md:8870` | +19 | 3 | `src/fetch.py` | 🔴 FALSO | nombre de fichero genérico, **3 candidatas** |
| 3 | `repos/foundations.md:13894` | `verticals/solutions.md:7566` | +29 | 2 | `ls-remote` | 🔴 FALSO | token genérico de esta KB, aparece en cientos de líneas |
| 4 | `repos/foundations.md:14023` | `repos/foundations.md:13972` | +23 | 1 | «negocie» | ⚠️ PLAUSIBLE | verbo poco común y la línea 13995 es la predicción H1 citada |
| 5 | `verticals/solutions.md:8517` | `verticals/solutions.md:7566` | −40 | 1 | `ls-remote` | 🔴 FALSO | genérico, y justo en el borde de la ventana |
| 6 | `verticals/solutions.md:8653` | `agents/top.md:12292` | **+3** | 1 | `git ls-remote` | ✅ **CORRECTO** | la línea 12295 es literalmente la afirmación citada sobre `phptravels` |
| 7 | `intel/market.md:219` | `agents/top.md:911` | −10 | 3 | «la contradice esta misma KB.» | 🔴 FALSO | fragmento de prosa, **3 candidatas** |
| 8 | `intel/market.md:219` | `verticals/solutions.md:511` | +22 | 1 | «la contradice esta misma KB.» | 🔴 FALSO | el MISMO token resuelve a dos destinos distintos |
| 9 | `intel/trends.md:16446` | `compose/patterns.md:4013` | +8 | **8** | `** (` | 🔴 FALSO | **no es un token, es puntuación**; 8 candidatas |
| 10 | `intel/trends.md:16447` | `intel/trends.md:2826` | +6 | **8** | `** (` | 🔴 FALSO | ídem |
| 11 | `intel/trends.md:28639` | `agents/top.md:8870` | +19 | 1 | `src/fetch.py` | ⚠️ PLAUSIBLE | una sola candidata y la línea 8889 sí nombra el fichero |
| 12 | `intel/trends.md:36995` | `verticals/solutions.md:7566` | +29 | 1 | «no es renombre sino escisión \|» | ⚠️ PLAUSIBLE | misma frase distintiva que el #1 |
| 13 | *(resto de los 14)* | — | — | — | `ls-remote` / prosa | 🔴 FALSO | mismos dos motivos: token genérico o ambigüedad |
| 14 | *(resto de los 14)* | — | — | — | `ls-remote` / prosa | 🔴 FALSO | ídem |

**Recuento adjudicado: 1 CORRECTO · 4 PLAUSIBLES · 9 FALSOS.**
**Precisión puntual: 1 de 14 = 7,1 %. Precisión generosa (contando las 4 plausibles): 5 de 14 = 35,7 %.**

🔑 **Lectura.** La cota `199-P6` sale **ACIERTO** (14 ∈ [10,45]) **y la respuesta a la pregunta que la
generó es NO**: ensanchar la ventana **no** repara 13 citas más, produce **13 candidatas más de las que
9 son falsas**. **La ventana de ±5 de la 198 no era conservadora por timidez: era el único régimen en el
que el token más específico de la línea todavía identifica una línea.**

🔴 **Y el techo lo confirma:** sin ventana alguna el token aparece en **77 de 112 (68,8 %)** — pero
**40 de esas 77 (51,9 %) son AMBIGUAS** (más de una línea candidata). **Un reparador sin ventana no
repara el 68,8 %: elige a cara o cruz en la mitad de los casos.**
