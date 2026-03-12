import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap

# ── Visualizar red estática ───────────────────────────────────────
def plot_red(red, title="Red de espines"):
    cmap = ListedColormap(["#2196F3", "#F44336"])  # azul=-1, rojo=+1
    plt.figure(figsize=(6, 6))
    plt.imshow(red, cmap=cmap, vmin=-1, vmax=1)
    plt.colorbar(label="Espín")
    plt.title(title)
    plt.axis("off")

# ── Energía y magnetización vs pasos ─────────────────────────────
def plot_observables(E_list, M_list, title="Observables"):
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 6))

    ax1.plot(E_list, color="red")
    ax1.set_ylabel("Energía")
    ax1.set_title(f"{title} - Energía")
    ax1.grid(True)

    ax2.plot(M_list, color="blue")
    ax2.set_ylabel("|Magnetización|")
    ax2.set_xlabel("Paso")
    ax2.set_title(f"{title} - Magnetización")
    ax2.grid(True)

    plt.tight_layout()

# ── Magnetización y energía vs temperatura ────────────────────────
def plot_vs_temperatura(T_list, M_list, E_list, title="Transición de fase"):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    ax1.plot(T_list, M_list, "o-", color="blue")
    ax1.set_xlabel("Temperatura")
    ax1.set_ylabel("|Magnetización|")
    ax1.set_title("Magnetización vs T")
    ax1.axvline(x=2.269, color="red", linestyle="--", label="T crítica")
    ax1.legend()
    ax1.grid(True)

    ax2.plot(T_list, E_list, "o-", color="red")
    ax2.set_xlabel("Temperatura")
    ax2.set_ylabel("Energía")
    ax2.set_title("Energía vs T")
    ax2.axvline(x=2.269, color="red", linestyle="--", label="T crítica")
    ax2.legend()
    ax2.grid(True)

    plt.suptitle(title)
    plt.tight_layout()

# ── Animación de la red ───────────────────────────────────────────
def animate_ising(red, T, n_frames, J=1.0, title="Animación Ising"):
    from ising import metropolis_sweep

    cmap = ListedColormap(["#2196F3", "#F44336"])
    fig, ax = plt.subplots(figsize=(6, 6))
    im = ax.imshow(red, cmap=cmap, vmin=-1, vmax=1, animated=True)
    ax.axis("off")
    ax.set_title(f"{title} | T={T}")
    plt.colorbar(im, ax=ax, label="Espín")

    def update(frame):
        nonlocal red
        red = metropolis_sweep(red, T, J)
        im.set_data(red)
        return [im]

    ani = FuncAnimation(fig, update, frames=n_frames, interval=100, blit=True)
    return ani