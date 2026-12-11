# Memoria técnica — Práctica guiada 4a-bis

**Escuela Politécnica Nacional · IDSD422 · Estadística y Programación para Ciencia de Datos I · 2026-B**  
**Autor:** Anthony Alexander Jaramillo Cuarán · **Caso:** RetailAndina S.A.  
**Repositorio:** [Anthony8719/IDSD422-lab4a-bis-barras-pastel](https://github.com/Anthony8719/IDSD422-lab4a-bis-barras-pastel)

## 1. Alcance y organización documental

Esta memoria complementa el [informe principal](../informe.md) y el [índice de evidencias](README.md). Documenta los fundamentos estadísticos, las decisiones de implementación, las comprobaciones realizadas y las dificultades técnicas de la práctica. El informe académico exportado desde Markdown contiene una carátula y tres páginas de análisis, con cuatro tablas, seis gráficos y sus interpretaciones. Las capturas de ejecución y los gráficos adicionales de R se conservan como respaldo en el repositorio. Esta organización diferencia la exposición de resultados del registro detallado del procedimiento; no sustituye los requisitos del informe ni modifica el límite establecido en la guía.

Los fragmentos incluidos aquí son extractos representativos de las implementaciones trabajadas, con las correcciones de etiquetas y rutas realizadas durante la práctica; no reemplazan los scripts completos ni pretenden reproducir cada línea del último commit. Los resultados corresponden a las salidas de consola y figuras obtenidas durante las ejecuciones locales.

## 2. Contexto y objetivos

RetailAndina S.A. necesitaba comparar la cobertura de registros de venta y el volumen monetario de sus sucursales para el reporte de gerencia. La pregunta central fue qué región vende más por día y por qué no coincide necesariamente con aquella que tiene más días registrados. La práctica amplía el ejemplo de barras y pastel de la diapositiva 92 del capítulo 4, sección 4.2.

**Objetivo general:** analizar las ventas mediante tablas de frecuencia y gráficos categóricos, diferenciando la frecuencia de registros del volumen monetario y de la venta media por sucursal-día.

**Objetivos específicos:**

1. Leer y validar los 280 registros, las cinco sucursales y las 56 fechas del conjunto de datos.
2. Calcular las frecuencias absolutas y relativas por región y sucursal y comprobar sus totales.
3. Generar e interpretar seis gráficos, aplicando las reglas de diseño y evaluando las limitaciones de los pasteles.
4. Comparar ventas totales y medias por sucursal-día, y reproducir los resultados en Python y R.

## 3. Datos y unidad de análisis

Fuente: [ventas_diarias.csv](../data/ventas_diarias.csv), proporcionado en la práctica. La guía identifica el intervalo del 28/09/2026 al 22/11/2026.

| Variable | Tipo según la guía | Uso |
|---|---|---|
| `fecha` | Fecha | Cobertura temporal y validación de fechas |
| `sucursal` | Categórica nominal | Agrupación de cinco establecimientos |
| `region` | Categórica nominal | Agrupación Sierra/Costa |
| `ventas` | Numérica continua, USD | Sumas, participaciones y medias |
| `clientes` | Numérica discreta | Variable disponible; no interviene en los cálculos centrales |

La unidad es **sucursal-día**: un registro de una sucursal en una fecha. Cinco sucursales por 56 fechas producen 280 registros. La Sierra reúne Cuenca, Quito Norte y Quito Sur; la Costa, Guayaquil Centro y Guayaquil Norte. Así, 3 × 56 = 168 y 2 × 56 = 112. No se deben interpretar estos números como fechas distintas de calendario. Tampoco se calculó ticket por cliente, utilidad ni rentabilidad.

## 4. Entorno y reproducción

Trabajé en Visual Studio Code, con PowerShell, Python 3.13.17, R 4.6.1 y Git. Utilicé pandas y matplotlib en Python; ggplot2, dplyr y scales en R. Desde la raíz del repositorio:

```powershell
python -m pip install pandas matplotlib
python scripts/practica_barras_pastel.py
Rscript -e "install.packages(c('ggplot2','dplyr','scales'), repos='https://cloud.r-project.org')"
Rscript scripts/practica_barras_pastel.R
```

Si R no dispone de permisos en la biblioteca del sistema, se puede utilizar la biblioteca personal:

```powershell
Rscript -e "dir.create(Sys.getenv('R_LIBS_USER'), recursive=TRUE, showWarnings=FALSE)"
Rscript -e "install.packages(c('ggplot2','dplyr','scales'), lib=Sys.getenv('R_LIBS_USER'), repos='https://cloud.r-project.org')"
Rscript -e "library(ggplot2); library(dplyr); library(scales)"
```

Python localiza el CSV mediante `Path(__file__)` y utiliza el backend `Agg` para exportar sin pantalla. R lee la ruta relativa desde la raíz. Los directorios de salida son `figuras/` y `figuras/R/`, respectivamente. La separación permite ejecutar cualquiera de los dos lenguajes sin sobrescribir las figuras del otro. No se requiere una ruta absoluta de Windows.

## 5. Desarrollo por TODO: Python y R

Los nueve TODO de cada lenguaje implementan el mismo flujo: validar → contar → graficar frecuencias → agregar ventas → comparar → graficar volumen y proporciones → comprobar los archivos. Se conservaron los comentarios de la práctica como guía de cada etapa.

### TODO 1. Lectura y validación

En Python, `read_csv()` lee el conjunto y `parse_dates` interpreta la fecha. Las comprobaciones de dimensiones, columnas, valores faltantes en campos esenciales, duplicados por fecha y sucursal, y cobertura temporal permiten detectar entradas que no correspondan al escenario esperado. En R se emplea `read.csv()` y `stopifnot()` con comprobaciones equivalentes.

```python
ventas = pd.read_csv(ENTRADA, parse_dates=["fecha"])
assert ventas.shape == (280, 5)
assert ventas["sucursal"].nunique() == 5
assert ventas["fecha"].nunique() == 56
assert not ventas.duplicated(subset=["fecha", "sucursal"]).any()
assert (ventas.groupby("sucursal")["fecha"].nunique() == 56).all()
```

```r
ventas <- read.csv("data/ventas_diarias.csv", stringsAsFactors = FALSE)
stopifnot(nrow(ventas) == 280, ncol(ventas) == 5)
stopifnot(length(unique(ventas$sucursal)) == 5)
stopifnot(length(unique(ventas$fecha)) == 56)
stopifnot(!any(duplicated(ventas[, c("fecha", "sucursal")])))
stopifnot(all(table(ventas$sucursal) == 56))
```

**Resultado observado:** ambos programas informaron 280 registros, cinco sucursales y 56 fechas. Estas comprobaciones son estructurales y no equivalen a una auditoría comercial de la fuente.

### TODO 2. Frecuencias absolutas y relativas

La frecuencia absoluta $f_i$ cuenta observaciones de una categoría; la relativa $h_i=f_i/N$ divide ese conteo entre el total $N=280$. El porcentaje es $100h_i$. En Python se utiliza `value_counts()` y en R `count()`; el ordenamiento no altera las frecuencias. Se verifica que la suma de las absolutas sea 280 y la de las relativas sea 1, usando tolerancia numérica en las comparaciones decimales.

```python
absoluta = ventas["region"].value_counts()
relativa = absoluta / len(ventas)
assert absoluta.sum() == 280
assert abs(relativa.sum() - 1.0) < 1e-12
```

```r
frecuencia_region <- ventas %>%
  count(region, name = "dias") %>%
  arrange(desc(dias), region) %>%
  mutate(prop = dias / sum(dias))
stopifnot(sum(frecuencia_region$dias) == 280,
          isTRUE(all.equal(sum(frecuencia_region$prop), 1)))
```

El mismo procedimiento se aplica a `sucursal`.

| Región | Frecuencia absoluta | Relativa | Porcentaje |
|---|---:|---:|---:|
| Sierra | 168 | 0,60 | 60 % |
| Costa | 112 | 0,40 | 40 % |
| Total | 280 | 1,00 | 100 % |

| Sucursal | Frecuencia absoluta | Relativa | Porcentaje |
|---|---:|---:|---:|
| Cuenca | 56 | 0,20 | 20 % |
| Guayaquil Centro | 56 | 0,20 | 20 % |
| Guayaquil Norte | 56 | 0,20 | 20 % |
| Quito Norte | 56 | 0,20 | 20 % |
| Quito Sur | 56 | 0,20 | 20 % |
| Total | 280 | 1,00 | 100 % |

Comprobaciones: 168 + 112 = 280; 5 × 56 = 280; 168/280 = 0,60; 112/280 = 0,40; 56/280 = 0,20; 5 × 0,20 = 1,00. Evidencia: tablas 1 y 2 del informe y capturas del TODO 2 de Python y TODO 1–2 de R.

### TODO 3. Barras de días por región

En Python, `ax.bar()` representa los conteos y `ax.bar_label()` añade los valores. `set_ylim(bottom=0, ...)` mantiene el origen en cero. En R, `geom_col()` utiliza directamente las frecuencias calculadas, a diferencia de `geom_bar()` con su conteo predeterminado; `reorder(region, -dias)` ordena por magnitud y `scale_y_continuous()` fija el origen.

```python
barras = ax.bar(dias_region.index, dias_region,
                color=[COLORES_REGION[r] for r in dias_region.index])
ax.bar_label(barras)
ax.set_ylim(bottom=0)
```

```r
ggplot(frecuencia_region, aes(x = reorder(region, -dias), y = dias, fill = region)) +
  geom_col() +
  scale_y_continuous(limits = c(0, 200))
```

**Resultado:** Sierra 168 y Costa 112. La escala común permite ver que la Sierra registra 56 observaciones adicionales. No se representan ventas en dólares. Archivos: `barras_dias_region.png` en ambas carpetas de figuras.

### TODO 4. Barras horizontales de días por sucursal

Se utilizó `barh()` en Python y `geom_col()` con la magnitud en el eje X en R. La asociación sucursal-región permite asignar colores mediante el mapeo regional (`region_de_sucursal` en Python y unión con `regiones_sucursal` en R). Los cinco conteos son iguales; el desempate por nombre no representa una diferencia de rendimiento. Las barras horizontales evitan girar las etiquetas largas. El eje comienza en cero y se deja espacio para mostrar 56 al final de cada barra.

```python
dias_sucursal = frecuencia_sucursal["Dias"].sort_values(ascending=True, kind="stable")
ax.barh(dias_sucursal.index, dias_sucursal)
ax.set_xlim(left=0)
```

```r
ggplot(frecuencia_sucursal_plot, aes(x = dias, y = reorder(sucursal, dias), fill = region)) +
  geom_col() + scale_x_continuous(limits = c(0, 65))
```

**Resultado:** 56 registros por sucursal, 20 % del total en cada caso. La cobertura temporal uniforme hace comparable el volumen de las sucursales en este período. Archivo: `barras_dias_sucursal.png`.

### TODO 5. Volumen y venta media

El conteo de filas no es la suma monetaria. Para una región $r$, el volumen es $V_r=\sum_{i\in r}v_i$; la participación monetaria es $100V_r/V_T$ y la venta media por sucursal-día es $\bar v_r=V_r/n_r$. `groupby()` y `sum()` en Python, y `group_by()` y `summarise()` en R, realizan las agregaciones. La unión por categoría evita asociar una venta a una región equivocada por diferencias de orden.

```python
volumen_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
volumen_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)
comparacion = frecuencia_region[["Dias"]].copy()
comparacion["% días"] = comparacion["Dias"] / len(ventas) * 100
comparacion["Ventas (USD)"] = volumen_region.reindex(comparacion.index)
comparacion["% volumen"] = comparacion["Ventas (USD)"] / ventas["ventas"].sum() * 100
comparacion["Venta media por día (USD)"] = comparacion["Ventas (USD)"] / comparacion["Dias"]
```

```r
volumen_region <- ventas %>% group_by(region) %>%
  summarise(ventas_usd = sum(ventas), .groups = "drop")
volumen_sucursal <- ventas %>% group_by(sucursal, region) %>%
  summarise(ventas_usd = sum(ventas), .groups = "drop")
comparacion <- frecuencia_region %>% left_join(volumen_region, by = "region") %>%
  mutate(porcentaje_dias = prop * 100,
         porcentaje_volumen = ventas_usd / sum(ventas_usd) * 100,
         venta_media_por_dia = ventas_usd / dias)
```

**Resultado observado:**

| Región | Días | % días | Ventas USD | % volumen | Media USD/sucursal-día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60 | 266.792 | 51,85 | 1.588,05 |
| Costa | 112 | 40 | 247.784 | 48,15 | 2.212,36 |
| Total | 280 | 100 | 514.576 | 100 | 1.837,77 |

Verificación: 266.792 + 247.784 = 514.576; 266.792/168 = 1.588,047619; 247.784/112 = 2.212,357143; 514.576/280 = 1.837,771429. Las participaciones monetarias sin redondear suman 100 %. La media global se pondera por los registros de cada región; no es la media simple de las dos medias regionales. La diferencia regional acumulada es USD 19.008; la diferencia de medias es USD 624,31. La Costa tiene una media aproximadamente 39,31 % superior a la Sierra: `(2212.357143 / 1588.047619 - 1) * 100`.

Si se dividiera por las 56 fechas de calendario, se obtendrían ventas diarias agregadas de toda la región, una pregunta diferente que no normaliza por cantidad de sucursales. La media que solicita la práctica usa los registros sucursal-día.

### TODO 6. Barras de volumen por región y sucursal

Se emplearon las sumas del TODO 5. En Python, `sort_values()`, `bar()` y `barh()` permiten ordenar y representar los totales; `FuncFormatter` muestra separadores de miles. Para que la barra mayor aparezca arriba en `barh()`, se entrega la serie en orden ascendente. En R, `reorder()` organiza las categorías y `label_comma()` formatea la escala. En ambos lenguajes se mantiene el cero y se muestran unidades USD.

```python
volumen_asc = volumen_sucursal.sort_values(ascending=True)
ax.barh(volumen_asc.index, volumen_asc)
ax.set_xlim(left=0)
ax.xaxis.set_major_formatter(MILES)
```

```r
ggplot(volumen_sucursal, aes(x = ventas_usd, y = reorder(sucursal, ventas_usd), fill = region)) +
  geom_col() + scale_x_continuous(labels = label_comma())
```

| Sucursal | Días | Ventas USD | % volumen (1 decimal) |
|---|---:|---:|---:|
| Guayaquil Centro | 56 | 130.917 | 25,4 |
| Guayaquil Norte | 56 | 116.867 | 22,7 |
| Quito Norte | 56 | 108.537 | 21,1 |
| Quito Sur | 56 | 85.784 | 16,7 |
| Cuenca | 56 | 72.471 | 14,1 |
| Total | 280 | 514.576 | 100,0 |

Comprobación por región: 130.917 + 116.867 = 247.784; 108.537 + 85.784 + 72.471 = 266.792. La diferencia entre Guayaquil Centro y Cuenca es USD 58.446. Archivos: `barras_volumen_region.png` y `barras_volumen_sucursal.png`.

### TODO 7. Pastel de proporción de días por región

El pastel utiliza las frecuencias de región, no las ventas. En Python, `pie()` transforma magnitudes positivas en sectores del total; `autopct` muestra un decimal. Convertí el índice a cadenas explícitas para resolver la advertencia de Pylance. En R, `geom_col()` construye una barra apilada que `coord_polar(theta = "y")` transforma en sectores; `position_stack(vjust = 0.5)` ubica las etiquetas en sus centros.

```python
ax.pie(dias_region, labels=[str(r) for r in dias_region.index],
       autopct="%1.1f%%", startangle=90,
       colors=[COLORES_REGION[r] for r in dias_region.index])
```

```r
ggplot(frecuencia_region, aes(x = "", y = dias, fill = region)) +
  geom_col(width = 1) + coord_polar(theta = "y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5)) + theme_void()
```

**Resultado:** Sierra 60 % (216°), Costa 40 % (144°). Dos categorías permiten observar partes de un todo; no añade información estadística a las barras de días. Archivo: `pastel_dias_region.png`.

### TODO 8. Pastel de participación monetaria por sucursal

Se utiliza `volumen_sucursal` como entrada. En R se calcula `prop = ventas_usd / sum(ventas_usd)` y se emplea el mismo esquema polar. Los colores representan sucursales, no regiones, por lo que se usa una leyenda específica. La orientación de los sectores puede diferir entre bibliotecas sin cambiar sus proporciones.

```python
sectores, textos, porcentajes = ax.pie(volumen_sucursal,
    autopct="%1.1f%%", startangle=90, colors=COLORES_SUCURSAL)
ax.legend(sectores, volumen_sucursal.index, title="Sucursal")
```

```r
volumen_sucursal <- volumen_sucursal %>% mutate(prop = ventas_usd / sum(ventas_usd))
ggplot(volumen_sucursal, aes(x = "", y = ventas_usd, fill = sucursal)) +
  geom_col(width = 1) + coord_polar(theta = "y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5)) + theme_void()
```

**Diagnóstico:** la guía recomienda pasteles con 2–4 categorías, pero solicita deliberadamente este gráfico de cinco sucursales para evaluar sus limitaciones. Guayaquil Centro (25,4 %) y Guayaquil Norte (22,7 %) difieren en 2,7 puntos porcentuales al usar las etiquetas redondeadas. Quito Norte (21,1 %) también es cercano. Las etiquetas permiten identificar las posiciones, pero los ángulos son menos precisos para comparar magnitudes que una escala lineal común. Recomiendo las barras horizontales ordenadas del TODO 6. No se debe construir este pastel con días, pues produciría cinco sectores iguales de 20 %. Archivo: `pastel_volumen_sucursal.png`.

### TODO 9. Validación final y archivos de salida

Las tablas se imprimen durante los TODO 2 y 5. La validación final comprueba que existan los seis nombres esperados. En Python, `guardar()` exporta con `savefig()` y cierra cada figura. En R, `ggsave()` exporta cada objeto gráfico; la ruta final debe corresponder a la carpeta de R y no a la de Python.

```python
esperados = ["barras_dias_region", "barras_dias_sucursal",
             "barras_volumen_region", "barras_volumen_sucursal",
             "pastel_dias_region", "pastel_volumen_sucursal"]
assert all((SALIDA / f"{nombre}.png").is_file() for nombre in esperados)
```

```r
nombres <- c("barras_dias_region", "barras_dias_sucursal",
             "barras_volumen_region", "barras_volumen_sucursal",
             "pastel_dias_region", "pastel_volumen_sucursal")
stopifnot(all(file.exists(file.path("figuras/R", paste0(nombres, ".png")))))
```

La existencia de archivos no demuestra por sí sola que sean recientes o correctos; por ello revisé visualmente las figuras y las salidas de consola después de cada etapa. Las ejecuciones compartidas muestran la generación de seis PNG por lenguaje. Durante la revisión se detectó que el TODO 9 de R comprobaba inicialmente `figuras/`; se indicó cambiarlo a `figuras/R/` para evitar depender de Python. El script publicado es la referencia para comprobar la aplicación definitiva de esa corrección.

## 6. Galería de resultados y análisis comparativo de las doce figuras

Cada fila enlaza a las dos versiones de la misma figura. Las imágenes originales permiten ampliar etiquetas que son pequeñas en el PDF.

| Figura | Python | R | Interpretación y criterio de diseño |
|---|---|---|---|
| 1. Días por región | [PNG](../figuras/barras_dias_region.png) | [PNG](../figuras/R/barras_dias_region.png) | 168 frente a 112; base sucursal-días, barras verticales desde cero, títulos y unidades. |
| 2. Días por sucursal | [PNG](../figuras/barras_dias_sucursal.png) | [PNG](../figuras/R/barras_dias_sucursal.png) | Cinco barras de 56; base sucursal-días, horizontales para etiquetas largas, empate sin diferencia de magnitud. |
| 3. Volumen por región | [PNG](../figuras/barras_volumen_region.png) | [PNG](../figuras/R/barras_volumen_region.png) | USD 266.792 frente a 247.784; base USD, orden descendente, origen cero y miles. |
| 4. Volumen por sucursal | [PNG](../figuras/barras_volumen_sucursal.png) | [PNG](../figuras/R/barras_volumen_sucursal.png) | Guayaquil Centro 130.917 y Cuenca 72.471 USD; base USD, barras horizontales ordenadas y escala monetaria. |
| 5. Pastel regional | [PNG](../figuras/pastel_dias_region.png) | [PNG](../figuras/R/pastel_dias_region.png) | 60/40 % de los días; muestra composición, no agrega datos respecto a la figura 1. |
| 6. Pastel por sucursal | [PNG](../figuras/pastel_volumen_sucursal.png) | [PNG](../figuras/R/pastel_volumen_sucursal.png) | 25,4/22,7/21,1/16,7/14,1 % del volumen; cinco sectores próximos, preferible figura 4. |

Las barras y el pastel regional conservan azul para Sierra y dorado para Costa. El pastel de sucursales usa una paleta categórica distinta con leyenda propia. No se utilizaron efectos 3D, sombras ni degradados. Las diferencias de tipografía, orientación polar y orden de las leyendas entre Matplotlib y ggplot2 no alteran las cantidades. Una mejora futura sería aumentar el contraste de las etiquetas negras sobre sectores oscuros y ampliar las figuras en una versión sin límite de espacio.

## 7. Consistencia entre Python y R

| Indicador | Python (consola) | R (consola) |
|---|---:|---:|
| Registros | 280 | 280 |
| Sucursales / fechas | 5 / 56 | 5 / 56 |
| Sierra: días / proporción | 168 / 0,6000 | 168 / 0,6 |
| Costa: días / proporción | 112 / 0,4000 | 112 / 0,4 |
| Días por sucursal | 56 | 56 |
| Total USD | 514.576 | 514.576 |
| Sierra: % volumen | 51,85 | 51,84696 |
| Costa: % volumen | 48,15 | 48,15304 |
| Sierra: media USD | 1.588,05 | 1.588,048 |
| Costa: media USD | 2.212,36 | 2.212,357 |
| Figuras exportadas | 6 | 6 |

Las diferencias decimales son de presentación: Python imprime dos decimales en la tabla comparativa y R muestra más cifras. La coincidencia de estos resultados se comprobó a partir de las ejecuciones compartidas, no mediante una prueba automatizada de igualdad entre archivos. La implementación en ambos lenguajes corresponde al criterio adicional de la práctica (+5 puntos).

## 8. Incidencias técnicas y decisiones adoptadas

| Incidencia observada | Solución aplicada o indicada | Fundamento |
|---|---|---|
| VS Code mostraba advertencias de importación pese a instalar pandas y matplotlib | Comprobación de `python --version` e importaciones; selección del intérprete correspondiente a Python 3.13 | El analizador y el ejecutable deben referirse al entorno con las dependencias instaladas. |
| Pylance marcaba `Index[Any]` en `labels` del pastel | Conversión `[str(r) for r in dias_region.index]` | Se entrega explícitamente una lista de cadenas; no cambia ningún conteo. |
| R no tenía ggplot2 y la biblioteca en Program Files no era escribible | Creación e instalación en `R_LIBS_USER` | Evita requerir permisos de administrador. |
| Aviso de paquetes compilados bajo R 4.6.2 | Se verificó que cargaban y se continuó usando R 4.6.1 | Las advertencias no impidieron las ejecuciones observadas. |
| Riesgo de sobrescribir las imágenes de Python al ejecutar R | Salida independiente `figuras/R/` | Conserva las doce figuras. |
| Validación inicial de R apuntaba a `figuras/` | Corrección indicada a `figuras/R/` | El control debe comprobar la salida propia. |
| Primera exportación de Markdown fallaba al cargar imágenes y fuentes | Uso de Markdown PDF de yzane y configuración de CSS en VS Code | La extensión seleccionada debe reconocer sus propiedades de configuración. |
| PDF de 6–7 páginas y tablas divididas | Reducción de espaciado, eliminación de saltos innecesarios y `break-inside: avoid` | El PDF final compartido tiene cuatro páginas y la tabla 3 completa. |
| Enlaces locales en exportaciones iniciales | Rutas del repositorio como texto en PDF; enlaces relativos en Markdown | Evita depender de la ubicación del equipo. |

## 9. Reflexión personal

Aprendí a distinguir el conteo de categorías de la agregación de una variable monetaria. Antes de comparar regiones es necesario determinar la unidad de observación y el denominador. En este caso, más registros no equivalen a una mayor media por sucursal-día. También comprendí que dos gráficos pueden comunicar exactamente los mismos datos y que la elección del tipo de gráfico depende del mensaje.

La dificultad técnica más importante fue mantener entornos y salidas reproducibles en dos lenguajes. Las advertencias de tipos y los permisos de R requirieron revisar la configuración, no modificar los resultados estadísticos. Las pruebas progresivas facilitaron detectar errores de rutas y confirmar cada etapa antes de continuar.

En una próxima práctica comprobaría las dependencias desde el inicio, automatizaría la comparación de las tablas de ambos lenguajes y revisaría el contraste de las etiquetas y la exportación del informe antes de la entrega. Esta reflexión se basa en las incidencias documentadas durante el trabajo.

## 10. Conclusiones

1. Las tablas de frecuencia cerraron en 280 registros y 1,00 de proporción. La Sierra tiene 168 registros y la Costa 112 debido a que participan tres y dos sucursales, respectivamente.
2. La Sierra acumuló USD 266.792 frente a USD 247.784 de la Costa. No obstante, la Costa obtuvo USD 2.212,36 por sucursal-día frente a USD 1.588,05, aproximadamente 39,31 % más.
3. Las barras ordenadas permiten comparar mejor el volumen de las cinco sucursales que el pastel, especialmente por la cercanía de 25,4 %, 22,7 % y 21,1 % de las tres mayores participaciones.
4. Las implementaciones en Python y R produjeron los mismos resultados al aplicar igual redondeo, y las seis figuras de cada lenguaje permiten contrastar el análisis.

**Respuesta a gerencia:** recomiendo evaluar conjuntamente cobertura, volumen y media por sucursal-día. La Costa tiene la mayor media por registro, mientras que la Sierra posee mayor cobertura y volumen acumulado. Los datos describen las cinco sucursales durante el período observado; no explican causalmente las diferencias ni permiten afirmar qué región será más rentable en el futuro.

## 11. Matriz de trazabilidad de la práctica

La siguiente correspondencia se basa en los criterios de [EVALUACION.md](../EVALUACION.md), no constituye una asignación de calificación.

| Criterio específico | Puntos disponibles | Evidencia principal | Respaldo técnico |
|---|---:|---|---|
| Tablas de frecuencia | 15 | Tablas 1–2 | TODO 2, sección 5 de esta memoria |
| Barras de días | 15 | Figuras 1–2 | TODO 3–4, PNG de ambos lenguajes |
| Barras de volumen | 25 | Figuras 3–4, tablas 3–4 | TODO 5–6, cálculos y PNG |
| Pastel regional + evaluación | 15 | Figura 5 e interpretación | TODO 7 |
| Pastel de sucursal + diagnóstico | 10 | Figura 6 y diagnóstico | TODO 8 |
| Interpretaciones con cifras | 15 | Texto junto a las seis figuras y respuesta final | Secciones 5, 6 y 10 |
| Reproducibilidad | 5 | Comandos y dependencias del informe | Secciones 4, 5 y 8; scripts |
| Ambos lenguajes (bonus) | +5 | Declaración en carátula | Scripts, doce PNG, capturas y tabla de consistencia |

La documentación complementaria también desarrolla los objetivos, el procedimiento, los fragmentos de código, la reflexión y las conclusiones contemplados en la plantilla general del curso. No reemplaza el informe entregado ni implica que todos los criterios generales deban calificarse por separado.

## 12. Recursos y evidencias originales

- [Informe en Markdown](../informe.md) y [directorio de informes PDF](../informes/).
- [Hoja de estilos](../informe.css).
- [Script Python](../scripts/practica_barras_pastel.py) y [script R](../scripts/practica_barras_pastel.R).
- [Datos](../data/ventas_diarias.csv), [figuras Python](../figuras/) y [figuras R](../figuras/R/).
- [Índice de anexos](README.md): localización de las capturas originales de Python y R. No se asignan nombres de archivos individuales a las capturas sin comprobarlos.
- [Historial de commits](https://github.com/Anthony8719/IDSD422-lab4a-bis-barras-pastel/commits/main/): registro del desarrollo por etapas.

Todas las rutas internas se interpretan desde la ubicación de esta memoria (`anexos/`) dentro del repositorio. No se utilizan hipervínculos absolutos de Windows ni rutas `file://`.

## 13. Bibliografía y declaración de IA

- Escuela Politécnica Nacional. (2026). *Práctica guiada 4a-bis: Barras y pastel: dos lecturas de la misma categoría*. Capítulo 4, sección 4.2, diapositiva 92; guía, rúbrica y conjunto de datos del curso.
- pandas development team. (s. f.). [read_csv](https://pandas.pydata.org/docs/reference/api/pandas.read_csv.html), [Series.value_counts](https://pandas.pydata.org/docs/reference/api/pandas.Series.value_counts.html), [DataFrame.groupby](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.groupby.html) y [API reference](https://pandas.pydata.org/docs/reference/index.html). Lectura, frecuencias, agrupación y sumas.
- Matplotlib development team. (s. f.). [API reference](https://matplotlib.org/stable/api/index.html). `bar`, `barh`, `pie`, `bar_label`, `FuncFormatter`, `savefig` y backend `Agg`.
- R Core Team. (s. f.). [read.table / read.csv](https://stat.ethz.ch/R-manual/R-devel/library/utils/html/read.table.html). Lectura del CSV y validaciones de R base.
- dplyr. (s. f.). [Function reference](https://dplyr.tidyverse.org/reference/). `count`, `mutate`, `group_by`, `summarise`, `arrange`, `left_join`.
- ggplot2. (s. f.). [Function reference](https://ggplot2.tidyverse.org/reference/). `geom_col`, `geom_text`, `coord_polar`, `position_stack`, `ggsave` y escalas.
- scales. (s. f.). [Function reference](https://scales.r-lib.org/reference/). Formato de porcentajes y separadores de miles.

**Declaración de IA:** utilicé ChatGPT como apoyo para desarrollar y revisar los scripts, resolver dificultades técnicas, organizar el informe y elaborar esta memoria complementaria. Las ejecuciones y capturas corresponden al trabajo local; los resultados se comprobaron durante el desarrollo. La documentación describe ese proceso y debe poder explicarse a partir del código y las evidencias originales.
