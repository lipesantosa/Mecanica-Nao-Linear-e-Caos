
import numpy as np
import matplotlib.pyplot as plt

# Parameters
ri = [2.6, 3.3, 3.6]

# Init
x0 = 0.4
x0_l = 0.5

n = 40

# Eixo do tempo discreto
tempos = np.arange(1, n + 1)


for r in ri:

    x = np.zeros(n + 1)
    x_l = np.zeros(n + 1)

  
    x[0] = x0
    x_l[0] = x0_l

    # Iteration
    for t in range(n):
        x[t+1] = r * x[t] * (1 - x[t])
        x_l[t+1] = r * x_l[t] * (1 - x_l[t])

    dif = np.abs(x_l[1:] - x[1:])

    log_dif = np.log(dif)

    # Grafico
    plt.figure(figsize=(9, 5))

    plt.plot(tempos, log_dif,
             marker='o', label=fr'$r={r}$')

    plt.xlabel(r'$t$')
    plt.ylabel(r'$\ln|x_t^{\prime}-x_t|$')
    plt.title(fr'Sensibilidade às condições iniciais ($r={r}$)')

    plt.xticks(tempos)
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.show()

    # Mostrar os valores calculados
    print(f"\nValores para r = {r}:")
    print(" t       x_t       x_t linha       diferenca")

    for t in range(1, n + 1):
        print(f"{t:2d}   {x[t]:.6f}   "
              f"{x_l[t]:.6f}   "
              f"{abs(x_l[t]-x[t]):.6e}")


# c
r = 3.6

x = np.zeros(n + 1)
x_l = np.zeros(n + 1)

x[0] = 0.4
x_l[0] = 0.400001


for t in range(n):
    x[t+1] = r * x[t] * (1 - x[t])
    x_l[t+1] = r * x_l[t] * (1 - x_l[t])

dif = np.abs(x_l[1:] - x[1:])
log_dif = np.log(dif)

# Grafico
plt.figure(figsize=(9, 5))

plt.plot(tempos, log_dif,
         marker='o', label=r'$x_0=0.4$ e $x_0^{\prime}=0.400001$')

plt.xlabel(r'$t$')
plt.ylabel(r'$\ln|x_t^{\prime}-x_t|$')
plt.title(r'Sensibilidade às condições iniciais ($r=3.6$)')

plt.xticks(tempos)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
