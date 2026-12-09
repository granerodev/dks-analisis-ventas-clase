"""Funciones de limpieza de datos de ventas."""

import csv
from pathlib import Path


def cargar_ventas(ruta_csv: str) -> list[dict]:
    """Carga un CSV de ventas y descarta filas con datos inválidos."""
    registros = []
    with Path(ruta_csv).open(encoding="utf-8") as f:
        lector = csv.DictReader(f)
        for fila in lector:
            if not fila["unidades"] or not fila["precio_unitario"]:
                continue
            unidades = int(fila["unidades"])
            precio = float(fila["precio_unitario"])
            if unidades <= 0 or precio <= 0:
                continue
            registros.append(
                {
                    "fecha": fila["fecha"],
                    "producto": fila["producto"],
                    "categoria": fila["categoria"],
                    "unidades": unidades,
                    "precio_unitario": precio,
                }
            )
    return registros
