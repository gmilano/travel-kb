# Prospección comercial con datos abiertos

Herramientas en Python para construir una base de clientes potenciales **verificada** (empresas que de verdad existen) a partir de datos abiertos del Estado colombiano, cruzada con Google Maps y volcada a Excel con seguimiento comercial.

Resultado real: de 1.320 agencias de viajes activas en el Registro Nacional de Turismo, 505 quedaron confirmadas con dirección y teléfono; el 38 % no aparecía en Maps (empresas que solo existen en papel).

## Flujo

```
datos.gov.co (API Socrata)  ─►  fetch_rnt.py  ─►  Excel (Base_comercial_verificada)
                                                    │
                prep.py  ─►  cola de verificación ◄─┘
                   │
   gen.py / gen2.py + helpers_*.js  ─►  verificación en Google Maps (navegador)
                   │
          store.py  ─►  apply.py  ─►  Lista_para_contactar (+ seguimiento.py)
```

| Script | Qué hace |
|---|---|
| `fetch_rnt.py` | Descarga agencias **activas** del RNT (`thwd-ivmp`) por municipio, deduplica por NIT y las agrega al libro |
| `prep.py` | Arma la siguiente tanda de empresas pendientes de verificar |
| `gen.py`, `gen2.py`, `helpers_maps.js`, `helpers_iframe.js` | Automatizan la consulta en Google Maps desde el navegador y extraen dirección, teléfono y web |
| `store.py`, `apply.py` | Guardan los resultados y los agregan al Excel **sin reconstruir** la lista (conserva el seguimiento) |
| `seguimiento.py` | Agrega estados con lista desplegable, fechas, notas y una hoja de métricas |
| `sellbird_a_excel.py`, `cola_maps.py`, `agregar_maps.py` | Exportan negocios descubiertos en OpenStreetMap (vía Sellbird) a Excel por nicho/ciudad y arman su cola de verificación |

Criterio de verificación: **C** confirmada, **CN** confirmada por nombre, **FN** otro rubro, **P** probable, **X** cerrada, **NL** no localizada. Nada se marca sin evidencia.

## Notas

- Las rutas de los archivos Excel están fijas al equipo donde se usó; ajústalas antes de correr.
- El repositorio no incluye los datos recolectados (solo el código).
- Fuentes: RNT (`thwd-ivmp`), REPS salud (`c36g-9fc2`) y SECOP II proveedores (`qmzu-gj57`) en datos.gov.co.

**Stack:** Python 3.11, openpyxl, urllib, JavaScript en el navegador.
