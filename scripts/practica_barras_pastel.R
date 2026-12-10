# practica_barras_pastel.R — Práctica guiada 4a-bis (R)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   Rscript scripts/practica_barras_pastel.R
#
# Requiere: ggplot2, dplyr, scales.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

library(ggplot2)
library(dplyr)
library(scales)

AZUL <- "#205080"
ORO <- "#b28d37"
COLORES_REGION <- c("Sierra" = AZUL, "Costa" = ORO)
COLORES_SUCURSAL <- c("#205080", "#b28d37", "#5280ad", "#8b6d9c", "#5f9b88")

# Usamos la raíz del repositorio como carpeta de trabajo (instrucción del README).
dir.create("figuras/R", showWarnings = FALSE)

guardar <- function(grafico, nombre, width = 7, height = 4.5) {
  ggsave(filename = file.path("figuras/R", paste0(nombre, ".png")),
        plot = grafico, width = width, height = height, dpi = 180,
        bg = "white")
  cat("Figura guardada: figuras/R/", nombre, ".png\n", sep = "")
}

# ---------------------------------------------------------------------------
# TODO 1: carga data/ventas_diarias.csv en `ventas`
#         Pista: read.csv("data/ventas_diarias.csv")
# ---------------------------------------------------------------------------
ventas <- read.csv("data/ventas_diarias.csv", stringsAsFactors = FALSE)
stopifnot(nrow(ventas) == 280, ncol(ventas) == 5)
stopifnot(all(c("fecha", "sucursal", "region", "ventas", "clientes") %in% names(ventas)))
stopifnot(length(unique(ventas$sucursal)) == 5)
stopifnot(length(unique(ventas$region)) == 2)
stopifnot(length(unique(ventas$fecha)) == 56)
stopifnot(!anyNA(ventas[, c("fecha", "sucursal", "region", "ventas")]))
stopifnot(!any(duplicated(ventas[, c("fecha", "sucursal")])))
stopifnot(all(table(ventas$sucursal) == 56))
cat("Datos correctos: 280 registros, 5 sucursales y 56 fechas.\n")

# ---------------------------------------------------------------------------
# TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
#         Pista: count(region) |> mutate(prop = n / sum(n))
#         Verifica que las absolutas suman 280 y las relativas 1.0.
# ---------------------------------------------------------------------------
frecuencia_region <- ventas %>%
  count(region, name = "dias") %>%
  arrange(desc(dias), region) %>%
  mutate(prop = dias / sum(dias))

frecuencia_sucursal <- ventas %>%
  count(sucursal, name = "dias") %>%
  arrange(desc(dias), sucursal) %>%
  mutate(prop = dias / sum(dias))

stopifnot(sum(frecuencia_region$dias) == 280,
          sum(frecuencia_sucursal$dias) == 280,
          isTRUE(all.equal(sum(frecuencia_region$prop), 1)),
          isTRUE(all.equal(sum(frecuencia_sucursal$prop), 1)))

cat("\nFRECUENCIAS POR REGIÓN (base: sucursal-días)\n")
print(frecuencia_region)
cat("\nFRECUENCIAS POR SUCURSAL (base: sucursal-días)\n")
print(frecuencia_sucursal)

regiones_sucursal <- ventas %>% distinct(sucursal, region)

# ---------------------------------------------------------------------------
# TODO 3: barras de días por región
#         - geom_col() con reorder(region, -n)
#         - labs(title, x = "Región", y = "Días registrados")
#         - escala desde cero: scale_y_continuous(limits = c(0, 200))
#         - guardar con guardar(p, "barras_dias_region")
# ---------------------------------------------------------------------------
g1 <- ggplot(frecuencia_region,
            aes(x = reorder(region, -dias), y = dias, fill = region)) +
  geom_col(width = 0.55) +
  geom_text(aes(label = dias), vjust = -0.4) +
  scale_fill_manual(values = COLORES_REGION) +
  scale_y_continuous(limits = c(0, max(frecuencia_region$dias) * 1.18),
                    expand = expansion(mult = c(0, 0))) +
  labs(title = "Días de venta registrados por región", x = "Región",
      y = "Días registrados (sucursal-días)") +
  theme_minimal() + theme(legend.position = "none")
guardar(g1, "barras_dias_region")

# ---------------------------------------------------------------------------
# TODO 4: barras de días por sucursal
#         - horizontales: aes(x = n, y = reorder(sucursal, n)) + geom_col()
#         - x = "Días registrados", y = NULL
#         - scale_x_continuous(limits = c(0, 60))
#         - guardar "barras_dias_sucursal"
# ---------------------------------------------------------------------------

# Hay 56 registros en todas; el orden entre empates es alfabético.
frecuencia_sucursal_plot <- frecuencia_sucursal %>%
  left_join(regiones_sucursal, by = "sucursal")
g2 <- ggplot(frecuencia_sucursal_plot,
            aes(x = dias, y = reorder(sucursal, dias), fill = region)) +
  geom_col() +
  geom_text(aes(label = dias), hjust = -0.25) +
  scale_fill_manual(values = COLORES_REGION) +
  scale_x_continuous(limits = c(0, 65), expand = expansion(mult = c(0, 0))) +
  labs(title = "Días de venta registrados por sucursal",
      x = "Días registrados (sucursal-días)", y = "Sucursal", fill = "Región") +
  theme_minimal()
guardar(g2, "barras_dias_sucursal", width = 8)

# ---------------------------------------------------------------------------
# TODO 5: volumen por región y por sucursal
#         Pista: group_by(region) |> summarise(ventas = sum(ventas))
#                group_by(sucursal) |> summarise(ventas = sum(ventas))
#         Calcula también la venta media por día (volumen / días).
# ---------------------------------------------------------------------------

volumen_region <- ventas %>%
  group_by(region) %>%
  summarise(ventas_usd = sum(ventas), .groups = "drop") %>%
  arrange(desc(ventas_usd))

volumen_sucursal <- ventas %>%
  group_by(sucursal, region) %>%
  summarise(ventas_usd = sum(ventas), .groups = "drop") %>%
  arrange(desc(ventas_usd))

comparacion <- frecuencia_region %>%
  left_join(volumen_region, by = "region") %>%
  mutate(porcentaje_dias = prop * 100,
         porcentaje_volumen = ventas_usd / sum(ventas_usd) * 100,
        venta_media_por_dia = ventas_usd / dias) %>%
  select(region, dias, porcentaje_dias, ventas_usd,
        porcentaje_volumen, venta_media_por_dia)

stopifnot(abs(sum(comparacion$porcentaje_dias) - 100) < 1e-9,
          abs(sum(comparacion$porcentaje_volumen) - 100) < 1e-9)
cat("\nCOMPARACIÓN DÍAS VS. DÓLARES\n")
print(comparacion)
cat("Total USD:", sum(ventas$ventas), "\n")
cat("Promedio por sucursal-día = ventas de región / registros de región.\n")

# ---------------------------------------------------------------------------
# TODO 6: barras de volumen
#         - por región: geom_col(), eje Y "Ventas (USD)",
#           escala desde cero y labels = label_comma().
#         - por sucursal: horizontales y ordenadas por magnitud,
#           eje X "Ventas (USD)".
#         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
# ---------------------------------------------------------------------------

g3 <- ggplot(volumen_region,
            aes(x = reorder(region, -ventas_usd), y = ventas_usd, fill = region)) +
  geom_col(width = 0.55) +
  geom_text(aes(label = comma(ventas_usd)), vjust = -0.4) +
  scale_fill_manual(values = COLORES_REGION) +
  scale_y_continuous(labels = label_comma(),
                     limits = c(0, max(volumen_region$ventas_usd) * 1.18),
                    expand = expansion(mult = c(0, 0))) +
  labs(title = "Ventas totales por región", x = "Región", y = "Ventas (USD)") +
  theme_minimal() + theme(legend.position = "none")
guardar(g3, "barras_volumen_region")

# Barras de volumen por sucursal: horizontales y ordenadas.
g4 <- ggplot(volumen_sucursal,
            aes(x = ventas_usd, y = reorder(sucursal, ventas_usd), fill = region)) +
  geom_col() +
  geom_text(aes(label = comma(ventas_usd)), hjust = -0.15) +
  scale_fill_manual(values = COLORES_REGION) +
  scale_x_continuous(labels = label_comma(),
                     limits = c(0, max(volumen_sucursal$ventas_usd) * 1.19),
                    expand = expansion(mult = c(0, 0))) +
  labs(title = "Ventas totales por sucursal", x = "Ventas (USD)",
      y = "Sucursal", fill = "Región") +
  theme_minimal()
guardar(g4, "barras_volumen_sucursal", width = 8)

# ---------------------------------------------------------------------------
# TODO 7: pastel de región (2 categorías)
#         - geom_col(width = 1) + coord_polar("y") + theme_void()
#         - etiquetas con percent(prop, accuracy = 0.1) y geom_text()
#         - guardar "pastel_dias_region"
#         - En el informe: ¿aporta algo frente a las barras?
# ---------------------------------------------------------------------------
g5 <- ggplot(frecuencia_region,
            aes(x = "", y = dias, fill = region)) +
  geom_col(width = 1, color = "white") +
  coord_polar(theta = "y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5)) +
  scale_fill_manual(values = COLORES_REGION) +
  labs(title = "Proporción de días registrados por región", fill = "Región") +
  theme_void() + theme(plot.title = element_text(hjust = 0.5))
guardar(g5, "pastel_dias_region", width = 6, height = 5)

# ---------------------------------------------------------------------------
# TODO 8: pastel de sucursal (5 categorías)
#         - mismo esquema, con la participación por volumen
#         - guardar "pastel_volumen_sucursal"
#         - En el informe: ¿se distingue la porción mayor de la segunda?
# ---------------------------------------------------------------------------

# Las barras permiten comparar mejor las cinco categorías.
volumen_sucursal <- volumen_sucursal %>%
  mutate(prop = ventas_usd / sum(ventas_usd))
colores_pastel <- setNames(COLORES_SUCURSAL, volumen_sucursal$sucursal)
g6 <- ggplot(volumen_sucursal,
            aes(x = "", y = ventas_usd, fill = sucursal)) +
  geom_col(width = 1, color = "white") +
  coord_polar(theta = "y") +
  geom_text(aes(label = percent(prop, accuracy = 0.1)),
            position = position_stack(vjust = 0.5), size = 3.5) +
  scale_fill_manual(values = colores_pastel) +
  labs(title = "Participación de cada sucursal en ventas (USD)", fill = "Sucursal") +
  theme_void() + theme(plot.title = element_text(hjust = 0.5))
guardar(g6, "pastel_volumen_sucursal", width = 8, height = 5)


# ---------------------------------------------------------------------------
# TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
#         Pista: print(...) y cat("Listo: revisa los gráficos en figuras/\n")
# ---------------------------------------------------------------------------

nombres <- c("barras_dias_region", "barras_dias_sucursal",
            "barras_volumen_region", "barras_volumen_sucursal",
            "pastel_dias_region", "pastel_volumen_sucursal")

stopifnot(all(file.exists(file.path("figuras/R", paste0(nombres, ".png")))))

cat("\nCompletado: seis imágenes PNG disponibles en figuras/R/.\n")