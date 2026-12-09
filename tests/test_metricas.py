"""Tests unitarios de métricas (biblioteca estándar, sin dependencias externas)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from limpieza import cargar_ventas
from metricas import ingresos_totales, ticket_medio


class TestMetricas(unittest.TestCase):
    def setUp(self):
        ruta_csv = Path(__file__).resolve().parents[1] / "data" / "ventas_ejemplo.csv"
        self.ventas = cargar_ventas(str(ruta_csv))

    def test_filtra_filas_invalidas(self):
        # El CSV tiene 6 filas: 1 con unidades negativas y 1 sin precio -> deben quedar 4
        self.assertEqual(len(self.ventas), 4)

    def test_ingresos_totales(self):
        self.assertAlmostEqual(ingresos_totales(self.ventas), 6277.0, places=2)

    def test_ticket_medio(self):
        self.assertAlmostEqual(ticket_medio(self.ventas), 1569.25, places=2)

    def test_ticket_medio_lista_vacia(self):
        self.assertEqual(ticket_medio([]), 0.0)


if __name__ == "__main__":
    unittest.main()
