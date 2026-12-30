
## Pasada 137 (2026-12-30) — qué se publica cuando la familia viene por MENCIÓN

`136-D2` degradó la **procedencia** (*«adapted from...»*) y dejó en pie el caso más numeroso:
**38 de los 405 cuerpos llegan a nombre de familia porque el texto la MENCIONA**, no porque el
fichero se autodesigne. **28 de esos 38 son `README.md`.**

🔑 **Un README que dice «MIT» no es una concesión: es una DECLARACIÓN SOBRE una concesión.**
Puede ser verdadera, y casi siempre lo es — pero el grant no está ahí, y una celda que descansa
sólo en ella **no está verificada según el propio criterio de esta KB** (*«licencia leída del
archivo de licencia, no del badge»*, cabecera de este fichero).

### `137-P1`, medido: los 38 cruzados por DOS hechos ortogonales

| tipo de CUERPO | ¿el repo tiene concesión propia en el corpus? | n | celda publicable |
|----------------|---------------------------------------------|---|------------------|
| `README` | **sí** | **17** | verificable: **leer la concesión propia** |
| `README` | **no** | **11** | 🔴 **`DECLARACIÓN DE README`**, no licencia |
| `CONCESION` | sí | 6 | concesión propia, familia sólo MENCIONADA en ella |
| `NOTICE` | sí | 2 | 🔴 **licencia DE TERCEROS** |
| `THIRD_PARTY` | sí | 2 | 🔴 **licencia DE TERCEROS** |

**27 de 38 tienen concesión propia** (bar sellada: ≥ 12 y ≤ 30) · **los 38 en una clase nombrada** ·
**0 sin clasificar** ⇒ **`137-P1` ACIERTO**.

### 🔴 `137-D1` — y el defecto estaba en MI clasificador, no en los datos

La primera versión clasificó los 38 en **una cadena de prioridad** y la clase `TERCEROS` salió
**0**. **Una clase que no puede disparar no es una clase:** `CONCESION_PROPIA` iba primero y se
comía todo cuerpo de terceros cuyo repo tuviera además un `LICENSE` — **que son todos**. Es
`89-D1` de `retail` (la primera rama del orden nunca dispara) y `89-P1` (una clase residual
garantiza concentración y el falsador no llega a dispararse). **Son DOS HECHOS ORTOGONALES y hay
que medirlos en DOS COLUMNAS.** Con el cruce aparecen los cuatro que la cadena escondía:

| cuerpo | familia «nombrada» | qué es de verdad |
|--------|--------------------|------------------|
| `TelivityAI_haip__main__THIRD_PARTY_LICENSES` | `MIT` | licencias de sus **dependencias** |
| `TelivityAI_haip_THIRD_PARTY_LICENSES` | `MIT` | ídem, bajo la convención de nombre **antigua** |
| `liketrek_TREK__main__NOTICE.md` | `ODbL` | **ODbL es la licencia de los DATOS de OSM**, no del código de TREK |
| `liketrek_TREK_NOTICE.md` | `ODbL` | ídem |

⇒ **Atribuirle a un repositorio la licencia de su `THIRD_PARTY_LICENSES` es atribuirle la licencia
de sus dependencias.** ⇒ `Patrón 278`, `Patrón 279`.

### Las 11 celdas que descansan SÓLO en un README, nombradas una a una

| cuerpo | familia MENCIONADA | ¿publicada en una tabla de esta KB? |
|--------|--------------------|-----------------------------------|
| `komoot_photon__master__README.md` | `Apache-2.0` | 🔴 **SÍ — `repos/foundations.md:29` y `compose/patterns.md:302`** |
| `noi-techpark_transmodel-api__{main,master}__README.md` | `AGPL-3.0` | 🔴 **SÍ — `agents/trending.md:66`** |
| `Y-66_Traveler__master__README.md` | `MIT` | sí, pero por el **canal de MANIFIESTO** (`pyproject.toml`), declarado aparte |
| `yealexchen_flyai__{main,master}__README.md` | `MIT` | citada en prosa |
| `ZeroPass_dmrtd__master__README.md` | `LGPL` | citada en prosa |
| `andya901_generic-ota-hotel-api-service__master__README.md` | `MIT` | citada en prosa |
| `drazen-citrus_tourist-guides-registry__{main,master}__README.md` | `MIT` | citada en prosa |
| `moizkamran_ExcursioX__developMain__README.md` | `MIT` | citada en prosa |

🔑 **No se afirma que ninguna de estas licencias sea FALSA.** `komoot/photon` es, casi con certeza,
Apache-2.0 de verdad. Lo que se afirma —y es lo accionable— es que **esta KB nunca ha leído su
fichero de concesión**, y que una fila fundacional con esa evidencia debería decirlo. **Nombrarlas
cuesta cero red; arreglarlas son 11 peticiones.**
