import numpy as np
import matplotlib.pyplot as plt

# =========================
# parameters
# =========================
n_r, n_phi = 200, 400
times = np.linspace(0, 2*np.pi, 10)
spacing = 2.5

# disc grid
r = np.linspace(0, 0.98, n_r)
phi = np.linspace(0, 2*np.pi, n_phi)

R, Phi = np.meshgrid(r, phi)

X = R * np.cos(Phi)
Y = R * np.sin(Phi)

# =========================
# the figure
# =========================
fig, ax = plt.subplots(figsize=(12, 4))

vmin = 0
vmax = 6  # can be changed for better visualization

for i, t in enumerate(times):

    shift = i * spacing

    # =========================
    # embedding AdS3
    # =========================
    denom = (1 - R**2)

    X0 = (1 + R**2) / denom * np.cos(t)
    X3 = (1 + R**2) / denom * np.sin(t)
    X1 = (2 * R / denom) * np.cos(Phi)
    X2 = (2 * R / denom) * np.sin(Phi)

    
    Z = -X0 + X1

    # phi
    f_plot = np.log(1 + Z**2)

    # =========================
    # the disc
    # =========================
    ax.pcolormesh(
    X + shift, Y, f_plot,
    cmap='magma',
    vmin=vmin, vmax=vmax,
    shading='gouraud',
    rasterized=True
    )

    # =========================
    # Z=0 lines
    # =========================

    # contour gives smooth lines
    ax.contour(
        X + shift, Y,
        Z,
        levels=[0],
        colors='red',
        linewidths=1.5
    )

    # =========================
    # lines to see gradients
    # =========================

    ax.contour(
    X + shift, Y, f_plot,
    levels=7, # 7 levels
    colors='white',
    alpha=0.2,
    linewidths=0.5
    )

    # =========================
    # disc boundary
    # =========================
    theta = np.linspace(0, 2*np.pi, 300)
    ax.plot(np.cos(theta) + shift, np.sin(theta), color='black', linewidth=1)

# =========================
# vizualization
# =========================
ax.set_aspect('equal')
ax.axis('off')

plt.tight_layout()

plt.show()