import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.style.use("dark_background")
BG="#1a1d23"
plt.rcParams.update({"figure.facecolor":BG,"axes.facecolor":BG,"savefig.facecolor":BG,"axes.edgecolor":"#a0aec0","grid.color":"#4a5568"})
FG="#e2e8f0"
from mpl_toolkits.mplot3d import Axes3D  # noqa
out = "/tmp/l18build/"
P = "#c084fc"; B = "#63b3ed"; O = "#f6ad55"

# 1 helix
fig = plt.figure(figsize=(5,4.6)); ax = fig.add_subplot(111, projection="3d"); [a.set_pane_color((0.13,0.15,0.18,1)) for a in (ax.xaxis,ax.yaxis,ax.zaxis)]
t = np.linspace(0, 2*np.pi, 400)
ax.plot(np.cos(t), np.sin(t), t, color=B, lw=2.4)
ax.plot(np.cos(t), np.sin(t), 0*t, color="#718096", lw=1, ls="--")
for tt in [0, np.pi/2, np.pi, 3*np.pi/2]:
    v = np.array([-np.sin(tt), np.cos(tt), 1])*0.8
    ax.quiver(np.cos(tt), np.sin(tt), tt, *v, color=P, lw=2, arrow_length_ratio=0.2)
ax.scatter([1,1],[0,0],[0,2*np.pi], color=O, s=30)
ax.text(1.1,0,0,"γ(0)"); ax.text(1.1,0,2*np.pi,"γ(2π)")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z")
ax.set_title("γ(t)=(cos t, sin t, t),  ‖γ'(t)‖=√2", fontsize=11)
fig.tight_layout(); fig.savefig(out+"fig1.png", dpi=170); plt.close(fig)

# 2 polygon approximation
fig, axs = plt.subplots(1, 2, figsize=(9,3.3))
g = lambda s: (s, np.sin(1.4*s)+0.25*s)
s = np.linspace(0, 4, 400)
for ax, k in zip(axs, [4, 12]):
    ax.plot(*g(s), color=FG, lw=2)
    tk = np.linspace(0, 4, k+1); x, y = g(tk)
    ax.plot(x, y, color=P, lw=1.6, marker="o", ms=4)
    L = np.sum(np.hypot(np.diff(x), np.diff(y)))
    ax.set_title(f"k={k}:  S≈{L:.3f}", fontsize=11); ax.set_aspect("equal"); ax.axis("off")
xs, ys = g(s); fig.suptitle(f"Length = {np.sum(np.hypot(np.diff(xs),np.diff(ys))):.3f}", fontsize=11)
fig.tight_layout(); fig.savefig(out+"fig2.png", dpi=170); plt.close(fig)

# 3 type I as curtain area / wire mass
fig = plt.figure(figsize=(5.4,4.2)); ax = fig.add_subplot(111, projection="3d"); [a.set_pane_color((0.13,0.15,0.18,1)) for a in (ax.xaxis,ax.yaxis,ax.zaxis)]
t = np.linspace(0, np.pi, 200); x, y = 2*np.cos(t), np.sin(t)*1.2+1; f = 1+0.5*x**2*0+0.6*np.sin(2*t)+0.6
for i in range(0, 200, 4):
    ax.plot([x[i],x[i]],[y[i],y[i]],[0,f[i]], color="#2c5282", lw=2)
ax.plot(x, y, 0*t, color=B, lw=2.5); ax.plot(x, y, f, color=O, lw=2)
ax.text(x[100], y[100], -0.3, "C"); ax.text(x[60], y[60], f[60]+0.15, "f(x,y)")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z"); ax.set_zlim(0, 2)
ax.set_title("∫_C f ds = area of the 'curtain' over C", fontsize=11)
fig.tight_layout(); fig.savefig(out+"fig3.png", dpi=170); plt.close(fig)

# 4 type II: F along curve, tangential component
fig, ax = plt.subplots(figsize=(7,3.4))
s = np.linspace(0, 6, 400); cy = lambda s: 0.8*np.sin(s)
ax.plot(s, cy(s), color=FG, lw=2)
F = lambda x, y: np.array([0.6+0.0*x, 0.5*np.cos(x)+0.3])
for x0 in [0.6, 1.9, 3.2, 4.5, 5.6]:
    y0 = cy(x0); Fv = F(x0, y0); T = np.array([1, 0.8*np.cos(x0)]); T /= np.linalg.norm(T)
    ax.quiver(x0, y0, *Fv, angles="xy", scale_units="xy", scale=1, color=FG, width=0.006)
    ax.quiver(x0, y0, *(T*0.55), angles="xy", scale_units="xy", scale=1, color=P, width=0.006)
    comp = Fv@T
    ax.text(x0, y0-0.35, f"F·T={comp:.2f}", fontsize=8, ha="center", color=O)
ax.set_aspect("equal"); ax.axis("off")
ax.set_title("white: F(γ(t))   purple: T(t)   orange: tangential component", fontsize=10)
fig.tight_layout(); fig.savefig(out+"fig4.png", dpi=170); plt.close(fig)

# 5 example page 8
fig, ax = plt.subplots(figsize=(5.4,5))
t = np.linspace(0, 2*np.pi, 400); x, y = t+np.cos(t), t-np.sin(t)
X, Y = np.meshgrid(np.linspace(-1, 8, 13), np.linspace(-2, 8, 13))
ax.quiver(X, Y, -Y, X, color="#718096", alpha=0.8)
ax.plot(x, y, color=B, lw=2.5)
for tt in [0.8, 2.4, 4, 5.5]:
    i = np.argmin(abs(t-tt)); ax.annotate("", (x[i+5], y[i+5]), (x[i], y[i]), arrowprops=dict(color=B, arrowstyle="-|>", lw=2))
ax.plot([x[0]], [y[0]], "o", color=O); ax.text(x[0]+0.2, y[0]-0.5, "γ(0)=(1,0)")
ax.plot([x[-1]], [y[-1]], "o", color=O); ax.text(x[-1]-2.5, y[-1]+0.3, "γ(2π)=(2π+1, 2π)")
ax.set_aspect("equal"); ax.set_xlabel("x"); ax.set_ylabel("y")
ax.set_title("F=(−y,x),  γ(t)=(t+cos t, t−sin t)", fontsize=11)
fig.tight_layout(); fig.savefig(out+"fig5.png", dpi=170); plt.close(fig)

# 6 reparametrization / direction
fig, axs = plt.subplots(1, 2, figsize=(8,3))
t = np.linspace(0, np.pi, 200)
for ax, rev, ttl in [(axs[0], False, "γ: from A to B"), (axs[1], True, "γ∘h, h decreasing: from B to A")]:
    x, y = np.cos(t), np.sin(t)
    if rev: x, y = x[::-1], y[::-1]
    ax.plot(x, y, color=B, lw=2.5)
    for i in [50, 120]:
        ax.annotate("", (x[i+6], y[i+6]), (x[i], y[i]), arrowprops=dict(color=P, arrowstyle="-|>", lw=2))
    ax.text(1.02, -0.12, "A"); ax.text(-1.1, -0.12, "B")
    ax.set_title(ttl, fontsize=10); ax.set_aspect("equal"); ax.axis("off")
fig.tight_layout(); fig.savefig(out+"fig6.png", dpi=170); plt.close(fig)
print("ok")
