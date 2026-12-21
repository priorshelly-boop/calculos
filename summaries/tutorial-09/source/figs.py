import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.style.use("dark_background")
BG = "#1a1d23"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
                     "axes.edgecolor": "#a0aec0", "grid.color": "#4a5568", "font.size": 11})
FG = "#e2e8f0"; P = "#c084fc"; B = "#63b3ed"; O = "#f6ad55"; G = "#68d391"; R = "#fc8181"
out = "/tmp/t9build/"
from mpl_toolkits.mplot3d import Axes3D  # noqa
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def pane(ax):
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.set_pane_color((0.13, 0.15, 0.18, 1))


def axes2d(ax):
    ax.axhline(0, color="#718096", lw=0.8); ax.axvline(0, color="#718096", lw=0.8)
    ax.grid(alpha=0.3)

# ---------- fig1: x-simple vs y-simple ----------
fig, axs = plt.subplots(1, 2, figsize=(9.5, 4))
ax = axs[0]
yy = np.linspace(0.5, 3, 200); a = 0.6 + 0.3 * np.sin(2 * yy); b = 2.4 + 0.5 * np.cos(1.5 * yy)
ax.fill_betweenx(yy, a, b, color=B, alpha=0.25); ax.plot(a, yy, color=O, lw=2); ax.plot(b, yy, color=G, lw=2)
for y0 in np.linspace(0.7, 2.8, 7):
    i = np.argmin(abs(yy - y0)); ax.annotate("", (b[i], y0), (a[i], y0), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
ax.axhline(0.5, color="#a0aec0", ls=":", lw=1); ax.axhline(3, color="#a0aec0", ls=":", lw=1)
ax.text(0.15, 0.45, "c", color=FG, va="top"); ax.text(0.15, 3.05, "d", color=FG)
ax.text(0.2, 1.6, "x=a(y)", color=O); ax.text(2.55, 1.0, "x=b(y)", color=G)
ax.set_title("Simple in x: c≤y≤d,  a(y)≤x≤b(y)\nhorizontal slices, inner integral dx", fontsize=11)
ax.set_xlim(0, 3.6); ax.set_ylim(0, 3.5); axes2d(ax)
ax = axs[1]
xx = np.linspace(0.5, 3, 200); c = 0.5 + 0.3 * np.sin(2 * xx); d = 2.5 + 0.4 * np.cos(1.7 * xx)
ax.fill_between(xx, c, d, color=B, alpha=0.25); ax.plot(xx, c, color=O, lw=2); ax.plot(xx, d, color=G, lw=2)
for x0 in np.linspace(0.7, 2.8, 7):
    i = np.argmin(abs(xx - x0)); ax.annotate("", (x0, d[i]), (x0, c[i]), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
ax.axvline(0.5, color="#a0aec0", ls=":", lw=1); ax.axvline(3, color="#a0aec0", ls=":", lw=1)
ax.text(0.45, 0.05, "a", color=FG, ha="right"); ax.text(3.05, 0.05, "b", color=FG)
ax.text(1.2, 0.1, "y=c(x)", color=O); ax.text(1.2, 3.05, "y=d(x)", color=G)
ax.set_title("Simple in y: a≤x≤b,  c(x)≤y≤d(x)\nvertical slices, inner integral dy", fontsize=11)
ax.set_xlim(0, 3.6); ax.set_ylim(0, 3.5); axes2d(ax)
fig.tight_layout(); fig.savefig(out + "fig1.png", dpi=160); plt.close(fig)

# ---------- fig2: 1a region ----------
fig, ax = plt.subplots(figsize=(6.2, 3.6))
yy = np.linspace(1, 2, 200)
ax.fill_betweenx(yy, yy, yy ** 3, color=B, alpha=0.3)
Y = np.linspace(0.8, 2.2, 200)
ax.plot(Y, Y, color=O, lw=2, label="x = y"); ax.plot(Y ** 3, Y, color=G, lw=2, label="x = y³")
for y0 in [1.15, 1.35, 1.55, 1.75, 1.95]:
    ax.annotate("", (y0 ** 3, y0), (y0, y0), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
ax.axhline(1, color="#a0aec0", ls=":"); ax.axhline(2, color="#a0aec0", ls=":")
ax.set_xlim(0, 9); ax.set_ylim(0.6, 2.4); ax.set_xlabel("x"); ax.set_ylabel("y")
ax.set_title("1(a): D = {1≤y≤2, y≤x≤y³}  (simple in x)", fontsize=11); ax.legend(loc="lower right"); ax.grid(alpha=0.3)
fig.tight_layout(); fig.savefig(out + "fig2.png", dpi=160); plt.close(fig)

# ---------- fig3: 1b region ----------
fig, ax = plt.subplots(figsize=(5, 4.2))
xx = np.linspace(0, 1, 300); X = np.linspace(0, 1.25, 300)
ax.fill_between(xx, xx ** 3, np.sqrt(xx), color=B, alpha=0.3)
ax.plot(X, np.sqrt(X), color=R, lw=2, label="y = √x"); ax.plot(X, X ** 3, color=B, lw=2, label="y = x³")
for x0 in [0.15, 0.3, 0.45, 0.6, 0.75, 0.9]:
    ax.annotate("", (x0, np.sqrt(x0)), (x0, x0 ** 3), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
ax.scatter([0, 1], [0, 1], color=O, zorder=5); ax.text(1.03, 0.93, "(1,1)", color=O)
ax.set_xlim(-0.05, 1.3); ax.set_ylim(-0.05, 1.3); axes2d(ax); ax.legend(loc="upper left")
ax.set_title("1(b): x³ ≤ y ≤ √x,  0≤x≤1", fontsize=11)
fig.tight_layout(); fig.savefig(out + "fig3.png", dpi=160); plt.close(fig)

# ---------- fig4: 1c two orders ----------
fig, axs = plt.subplots(1, 2, figsize=(9.5, 4))
xx = np.linspace(0, 2, 300)
for k, ax in enumerate(axs):
    ax.fill_between(xx, 0, xx ** 2, color=R, alpha=0.25); ax.plot(xx, xx ** 2, color=R, lw=2)
    ax.axvline(2, color=G, lw=2); ax.set_xlim(-0.2, 2.4); ax.set_ylim(-0.3, 4.4); axes2d(ax)
    ax.text(0.6, 2.6, "y = x²  (x = √y)", color=R)
    if k == 0:
        for y0 in [0.5, 1.2, 2, 2.8, 3.6]:
            ax.annotate("", (2, y0), (np.sqrt(y0), y0), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
        ax.set_title("As given: 0≤y≤4,  √y≤x≤2\ninner ∫ dx/(1+x³) — unpleasant", fontsize=11)
    else:
        for x0 in [0.6, 0.95, 1.3, 1.65, 1.9]:
            ax.annotate("", (x0, x0 ** 2), (x0, 0), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
        ax.set_title("Switched: 0≤x≤2,  0≤y≤x²\ninner ∫ dy = x²  — easy", fontsize=11)
fig.tight_layout(); fig.savefig(out + "fig4.png", dpi=160); plt.close(fig)

# ---------- fig5: 1d paraboloid ----------
fig = plt.figure(figsize=(10, 4.3))
ax = fig.add_subplot(121, projection="3d"); pane(ax)
r = np.linspace(0, 2, 30); th = np.linspace(0, 2 * np.pi, 60); Rr, T = np.meshgrid(r, th)
Xs = Rr * np.cos(T); Zs = Rr * np.sin(T); Ys = 2 * Xs ** 2 + 2 * Zs ** 2
ax.plot_surface(Xs, Ys, Zs, color=B, alpha=0.55, edgecolor="none")
ax.plot_surface(Xs, 8 + 0 * Xs, Zs, color=O, alpha=0.45, edgecolor="none")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z"); ax.view_init(18, -60)
ax.set_title("y = 2x²+2z²  up to  y = 8", fontsize=11)
ax2 = fig.add_subplot(122)
t = np.linspace(0, 2 * np.pi, 300)
ax2.fill(2 * np.cos(t), 2 * np.sin(t), color=O, alpha=0.25); ax2.plot(2 * np.cos(t), 2 * np.sin(t), color=O, lw=2)
ax2.fill_between([0, 2], [0, 0], [0, 0])
xx = np.linspace(0, 2, 200)
ax2.fill_between(np.linspace(-2, 0, 200), -np.sqrt(4 - np.linspace(-2, 0, 200) ** 2), np.sqrt(4 - np.linspace(-2, 0, 200) ** 2), color="#718096", alpha=0.25, hatch="//")
ax2.text(-1.6, 0, "half missed\nwhen 0≤x≤2", color="#cbd5e0", fontsize=9)
ax2.text(0.6, 1.0, "z>0: +", color=G); ax2.text(0.6, -1.2, "z<0: −", color=R)
ax2.axhline(0, color="#a0aec0", lw=0.8); ax2.axvline(0, color="#a0aec0", lw=0.8)
ax2.set_aspect("equal"); ax2.set_xlabel("x"); ax2.set_ylabel("z"); ax2.grid(alpha=0.3)
ax2.set_title("Shadow on xz-plane: x²+z² ≤ 4", fontsize=11)
fig.tight_layout(); fig.savefig(out + "fig5.png", dpi=160); plt.close(fig)

# ---------- fig6: 1e volume ----------
fig = plt.figure(figsize=(10, 4.3))
ax = fig.add_subplot(121, projection="3d"); pane(ax)
u = np.linspace(-1, 1, 40); s = np.linspace(0, 1, 20)
U, S = np.meshgrid(u, s)
Zb = U ** 2 - 1; Zt = 1 - U ** 2
Zm = Zb + S * (Zt - Zb)
ax.plot_surface(U, 0 * U, Zm, color=G, alpha=0.35, edgecolor="none")          # y=0 wall
ax.plot_surface(U, 1 - Zm, Zm, color=P, alpha=0.45, edgecolor="none")         # y+z=1
Ys = np.linspace(0, 1, 20)
for Zf, col in [(Zt, B), (Zb, O)]:
    Uu, Yy = np.meshgrid(u, np.linspace(0, 1, 20))
    Zz = np.tile(Zf[0], (20, 1)); Yy = Yy * (1 - Zz)
    ax.plot_surface(Uu, Yy, Zz, color=col, alpha=0.45, edgecolor="none")
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z"); ax.view_init(20, -55)
ax.set_title("walls z=±(1−x²), floor y=0, roof y=1−z", fontsize=10)
ax2 = fig.add_subplot(122)
xx = np.linspace(-1, 1, 300)
ax2.fill_between(xx, xx ** 2 - 1, 1 - xx ** 2, color=B, alpha=0.25)
ax2.plot(xx, 1 - xx ** 2, color=B, lw=2, label="z = 1−x²"); ax2.plot(xx, xx ** 2 - 1, color=O, lw=2, label="z = x²−1")
for x0 in [-0.6, 0, 0.6]:
    ax2.annotate("", (x0, 1 - x0 ** 2), (x0, x0 ** 2 - 1), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
ax2.text(0.05, 0.35, "height in y:\n0 ≤ y ≤ 1−z", color=P, fontsize=9)
ax2.set_aspect("equal"); ax2.grid(alpha=0.3); ax2.legend(loc="lower center", fontsize=9)
ax2.set_xlabel("x"); ax2.set_ylabel("z"); ax2.set_title("Shadow on xz-plane (lens)", fontsize=11)
fig.tight_layout(); fig.savefig(out + "fig6.png", dpi=160); plt.close(fig)

# ---------- fig7: ex2 triangle ----------
fig, axs = plt.subplots(1, 2, figsize=(9, 3.8))
for k, ax in enumerate(axs):
    ax.fill([0, 1, 1], [0, 0, 1], color=B, alpha=0.3); ax.plot([0, 1, 1, 0], [0, 0, 1, 0], color=B, lw=2)
    ax.set_xlim(-0.1, 1.2); ax.set_ylim(-0.1, 1.2); ax.set_aspect("equal"); ax.grid(alpha=0.3)
    ax.set_xticks([0, 1]); ax.set_xticklabels(["0", "x"]); ax.set_yticks([0, 1]); ax.set_yticklabels(["0", "x"])
    ax.set_xlabel("x₁"); ax.set_ylabel("t")
    ax.text(0.55, 0.62, "t = x₁", color=O, rotation=45)
    if k == 0:
        for a0 in [0.2, 0.4, 0.6, 0.8, 0.95]:
            ax.annotate("", (a0, a0), (a0, 0), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
        ax.set_title("Before: x₁∈[0,x], t∈[0,x₁]", fontsize=11)
    else:
        for a0 in [0.1, 0.3, 0.5, 0.7, 0.9]:
            ax.annotate("", (1, a0), (a0, a0), arrowprops=dict(arrowstyle="->", color=P, lw=1.4))
        ax.set_title("After: t∈[0,x], x₁∈[t,x]", fontsize=11)
fig.tight_layout(); fig.savefig(out + "fig7.png", dpi=160); plt.close(fig)

# ---------- fig8: ex3 symmetry ----------
fig, axs = plt.subplots(1, 2, figsize=(9.5, 3.9))
xg, yg = np.meshgrid(np.linspace(-2, 2, 200), np.linspace(-1, 1, 100))
f1 = xg * np.exp(-0.3 * yg ** 2) * (1 + 0.5 * yg)
f2 = xg * yg ** 2 + yg ** 3 + xg ** 3 * 0.2
for ax, F, ttl in [(axs[0], f1, "(a) f(−x₁,x₂) = −f(x₁,x₂)\nantisymmetric across x₁=0"),
                   (axs[1], f2, "(b) f(−x) = −f(x)\nantisymmetric through the origin")]:
    m = np.abs(F).max()
    im = ax.contourf(xg, yg, F, levels=np.linspace(-m, m, 15), cmap="RdBu_r", alpha=0.6)
    ax.axvline(0, color=FG, lw=1); ax.axhline(0, color=FG, lw=0.6, ls=":")
    ax.set_title(ttl, fontsize=10.5); ax.set_xlabel("x₁"); ax.set_ylabel("x₂")
axs[0].text(1, 0.75, "+", fontsize=18, color="#fff"); axs[0].text(-1.1, 0.75, "−", fontsize=18, color="#fff")
axs[1].plot([0], [0], "o", color=O)
fig.tight_layout(); fig.savefig(out + "fig8.png", dpi=160); plt.close(fig)
print("figs ok")
