# ESCUELA POLITÉCNICA NACIONAL

**Facultad de Ingeniería de Sistemas**  
**Carrera de Ciencia de Datos e Inteligencia Artificial**

## INFORME DE LABORATORIO · PRÁCTICA 4a-bis

### BARRAS Y PASTEL: DOS LECTURAS DE LA MISMA CATEGORÍA

Estadística y Programación para Ciencia de Datos I · IDSD422

| Campo | Información |
|---|---|
| Estudiante(s) | Anthony Alexander Jaramillo Cuarán |
| Usuario de GitHub | Anthony8719 |
| Docente | Christian Suárez |
| Período académico | 2026-B |
| Fecha de entrega | 10/12/2026 |
| Repositorio (fork) | [github.com/Anthony8719/IDSD422-lab4a-bis-barras-pastel](https://github.com/Anthony8719/IDSD422-lab4a-bis-barras-pastel) |

### Cumplimiento del criterio adicional: Python y R

Desarrollé los nueve TODO establecidos en cada uno de los scripts de Python y R. En ambos lenguajes calculé las frecuencias absolutas y relativas, los volúmenes de ventas, las participaciones porcentuales y las ventas medias por sucursal-día.

Comprobé la coincidencia de los resultados estadísticos y generé los seis gráficos solicitados en cada lenguaje, obteniendo doce archivos PNG en total. Conservé las imágenes de Python en `figuras/` y las de R en `figuras/R/`.

Los scripts, figuras e historial de commits documentan el desarrollo progresivo.

Esta implementación corresponde al criterio adicional de 5 puntos establecido en `EVALUACION.md`. Las evidencias se organizan en los anexos A (Python), B (R) y C (gráficos de R). Su organización y trazabilidad se documentan en el archivo `anexos/README.md` del repositorio.

<div class="salto-pagina" style="page-break-after: always; break-after: page;"></div>

## 1. Frecuencias y barras de días

**Para:** Gerencia de RetailAndina S.A.  
**De:** Equipo de Business Intelligence.

**Resumen ejecutivo.** Analicé 280 registros de ventas correspondientes a cinco sucursales durante 56 días, entre el 28 de septiembre y el 22 de noviembre de 2026. La Sierra presentó más registros y mayor volumen acumulado, mientras que la Costa obtuvo una mayor venta media por sucursal-día.

### Tablas de frecuencia

**Tabla 1. Frecuencia por región. Base: días registrados.**

| Región | Absoluta | Relativa | % |
|---|---:|---:|---:|
| Sierra | 168 | 0,60 | 60 |
| Costa | 112 | 0,40 | 40 |
| **Total** | **280** | **1,00** | **100** |

**Tabla 2. Frecuencia por sucursal. Base: días registrados.**

| Sucursal | Absoluta | Relativa | % |
|---|---:|---:|---:|
| Cuenca | 56 | 0,20 | 20 |
| Guayaquil Centro | 56 | 0,20 | 20 |
| Guayaquil Norte | 56 | 0,20 | 20 |
| Quito Norte | 56 | 0,20 | 20 |
| Quito Sur | 56 | 0,20 | 20 |
| **Total** | **280** | **1,00** | **100** |

**Verificación:** 168 + 112 = 280; 5 × 56 = 280; 0,60 + 0,40 = 1,00; 5 × 0,20 = 1,00.

Calculé las frecuencias mediante `value_counts()` de Pandas y `count()` de dplyr [1, 4]. La unidad de análisis corresponde a un registro sucursal-día, no a fechas calendario distintas ni a dólares.

| Figura 1. Días por región | Figura 2. Días por sucursal |
|---|---|
| ![Días por región](figuras/barras_dias_region.png) | ![Días por sucursal](figuras/barras_dias_sucursal.png) |
| **Base: días.** La Sierra registró 168 observaciones (60 %) y la Costa 112 (40 %). La diferencia de 56 registros correspondió a una sucursal adicional en la Sierra. | **Base: días.** Cada sucursal registró 56 observaciones (20 %). Todas presentaron la misma cobertura temporal, por lo que las diferencias en ventas no se debieron a una cantidad distinta de días registrados. |

**Diseño:** utilicé títulos descriptivos, unidades, escalas desde cero y barras horizontales para las etiquetas largas. Mantuve los colores azul para la Sierra y dorado para la Costa.


## 2. Volumen de ventas y comparación

Calculé las ventas totales mediante la agrupación de los registros por región y sucursal. Utilicé `groupby()` y `sum()` en Python, y `group_by()` y `summarise()` en R [1, 4].

La venta media por sucursal-día se obtuvo dividiendo el volumen total de ventas entre los registros correspondientes a cada categoría.

### Tabla 3. Comparación por región

| Región | Días | % días | Ventas (USD) | % volumen | Media diaria (USD) |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60 | 266.792 | 51,85 | 1.588,05 |
| Costa | 112 | 40 | 247.784 | 48,15 | 2.212,36 |
| **Total** | **280** | **100** | **514.576** | **100** | **1.837,77** |

**¿Qué región tiene más días?** La Sierra, con 168 registros frente a los 112 de la Costa.

**¿Cuál vende más por día?** La Costa, con USD 2.212,36 por sucursal-día, frente a USD 1.588,05 de la Sierra.

**¿Por qué no coincide?** La Sierra cuenta con tres sucursales y la Costa con dos. Esto explica la diferencia en la cantidad de registros. Al dividir las ventas totales entre los registros de cada región, la Costa presenta una mayor venta media por sucursal-día.

### Tabla 4. Volumen por sucursal

| Sucursal | Días | Ventas (USD) | % volumen |
|---|---:|---:|---:|
| Guayaquil Centro | 56 | 130.917 | 25,4 |
| Guayaquil Norte | 56 | 116.867 | 22,7 |
| Quito Norte | 56 | 108.537 | 21,1 |
| Quito Sur | 56 | 85.784 | 16,7 |
| Cuenca | 56 | 72.471 | 14,1 |
| **Total** | **280** | **514.576** | **100,0** |

| Figura 3. Volumen por región | Figura 4. Volumen por sucursal |
|---|---|
| ![Volumen por región](figuras/barras_volumen_region.png) | ![Volumen por sucursal](figuras/barras_volumen_sucursal.png) |
| **Base: USD.** La Sierra acumuló USD 266.792 y la Costa USD 247.784. La diferencia fue de USD 19.008. La Costa concentró el 48,15 % del volumen con solamente el 40 % de los registros. | **Base: USD.** Guayaquil Centro lideró con USD 130.917, mientras que Cuenca registró USD 72.471. La diferencia fue de USD 58.446. Todas las sucursales tuvieron 56 días registrados. |

**Diseño:** apliqué escalas desde cero, separadores de miles, unidades monetarias y orden descendente mediante las herramientas de Matplotlib, ggplot2 y scales [2, 5, 6].


## 3. Pasteles, diagnóstico y recomendación

| Figura 5. Proporción de días por región | Figura 6. Participación en ventas por sucursal |
|---|---|
| ![Pastel de región](figuras/pastel_dias_region.png) | ![Pastel de sucursal](figuras/pastel_volumen_sucursal.png) |
| **Base: días.** La Sierra representó el 60 % (168 registros) y la Costa el 40 % (112 registros). El pastel mostró las partes del total, pero no añadió información frente al gráfico de barras. | **Base: USD.** Guayaquil Centro concentró el 25,4 % de las ventas y Guayaquil Norte el 22,7 %. La cercanía entre ambas proporciones dificultó su comparación visual. |

**¿Se distingue la porción mayor de la segunda?** Las etiquetas permiten identificarlas, pero comparar visualmente sus ángulos es menos preciso. Con cinco categorías (más de las 2–4 recomendadas), la diferencia de 2,7 puntos porcentuales y otras proporciones cercanas, como Quito Norte (21,1 %), dificultan la comparación. Por ello, utilizaría las barras horizontales ordenadas de la Figura 4.

### Interpretación final para gerencia

La Costa obtuvo USD 2.212,36 por sucursal-día frente a USD 1.588,05 de la Sierra, pese al mayor volumen y frecuencia de esta última. Recomendaría evaluar conjuntamente frecuencia, volumen y venta media.

El análisis describe las cinco sucursales y el período estudiado; no establece causas ni proyecciones.

### Reproducibilidad y consistencia

Completé los nueve TODO en VS Code (Python 3.13.17 y R 4.6.1); coincidieron los 280 registros, frecuencias, USD 514.576 de ventas, medias y participaciones.

**Desde la raíz:** `python scripts/practica_barras_pastel.py`  
`Rscript scripts/practica_barras_pastel.R`

**Dependencias:** pandas y matplotlib en Python; ggplot2, dplyr y scales en R. Leí el CSV con `read_csv()` y `read.csv()` [1, 3].

Exporté con `Agg` y `ggsave()`; validé con `assert` y `stopifnot()`.

Corregí el intérprete de Python, los tipos de las etiquetas y los permisos de paquetes de R. Separé las carpetas de salida para no sobrescribir gráficos.

### Bibliografía

[1] pandas development team. (s. f.). [API reference](https://pandas.pydata.org/docs/reference/index.html). Funciones read_csv(), value_counts(), groupby(), sum() y sort_values().  
[2] Matplotlib development team. (s. f.). [API reference](https://matplotlib.org/stable/api/index.html). Funciones bar(), barh(), pie(), FuncFormatter() y savefig().  
[3] R Core Team. (s. f.). [R Documentation](https://stat.ethz.ch/R-manual/R-devel/library/utils/html/read.table.html). Función read.csv().  
[4] dplyr. (s. f.). [Function reference](https://dplyr.tidyverse.org/reference/). Funciones count(), mutate(), group_by(), summarise() y arrange().  
[5] ggplot2. (s. f.). [Function reference](https://ggplot2.tidyverse.org/reference/). Funciones geom_col(), geom_text(), coord_polar() y ggsave().  
[6] scales. (s. f.). [Function reference](https://scales.r-lib.org/reference/). Formato de porcentajes y separadores de miles.  
[7] Escuela Politécnica Nacional. (2026). Guía de la práctica 4a-bis y material del capítulo 4, sección 4.2, diapositiva 92. Datos: data/ventas_diarias.csv.

**Declaración de IA:** Utilicé ChatGPT como herramienta de apoyo para desarrollar los scripts, solucionar dificultades de ejecución y organizar el informe. Realicé las ejecuciones, comprobé los resultados y registré los commits progresivamente.


### Anexos y evidencias complementarias

Carátula, tres páginas de análisis y anexos separados. Rutas relativas al repositorio de la carátula.

**Evidencias:** capturas A–B: `anexos/`; índice: `anexos/README.md`; gráficos C: `figuras/R/`; gráficos principales: `figuras/`; scripts: `scripts/`; informe: `informes/`; datos: `data/ventas_diarias.csv`; rúbrica: `EVALUACION.md`.
