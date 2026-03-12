import numpy as np

def inicializar_red(N, modo="aleatorio"):
    """
    Crea la red de espines NxN.
    modo: 'aleatorio', 'arriba', 'abajo'
    """
    if modo == "aleatorio":
        return np.random.choice([-1, 1], size=(N, N))
    elif modo == "arriba":
        return np.ones((N, N), dtype=int)
    elif modo == "abajo":
        return -np.ones((N, N), dtype=int)

def energia_total(red, J=1.0):
    """
    Calcula la energía total de la red.
    Condiciones de contorno periódicas.
    """
    N = red.shape[0]
    E = 0
    for i in range(N):
        for j in range(N):
            vecinos = (
                red[(i+1) % N, j] +
                red[(i-1) % N, j] +
                red[i, (j+1) % N] +
                red[i, (j-1) % N]
            )
            E -= J * red[i, j] * vecinos
    return E / 2  # cada par contado dos veces

def energia_total_rapida(red, J=1.0):
    """
    Versión vectorizada de energía total (mucho más rápida).
    """
    E = -J * np.sum(
        red * (np.roll(red, 1, axis=0) +
               np.roll(red,-1, axis=0) +
               np.roll(red, 1, axis=1) +
               np.roll(red,-1, axis=1))
    )
    return E / 2

def magnetizacion(red):
    """
    Magnetización media de la red.
    """
    return np.mean(red)

def metropolis_paso(red, T, J=1.0):
    """
    Un paso del algoritmo de Metropolis:
    propone voltear un espín aleatorio y lo acepta
    según el criterio de Boltzmann.
    """
    N = red.shape[0]
    i = np.random.randint(0, N)
    j = np.random.randint(0, N)

    vecinos = (
        red[(i+1) % N, j] +
        red[(i-1) % N, j] +
        red[i, (j+1) % N] +
        red[i, (j-1) % N]
    )

    dE = 2 * J * red[i, j] * vecinos

    if dE < 0 or np.random.rand() < np.exp(-dE / T):
        red[i, j] *= -1

    return red

def metropolis_sweep(red, T, J=1.0):
    """
    N² pasos de Metropolis (un sweep completo de la red).
    """
    N = red.shape[0]
    for _ in range(N * N):
        red = metropolis_paso(red, T, J)
    return red

def simular(red, T, n_pasos, J=1.0):
    """
    Corre la simulación completa guardando energía y magnetización.
    """
    E_list = []
    M_list = []

    for _ in range(n_pasos):
        red = metropolis_sweep(red, T, J)
        E_list.append(energia_total_rapida(red, J))
        M_list.append(abs(magnetizacion(red)))

    return red, np.array(E_list), np.array(M_list)