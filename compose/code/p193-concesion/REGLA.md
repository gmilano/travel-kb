# Regla de pertenencia a «NO CONCEDE» — pasada 193 (escrita ANTES de aplicarla)

Un slug pertenece a la categoría **`NO CONCEDE`** si y sólo si existe una **DECLARACIÓN
localizable que niega la concesión**, por alguno de estos canales:

- **C-a** cuerpo de un fichero de concesión que declara propiedad («Proprietary», «All rights
  reserved», «Todos los derechos reservados», «Propietario»);
- **C-b** badge o cabecera de README que declara `License: Proprietary` (canal hallado en `retail` 89);
- **C-c** cláusula explícita en la prosa del propio repositorio.

**NO pertenece** —y esto es lo que la pasada 192 no separaba— cuando:

- **R2** la única evidencia es la **AUSENCIA de un fichero**. *Una ausencia no es un valor*
  (`192-D2`). Estos van a **`SIN DATO`**, que es una categoría distinta y **opuesta en
  consecuencia** para un estudio: `SIN DATO` se puede resolver preguntando; `NO CONCEDE` no.
- **R3** la evidencia es `NOASSERTION`, vacío o `UNKNOWN` del API. *Un no-dato no entra en un
  vocabulario de valores* (`191-P1`), y además el campo `license` del API es **afirmación de
  tercero** (erró en 2 de 11 filas en `retail`, **las dos hacia lo permisivo**).
- **R4** el fichero existe **bajo otra grafía**. Cuatro grafías no son evidencia de ausencia
  (`89-D9`: esta KB ya compró la lección a 12, 15, 26, 41 y 45 grafías).

**Tres categorías, no dos:** `CONCEDE` · `NO CONCEDE` · `SIN DATO`.
