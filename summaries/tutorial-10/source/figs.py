import os, sys
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
plt.style.use("dark_background")
BG = "#1a1d23"
plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG,
                     "axes.edgecolor": "#a0aec0", "grid.color": "#4a5568", "font.size": 11})
FG = "#e2e8f0"; P = "#c084fc"; B = "#63b3ed"; O = "#f6ad55"; G = "#68d391"; R = "#fc8181"; GR = "#a0aec0"
out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))


def save(fig, n):
    fig.tight_layout(); fig.savefig(os.path.join(out, f"fig{n}.png"), dpi=160); plt.close(fig)


def axes2d(ax, grid=True):
    ax.axhline(0, color="#718096", lw=0.9); ax.axvline(0, color="#718096", lw=0.9)
    if grid: ax.grid(alpha=0.25)


def arrow(ax, a, b, c=P, lw=1.6):
    ax.annotate("", b, a, arrowprops=dict(arrowstyle="->", color=c, lw=lw))


def pane(ax):
    for a in (ax.xaxis, ax.yaxis, ax.zaxis):
        a.set_pane_color((0.13, 0.15, 0.18, 1))


# ---- fig1: polar cell -> why r ----
fig, axs = plt.subplots(1, 2, figsize=(9.5, 4))
ax = axs[0]
for v in np.linspace(0, 1.5, 7): ax.plot([v, v], [0, 3], color="#4a5568", lw=0.8)
for v in np.linspace(0, 3, 7): ax.plot([0, 1.5], [v, v], color="#4a5568", lw=0.8)
ax.fill([0.75, 1, 1, 0.75], [2, 2, 2.5, 2.5], color=O, alpha=0.8)
ax.fill([0.75, 1, 1, 0.75], [0.5, 0.5, 1, 1], color=G, alpha=0.8)
ax.set_xlabel("φ"); ax.set_ylabel("r"); ax.set_title("New variables (φ, r): equal cells\narea = Δr·Δφ", fontsize=11)
ax = axs[1]
th = np.linspace(0, 1.5, 100)
for v in np.linspace(0.5, 3, 6): ax.plot(v*np.cos(th), v*np.sin(th), color="#4a5568", lw=0.8)
for v in np.linspace(0, 1.5, 7): ax.plot([0, 3*np.cos(v)], [0, 3*np.sin(v)], color="#4a5568", lw=0.8)
s = np.linspace(0.75, 1, 30)
for a, b, c in [(2, 2.5, O), (0.5, 1, G)]:
    ax.fill(np.r_[a*np.cos(s), b*np.cos(s[::-1])], np.r_[a*np.sin(s), b*np.sin(s[::-1])], color=c, alpha=0.8)
ax.set_aspect("equal"); ax.set_xlabel("x"); ax.set_ylabel("y")
ax.set_title("Same cells in (x, y): far cell is bigger\narea ≈ r·Δr·Δφ", fontsize=11)
save(fig, 1)

# ---- fig2: square halves / cube pyramid ----
fig = plt.figure(figsize=(10, 4.4))
ax = fig.add_subplot(121)
ax.fill([0, 0, 1], [0, 1, 1], color=B, alpha=0.45); ax.fill([0, 1, 1], [0, 0, 1], color=O, alpha=0.35)
ax.plot([0, 1], [0, 1], color=FG, lw=2)
ax.text(0.2, 0.72, "a ≤ x ≤ y ≤ b", color=FG); ax.text(0.48, 0.2, "a ≤ y ≤ x ≤ b", color=FG)
ax.text(0.5, 0.42, "x = y", color=FG, rotation=45)
ax.set_xticks([0, 1]); ax.set_xticklabels(["a", "b"]); ax.set_yticks([0, 1]); ax.set_yticklabels(["a", "b"])
ax.set_aspect("equal"); ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_title("2D: 2! = 2 orders → 2 equal triangles", fontsize=11)
ax = fig.add_subplot(122, projection="3d"); pane(ax)
V = np.array([[0, 0, 0], [0, 0, 1], [0, 1, 1], [1, 1, 1]], float)
for f in [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]:
    ax.add_collection3d(Poly3DCollection([V[list(f)]], facecolor=B, alpha=0.38, edgecolor="#bee3f8", lw=1.5))
for a in (0, 1):
    for b in (0, 1):
        ax.plot([0, 1], [a, a], [b, b], color="#718096", lw=0.8); ax.plot([a, a], [0, 1], [b, b], color="#718096", lw=0.8); ax.plot([a, a], [b, b], [0, 1], color="#718096", lw=0.8)
for v, t in zip(V, ["(a,a,a)", "(a,a,b)", "(a,b,b)", "(b,b,b)"]):
    ax.scatter(*v, color=O, s=22); ax.text(v[0], v[1], v[2]+0.05, t, color=O, fontsize=9)
ax.set_xticks([0, 1]); ax.set_yticks([0, 1]); ax.set_zticks([0, 1])
for q in "xyz": getattr(ax, f"set_{q}ticklabels")(["a", "b"]); getattr(ax, f"set_{q}label")(q)
ax.view_init(18, -58); ax.set_title("3D: 3! = 6 orders\nU = {a ≤ x ≤ y ≤ z ≤ b} is one of 6 pyramids", fontsize=11)
save(fig, 2)

# ---- fig3: ex2 ----
fig, axs = plt.subplots(1, 2, figsize=(10, 4.3))
ax = axs[0]; t = np.linspace(0, 2*np.pi, 300)
ax.plot(np.cos(t), 1+np.sin(t), color=G, lw=2)
s = np.linspace(np.pi/2, np.pi, 100)
ax.fill(np.r_[np.cos(s), 0], np.r_[1+np.sin(s), 1], color=B, alpha=0.35)
ax.plot([-1.5, 1.5], [1, 1], color=O, lw=1.6)
for ph in [1.75, 1.95, 2.15]:
    a, b = 1/np.sin(ph), 2*np.sin(ph); c = np.array([np.cos(ph), np.sin(ph)])
    ax.plot([0, a*c[0]], [0, a*c[1]], color=GR, ls=":", lw=1.2); arrow(ax, a*c, b*c)
    ax.scatter(*(a*c), color=O, s=20, zorder=5); ax.scatter(*(b*c), color=G, s=20, zorder=5)
ax.plot([0, -1], [0, 1], color=R, ls="--", lw=1.3)
ax.text(-1.45, 0.52, "φ = 3π/4", color=R); ax.text(0.06, 1.55, "φ = π/2", color=R)
ax.text(1.08, 1.06, "in: y = 1\nr = 1/sin φ", color=O, fontsize=9); ax.text(0.78, 1.85, "out: r = 2 sin φ", color=G, fontsize=9)
axes2d(ax); ax.set_aspect("equal"); ax.set_xlim(-1.6, 2.1); ax.set_ylim(-0.2, 2.25); ax.set_xlabel("x"); ax.set_ylabel("y")
ax.set_title("Rays from the origin enter at the line,\nexit at the circle", fontsize=11)
ax = axs[1]; ph = np.linspace(np.pi/2, 3*np.pi/4, 200)
ax.fill_between(ph, 1/np.sin(ph), 2*np.sin(ph), color=B, alpha=0.35)
ax.plot(ph, 1/np.sin(ph), color=O, lw=2, label="r = 1/sin φ (floor)"); ax.plot(ph, 2*np.sin(ph), color=G, lw=2, label="r = 2 sin φ (ceiling)")
for q in [1.75, 1.95, 2.15]: arrow(ax, (q, 1/np.sin(q)), (q, 2*np.sin(q)))
ax.scatter([3*np.pi/4], [np.sqrt(2)], color=R, zorder=5); ax.text(2.17, 1.0, "meet: r = √2", color=R)
ax.set_xticks([np.pi/2, 3*np.pi/4]); ax.set_xticklabels(["π/2", "3π/4"]); ax.set_ylim(0.8, 2.4); ax.grid(alpha=0.25)
ax.set_xlabel("φ"); ax.set_ylabel("r"); ax.legend(loc="upper right", fontsize=9)
ax.set_title("Same D in the (φ, r) plane:\na simple region, as in tutorial 9", fontsize=11)
save(fig, 3)

# ---- fig4: ex3 ----
fig, axs = plt.subplots(1, 2, figsize=(10, 4.4), gridspec_kw={"width_ratios": [1.25, 1]})
ax = axs[0]; ax.plot(3+5*np.cos(t), 2+5*np.sin(t), color=G, lw=2)
s = np.linspace(np.pi/4, np.pi, 100); ax.fill(np.r_[3+5*np.cos(s), 3], np.r_[2+5*np.sin(s), 2], color=B, alpha=0.35)
ax.plot([-3, 9], [2, 2], color=O, ls="--"); ax.plot([-2, 8.5], [-3, 7.5], color=P, ls="--")
for q in [1.15, 1.7, 2.25, 2.8]: arrow(ax, (3, 2), (3+5*np.cos(q), 2+5*np.sin(q)), GR, 1.2)
ax.scatter([3], [2], color=R, zorder=6); ax.text(3.1, 1.2, "(3, 2)", color=R)
q = np.linspace(0, np.pi/4, 30); ax.plot(3+1.3*np.cos(q), 2+1.3*np.sin(q), color=FG); ax.text(4.45, 2.4, "π/4", color=FG)
ax.text(7.9, 5.9, "y = x − 1", color=P); ax.text(9.1, 1.8, "y = 2", color=O); ax.text(0.4, 4.2, "D", color=FG, fontsize=15)
axes2d(ax); ax.set_xlim(-3.3, 11.2); ax.set_aspect("equal"); ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_title("Center moved to (3, 2): all rays start at the center", fontsize=11)
ax = axs[1]; ax.fill([np.pi/4, np.pi, np.pi, np.pi/4], [0, 0, 5, 5], color=B, alpha=0.35); ax.plot([np.pi/4, np.pi, np.pi, np.pi/4, np.pi/4], [0, 0, 5, 5, 0], color=B, lw=2)
ax.set_xticks([0, np.pi/4, np.pi]); ax.set_xticklabels(["0", "π/4", "π"]); ax.set_yticks([0, 5]); ax.set_xlim(0, 3.5); ax.set_ylim(-0.3, 6)
ax.set_xlabel("φ"); ax.set_ylabel("r"); ax.set_title("In (φ, r): a rectangle,\nall bounds are numbers", fontsize=11)
save(fig, 4)

# ---- fig5: ex4 body (vertical axis = y) ----
fig = plt.figure(figsize=(10, 4.6))
ax = fig.add_subplot(121)
ax.fill([0, 1, -1], [0, 1, 1], color=B, alpha=0.3); ax.plot([0, 1, -1, 0], [0, 1, 1, 0], color=B, lw=2)
for z0 in [0.3, 0.55, 0.8]: arrow(ax, (-z0, z0), (z0, z0))
ax.text(0.62, 0.45, "x = z", color=G); ax.text(-0.98, 0.45, "x = −z", color=O); ax.text(-0.1, 1.04, "z = 1", color=FG)
axes2d(ax); ax.set_aspect("equal"); ax.set_xlim(-1.25, 1.25); ax.set_ylim(-0.15, 1.25); ax.set_xlabel("x"); ax.set_ylabel("z")
ax.set_title("Shadow D on the xz-plane:\n0 ≤ z ≤ 1,  −z ≤ x ≤ z", fontsize=11)
ax = fig.add_subplot(122, projection="3d"); pane(ax)
z = np.linspace(0, 1, 25); k = np.linspace(-1, 1, 25); Z, K = np.meshgrid(z, k); X = K*Z
top = np.sqrt(4-X**2-Z**2)
ax.plot_surface(X, Z, 0*X, color="#a0aec0", alpha=0.35, edgecolor="none")
ax.plot_surface(X, Z, Z, color=O, alpha=0.65, edgecolor="none")
ax.plot_surface(X, Z, top, color="#38b2ac", alpha=0.65, edgecolor="none")
for x0, z0 in [(0.4, 0.8), (-0.4, 0.8), (0, 0.4)]:
    ax.plot([x0, x0], [z0, z0], [z0, np.sqrt(4-x0**2-z0**2)], color=P, lw=2.4)
for x0, z0 in [(1, 1), (-1, 1)]: ax.plot([x0, x0], [z0, z0], [0, np.sqrt(2)], color=FG, lw=0.9, ls=":")
ax.text(-0.9, 0.0, 2.15, "ceiling: sphere", color="#81e6d9", fontsize=9); ax.text(-1.0, 0.0, 0.75, "floor: y = z", color=O, fontsize=9); ax.text(0.7, 0.3, 0.0, "D", color=FG)
ax.set_xlabel("x"); ax.set_ylabel("z"); ax.set_zlabel("y"); ax.view_init(20, -60); ax.set_title("G: y runs from the plane to the sphere\n(here y points up)", fontsize=11)
save(fig, 5)

# ---- fig6: ex5 ----
def Gm(u, v, w): return np.array([v+u*(v+w), w-u*(v+w), u*(v+w)])
def faces(ax, f, lo, hi, n=12):
    cols = [O, G, P]
    for i in range(3):
        j, l = [q for q in range(3) if q != i]
        a, b = np.meshgrid(np.linspace(lo[j], hi[j], n), np.linspace(lo[l], hi[l], n))
        for val in (lo[i], hi[i]):
            c = [None]*3; c[i] = np.full_like(a, val); c[j] = a; c[l] = b
            S = f(*c); ax.plot_surface(S[0], S[1], S[2], color=cols[i], alpha=0.42, edgecolor="none")
    for i in range(3):
        j, l = [q for q in range(3) if q != i]
        for a in (lo[j], hi[j]):
            for b in (lo[l], hi[l]):
                c = [None]*3; c[i] = np.linspace(lo[i], hi[i], 20); c[j] = np.full(20, a); c[l] = np.full(20, b)
                S = f(*c); ax.plot(S[0], S[1], S[2], color=FG, lw=1.2)
fig = plt.figure(figsize=(10, 4.6)); lo, hi = [1, 0, 1], [2, 1, 2]
ax = fig.add_subplot(121, projection="3d"); pane(ax); faces(ax, lambda u, v, w: np.array([u, v, w]), lo, hi)
ax.set_xlabel("u"); ax.set_ylabel("v"); ax.set_zlabel("w"); ax.set_xticks([1, 1.5, 2]); ax.set_yticks([0, .5, 1]); ax.set_zticks([1, 1.5, 2]); ax.view_init(20, -55)
ax.set_title("B: a box, bounds are numbers", fontsize=11)
ax = fig.add_subplot(122, projection="3d"); pane(ax); faces(ax, Gm, lo, hi)
ax.set_xlabel("x"); ax.set_ylabel("y"); ax.set_zlabel("z"); ax.view_init(14, -78); ax.set_box_aspect((1.6, 1, 1.25), zoom=1.1); ax.set_title("D = G(B): six slanted planes\n(orange: u, green: v, purple: w constant)", fontsize=11)
save(fig, 6)

# ---- fig7: ex6 chain ----
fig, axs = plt.subplots(1, 4, figsize=(12, 3.5))
c, s_ = np.cos(t), np.sin(t); U = np.sqrt(2)*c; Vv = np.sqrt(2/3)*s_
ax = axs[0]; ax.fill((U-Vv)/np.sqrt(2), (U+Vv)/np.sqrt(2), color=B, alpha=0.35); ax.plot((U-Vv)/np.sqrt(2), (U+Vv)/np.sqrt(2), color=B, lw=2)
arrow(ax, (-1.3, -1.3), (1.4, 1.4), O); arrow(ax, (1.1, -1.1), (-1.2, 1.2), G); ax.text(1.2, 1.0, "u", color=O); ax.text(-1.35, 0.85, "v", color=G)
ax.set_title("S₁: x²+y²−xy ≤ 1", fontsize=10); ax.set_xlabel("x")
ax = axs[1]; ax.fill(U, Vv, color=B, alpha=0.35); ax.plot(U, Vv, color=B, lw=2); ax.plot([0, np.sqrt(2)], [0, 0], color=O, lw=3); ax.plot([0, 0], [0, np.sqrt(2/3)], color=G, lw=3)
ax.text(0.45, -0.32, "√2", color=O); ax.text(0.1, 0.35, "√(2/3)", color=G); ax.set_title("S₂: rotated by 45°\narea factor 1", fontsize=10); ax.set_xlabel("u")
ax = axs[2]; ax.fill(c, s_, color=B, alpha=0.35); ax.plot(c, s_, color=B, lw=2); ax.set_title("unit disc: axes rescaled\narea factor √2·√(2/3) = 2/√3", fontsize=10); ax.set_xlabel("u/√2")
for ax in axs[:3]: axes2d(ax); ax.set_aspect("equal"); ax.set_xlim(-1.6, 1.6); ax.set_ylim(-1.6, 1.6)
ax = axs[3]; ax.fill([0, 2*np.pi, 2*np.pi, 0], [0, 0, 1, 1], color=B, alpha=0.35); ax.set_xlim(-0.4, 7); ax.set_ylim(-0.15, 1.5)
ax.set_xticks([0, 2*np.pi]); ax.set_xticklabels(["0", "2π"]); ax.set_yticks([0, 1]); ax.set_xlabel("φ"); ax.set_ylabel("r"); ax.set_title("rectangle in (φ, r)\nfactor r", fontsize=10)
save(fig, 7)
