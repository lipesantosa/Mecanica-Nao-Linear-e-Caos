
import numpy as np
import matplotlib.pyplot as plt

# Parameters
x0 = 0.8
ri = [0.60, 0.79, 0.85, 0.865]

n = 20

# Problem
for r in ri:

    x = np.zeros(n + 1)

    # Init
    x[0] = x0

    for t in range(n):
        x[t+1] = r * np.sin(np.pi * x[t])

    ts = np.arange(n + 1)   # Time Discretization

    # Plot
    plt.figure(figsize=(9, 5))

    plt.plot(ts, x, marker='o',
             linestyle='-', label=fr'$r={r}$')

    plt.xlabel(r'$t$')
    plt.ylabel(r'$x_t$')
    plt.title(fr'Mapa seno para $r={r}$')

    plt.xticks(ts)
    plt.xlim(0, n)
    plt.ylim(0, 1)

    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

    # Mostrar os valores calculados
    print(f"\nValores para r = {r}:")

    for t in range(n + 1):
        print(f"x[{t}] = {x[t]:.6f}")
