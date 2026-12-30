## 2026-12-30 — pasada 132: 🥇🥇 **El residuo `familia: None` de esta KB está explicado al 100 % y NO contiene ni un solo fallo de clasificación: 2 son el propio conjunto de validación y 7 no son concesiones**

> Verificado con `compose/pasada132_p2p3.py` y `compose/pasada132_censo.py`. **Cero red: todos los
> cuerpos estaban cacheados.** Las cotas se sellaron en `36b9374` antes de medir.

### El censo que cambió la pregunta

La nominación 2 de la pasada 131 ordenaba aplicar `familia_v5()` al corpus y advertía —con razón—
que *«el denominador honesto son los 81 cuerpos cacheados de 63 repositorios»*. **Contado antes de
sellar, el denominador real es todavía otro:**

| magnitud | medida |
|---|---|
| cuerpos cacheados | **81**, de **63** repositorios |
| con `familia = None` bajo el lector de producción | **9**, de **8** repositorios |
| **de esas 9, que son TEXTOS CANÓNICOS DE SPDX duplicados en el corpus** | 🔴 **2** |
| población **FUERA DE MUESTRA** | **7** |

🥇 **Las dos son `text_BSD-3-Clause.txt` y `text_Unlicense.txt`: exactamente dos de los tres textos
sobre los que `131-P2` validó `familia_v5()`.** 🔑 **Medir el «delta de `v5` sobre el corpus» con
esas dos dentro habría dado «2 de 9 recuperadas» con toda la apariencia de un hallazgo, cuando es
un instrumento puntuándose contra su propio conjunto de validación.** ⇒ `Patrón 267`.

### El desglose completo de las 9, leyendo cada cuerpo

🔴 **Determinado abriendo el fichero, NO deduciéndolo de su nombre** (la cota lo exigía así).

| cuerpo | B | ¿qué es realmente? | ¿concede? |
|---|---|---|---|
| `spdx…text_BSD-3-Clause.txt` | 1.460 | texto canónico de SPDX (conjunto de validación) | ✅ sí |
| `spdx…text_Unlicense.txt` | 1.211 | texto canónico de SPDX (conjunto de validación) | ✅ sí |
| `HL7/davinci-pas` `LICENSE` | 167 | 🔴 **PUNTERO**: *«licensed under the terms of HL7's FHIR license»* + URL | **no** |
| `HL7/fhir-ips` `LICENSE` | 167 | 🔴 **el MISMO fichero, byte a byte** | **no** |
| `odoo/odoo@20.0` `COPYRIGHT` | 433 | aviso de PROCEDENCIA que remite a otros ficheros | **no** |
| `GIScience/openrouteservice` `README.md` | 8.358 | README; sólo un **badge** de shields.io | **no** |
| `Project-OSRM/osrm-backend` `README.md` | 10.639 | README; **no menciona licencia en absoluto** | **no** |
| `motis-project/motis` `README.md` | 5.806 | README; **no menciona licencia en absoluto** | **no** |
| `opentripplanner/OpenTripPlanner` `README.md` | 4.462 | README; **no menciona licencia en absoluto** | **no** |

**`132-P3` pedía ≥ 4 sin concesión alguna. Son 7 de 9** — y con el arreglo `re.S` ya aplicado,
para que nadie pueda decir que es el fallo del salto de línea disfrazado.

🥇 **Tres de los cuatro README no mencionan la palabra «licencia» ni una vez**, y aun así están
archivados como «cuerpos de licencia» de los que esta KB concluía `familia: None`. 🔑 **Es la
lección que `retail` compró en su pasada 89 —*el residuo es un problema de PERTENENCIA al corpus,
no de clasificación*— y aquí se cumple al 100 %: cero de las 9 celdas es un fallo del
clasificador.** Las dos que conceden son textos canónicos; las siete que no, no son concesiones.

### 🔑 Los dos ficheros de HL7 son el mismo fichero, y nombran una licencia que no otorgan

```
Copyright (c) 2017, HL7
This document is licensed under the terms of HL7's FHIR license.
http://hl7.org/fhir/license.html
Creative Commons "No Rights Reserved" (CC0)
```

**167 bytes, idénticos en `davinci-pas` y en `fhir-ips`.** El fichero **nombra CC0** pero no lo
otorga: remite a una página externa. 🔴 **Un clasificador ingenuo que buscara la cadena «CC0»
devolvería `CC0` con total confianza, y estaría leyendo una REFERENCIA como si fuera una
CONCESIÓN.** El lector hace lo correcto —se niega a llamarlo concesión— y por eso cae en el
residuo. ⇒ **el residuo contiene aciertos del lector archivados como si fueran fallos.**
**Y el riesgo operativo real es que la licencia efectiva vive detrás de una URL de 2017.**

### `phpvms/phpvms` — el repositorio que destapó el fallo del lector

| Repo | Licencia (leída del fichero) | ★ | Creado | Último push | Qué es |
|---|---|---|---|---|---|
| [`phpvms/phpvms`](https://github.com/phpvms/phpvms) | **BSD-3-Clause** ✅ leída (vía cláusula de no-endoso) | 204 | 2017-06-07 | 2026-12-30 | gestión de **aerolíneas virtuales** |

🔴 **No se promueve a `agents/top.md` ni a `repos/foundations.md`, y la razón se dice entera:
`phpvms` gestiona aerolíneas VIRTUALES —comunidad de simulación de vuelo—, no operación aérea
real.** Tiene 204★, nueve años de historia y push de hoy; es software serio **de otro dominio**.
Se publica aquí porque **es el fichero que destapó `132-D1`**, no porque sea una base de viaje.
🔑 **Es el mismo criterio que dejó fuera a los tres agentes genéricos: dominio primero, licencia
después.**

### Dos repositorios de transporte REALMENTE sin concesión localizable

Barridos **15 grafías × 2 ramas** (`LICENSE`, `LICENCE` británico, `COPYING`, `LICENSE-MIT`, …:
la lección de `89-D9`), y además leído el README:

| Repo | ★ | Qué es | Veredicto |
|---|---|---|---|
| [`planarnetwork/raptor`](https://github.com/planarnetwork/raptor) | 122 | implementación del algoritmo RAPTOR de transporte público | 🔴 **SIN CONCESIÓN** en 30 sondas |
| [`planarnetwork/gb-transit`](https://github.com/planarnetwork/gb-transit) | 40 | importación de feeds DTD y conversión a GTFS (GB) | 🔴 **SIN CONCESIÓN** en 30 sondas |

🔑 **`raptor` con 122★ es justo el repositorio que un estudio apurado copiaría para la capa de
ruteo multimodal**, y no hay licencia que compatibilizar: **no hay licencia.** El campo `license`
de la API dice `null` para ambos, **y aquí coincide con la lectura del fichero** — se deja
constancia porque esta KB lleva varias pasadas midiéndolo fallar, y un acierto del canal también
es dato.

---
