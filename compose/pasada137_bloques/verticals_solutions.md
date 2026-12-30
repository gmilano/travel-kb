
## Pasada 137 (2026-12-30) — el «excluding» de QloApps no es alcance, y el de Bahmni sí

El barrido de alcance de esta pasada (`137-P2`) tocó directamente a dos de las plataformas
verticales recomendadas en este fichero, y **las dos salen en direcciones opuestas**:

| plataforma | la cadena que disparó | ¿es alcance partido? | lectura correcta |
|------------|----------------------|----------------------|------------------|
| **QloApps** | *«...of that jurisdiction **excluding** its conflict-of-law provisions»* | ❌ **NO** | Es la **cláusula de ley aplicable de la OSL-3.0**. No parte el alcance de la licencia: elige jurisdicción. **La asimetría real de QloApps sigue siendo la ya publicada —`OSL-3.0` el core, `AFL-3.0` los módulos—, y esa no la encuentra ningún barrido de texto: está en DOS ficheros distintos.** |
| **Bahmni** (`openmrs-module-bahmniapps`) | *«folder: `ui/app/` to under»* | ✅ **SÍ** | Alcance **por directorio**: la licencia que cubre `ui/app/` no es la del resto del repositorio. Es la misma forma que `n8n` (`.ee.` por nombre de fichero) y que `headwaymaps/headway` (por directorio), **las tres encontradas en esta KB en dos pasadas**. |

🔑 **La consecuencia para una propuesta** es que el alcance partido **no se detecta leyendo la
licencia del repositorio**: se detecta leyendo **dónde dice que se aplica**. Las tres formas
medidas hasta hoy en `travel` son **por nombre de fichero** (`n8n`: `.ee.`), **por directorio**
(`Bahmni`: `ui/app/`; `headway`: `clients/`) y **por tipo REUSE** (`transmodel-api`:
`SPDX-FileCopyrightText`, código AGPL-3.0 y documentación CC0-1.0).

### 🔴 Y la plataforma cuya licencia se leyó de la rama equivocada

| plataforma | archivada bajo | rama por defecto REAL | qué hay que re-leer |
|------------|----------------|-----------------------|---------------------|
| **openIMIS** — [`openimis-be_py`](https://github.com/openimis/openimis-be_py), [`openimis-fe_js`](https://github.com/openimis/openimis-fe_js), [`openimis-dist_dkr`](https://github.com/openimis/openimis-dist_dkr) | `main` | **`develop`** | los **tres** `LICENSE.md`, uno por repositorio |
| **Ushahidi** — [`ushahidi/platform`](https://github.com/ushahidi/platform) | `main` | **`develop`** | `LICENSE.md` |
| **Medusa** — [`medusajs/medusa`](https://github.com/medusajs/medusa) | `master` | **`develop`** | `LICENSE` |
| **HotelDruid** — [`digital-druid/hoteldruid`](https://github.com/digital-druid/hoteldruid) | — | `master` (correcta) | ninguna acción |

**No se cambia ninguna celda de licencia de la tabla de arriba**: no hay medida que diga que estén
mal. Se deja escrito **de qué rama se leyó cada una**, que es lo que permitía descubrirlo y lo que
esta KB no venía registrando. **Para openIMIS y Medusa la lectura pendiente es sobre `develop`**,
que es donde esos proyectos trabajan.
