import numpy as np
import plotly.graph_objects as go

print("Creating the hyperboloid...")

# ============================================================
# 1. calculations & variables
# ============================================================
t_min, t_max = -5, 5
n_t, n_theta = 200, 150

t = np.linspace(t_min, t_max, n_t)
theta = np.linspace(0, 2*np.pi, n_theta)

T, Theta = np.meshgrid(t, theta)

X0 = np.sinh(T)
X1 = np.cosh(T) * np.cos(Theta)
X2 = np.cosh(T) * np.sin(Theta)

Z = np.sinh(T) - np.cosh(T) * np.cos(Theta)
phi = np.abs(-np.log(1 + np.abs(Z)))
phi_norm = (phi - np.min(phi)) / (np.max(phi) - np.min(phi))

# Z=0 lines
t_line = np.linspace(-5, 5, 500)
tanh_t = np.clip(np.tanh(t_line), -1, 1)
theta_line = np.arccos(tanh_t)

X0_line = np.sinh(t_line)
X1_line = np.cosh(t_line) * np.cos(theta_line)
X2_line = np.cosh(t_line) * np.sin(theta_line)

# ============================================================
# plot
# ============================================================
fig = go.Figure()

# surface
fig.add_trace(go.Surface(
    x=X1, y=X2, z=X0, surfacecolor=phi_norm,
    colorscale='viridis', showscale=False, opacity=0.95
))

# making red lines above the surface
fig.add_trace(go.Scatter3d(
    x=X1_line, y=X2_line, z=X0_line + 0.05,
    mode='lines', line=dict(color='red', width=3), name='Z=0'
))
fig.add_trace(go.Scatter3d(
    x=X1_line, y=-X2_line, z=X0_line + 0.05,
    mode='lines', line=dict(color='red', width=3), showlegend=False
))

fig.update_layout(
    scene=dict(
        xaxis=dict(title='X1', showgrid=False, showticklabels=False),
        yaxis=dict(title='X2', showgrid=False, showticklabels=False),
        zaxis=dict(title='X0', showgrid=False, showticklabels=False),
        aspectmode='cube'  # fixing the size
    ),
    width=1000, height=900,  # fixing zoom
    margin=dict(l=0, r=0, t=50, b=0)
)

fig.show()
