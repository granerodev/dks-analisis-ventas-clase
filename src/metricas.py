"""Cálculo de métricas básicas de negocio."""

from pathlib import Path
from limpieza import cargar_ventas


def ingresos_totales(ventas: list[dict]) -> float:
    return sum(v["unidades"] * v["precio_unitario"] for v in ventas)


def ticket_medio(ventas: list[dict]) -> float:
    if not ventas:
        return 0.0
    return ingresos_totales(ventas) / len(ventas)


if __name__ == "__main__":
    ruta_csv = Path(__file__).resolve().parents[1] / "data" / "ventas_ejemplo.csv"
    datos = cargar_ventas(str(ruta_csv))
    print(f"Registros válidos: {len(datos)}")
    print(f"Ingresos totales:  {ingresos_totales(datos):.2f} EUR")
    print(f"Ticket medio:      {ticket_medio(datos):.2f} EUR")
