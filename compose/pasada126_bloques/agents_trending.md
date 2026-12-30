## 2026-12-30 — pasada 126: 🥇🥇🥇 **El arreglo que esta KB se ordenó a sí misma fabrica una licencia: convierte el `NOTICE` de Apache en una concesión, y lo único que lo frenó fue una minúscula**

> **Serie de ruido #66.** `126-P1` **REFUTADA** (12 comparables, bar ≤ 8) · `126-P2` **REFUTADA**
> (1 desajuste real, bar ≥ 2) · `126-P3` **ACIERTO** (2 de 5, bar ≥ 2) · `126-P4` **REFUTADA**
> (0 de 5) · `126-P5` **ACIERTO en 0** (duodécima saturación regional) · `126-P6` **REFUTADA**
> (0 repos nuevos, cuarta pasada con el canal global agotado).
> Sobre sellado en `compose/predictions_pasada126.md`, **commiteado antes de la primera
> búsqueda** (`2d0a0e5`). **2 ACIERTO / 4 REFUTADA.**

### 🥇🥇🥇 El hallazgo: tres canales, tres licencias, y la verdadera es la del medio

`GIScience/openrouteservice` —**base fundacional de esta KB**, 2.020★, `pushed_at` 2026-12-28—
devuelve hoy:

- **API de GitHub:** `GPL-3.0` → error en dirección **RESTRICTIVA**
- **`NOTICE.md` (1.590 B):** *«licensed under the Apache license, Version 2.0»* → error en
  dirección **PERMISIVA**
- **`LICENSE` + `LICENSE.LESSER`:** ✅ **`LGPL-3.0`**, la concesión real

🔑 **Las dos lecturas automáticas fallan en direcciones OPUESTAS sobre el MISMO repositorio y la
correcta es la intermedia.** Para un estudio, el error permisivo es el peor de los dos: **no
produce ningún síntoma.** Publica «Apache-2.0 limpio» y nadie vuelve a mirar.

### 🔴 Y el `NOTICE.md` sólo se libró por la caja de una letra

La nominación 2 de la 125 ordenaba *«título nombra familia y ≥ 400 B ⇒ CONCEDE, sea cual sea el
nombre»*. Aplicada (`126-P3`), hizo conceder **2 de 5** — y **uno de los dos es falso**: el
`NOTICE` de `ZUGFeRD/mustangproject` (2.425 B) es **el boilerplate del apéndice de Apache**, que
REMITE a la licencia y no la concede. **`openrouteservice` no pasó únicamente porque su `NOTICE`
escribe «Apache license» en minúscula y `familia()` compara con `"Apache License"`.** Con el
matcher insensible a caja —el mismo arreglo que `122-D4` aplicó a las grafías— **la regla habría
publicado Apache-2.0 sobre un repositorio LGPL-3.0.** Control: `compose/pasada126_caja.sh`.
⇒ **`Patrón 243`.** **El bar se ganó, y se ganó por la razón equivocada.**

### 🔴 El barrido de `Patrón 240`: 11, luego 6, luego 1

La nominación 1 pedía barrer *«cuántas transcripciones a mano más hay»* en los instrumentos.
**429 instrumentos · 415 bloques con verbo de reclamo · 174 que citan otro fichero · 39 que
declaran cardinalidad · 12 comparables.** Los desajustes salieron **11 de 12** con una unidad de
comparación, **6 de 6** con otra (que excluyó el único `COINCIDE`) y **1** al leerlos a mano.
🔑 **`Patrón 240` no tenía hermanos: era un caso, no una clase** (`Patrón 245`). **Predije ACIERTO
en `126-P1` y en `126-P2` y las dos salieron REFUTADAS; son las que produjeron los dos patrones.**

### ⬜ Cero agentes nuevos, y el canal agotado medido, no supuesto

Los **10** slugs candidatos devueltos por las cuatro consultas globales **ya estaban los 10 en este
corpus** (`grep -ril`, entre 7 y 12 ficheros cada uno): `yealexchen/flyai`,
`virajmishra1/wander-agent`, `alibaba-flyai/flyai-skill`, `michaelpersonal/trip-optimizer`,
`mater1996/travel-planning`, `Danceiny/gotry`, `Trunks820/Yuntu`, `pydevcasts/travelai`,
`apache/ofbiz-framework`, `Qloapps/QloApps`. **No se añade ninguna fila.**

---
