import numpy as np
import plotly.graph_objects as go

print("Creating spheres on the 3d hyperboloid...")

# ============================================================
# calculations & variables 
# ============================================================
n_theta, n_phi = 150, 150
theta = np.linspace(0, np.pi, n_theta)
phi = np.linspace(0, 2*np.pi, n_phi)

Theta, Phi = np.meshgrid(theta, phi)

nx = np.sin(Theta) * np.cos(Phi)
ny = np.sin(Theta) * np.sin(Phi)
nz = np.cos(Theta)

times = np.linspace(-5, 5, 7)
spacing = 3.0

# ============================================================
# plot
# ============================================================
fig = go.Figure()

for i, t in enumerate(times):
    real_time = np.cosh(t)
    R = 1.0
    shift = i * spacing

    # coordinates of the spheres
    X1 = R * nx + shift
    X2 = R * ny
    X3 = R * nz

    Z = np.sinh(t) - real_time * nx
    field = np.abs(np.log(1 + Z**2))
    field_norm = (field - field.min()) / (field.max() - field.min())

    fig.add_trace(go.Surface(
        x=X1,
        y=X2,
        z=X3,
        surfacecolor=field_norm,
        colorscale='Viridis',
        showscale=False,
        opacity=0.999
    ))

    # ============================================================
    # Z = 0 line
    # ============================================================
    c = np.tanh(t)
    phi_line = np.linspace(0, 2*np.pi, 300)

    nx_line = c * np.ones_like(phi_line)
    r_perp = np.sqrt(1 - c**2)

    ny_line = r_perp * np.cos(phi_line)
    nz_line = r_perp * np.sin(phi_line)

    X1_line = R * nx_line + shift
    X2_line = R * ny_line
    X3_line = R * nz_line + 0.01  # above the surface

    fig.add_trace(go.Scatter3d(
        x=X1_line,
        y=X2_line,
        z=X3_line,
        mode='lines',
        line=dict(color='red', width=3),
        showlegend=False
    ))

# ============================================================
# visuals
# ============================================================
fig.update_layout(
    scene=dict(
        xaxis=dict(title='t', showticklabels=False),
        yaxis=dict(title='', showticklabels=False, showgrid=False, showline=False),
        zaxis=dict(title='', showticklabels=False, showgrid=False, showline=False),
        aspectmode='data'
    ),
    width=1200,
    height=900,
    margin=dict(l=20, r=0, t=30, b=0)
)

fig.show()
