# Ising Model Simulation 🧲

Simulación 2D del modelo de Ising para estudiar transiciones de fase y magnetismo con el algoritmo de Metropolis.

## Descripción

El modelo de Ising es un modelo matemático del ferromagnetismo. Una red 2D de espines (+1/-1) evoluciona según el algoritmo de Metropolis, minimizando energía a temperatura dada. Permite observar la transición de fase ferromagnética-paramagnética en la temperatura crítica de Onsager T≈2.269.

## Estructura del proyecto
```
Ising-Model/
├── main.py          # Script principal con menú interactivo
├── ising.py         # Física: energía, magnetización, Metropolis
├── plots.py         # Gráficos y animación
├── requirements.txt
├── examples/
│   └── demo.ipynb
└── README.md
```

## Instalación
```bash
pip install -r requirements.txt
```

## Uso
```bash
python3 main.py
```
```
╔══════════════════════════════════════╗
║         MODELO DE ISING 2D           ║
╠══════════════════════════════════════╣
║  1. Simulación a temperatura fija    ║
║  2. Transición de fase               ║
║  3. Animación en tiempo real         ║
╚══════════════════════════════════════╝
```

## Casos disponibles

**1. Simulación a temperatura fija**
Evoluciona la red a una temperatura dada y muestra la red inicial y final, la energía y la magnetización en función del tiempo.

**2. Transición de fase**
Barre un rango de temperaturas y grafica magnetización y energía vs T. Reproduce la temperatura crítica de Onsager T≈2.269, donde el sistema pasa de ferromagnético a paramagnético.

**3. Animación en tiempo real**
Visualiza la evolución de los espines en tiempo real. A T baja se forman dominios magnéticos, a T alta los espines son aleatorios.

## Parámetros recomendados

| Caso | N | T | Pasos |
|------|---|---|-------|
| Simulación fija | 50 | 2.0 o 3.0 | 200 |
| Transición de fase | 100 | 1.0 - 4.5 | 200 |
| Animación | 50 | 2.0 o 3.0 | 200 |

## Temperatura crítica

La temperatura crítica exacta del modelo de Ising 2D fue calculada analíticamente por Lars Onsager en 1944:

**Tc = 2 / ln(1 + √2) ≈ 2.269**

Esta simulación reproduce ese resultado numéricamente.