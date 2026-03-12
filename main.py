import numpy as np
import matplotlib.pyplot as plt
from ising import inicializar_red, simular, energia_total_rapida, magnetizacion
from plots import plot_red, plot_observables, plot_vs_temperatura, animate_ising

# ── Menú principal ────────────────────────────────────────────────
print("\n╔══════════════════════════════════════╗")
print("║         MODELO DE ISING 2D           ║")
print("╠══════════════════════════════════════╣")
print("║  1. Simulación a temperatura fija    ║")
print("║  2. Transición de fase               ║")
print("║  3. Animación en tiempo real         ║")
print("╚══════════════════════════════════════╝")
caso = input("\nElige un caso (1-3): ").strip()

# ── Parámetros comunes ────────────────────────────────────────────
N = int(input("Tamaño de la red NxN (recomendado 50): ") or "50")
print("\nEstado inicial:")
print("  1. Aleatorio")
print("  2. Todos arriba")
print("  3. Todos abajo")
modo = {"1": "aleatorio", "2": "arriba", "3": "abajo"}.get(
    input("Modo (1-3): ").strip(), "aleatorio")

red = inicializar_red(N, modo=modo)

# ── Caso 1: Simulación a temperatura fija ────────────────────────
if caso == "1":
    T       = float(input("Temperatura T (recomendado 2.0 o 3.0): ") or "2.0")
    n_pasos = int(input("Número de pasos (recomendado 200): ") or "200")

    print("\nSimulando...")
    red_final, E_list, M_list = simular(red, T, n_pasos)

    plot_red(red, title=f"Red inicial | T={T}")
    plot_red(red_final, title=f"Red final | T={T} | {n_pasos} pasos")
    plot_observables(E_list, M_list, title=f"T={T}")
    plt.show()

# ── Caso 2: Transición de fase ────────────────────────────────────
elif caso == "2":
    T_min   = float(input("Temperatura mínima (recomendado 1.0): ") or "1.0")
    T_max   = float(input("Temperatura máxima (recomendado 4.0): ") or "4.0")
    n_T     = int(input("Número de temperaturas (recomendado 20): ") or "20")
    n_pasos = int(input("Pasos por temperatura (recomendado 100): ") or "100")

    T_list = np.linspace(T_min, T_max, n_T)
    M_vals = []
    E_vals = []

    print("\nSimulando transición de fase...")
    for i, T in enumerate(T_list):
        print(f"  T = {T:.2f} ({i+1}/{n_T})")
        red = inicializar_red(N, modo=modo)
        red, E_list, M_list = simular(red, T, n_pasos)
        M_vals.append(np.mean(M_list[-50:]))  # promedio últimos 50 pasos
        E_vals.append(np.mean(E_list[-50:]))

    plot_vs_temperatura(T_list, M_vals, E_vals, title=f"Transición de fase | N={N}")
    plt.show()

# ── Caso 3: Animación ─────────────────────────────────────────────
elif caso == "3":
    T        = float(input("Temperatura T (recomendado 2.0 o 3.0): ") or "2.0")
    n_frames = int(input("Número de frames (recomendado 200): ") or "200")

    print("\nAbriendo animación...")
    ani = animate_ising(red, T, n_frames, title="Modelo de Ising")
    plt.show()

else:
    print("Opción no válida.")
    exit()