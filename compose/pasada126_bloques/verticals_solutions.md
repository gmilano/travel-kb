
---

## Pasada 126 (2026-12-30) — qué NO es una concesión en las plataformas insignia de este vertical

> **Serie de ruido #66.** Cuerpos leídos, no inferidos: `compose/pasada126_cuerpos.tsv`.

Esta pasada abrió los ficheros que un inventario confunde con licencias en **tres plataformas que
este vertical recomienda**, y ninguna de las tres cambia de veredicto — pero las tres cambian de
RAZÓN, que es lo que un pliego necesita saber:

| Plataforma | Fichero que confunde | Qué es realmente | Concesión que de verdad manda |
|---|---|---|---|
| **Odoo** ([odoo/odoo](https://github.com/odoo/odoo), 56.758★) | `COPYRIGHT` (433 B, rama `20.0`) | Aviso de titularidad: *«Most of the files are Copyright (c) 2004-2015 Odoo S.A.»* | **LGPL-3.0** (`LICENSE`) — **los módulos propietarios SIGUEN permitidos** |
| **TREK** ([liketrek/TREK](https://github.com/liketrek/TREK), 16.677★) | `NOTICE.md` (6.876 B) | **Atribución de DATOS de terceros** (geoBoundaries, fronteras admin-0/admin-1) | **AGPL-3.0** — copyleft de red, sin cambios |
| **Mustangproject** ([ZUGFeRD/mustangproject](https://github.com/ZUGFeRD/mustangproject), 535★) | `NOTICE` (2.425 B) | Boilerplate del apéndice Apache: *«you may not use this file except in compliance with the License»* | **Apache-2.0** (`LICENSE`) |

🔑 **El hallazgo útil para un encargo no es la licencia —ya estaba bien publicada— es que
`NOTICE` de TREK impone una OBLIGACIÓN DISTINTA de la licencia del código:** atribuir
**geoBoundaries** en el producto. **Un estudio que cumpla la AGPL-3.0 y no atribuya los datos
sigue incumpliendo**, y eso no está en ninguna celda de licencia de esta KB.
⇒ Ver `Receta P126-2`.

🔴 **Y el aviso operativo:** `odoo/odoo` se encontró en la rama **`20.0`**, no en `main` ni en
`master` (`Patrón 238`, re-confirmado). Un `git clone` sin `--branch` sobre esta plataforma trae
otra cosa de la que diga el pliego.
