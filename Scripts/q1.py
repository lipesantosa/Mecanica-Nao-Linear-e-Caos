import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parameters

gamma = 0.9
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
    [0, 0],
    [np.pi/2, 0],
    [-np.pi/2, 0]
]

nomes = [
    r'$\phi(0)=0$',
    r'$\phi(0)=+\pi/2$',
    r'$\phi(0)=-\pi/2$'
]

# Solution

t0 = 0
tf = 6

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


# Plot

plt.figure(figsize=(10, 5))

plt.plot(
    t[t <= 6],
    solution[0][t <= 6],
    label=r'$\phi(0)=0$'
)

plt.xlabel('Tempo (t)')
plt.ylabel(r'$\phi(t)$ (rad)')
plt.title('Movimento do pendulo - seis primeiros ciclos')

plt.xlim(0, 6)
plt.yticks(
    [-np.pi/2, 0, np.pi/2],
    [r'$-\pi/2$', '0', r'$\pi/2$']
)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()  # 1 (a)


# 1 (b) e (c)

plt.figure(figsize=(10, 5))

for i in range(3):

    plt.plot(
        t[t <= 6],
        solution[i][t <= 6],
        label=nomes[i]
    )

plt.xlabel('Tempo (t)')
plt.ylabel(r'$\phi(t)$ (rad)')
plt.title('Comparacao das tres condicoes iniciais')

plt.xlim(0, 6)
plt.yticks(
    [-np.pi/2, 0, np.pi/2],
    [r'$-\pi/2$', '0', r'$\pi/2$']
)
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.show()


