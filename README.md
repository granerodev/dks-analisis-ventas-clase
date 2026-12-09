# Análisis de Ventas — Proyecto Práctico Git & GitHub (DKS)

Proyecto hilo conductor para las sesiones de **Git y GitHub (2h + 2h)** del Máster de Data Science en Streaming (DKS).

## Estructura

```text
proyecto-base/
├── README.md
├── requirements.txt
├── .env.example
├── .github/workflows/ci.yml   # CI automático en cada Pull Request
├── alumnos/.gitkeep           # Carpeta para el ejercicio de Fork + PR
├── data/ventas_ejemplo.csv    # Muestra pequeña con filas sucias a propósito
├── notebooks/01_exploracion.ipynb
├── src/
│   ├── limpieza.py
│   └── metricas.py
└── tests/test_metricas.py     # Tests sin dependencias externas (unittest)
```

## Cómo ejecutar

```bash
python3 src/metricas.py
python3 -m unittest discover -s tests -v
```
