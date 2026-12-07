import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.size": 11})

# Fig 1: Q5 triangle + level curves
f = lambda x, y: x**2 + x*y + y**2 - 3*x - 3*y
x = np.linspace(-0.5, 4.5, 400); X, Y = np.meshgrid(x, x)
fig, ax = plt.subplots(figsize=(5.2, 5))
cs = ax.contour(X, Y, f(X, Y), levels=[-2.9, -2.5, -2, -1, 0, 1, 2, 3, 4, 6], cmap="viridis", linewidths=1)
ax.clabel(cs, fontsize=8)
ax.fill([0, 4, 0], [0, 0, 4], color="#bee3f8", alpha=0.5)
ax.plot([0, 4, 0, 0], [0, 0, 4, 0], color="#2b4c7e", lw=2)
pts = {"(1,1): f=-3": (1, 1, "#c53030"), "(3/2,0): -9/4": (1.5, 0, "#2b6cb0"), "(0,3/2): -9/4": (0, 1.5, "#2b6cb0"),
       "(2,2): 0": (2, 2, "#dd6b20"), "(4,0): 4": (4, 0, "#2f855a"), "(0,4): 4": (0, 4, "#2f855a"), "(0,0): 0": (0, 0, "#4a5568")}
for lab, (a, b, c) in pts.items():
    ax.plot(a, b, "o", color=c, ms=7, zorder=5)
    ax.annotate(lab, (a, b), textcoords="offset points", xytext=(6, 6), fontsize=9, color=c)
ax.set_xlim(-0.5, 4.8); ax.set_ylim(-0.5, 4.8); ax.set_aspect("equal")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig("fig1.png", dpi=170)

# Fig 2: Q2b contour
g = lambda x, y: (2*x - y) * np.exp(-(x**2 + y**2))
x = np.linspace(-2, 2, 400); X, Y = np.meshgrid(x, x)
fig, ax = plt.subplots(figsize=(5.2, 4.8))
cf = ax.contourf(X, Y, g(X, Y), levels=21, cmap="RdBu_r")
ax.contour(X, Y, g(X, Y), levels=[0], colors="k", linewidths=1)
fig.colorbar(cf, ax=ax, shrink=0.85)
s = 1/np.sqrt(10)
ax.plot(2*s, -s, "^", color="gold", mec="k", ms=10); ax.annotate("max", (2*s, -s), xytext=(8, -12), textcoords="offset points")
ax.plot(-2*s, s, "v", color="cyan", mec="k", ms=10); ax.annotate("min", (-2*s, s), xytext=(8, 6), textcoords="offset points")
t = np.linspace(0, 2*np.pi, 200); ax.plot(np.sqrt(.5)*np.cos(t), np.sqrt(.5)*np.sin(t), "k--", lw=0.8)
ax.set_aspect("equal"); ax.set_xlabel("x"); ax.set_ylabel("y")
fig.tight_layout(); fig.savefig("fig2.png", dpi=170)

# Fig 3: Q4 along the parabola y=x^2 and along x=0
s = np.linspace(-1, 1, 400)
fig, axs = plt.subplots(1, 2, figsize=(8, 3.2))
axs[0].plot(s, s**6, color="#2b6cb0", label="f(x, x²) = x⁶")
axs[0].plot(s, -s**6, color="#c53030", label="g(x, x²) = −x⁶")
axs[0].axhline(0, color="k", lw=0.6); axs[0].legend(fontsize=9); axs[0].set_title("along y = x²"); axs[0].set_xlabel("x")
axs[1].plot(s, s**2, color="#2f855a", label="f(0,y) = g(0,y) = y²")
axs[1].axhline(0, color="k", lw=0.6); axs[1].legend(fontsize=9); axs[1].set_title("along x = 0"); axs[1].set_xlabel("y")
fig.tight_layout(); fig.savefig("fig3.png", dpi=170)
