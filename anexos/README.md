
# Anexos y evidencias de la práctica 4a-bis

## 1. Propósito y organización del informe

El informe de la práctica se elaboró siguiendo el formato académico trabajado durante el semestre y las indicaciones específicas de la guía de laboratorio. Se organizó en una carátula institucional, tres páginas de contenido analítico y una sección independiente de anexos.

Esta distribución permitió concentrar el análisis principal en las tres páginas de contenido, incluyendo las tablas, los seis gráficos solicitados, sus interpretaciones, la comparación de resultados y la respuesta a la pregunta central de la práctica.

Los anexos se incorporaron como material complementario de respaldo, con el propósito de documentar el procedimiento realizado sin interrumpir la continuidad del análisis ni extender innecesariamente su contenido principal.

El archivo `informe.md` presenta los resultados en un formato adecuado para su consulta dentro del repositorio, mientras que el informe en PDF mantiene una presentación académica. Ambos documentos corresponden al mismo trabajo y presentan resultados estadísticos consistentes.

## 2. Organización de las evidencias

Las evidencias se organizaron de acuerdo con las etapas de desarrollo de la práctica y los dos lenguajes de programación utilizados.

| Apartado | Contenido |
|---|---|
| Informe principal | Tablas, seis gráficos, interpretaciones y respuesta a gerencia. |
| Anexo A | Capturas de ejecución y desarrollo de los TODO en Python. |
| Anexo B | Capturas de ejecución y desarrollo de los TODO en R. |
| Anexo C | Seis gráficos adicionales obtenidos mediante R. |
| Scripts | Implementaciones completas y comentadas en ambos lenguajes. |
| Historial de commits | Registro progresivo del desarrollo y validación de cada etapa. |

Las capturas corresponden a ejecuciones propias realizadas localmente en Visual Studio Code. Se conservaron como evidencias del procedimiento, el código ejecutado y los resultados obtenidos.

## 3. Correspondencia entre actividades y resultados

La organización del informe responde a las actividades establecidas en la guía de la práctica y a los criterios específicos de `EVALUACION.md`.

| Actividad | Evidencia en el informe |
|---|---|
| Frecuencias absolutas y relativas | Tablas 1 y 2, con verificación de sus totales. |
| Barras de días por región y sucursal | Figuras 1 y 2, con sus interpretaciones. |
| Volumen y venta media | Tablas 3 y 4, con comparación de días y dólares. |
| Barras de volumen | Figuras 3 y 4, con unidades monetarias y orden por magnitud. |
| Pastel de región | Figura 5 y evaluación frente al gráfico de barras. |
| Pastel de sucursal | Figura 6 y diagnóstico de sus limitaciones. |
| Interpretación final | Respuesta a la pregunta central y recomendación para gerencia. |
| Reproducibilidad | Scripts comentados, rutas relativas y comandos de ejecución. |
| Implementación en ambos lenguajes | Anexos A, B y C, scripts y gráficos de Python y R. |

Cada gráfico del contenido principal incluye una interpretación sustentada en cifras y la identificación de su base de análisis: días registrados o volumen de ventas en dólares.

## 4. Implementación en Python y R

La práctica se desarrolló completamente en ambos lenguajes, incluyendo los nueve TODO establecidos en cada script.

La implementación adicional en R permitió reproducir los resultados de Python y comprobar su consistencia mediante herramientas diferentes.

| Indicador | Python | R |
|---|---:|---:|
| Registros analizados | 280 | 280 |
| Sucursales | 5 | 5 |
| Fechas registradas | 56 | 56 |
| Frecuencia relativa total | 1,00 | 1,00 |
| Ventas totales (USD) | 514.576 | 514.576 |
| Venta media Sierra (USD) | 1.588,05 | 1.588,05 |
| Venta media Costa (USD) | 2.212,36 | 2.212,36 |
| Gráficos generados | 6 | 6 |
| TODO implementados | 9 | 9 |

Los resultados estadísticos coincidieron en ambos lenguajes al aplicar el mismo redondeo.

Esta implementación corresponde al criterio adicional de desarrollo en Python y R establecido en la rúbrica específica de la práctica.

## 5. Reproducibilidad

Los scripts utilizan el mismo conjunto de datos y pueden ejecutarse desde la raíz del repositorio.

**Python:**

    python -m pip install pandas matplotlib
    python scripts/practica_barras_pastel.py

**R:**

    Rscript -e "install.packages(c('ggplot2','dplyr','scales'), repos='https://cloud.r-project.org')"
    Rscript scripts/practica_barras_pastel.R

Se utilizaron rutas relativas para facilitar la ejecución en diferentes equipos.

Los gráficos se almacenaron en carpetas independientes para evitar que la ejecución de un lenguaje sobrescribiera los resultados del otro:

- Python: `figuras/`.
- R: `figuras/R/`.

## 6. Recursos del proyecto

- [Informe principal en Markdown](../informe.md).
- [Informe académico en PDF](../informes/).
- [Código fuente de Python](../scripts/practica_barras_pastel.py).
- [Código fuente de R](../scripts/practica_barras_pastel.R).
- [Conjunto de datos utilizado](../data/ventas_diarias.csv).
- [Gráficos de Python](../figuras/).
- [Gráficos de R](../figuras/R/).
- [Criterios específicos de evaluación](../EVALUACION.md).

## 7. Consideraciones finales

La separación entre el contenido analítico y los anexos respondió a una decisión de organización documental. El informe principal reúne los resultados necesarios para comprender el análisis, mientras que los anexos proporcionan respaldo y trazabilidad del procedimiento realizado.

El repositorio complementa el informe académico mediante el acceso al código fuente, los datos, los gráficos y el historial de desarrollo, permitiendo reproducir y comprobar los resultados de la práctica.
