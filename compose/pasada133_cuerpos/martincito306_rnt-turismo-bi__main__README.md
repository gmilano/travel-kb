# Formalidad del Turismo en Colombia — ETL, Data Warehouse y Power BI (RNT)

> **EN:** End-to-end BI project on Colombia's National Tourism Registry (124,676 records): T-SQL ETL into a star-schema data warehouse in SQL Server, a Power BI dashboard with DAX measures, and data-driven recommendations to prioritize business-formalization efforts.

¿Dónde se concentra la oferta turística de Colombia y en qué segmentos y territorios predominan los prestadores que operan sin registro mercantil? El proyecto responde esa pregunta con los datos abiertos del **Registro Nacional de Turismo (RNT)** del MinCIT, para que entidades como cámaras de comercio y alcaldías prioricen sus acciones de formalización e inspección con evidencia.

![Dashboard – Panorama](docs/img/02_dashboard_panorama.png)

## Hallazgos principales

| # | Hallazgo | Implicación |
|---|---|---|
| 1 | Las **viviendas turísticas** son el 59,2 % de los 124.676 prestadores activos. | La oferta está dominada por el alojamiento no hotelero. |
| 2 | **5 municipios** (Bogotá, Cartagena, Medellín, Santa Marta, Cali) concentran el **43,3 %** de los prestadores. | La inspección se puede focalizar en pocos destinos. |
| 3 | El **62,2 %** de los inmuebles turísticos y el **71,9 %** de los guías son **No Comerciantes**; en establecimientos es solo el 0,1 %. | La informalidad mercantil se concentra en personas naturales. |
| 4 | La región **Caribe** tiene la mayor proporción de No Comerciantes (41,96 %). | Prioridad para programas de formalización. |
| 5 | Los hoteles y similares aportan el **62,4 %** de las habitaciones, aunque las viviendas turísticas son más numerosas. | El número de prestadores no refleja la capacidad real. |

Hipótesis contrastadas: 4 de 4 aceptadas con la evidencia del Data Warehouse.

## Arquitectura

```mermaid
flowchart LR
    A[(datos.gov.co<br/>API SODA · CSV)] -->|BULK INSERT| B[stg.RNT_Raw<br/>24 campos texto]
    B -->|dw.sp_ETL_RNT<br/>limpieza + tipado| C[stg.RNT_Limpio]
    R[(Regiones DANE<br/>DIVIPOLA)] -->|LEFT JOIN| D
    C --> D[Dimensiones dw.Dim_*]
    C --> F[dw.Fact_RNT]
    D --- F
    F --> V[Vistas dw.vw_PD1…PD5]
    F --> P[Power BI<br/>3 páginas + DAX]
    B -.-> L[(stg.ETL_Log<br/>bitácora)]
    C -.-> L
```

**Modelo estrella:** `Fact_RNT` (1 fila = 1 registro RNT) + 5 dimensiones (`Geografía`, `Categoría`, `Prestador`, `Cámara`, `Tamaño`), con llaves sustitutas e integridad referencial definida en SQL Server.

![Modelo estrella](docs/img/01_modelo_estrella.png)

## Qué resuelve el ETL

| Problema en la fuente | Solución en T-SQL |
|---|---|
| Faltantes ocultos ("Sin dato") en contacto | `NULLIF` → `NULL` |
| Números con separador de miles (`264.223`) | `REPLACE` + `TRY_CAST` |
| Códigos DIVIPOLA sin cero inicial (`5` en vez de `05`) | `RIGHT('00' + cod, 2)` / `RIGHT('00000' + cod, 5)` |
| Posibles duplicados de `codigo_rnt` | `ROW_NUMBER() OVER (PARTITION BY …)` |
| Categorías duplicadas y texto irregular | Unificación + `UPPER(TRIM(...))` |
| Atípicos (grandes hoteles) | Detección con `PERCENTILE_CONT(0.99)` |
| Datos personales (Ley 1581 de 2012) | Se reemplazan por indicadores binarios; no llegan al tablero |

**Validación:** el conteo coincide en todas las etapas (CSV → staging → limpio → hechos → Power BI: 124.676 filas, 0 perdidas). Cada etapa queda registrada en una bitácora `stg.ETL_Log`.

![Validación ETL](docs/img/10_validacion_etl.png)

## Dashboard

Tres páginas con segmentadores por región, departamento, categoría y tipo de RNT:

| Página | Contenido |
|---|---|
| Panorama | KPIs, prestadores por categoría y por departamento |
| Capacidad | Habitaciones, camas y camas por habitación |
| Formalidad y empleo | % No Comerciante por tipo y región, empleos por categoría |

Medidas DAX: [`powerbi/medidas_dax.md`](powerbi/medidas_dax.md). Incluyen `% Participación` con `ALLSELECTED` y `Concentración Top5 Municipios` con `TOPN` + `SUMX`.

<p>
  <img src="docs/img/07_dashboard_formalidad.png" width="45%" alt="Formalidad">
  <img src="docs/img/03_dashboard_territorio.png" width="45%" alt="Territorio">
</p>

## Modelo predictivo (Python)

[`notebooks/RNT_mineria_datos.ipynb`](notebooks/RNT_mineria_datos.ipynb): clasificación de inmuebles turísticos (65.347 registros) en Comerciante / No Comerciante con Pandas y scikit-learn. Compara regresión logística, árbol de decisión y Random Forest contra dos líneas base triviales, usando ROC-AUC, accuracy balanceada y F1 macro, validación cruzada estratificada (5 pliegues) y un ranking de municipios calculado con probabilidades fuera de muestra.

**Resultados (conjunto de prueba, 19.605 inmuebles):**

| Modelo | ROC-AUC | F1 macro | Accuracy balanceada | F1 clase "No Comerciante" |
|---|---|---|---|---|
| Línea base: siempre "No Comerciante" | 0,500 | 0,38 | 0,50 | **0,767** |
| Regresión logística | 0,691 | 0,65 | 0,65 | 0,766 |
| Árbol de decisión | 0,672 | 0,64 | 0,64 | 0,752 |
| Random Forest | **0,696** | 0,65 | 0,65 | 0,761 |

**Conclusión:** los modelos tienen una capacidad de discriminación **moderada** (ROC-AUC ≈ 0,70; F1 macro 0,65 frente a 0,38 de la línea base). Pero el F1 de la clase positiva **no supera** al de un clasificador trivial, porque con 62 % de positivos esa métrica se infla sola. Por eso la hipótesis H5, formulada sobre ese F1, **se rechaza**. Las variables operativas del RNT (capacidad, ubicación, contacto) explican solo parte de la condición mercantil. La validación cruzada muestra un resultado estable (desviación de 0,003 entre pliegues).

## Stack

| Capa | Tecnología |
|---|---|
| Fuente | Datos Abiertos Colombia (API Socrata/SODA) |
| ETL y Data Warehouse | SQL Server 2022 Express, T-SQL (procedimientos almacenados, CTE, funciones de ventana, vistas) |
| Visualización | Power BI Desktop, DAX |
| Minería de datos | Python, Pandas, scikit-learn, Matplotlib (Google Colab) |
| Metodología | CRISP-DM y MAMBO |

## Cómo ejecutarlo

1. Descarga el CSV (ver [`data/README.md`](data/README.md)) y guárdalo en `C:\Users\Public\thwd-ivmp.csv`.
2. Abre [`sql/RNT_ETL_SQLServer.sql`](sql/RNT_ETL_SQLServer.sql) en SSMS y ejecútalo completo (F5). Requiere SQL Server 2017 o superior.
3. Verifica que aparezca `>>> TODO COMPLETADO CORRECTAMENTE <<<`.
4. En Power BI: Obtener datos → SQL Server → `localhost\SQLEXPRESS` → base `RNT_DW` → importa las tablas `dw.*`.
5. Crea las medidas de [`powerbi/medidas_dax.md`](powerbi/medidas_dax.md).

## Estructura

```
sql/RNT_ETL_SQLServer.sql   ETL completo: staging, perfil de calidad, modelo estrella, carga, validación y vistas
powerbi/medidas_dax.md      Medidas DAX del tablero
notebooks/                  Minería de datos en Python (Colab)
docs/img/                   Capturas del modelo, el tablero y la validación
data/README.md              Fuente y descarga del dataset (no versionado)
```

## Autor

Proyecto académico — Big Data / Bases de Datos Avanzadas, Tecnológico de Antioquia (2026).

- **Martín Montoya Herrera** - Desarrollo integral del proyecto: ETL en T-SQL, modelo estrella en SQL Server, medidas DAX, tablero en Power BI y modelo predictivo en Python.

## Próximas mejoras

1. Aplicar el modelo a anuncios de plataformas digitales que no figuran en el RNT (el caso de uso real de la predicción).
2. Automatizar la extracción desde la API SODA con Python, en lugar de la descarga manual.
3. Publicar el tablero en Power BI Service.
