import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parameters

gamma = 1.3
omega = 2*np.pi
omega0 = 1.5*omega
beta = omega0/4

# Problem

def pendulo(t, y):

    phi, v = y

    dphi = v

    dv = (
        -2*beta*v
        -omega0**2*np.sin(phi)
        +gamma*omega0**2*np.cos(omega*t)
    )

    return [dphi, dv]


init = [
    [0, 0]
]


# Solution

t0 = 0
tf = 8

t = np.linspace(t0, tf, 50001)

solution = []

for ci in init:

    sol = solve_ivp(
        pendulo,
        [t0, tf],
        ci,
        t_eval=t,
        method='DOP853',
        rtol=1e-9,
        atol=1e-11
    )

    if not sol.success:
        raise RuntimeError(sol.message)

    solution.append(sol.y[0])

phi = sol.y[0]

# Plot

tempos = np.arange(0, 9, 1)

indices = [np.argmin(np.abs(t - tempo)) for tempo in tempos]

valores = solution[0][indices]

plt.figure(figsize=(10, 5))

plt.plot(t[t <= 8], solution[0][t <= 8],
         label=r'$\phi(0)=0$')

plt.xlabel('Tempo (t)')
plt.ylabel(r'$\phi1(t)$ (rad)')
plt.title('Movimento do pendulo')
plt.scatter(tempos, valores, color='red',
            zorder=3, label='Pontos analisados')

plt.xlim(0, 8)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# 8 b
phi_cor = phi + 2*np.pi*t

plt.figure(figsize=(10, 5))

plt.plot(t, phi_cor,
         label=r'$\phi_1(t)+2\pi t$')

plt.xlabel('Tempo (t)')
plt.ylabel(r'$\phi_1(t)+2\pi t$ (rad)')
plt.title('Analise da captura de fase')

plt.xlim(0, 8)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()


# # Period Test
for i in range(len(tempos)-1):

    diferenca = valores[i+1] - valores[i]

    print(f"{tempos[i]} -> {tempos[i+1]}: "
          f"{diferenca:.6f} rad")
