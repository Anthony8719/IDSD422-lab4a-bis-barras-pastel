

# Anexos y evidencias de la práctica 4a-bis

## 1. Propósito y organización del informe

El informe de la práctica se elaboró considerando el formato académico trabajado durante el semestre y las actividades específicas establecidas en la guía de laboratorio.

El documento final en PDF consta de cuatro páginas: una carátula institucional y tres páginas de contenido analítico. En estas últimas se presentan las cuatro tablas de resultados, los seis gráficos solicitados, sus interpretaciones, la evaluación de los gráficos de pastel y la respuesta a la pregunta central de la práctica.

Las evidencias complementarias se organizaron de manera independiente en el repositorio, con el propósito de documentar el procedimiento realizado sin extender innecesariamente el contenido principal.

El archivo `informe.md` presenta los resultados en un formato adecuado para su consulta dentro del repositorio, mientras que el archivo PDF mantiene una presentación académica mediante una hoja de estilos CSS personalizada.

El PDF se generó directamente a partir del Markdown, conservando los resultados, las interpretaciones, las referencias bibliográficas y la identificación de las evidencias complementarias.

Esta organización permite diferenciar el contenido analítico de los materiales de respaldo, manteniendo la coherencia entre el informe académico y el proyecto desarrollado.

Como complemento del informe académico, se elaboró una
[memoria técnica](MEMORIA_TECNICA.md) que documenta los objetivos,
el desarrollo detallado de cada TODO en Python y R, los fundamentos
estadísticos, las comprobaciones matemáticas, las dificultades
técnicas y las conclusiones del trabajo.

Esta documentación permite ampliar la consulta del procedimiento
sin modificar la extensión del informe principal.


## 2. Organización de las evidencias

Las evidencias se organizaron de acuerdo con las etapas de desarrollo de la práctica y los dos lenguajes de programación utilizados.

| Apartado | Contenido | Ubicación |
|---|---|---|
| Informe principal | Cuatro tablas, seis gráficos, interpretaciones y respuesta a gerencia. | `informe.md` |
| Informe académico | Carátula y tres páginas de contenido analítico. | `informes/` |
| Anexo A | Capturas de ejecución y desarrollo de los TODO en Python. | `anexos/` |
| Anexo B | Capturas de ejecución y desarrollo de los TODO en R. | `anexos/` |
| Anexo C | Seis gráficos adicionales obtenidos mediante R. | `figuras/R/` |
| Gráficos principales | Seis gráficos generados mediante Python. | `figuras/` |
| Scripts | Implementaciones completas y comentadas en ambos lenguajes. | `scripts/` |
| Hoja de estilos | Configuración visual para la exportación del informe. | `informe.css` |
| Historial de commits | Registro progresivo del desarrollo y validación de cada etapa. | Historial de Git |

Las capturas corresponden a ejecuciones propias realizadas localmente en Visual Studio Code. Se conservaron como evidencias del procedimiento, el código ejecutado y los resultados obtenidos.

Las figuras principales se incorporaron directamente en el informe académico. Los gráficos adicionales y las capturas de ejecución se conservaron como respaldo complementario.

## 3. Correspondencia entre actividades y resultados

La organización del informe responde a las actividades establecidas en la guía de la práctica y a los criterios específicos de `EVALUACION.md`.

| Actividad | Evidencia en el informe y repositorio |
|---|---|
| Carga y validación de los datos | Scripts de Python y R y capturas de ejecución. |
| Frecuencias absolutas y relativas | Tablas 1 y 2, con verificación de sus totales. |
| Barras de días por región y sucursal | Figuras 1 y 2, con sus interpretaciones. |
| Volumen y venta media | Tablas 3 y 4, con comparación de días y dólares. |
| Barras de volumen | Figuras 3 y 4, con unidades monetarias y orden por magnitud. |
| Pastel de región | Figura 5 y evaluación frente al gráfico de barras. |
| Pastel de sucursal | Figura 6 y diagnóstico de sus limitaciones. |
| Reglas del buen gráfico | Títulos descriptivos, unidades, escalas desde cero, ordenamiento y etiquetas legibles. |
| Interpretación final | Respuesta a la pregunta central y recomendación para gerencia. |
| Reproducibilidad | Scripts comentados, rutas relativas y comandos de ejecución. |
| Implementación en ambos lenguajes | Anexos A, B y C, scripts y gráficos de Python y R. |
| Referencias bibliográficas | Documentación oficial de las funciones y librerías utilizadas. |

Cada gráfico del contenido principal incluye una interpretación sustentada en cifras y la identificación de su base de análisis: días registrados o volumen de ventas en dólares.

También se evaluó la conveniencia de utilizar gráficos de pastel frente a gráficos de barras, considerando la cantidad de categorías y la precisión de las comparaciones visuales.

## 4. Implementación en Python y R

La práctica se desarrolló completamente en ambos lenguajes, incluyendo los nueve TODO establecidos en cada script.

La implementación adicional en R permitió reproducir los resultados de Python y comprobar su consistencia mediante herramientas diferentes.

| Indicador | Python | R |
|---|---:|---:|
| Registros analizados | 280 | 280 |
| Sucursales | 5 | 5 |
| Fechas registradas | 56 | 56 |
| Días registrados en Sierra | 168 | 168 |
| Días registrados en Costa | 112 | 112 |
| Frecuencia relativa total | 1,00 | 1,00 |
| Ventas totales (USD) | 514.576 | 514.576 |
| Ventas Sierra (USD) | 266.792 | 266.792 |
| Ventas Costa (USD) | 247.784 | 247.784 |
| Venta media Sierra por sucursal-día (USD) | 1.588,05 | 1.588,05 |
| Venta media Costa por sucursal-día (USD) | 2.212,36 | 2.212,36 |
| Gráficos generados | 6 | 6 |
| TODO implementados | 9 | 9 |

Los resultados estadísticos coincidieron en ambos lenguajes al aplicar el mismo redondeo.

En total, se generaron doce gráficos PNG: seis mediante Python y seis mediante R.

Esta implementación corresponde al criterio adicional de 5 puntos por el desarrollo en ambos lenguajes, establecido en la rúbrica específica de la práctica.

## 5. Reproducibilidad

Los scripts utilizan el mismo conjunto de datos y pueden ejecutarse desde la raíz del repositorio.

### Entorno utilizado

| Herramienta | Versión o dependencia |
|---|---|
| Editor | Visual Studio Code |
| Python | 3.13.17 |
| R | 4.6.1 |
| Librerías de Python | pandas, matplotlib |
| Librerías de R | ggplot2, dplyr, scales |
| Control de versiones | Git y GitHub |

### Ejecución en Python

Instalación de dependencias:

```bash
python -m pip install pandas matplotlib
```

Ejecución:

```bash
python scripts/practica_barras_pastel.py
```

### Ejecución en R

Instalación de dependencias:

```bash
Rscript -e "install.packages(c('ggplot2','dplyr','scales'), repos='https://cloud.r-project.org')"
```

Ejecución:

```bash
Rscript scripts/practica_barras_pastel.R
```

Se utilizaron rutas relativas para facilitar la ejecución en diferentes equipos. Ambos scripts leen el archivo `data/ventas_diarias.csv`.

Los gráficos se almacenaron en carpetas independientes para evitar que la ejecución de un lenguaje sobrescribiera los resultados del otro:

- Python: `figuras/`.
- R: `figuras/R/`.

La generación de los gráficos se comprobó mediante las validaciones incorporadas en los scripts.

### Exportación del informe

El informe académico en PDF se generó desde `informe.md` mediante la extensión Markdown PDF de Visual Studio Code.

Se utilizó el archivo `informe.css` para controlar la tipografía, las tablas, los márgenes, el tamaño de los gráficos y la distribución del contenido.

La maquetación permitió conservar una carátula institucional independiente y tres páginas de contenido analítico, sin eliminar los resultados ni las interpretaciones solicitadas.

## 6. Recursos del proyecto

### Documentación

- [Informe principal en Markdown](../informe.md).
- [Informe académico en PDF](../informes/).
- [Hoja de estilos del informe](../informe.css).
- [README principal del proyecto](../README.md).
- [Memoria técnica: procedimiento, fundamentos y validaciones](MEMORIA_TECNICA.md).
- [Criterios específicos de evaluación](../EVALUACION.md).

### Código y datos

- [Código fuente de Python](../scripts/practica_barras_pastel.py).
- [Código fuente de R](../scripts/practica_barras_pastel.R).
- [Conjunto de datos utilizado](../data/ventas_diarias.csv).

### Gráficos de Python

- [Figura 1. Días por región](../figuras/barras_dias_region.png).
- [Figura 2. Días por sucursal](../figuras/barras_dias_sucursal.png).
- [Figura 3. Volumen por región](../figuras/barras_volumen_region.png).
- [Figura 4. Volumen por sucursal](../figuras/barras_volumen_sucursal.png).
- [Figura 5. Pastel de región](../figuras/pastel_dias_region.png).
- [Figura 6. Pastel de sucursal](../figuras/pastel_volumen_sucursal.png).

### Gráficos adicionales de R

- [Días por región](../figuras/R/barras_dias_region.png).
- [Días por sucursal](../figuras/R/barras_dias_sucursal.png).
- [Volumen por región](../figuras/R/barras_volumen_region.png).
- [Volumen por sucursal](../figuras/R/barras_volumen_sucursal.png).
- [Pastel de región](../figuras/R/pastel_dias_region.png).
- [Pastel de sucursal](../figuras/R/pastel_volumen_sucursal.png).

### Repositorio e historial de desarrollo

- [Repositorio del laboratorio](https://github.com/Anthony8719/IDSD422-lab4a-bis-barras-pastel).
- [Historial de commits](https://github.com/Anthony8719/IDSD422-lab4a-bis-barras-pastel/commits/main/).

Todos los enlaces internos corresponden a rutas relativas dentro del repositorio, por lo que su consulta no depende de la ubicación del proyecto en el equipo donde se desarrolló.

## 7. Consideraciones finales

La separación entre el contenido analítico y los anexos respondió a una decisión de organización documental. El informe principal reúne los resultados necesarios para comprender el análisis, mientras que las evidencias complementarias proporcionan respaldo y trazabilidad del procedimiento realizado.

La presentación del Markdown y la del PDF responden a sus respectivos medios de consulta, pero mantienen los mismos resultados, interpretaciones y fundamentos estadísticos.

El repositorio complementa el informe académico mediante el acceso al código fuente, los datos, los gráficos, las capturas de ejecución y el historial de desarrollo, permitiendo reproducir y comprobar los resultados de la práctica.
