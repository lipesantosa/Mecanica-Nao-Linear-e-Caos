
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

# Parameters

gamma = 1.073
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
    [np.pi/2, 0]
]


# Solution

t0 = 0
tf = 50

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

plt.plot(t[t <= 10], solution[0][t <= 10],
         label=r'$\phi(0)=\pi/2$')

plt.xlabel('Tempo (t)')
plt.ylabel(r'$\phi(t)$ (rad)')
plt.title('Movimento do pendulo - primeiros dez ciclos')

plt.xlim(0, 10)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# 3b
plt.figure(figsize=(10, 5))

plt.plot(t[t >= 40], solution[0][t >= 40],
         label=r'$\phi(0)=\pi/2$')

plt.xlabel('Tempo (t)')
plt.ylabel(r'$\phi(t)$ (rad)')
plt.title('Movimento do pendulo - ultimos dez ciclos')

plt.xlim(40, 50)
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

dt = t[1] - t[0]

phi = sol.y[0]
v = sol.y[1]

# # Period Test
# for periodo in [1, 2, 3, 4]:

#     n = round(periodo/dt)

#     indices = np.where((t >= 40) & (t <= 50-periodo))[0]

#     erro_phi = np.max(
#         np.abs(phi[indices+n] - phi[indices])
#     )

#     erro_v = np.max(
#         np.abs(v[indices+n] - v[indices])
#     )

#     print(f"\nPeriodo testado: {periodo}")
#     print(f"Erro em phi: {erro_phi:.6e}")
#     print(f"Erro em velocidade: {erro_v:.6e}")
