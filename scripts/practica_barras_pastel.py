# practica_barras_pastel.py — Práctica guiada 4a-bis (Python)
# Completa los pasos marcados con TODO. Ejecuta desde la raíz del repositorio:
#   python scripts/practica_barras_pastel.py
#
# Requiere: pandas, matplotlib.
#
# Reglas del buen gráfico que debes aplicar:
#   - título que diga qué se muestra
#   - ejes con unidades ("Días registrados", "Ventas (USD)")
#   - escala desde cero en las barras
#   - barras ordenadas por magnitud y horizontales para etiquetas largas
#   - pastel solo con 2–4 categorías y mensaje de proporción
#   - gráficos guardados como archivo en figuras/

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # permite ejecutar sin pantalla

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter

# Rutas de entrada y salida del repositorio.
RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "data" / "ventas_diarias.csv"
SALIDA = RAIZ / "figuras"
SALIDA.mkdir(parents=True, exist_ok=True)

AZUL = "#205080"
ORO = "#b28d37"
COLORES_REGION = {"Sierra": AZUL, "Costa": ORO}
COLORES_SUCURSAL = ["#205080", "#b28d37", "#5280ad", "#8b6d9c", "#5f9b88"]
MILES = FuncFormatter(lambda numero, posicion: f"{numero:,.0f}")


def guardar(fig, nombre):
    """Guarda y cierra la figura para no dejar ventanas o memoria ocupadas."""
    fig.tight_layout()
    ruta = SALIDA / f"{nombre}.png"
    fig.savefig(ruta, dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"Figura guardada: {ruta.relative_to(RAIZ)}")


def tabla_frecuencia(ventas, columna):
    """Cuenta los registros y calcula la frecuencia relativa sobre 280 filas."""
    absoluta = ventas[columna].value_counts().sort_index()
    absoluta = absoluta.sort_values(ascending=False, kind="stable")
    tabla = pd.DataFrame({"Dias": absoluta})
    tabla["Frecuencia relativa"] = tabla["Dias"] / len(ventas)
    assert tabla["Dias"].sum() == 280
    assert abs(tabla["Frecuencia relativa"].sum() - 1.0) < 1e-12
    return tabla


def formato_tabla(tabla):
    return tabla.to_string(float_format=lambda valor: f"{valor:,.4f}")


def main():
    # ------------------------------------------------------------------
    # TODO 1: carga data/ventas_diarias.csv en `ventas`
    #         Pista: pd.read_csv("data/ventas_diarias.csv")
    # ------------------------------------------------------------------
    ventas = pd.read_csv(ENTRADA, parse_dates=["fecha"])
    columnas = {"fecha", "sucursal", "region", "ventas", "clientes"}
    assert columnas.issubset(ventas.columns), "Faltan columnas del CSV."
    assert ventas.shape == (280, 5), f"Se esperaban (280, 5): {ventas.shape}"
    assert ventas["sucursal"].nunique() == 5, "Debe haber cinco sucursales."
    assert ventas["region"].nunique() == 2, "Debe haber dos regiones."
    assert ventas["fecha"].nunique() == 56, "Deben existir 56 fechas diferentes."
    assert not ventas[["fecha", "sucursal", "region", "ventas"]].isna().any().any()
    assert not ventas.duplicated(subset=["fecha", "sucursal"]).any()
    assert (ventas.groupby("sucursal")["fecha"].nunique() == 56).all()
    ventas["ventas"] = pd.to_numeric(ventas["ventas"], errors="raise")
    print(f"Datos correctos: {len(ventas)} registros, 5 sucursales, 56 fechas.")

    # ------------------------------------------------------------------
    # TODO 2: tablas de frecuencia (absoluta y relativa) por región y sucursal
    #         Pista: value_counts() y value_counts(normalize=True)
    #         Verifica que las absolutas suman 280 y las relativas 1.0.
    # ------------------------------------------------------------------
    frecuencia_region = tabla_frecuencia(ventas, "region")
    frecuencia_sucursal = tabla_frecuencia(ventas, "sucursal")
    print("\nTABLA DE FRECUENCIA POR REGIÓN (base: sucursal-días)")
    print(formato_tabla(frecuencia_region))
    print("\nTABLA DE FRECUENCIA POR SUCURSAL (base: sucursal-días)")
    print(formato_tabla(frecuencia_sucursal))
    print("Verificación: ambas tablas suman 280 registros y 1.0000 de proporción.")

    # Mapeo de sucursales a su región para mantener colores consistentes.
    region_de_sucursal = ventas.drop_duplicates("sucursal").set_index("sucursal")["region"]
    leyenda_region = [Patch(color=COLORES_REGION[r], label=r) for r in ["Sierra", "Costa"]]

    # ------------------------------------------------------------------
    # TODO 3: barras de días por región
    #         - `plot(kind="bar")`
    #         - título, xlabel "Región", ylabel "Días registrados"
    #         - escala desde cero (set_ylim(0, 200))
    #         - guardar con guardar(fig, "barras_dias_region")
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 4.5))
    dias_region = frecuencia_region["Dias"]
    barras = ax.bar(dias_region.index, dias_region, color=[COLORES_REGION[r] for r in dias_region.index], width=0.55)
    ax.bar_label(barras, padding=3, fmt="%.0f")
    ax.set(title="Días de venta registrados por región", xlabel="Región", ylabel="Días registrados (sucursal-días)")
    ax.set_ylim(bottom=0, top=dias_region.max() * 1.18)
    ax.grid(axis="y", alpha=0.18)
    ax.set_axisbelow(True)
    guardar(fig, "barras_dias_region")

    # ------------------------------------------------------------------
    # TODO 4: barras de días por sucursal
    #         - horizontales: `plot(kind="barh")`
    #         - xlabel "Días registrados", xlim 0–60
    #         - guardar con guardar(fig, "barras_dias_sucursal")
    # ------------------------------------------------------------------
    # Las cinco sucursales tienen 56 registros; los empates se ordenan por nombre.
    dias_sucursal = frecuencia_sucursal["Dias"].sort_values(ascending=True, kind="stable")
    fig, ax = plt.subplots(figsize=(8, 4.8))
    barras = ax.barh(dias_sucursal.index, dias_sucursal,
                    color=[COLORES_REGION[region_de_sucursal[s]] for s in dias_sucursal.index])
    ax.bar_label(barras, padding=3, fmt="%.0f")
    ax.set(title="Días de venta registrados por sucursal",
        xlabel="Días registrados (sucursal-días)", ylabel="Sucursal")
    ax.set_xlim(left=0, right=max(60, dias_sucursal.max() * 1.12))
    ax.grid(axis="x", alpha=0.18)
    ax.set_axisbelow(True)
    ax.legend(handles=leyenda_region, title="Región", loc="center left", bbox_to_anchor=(1.01, 0.5))
    guardar(fig, "barras_dias_sucursal")

    # ------------------------------------------------------------------
    # TODO 5: volumen por región y por sucursal
    #         Pista: ventas.groupby("region")["ventas"].sum()
    #                ventas.groupby("sucursal")["ventas"].sum()
    #         Calcula también la venta media por día (volumen / días).
    # ------------------------------------------------------------------
    volumen_region = ventas.groupby("region")["ventas"].sum().sort_values(ascending=False)
    volumen_sucursal = ventas.groupby("sucursal")["ventas"].sum().sort_values(ascending=False)
    comparacion = frecuencia_region[["Dias"]].copy()
    comparacion["% días"] = comparacion["Dias"] / len(ventas) * 100
    comparacion["Ventas (USD)"] = volumen_region.reindex(comparacion.index)
    comparacion["% volumen"] = comparacion["Ventas (USD)"] / ventas["ventas"].sum() * 100
    comparacion["Venta media por día (USD)"] = comparacion["Ventas (USD)"] / comparacion["Dias"]
    assert abs(comparacion["% días"].sum() - 100) < 1e-9
    assert abs(comparacion["% volumen"].sum() - 100) < 1e-9
    print("\nCOMPARACIÓN DE DÍAS VS. DÓLARES POR REGIÓN")
    print(comparacion.to_string(float_format=lambda v: f"{v:,.2f}"))
    print(f"\nTOTAL DE VENTAS: USD {ventas['ventas'].sum():,.2f}")
    print("Nota: 'venta media por día' divide entre registros sucursal-día, no entre 56 fechas de calendario.")

    # ------------------------------------------------------------------
    # TODO 6: barras de volumen
    #         - por región: barras verticales, eje Y "Ventas (USD)",
    #           escala desde cero y separador de miles.
    #         - por sucursal: barras horizontales y ordenadas por magnitud,
    #           eje X "Ventas (USD)".
    #         - guardar "barras_volumen_region" y "barras_volumen_sucursal".
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(7, 4.5))
    barras = ax.bar(volumen_region.index, volumen_region,
                    color=[COLORES_REGION[r] for r in volumen_region.index], width=0.55)
    ax.bar_label(barras, labels=[f"{x:,.0f}" for x in volumen_region], padding=3)
    ax.set(title="Ventas totales por región", xlabel="Región", ylabel="Ventas (USD)")
    ax.set_ylim(bottom=0, top=volumen_region.max() * 1.17)
    ax.yaxis.set_major_formatter(MILES)
    ax.grid(axis="y", alpha=0.18)
    ax.set_axisbelow(True)
    guardar(fig, "barras_volumen_region")

    # Barras de volumen por sucursal: horizontales y ordenadas.
    volumen_asc = volumen_sucursal.sort_values(ascending=True)
    fig, ax = plt.subplots(figsize=(9, 4.8))
    barras = ax.barh(volumen_asc.index, volumen_asc,
                    color=[COLORES_REGION[region_de_sucursal[s]] for s in volumen_asc.index])
    ax.bar_label(barras, labels=[f"{x:,.0f}" for x in volumen_asc], padding=4)
    ax.set(title="Ventas totales por sucursal", xlabel="Ventas (USD)", ylabel="Sucursal")
    ax.set_xlim(left=0, right=volumen_asc.max() * 1.19)
    ax.xaxis.set_major_formatter(MILES)
    ax.grid(axis="x", alpha=0.18)
    ax.set_axisbelow(True)
    ax.legend(handles=leyenda_region, title="Región", loc="center left", bbox_to_anchor=(1.01, 0.5))
    guardar(fig, "barras_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 7: pastel de región (2 categorías)
    #         - `plot(kind="pie", autopct="%.1f%%", startangle=90)`
    #         - sin ylabel; título "Proporción de días por región"
    #         - guardar "pastel_dias_region"
    #         - En el informe: ¿aporta algo frente a las barras?
    # ------------------------------------------------------------------
    fig, ax = plt.subplots(figsize=(6, 4.8))
    ax.pie(dias_region, labels=[str(r) for r in dias_region.index], autopct="%1.1f%%", startangle=90,
        colors=[COLORES_REGION[r] for r in dias_region.index],
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
        textprops={"fontsize": 11})
    ax.set_title("Proporción de días registrados por región")
    ax.set_ylabel("")
    guardar(fig, "pastel_dias_region")

    # ------------------------------------------------------------------
    # TODO 8: pastel de sucursal (5 categorías)
    #         - mismo esquema, con la participación por volumen
    #         - guardar "pastel_volumen_sucursal"
    #         - En el informe: ¿se distingue la porción mayor de la segunda?
    # ------------------------------------------------------------------

    # Las barras permiten comparar mejor las cinco categorías.
    fig, ax = plt.subplots(figsize=(8, 5))
    sectores, textos, porcentajes = ax.pie(
        volumen_sucursal, autopct="%1.1f%%", startangle=90,
        colors=COLORES_SUCURSAL, pctdistance=0.75,
        wedgeprops={"edgecolor": "white", "linewidth": 1.2},
        textprops={"fontsize": 10})
    ax.legend(sectores, volumen_sucursal.index, title="Sucursal",
            loc="center left", bbox_to_anchor=(1, 0.5))
    ax.set_title("Participación de cada sucursal en ventas (USD)")
    ax.set_ylabel("")
    guardar(fig, "pastel_volumen_sucursal")

    # ------------------------------------------------------------------
    # TODO 9: imprime las tablas de referencia y confirma los 6 gráficos
    #         Pista: print(pd.DataFrame({...})) y un print final.
    # ------------------------------------------------------------------
    esperados = [
        "barras_dias_region", "barras_dias_sucursal",
        "barras_volumen_region", "barras_volumen_sucursal",
        "pastel_dias_region", "pastel_volumen_sucursal",
    ]
    assert all((SALIDA / f"{nombre}.png").is_file() for nombre in esperados)
    print("\nCompletado: seis gráficos PNG en figuras/ y tablas de referencia en consola.")


if __name__ == "__main__":
    main()
