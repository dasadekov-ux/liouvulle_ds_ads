import numpy as np
import plotly.graph_objects as go

# =========================
# parameters
# =========================
psi_min, psi_max = 0, 4
n_psi, n_theta = 200, 150

psi = np.linspace(psi_min, psi_max, n_psi)
theta = np.linspace(0, 2*np.pi, n_theta)

Psi, Theta = np.meshgrid(psi, theta)

# =========================
# Lobachevsky space (H2)
# =========================
X0 = np.cosh(Psi)
X1 = np.sinh(Psi) * np.cos(Theta)
X2 = np.sinh(Psi) * np.sin(Theta)

# =========================
# Z and phi
# =========================
Z = np.cosh(Psi) - np.sinh(Psi) * np.cos(Theta)

phi = np.abs( -np.log(np.abs(Z)*np.sinh(1/np.abs(Z))) )

phi_min, phi_max = np.min(phi), np.max(phi)
phi_norm = (phi - phi_min) / (phi_max - phi_min)

# =========================
# figure
# =========================
fig = go.Figure()

# surface
fig.add_trace(go.Surface(
    x=X1,
    y=X2,
    z=X0,
    surfacecolor=phi_norm,
    colorscale='viridis',
    showscale=False,
    opacity=0.95
))

# =========================
# style
# =========================
fig.update_layout(
    scene=dict(
        xaxis=dict(
            title='X1',
            showgrid=True,
            zeroline=True,
            showline=True,
            showticklabels=False,
            showbackground=True
        ),
        yaxis=dict(
            title='X2',
            showgrid=True,
            zeroline=True,
            showline=True,
            showticklabels=False,
            showbackground=True
        ),
        zaxis=dict(
            title='X0',
            showgrid=True,
            zeroline=True,
            showline=True,
            showticklabels=False,
            showbackground=True
        ),
        aspectmode='data'
    )
)

fig.show()