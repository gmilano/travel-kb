
---

## Pasada 126 (2026-12-30) — la divergencia de tres canales sobre una base que esta KB recomienda

> **Serie de ruido #66.** Medido con `compose/pasada126_cuerpos.sh` (red: 5 GET a
> `raw.githubusercontent.com`) y `gh api search/repositories`. **Cero filas nuevas**: las cuatro
> consultas globales devolvieron sólo slugs ya publicados (detalle en `agents/top.md`).

**`GIScience/openrouteservice` es una base fundacional de esta KB** (`repos/foundations.md:742`,
ruteo peatonal y accesibilidad) y hoy devuelve **tres licencias distintas según por dónde se mire**:

| Canal | Resultado | Para un encargo |
|---|---|---|
| API de GitHub | `GPL-3.0` | 🔴 rechazarías una dependencia **enlazable** |
| `NOTICE.md` | `Apache-2.0` | 🔴 la integrarías **sub-cumpliendo** |
| `LICENSE` + `LICENSE.LESSER` | ✅ **`LGPL-3.0`** | enlazar sí; derivar, publicando fuente |

🔴 **Las dos lecturas automáticas fallan en direcciones OPUESTAS sobre el MISMO repositorio.** La
125 ya había medido que la API se equivoca en dirección restrictiva aquí; esta pasada añade el
canal que se equivoca en la **permisiva**, y es el más peligroso para un estudio porque **no
produce ningún síntoma**: publica «Apache-2.0 limpio» y nadie vuelve a mirar.

⚠️ **Regla de uso, concreta:** en toda base de familia GNU de este corpus,
**`LICENSE.LESSER` / `COPYING.LESSER` MANDA**, y **ni la API ni el `NOTICE` son canal admisible**.
Está implementado en `compose/lector_concesion_v2.py` (`MANDA_SI_EXISTE`) desde la pasada 122;
esta pasada lo re-confirma por un camino independiente.

**Frescura re-medida hoy** (`gh api search/repositories`): `odoo/odoo` 56.758★ `pushed_at`
**2026-12-30** (hoy mismo) · `liketrek/TREK` 16.677★ 2026-12-29 · `ZUGFeRD/mustangproject` 535★
2026-12-27 · `GIScience/openrouteservice` 2.020★ 2026-12-28 ·
`TaskarCenterAtUW/workspaces-backend` 4★ 2026-12-28.
🔑 **Las cinco están vivas y cuatro de las cinco se tocaron en los últimos tres días.** El estrato
insignia de este vertical **no es código abandonado**, y eso es lo que justifica construir encima.
