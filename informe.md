
# Práctica guiada 4a-bis: Barras y pastel con datos de ventas

**Escuela Politécnica Nacional**  
**Asignatura:** Estadística y Programación para Ciencia de Datos I  
**Estudiante:** Anthony Jaramillo  
**Caso:** RetailAndina S.A.

## 1. Resumen ejecutivo

Se analizaron 280 registros de ventas correspondientes a cinco sucursales durante 56 días. La Sierra concentra el 60 % de los días registrados y el 51,85 % de las ventas totales. Sin embargo, la Costa presenta una mayor venta media por sucursal-día. El análisis se realizó en Python y R, obteniendo los mismos resultados estadísticos.

## 2. Tablas de frecuencia

### Frecuencia por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0,60 |
| Costa | 112 | 0,40 |
| **Total** | **280** | **1,00** |

### Frecuencia por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Cuenca | 56 | 0,20 |
| Guayaquil Centro | 56 | 0,20 |
| Guayaquil Norte | 56 | 0,20 |
| Quito Norte | 56 | 0,20 |
| Quito Sur | 56 | 0,20 |
| **Total** | **280** | **1,00** |

Se verificó que ambas tablas suman 280 registros en frecuencia absoluta y 1,00 en frecuencia relativa. Cada registro corresponde a una sucursal en una fecha determinada.

## 3. Gráficos e interpretaciones

### Figura 1. Barras de días por región

![Barras de días por región](figuras/barras_dias_region.png)

La Sierra registra 168 días de venta (60 %), mientras que la Costa registra 112 (40 %). Esta diferencia se debe a que la Sierra tiene tres sucursales y la Costa dos. La base corresponde a días registrados por sucursal.

### Figura 2. Barras de días por sucursal

![Barras de días por sucursal](figuras/barras_dias_sucursal.png)

Las cinco sucursales registran 56 días de venta cada una, equivalentes al 20 % del total. Por tanto, todas tienen la misma cobertura temporal. La base del gráfico corresponde a días registrados.

### Figura 3. Barras de volumen por región

![Barras de volumen por región](figuras/barras_volumen_region.png)

La Sierra acumula USD 266.792 y la Costa USD 247.784, con una diferencia de USD 19.008. Aunque la Sierra registra más días, la diferencia en ventas totales es relativamente pequeña. La base corresponde al volumen en dólares.

### Figura 4. Barras de volumen por sucursal

![Barras de volumen por sucursal](figuras/barras_volumen_sucursal.png)

Guayaquil Centro lidera las ventas con USD 130.917, seguida de Guayaquil Norte con USD 116.867. Cuenca presenta el menor volumen, con USD 72.471. La base corresponde a las ventas totales en dólares.

### Figura 5. Pastel de días por región

![Pastel de días por región](figuras/pastel_dias_region.png)

La Sierra representa el 60 % de los días registrados y la Costa el 40 %. El pastel permite visualizar la participación respecto al total, pero no aporta información nueva frente a las barras, pues ambos utilizan la misma base de días.

### Figura 6. Pastel de volumen por sucursal

![Pastel de volumen por sucursal](figuras/pastel_volumen_sucursal.png)

Guayaquil Centro concentra el 25,4 % de las ventas, seguida de Guayaquil Norte con el 22,7 %. La diferencia de 2,7 puntos porcentuales es difícil de distinguir visualmente. Las barras horizontales ordenadas permiten comparar mejor las cinco categorías. La base es el volumen en dólares.

## 4. Comparación de días y volumen

| Región | Días | % días | Ventas (USD) | % volumen | Media por día (USD) |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60 % | 266.792 | 51,85 % | 1.588,05 |
| Costa | 112 | 40 % | 247.784 | 48,15 % | 2.212,36 |
| **Total** | **280** | **100 %** | **514.576** | **100 %** | **1.837,77** |

La venta media por día se calculó dividiendo las ventas totales de cada región entre su número de registros sucursal-día, no entre las 56 fechas del período.

## 5. Interpretación final para gerencia

La Costa vende más por sucursal-día, con una media de USD 2.212,36 frente a los USD 1.588,05 de la Sierra. Aunque la Sierra concentra más días registrados debido a su mayor número de sucursales, la Costa presenta un mayor promedio diario por sucursal. Por ello, es importante diferenciar la frecuencia de días del volumen de ventas en dólares.

## 6. Reproducibilidad y bonus

El análisis se implementó en Python mediante pandas y matplotlib, y en R mediante ggplot2, dplyr y scales. Ambas versiones generan las mismas tablas y resultados estadísticos.

Los scripts se ejecutan desde la raíz del repositorio:

- Python: `python scripts/practica_barras_pastel.py`
- R: `Rscript scripts/practica_barras_pastel.R`

Las figuras de Python se encuentran en `figuras/` y las de R en `figuras/R/`.

## 7. Declaración de uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de apoyo para la revisión de los bloques de código, resolver problemas de ejecución y preparación del entorno del proyecto para el uso de los dos lenguajes, verificar los resultados y organizar la redacción del informe. Los scripts fueron ejecutados progresivamente y sus resultados comprobados antes de realizar los commits correspondientes, por el estudiante.

## Referencias

- Material de clase IDSD422, capítulo 4, sección 4.2, diapositiva 92.
- Guía de la práctica 4a-bis: Barras y pastel con datos de ventas.
- Conjunto de datos `data/ventas_diarias.csv`.

### Documentación de Python

- Pandas. (s. f.). [API Reference](https://pandas.pydata.org/docs/reference/index.html). Funciones `read_csv()`, `value_counts()`, `groupby()`, `sum()` y `sort_values()`, utilizadas para la lectura, agrupación y análisis de los datos.
- Matplotlib. (s. f.). [API Reference](https://matplotlib.org/stable/api/index.html). Funciones `subplots()`, `bar()`, `barh()`, `pie()`, `FuncFormatter()` y `savefig()`, utilizadas para generar, personalizar y guardar los gráficos.

### Documentación de R

- R Core Team. (s. f.). [R Documentation](https://stat.ethz.ch/R-manual/R-devel/library/utils/html/read.table.html). Función `read.csv()`, utilizada para la lectura del conjunto de datos.
- Dplyr. (s. f.). [Function Reference](https://dplyr.tidyverse.org/reference/). Funciones `count()`, `mutate()`, `group_by()`, `summarise()` y `arrange()`, utilizadas para calcular frecuencias, proporciones y ventas totales.
- Ggplot2. (s. f.). [Function Reference](https://ggplot2.tidyverse.org/reference/). Funciones `ggplot()`, `geom_col()`, `geom_text()`, `coord_polar()` y `ggsave()`, utilizadas para construir y guardar los gráficos.
- Scales. (s. f.). [Function Reference](https://scales.r-lib.org/reference/). Funciones `label_comma()`, `comma()` y `percent()`, utilizadas para mostrar separadores de miles y porcentajes.

## Evidencias complementarias

La organización de los anexos, la correspondencia entre las
actividades y sus evidencias, y la verificación de resultados
en Python y R se encuentran documentadas en el
[índice de anexos](anexos/README.md).