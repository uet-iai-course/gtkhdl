"""Sinh các hình minh họa cho phần 3 (chủ đề thảo luận) của bài 5 -> img/bai05/topics/*.png"""
import heapq
import random
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from matplotlib.patches import Ellipse, FancyArrowPatch
from scipy.stats import chi2, gaussian_kde
from sklearn.cluster import KMeans

OUT = Path(__file__).resolve().parent.parent / "img" / "bai05" / "topics"
OUT.mkdir(parents=True, exist_ok=True)

TEAL, ORANGE, PURPLE, GREEN, RED, GRAY = "#2A7291", "#D9822B", "#6D4AA8", "#3E8E5A", "#C0392B", "#8A8F98"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
    "axes.titlesize": 11, "axes.titleweight": "bold", "figure.dpi": 140, "savefig.dpi": 140,
})


def save(fig, name):
    fig.tight_layout()
    fig.savefig(OUT / f"{name}.png", facecolor="white")
    plt.close(fig)
    print("ok", name)


# 1. Giao thông: mô hình Nagel-Schreckenberg ---------------------------------
def traffic():
    rng = np.random.default_rng(4)
    L, vmax, p, T = 220, 5, 0.3, 130
    n = int(0.3 * L)
    road = -np.ones(L, int)
    for x in rng.choice(L, n, replace=False):
        road[x] = 0
    hist = np.full((T, L), -1)
    for t in range(T):
        hist[t] = road
        new = -np.ones(L, int)
        pos = np.where(road >= 0)[0]
        for i, x in enumerate(pos):
            v = min(road[x] + 1, vmax)
            gap = (pos[(i + 1) % len(pos)] - x - 1) % L
            v = min(v, gap)
            if v > 0 and rng.random() < p:
                v -= 1
            new[(x + v) % L] = v
        road = new
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    cmap = plt.get_cmap("RdYlGn").copy()
    cmap.set_bad("white")
    ax.imshow(np.ma.masked_equal(hist, -1), cmap=cmap, vmin=0, vmax=vmax, aspect="auto", interpolation="nearest")
    ax.set_xlabel("Vị trí trên đường vòng")
    ax.set_ylabel("Thời gian (từ trên xuống)")
    ax.set_title("Sóng ùn tắc tự xuất hiện")
    sm = plt.cm.ScalarMappable(cmap=cmap, norm=plt.Normalize(0, vmax))
    cb = fig.colorbar(sm, ax=ax, pad=0.02)
    cb.set_label("Vận tốc xe (đỏ = dừng)")
    save(fig, "traffic")


# 2. Lan truyền thông tin: Independent Cascade --------------------------------
def cascade():
    rng = random.Random(5)
    G = nx.barabasi_albert_graph(70, 2, seed=3)
    seed = max(G.degree, key=lambda x: x[1])[0]
    step = {seed: 0}
    frontier = [seed]
    t = 0
    while frontier:
        t += 1
        nxt = []
        for u in frontier:
            for v in G[u]:
                if v not in step and rng.random() < 0.3:
                    step[v] = t
                    nxt.append(v)
        frontier = nxt
    pos = nx.spring_layout(G, seed=8)
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#C9CED6", width=0.7)
    cols = [step.get(v, -1) for v in G]
    sizes = [30 + 18 * G.degree[v] for v in G]
    sc = nx.draw_networkx_nodes(G, pos, ax=ax, node_color=cols, node_size=sizes, cmap="plasma_r",
                                vmin=-1, vmax=max(step.values()), edgecolors="white", linewidths=0.6)
    cb = fig.colorbar(sc, ax=ax, pad=0.02)
    cb.set_label("Bước nhận bài viết (-1 = chưa thấy)")
    ax.set_title(f"Lan truyền ({len(step)}/{len(G)} người nhận được)")
    ax.axis("off")
    save(fig, "cascade")


# 3. Phát hiện bất thường ------------------------------------------------------
def fraud():
    rng = np.random.default_rng(2)
    cov = [[1.0, 0.6], [0.6, 1.3]]
    X = rng.multivariate_normal([3.0, 2.0], cov, 400)
    out = np.array([[6.6, 0.0], [0.2, 5.2], [6.5, 5.6], [-0.6, -1.4], [5.9, -1.2], [1.0, 6.2]])
    D = np.vstack([X, out])
    mu, S = X.mean(0), np.cov(X.T)
    Si = np.linalg.inv(S)
    d = np.sqrt(np.einsum("ij,jk,ik->i", D - mu, Si, D - mu))
    thr = np.sqrt(chi2.ppf(0.997, 2))
    flag = d > thr
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    ax.scatter(*D[~flag].T, s=12, color=TEAL, alpha=0.6, label="bình thường")
    ax.scatter(*D[flag].T, s=45, color=RED, marker="x", label="bất thường")
    w, v = np.linalg.eigh(S)
    ang = np.degrees(np.arctan2(v[1, 1], v[0, 1]))
    ax.add_patch(Ellipse(mu, 2 * thr * np.sqrt(w[1]), 2 * thr * np.sqrt(w[0]), angle=ang, fill=False,
                         color=ORANGE, lw=1.8, ls="--"))
    ax.set_xlabel("Số tiền giao dịch (thang log)")
    ax.set_ylabel("Khoảng cách tới giao dịch trước (log)")
    ax.set_title("Khoảng cách Mahalanobis > 3 là đáng ngờ")
    ax.legend(frameon=False, loc="lower left")
    save(fig, "fraud")


# 4. Mê cung: Randomized DFS + BFS --------------------------------------------
def maze():
    n = 16
    rng = random.Random(11)
    walls = {(x, y): {"N", "S", "E", "W"} for x in range(n) for y in range(n)}
    dxy = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}
    opp = {"N": "S", "S": "N", "E": "W", "W": "E"}
    seen = {(0, 0)}
    stack = [(0, 0)]
    while stack:
        c = stack[-1]
        opts = [(d, (c[0] + dx, c[1] + dy)) for d, (dx, dy) in dxy.items()
                if 0 <= c[0] + dx < n and 0 <= c[1] + dy < n and (c[0] + dx, c[1] + dy) not in seen]
        if not opts:
            stack.pop()
            continue
        d, nb = rng.choice(opts)
        walls[c].discard(d)
        walls[nb].discard(opp[d])
        seen.add(nb)
        stack.append(nb)
    prev = {(0, 0): None}
    q = [(0, 0)]
    for c in q:
        for d, (dx, dy) in dxy.items():
            nb = (c[0] + dx, c[1] + dy)
            if d not in walls[c] and nb not in prev:
                prev[nb] = c
                q.append(nb)
    path, c = [], (n - 1, n - 1)
    while c:
        path.append(c)
        c = prev[c]
    fig, ax = plt.subplots(figsize=(4.6, 4.6))
    for (x, y), w in walls.items():
        if "N" in w: ax.plot([x, x + 1], [y + 1, y + 1], color="#222", lw=1.6)
        if "S" in w: ax.plot([x, x + 1], [y, y], color="#222", lw=1.6)
        if "E" in w: ax.plot([x + 1, x + 1], [y, y + 1], color="#222", lw=1.6)
        if "W" in w: ax.plot([x, x], [y, y + 1], color="#222", lw=1.6)
    px, py = zip(*[(x + 0.5, y + 0.5) for x, y in path])
    ax.plot(px, py, color=RED, lw=2.4)
    ax.set_title(f"Mê cung DFS ngẫu nhiên và đường ngắn nhất ({len(path)} ô)")
    ax.set_aspect("equal")
    ax.axis("off")
    save(fig, "maze")


# 5. Multi-Armed Bandit ----------------------------------------------------------
def bandit():
    p = np.array([0.10, 0.12, 0.15, 0.08, 0.20])
    T, R = 2500, 30
    best = p.max()

    def run(alg, rng):
        n = np.zeros(5); s = np.zeros(5); reg = np.zeros(T)
        a_ = np.ones(5); b_ = np.ones(5)
        for t in range(T):
            if alg == "eps":
                k = rng.integers(5) if (rng.random() < 0.1 or t < 5) else int(np.argmax(s / np.maximum(n, 1)))
            elif alg == "ucb":
                k = t if t < 5 else int(np.argmax(s / n + np.sqrt(2 * np.log(t + 1) / n)))
            elif alg == "ts":
                k = int(np.argmax(rng.beta(a_, b_)))
            else:
                k = rng.integers(5)
            r = rng.random() < p[k]
            n[k] += 1; s[k] += r; a_[k] += r; b_[k] += 1 - r
            reg[t] = best - p[k]
        return np.cumsum(reg)

    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    for alg, lab, col in [("rand", "Chọn ngẫu nhiên", GRAY), ("eps", "Epsilon-Greedy", ORANGE),
                          ("ucb", "UCB", PURPLE), ("ts", "Thompson Sampling", GREEN)]:
        reg = np.mean([run(alg, np.random.default_rng(100 + i)) for i in range(R)], axis=0)
        ax.plot(reg, label=lab, color=col, lw=2)
    ax.set_xlabel("Số lần hiển thị quảng cáo")
    ax.set_ylabel("Tiếc nuối tích lũy (regret)")
    ax.set_title("5 quảng cáo: thuật toán nào học nhanh hơn?")
    ax.legend(frameon=False)
    save(fig, "bandit")


# 6. Ước lượng pi ------------------------------------------------------------------
def pi_mc():
    rng = np.random.default_rng(1)
    N = 3000
    P = rng.random((N, 2))
    inside = (P ** 2).sum(1) <= 1
    est = 4 * inside.mean()
    fig, ax = plt.subplots(figsize=(4.6, 4.6))
    ax.scatter(*P[inside].T, s=5, color=TEAL)
    ax.scatter(*P[~inside].T, s=5, color=ORANGE)
    t = np.linspace(0, np.pi / 2, 200)
    ax.plot(np.cos(t), np.sin(t), color="#222", lw=1.5)
    ax.set_aspect("equal")
    ax.set_title(f"N = {N} điểm  →  π ≈ {est:.3f}")
    ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    save(fig, "pi")


# 7. Hàng đợi ----------------------------------------------------------------------
def queue():
    from math import factorial
    c = 3
    rho = np.linspace(0.1, 0.95, 120)
    sep = rho / (1 - rho)
    shared = []
    for r in rho:
        a = c * r
        top = a ** c / factorial(c) / (1 - r)
        C = top / (sum(a ** k / factorial(k) for k in range(c)) + top)
        shared.append(C / (c - a))
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    ax.plot(rho, sep, color=ORANGE, lw=2.2, label="3 hàng riêng (3 × M/M/1)")
    ax.plot(rho, shared, color=TEAL, lw=2.2, label="1 hàng chung (M/M/3)")
    ax.set_ylim(0, 15)
    ax.set_xlabel("Mức bận của quầy ρ")
    ax.set_ylabel("Thời gian chờ trung bình\n(đơn vị: thời gian phục vụ)")
    ax.set_title("Một hàng chung luôn chờ ít hơn")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "queue")


# 8. Mật khẩu -----------------------------------------------------------------------
def password():
    items = [("8 ký tự, chỉ chữ thường", 8 * np.log2(26)),
             ("8 ký tự, chữ + số + ký hiệu", 8 * np.log2(94)),
             ("4 từ chọn ngẫu nhiên", 4 * np.log2(7776)),
             ("12 ký tự, chỉ chữ thường", 12 * np.log2(26))]
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    y = np.arange(len(items))[::-1]
    ax.barh(y, [v for _, v in items], color=[ORANGE, TEAL, PURPLE, GREEN], height=0.6)
    for yi, (_, v) in zip(y, items):
        ax.text(v + 0.8, yi, f"{v:.1f} bit", va="center")
    ax.set_yticks(y)
    ax.set_yticklabels([n for n, _ in items])
    ax.set_xlim(0, 72)
    ax.set_xlabel("Entropy  H = L · log₂(kích thước bảng ký tự)")
    ax.set_title("Cùng độ dài, độ an toàn khác nhau")
    save(fig, "password")


# 9. Bản đồ nhiệt / KDE -----------------------------------------------------------------
def heatmap():
    rng = np.random.default_rng(7)
    pts = np.vstack([rng.normal([2, 3], [0.5, 0.4], (500, 2)), rng.normal([6, 6], [0.9, 0.7], (700, 2)),
                     rng.normal([7, 2], [0.5, 0.9], (400, 2)), rng.uniform(0, 9, (200, 2))])
    kde = gaussian_kde(pts.T, bw_method=0.18)
    gx, gy = np.mgrid[0:9:150j, 0:9:150j]
    z = kde(np.vstack([gx.ravel(), gy.ravel()])).reshape(gx.shape)
    fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.2))
    axs[0].scatter(*pts.T, s=3, alpha=0.4, color=TEAL)
    axs[0].set_title("Các điểm check-in")
    axs[1].imshow(z.T, origin="lower", extent=[0, 9, 0, 9], cmap="magma")
    axs[1].set_title("Mật độ (KDE)")
    for a in axs:
        a.set_xticks([]); a.set_yticks([]); a.set_aspect("equal")
    save(fig, "heatmap")


# 10. PageRank ----------------------------------------------------------------------------
def pagerank():
    edges = [("A", "B"), ("A", "C"), ("B", "C"), ("C", "A"), ("D", "C"), ("E", "C"), ("E", "D"), ("F", "C"),
             ("F", "E"), ("G", "C"), ("G", "H"), ("H", "G"), ("H", "C"), ("I", "C"), ("I", "J"), ("J", "I"), ("C", "B")]
    G = nx.DiGraph(edges)
    nodes = sorted(G)
    N, d = len(nodes), 0.85
    idx = {n: i for i, n in enumerate(nodes)}
    P = np.zeros((N, N))
    for u, v in G.edges:
        P[idx[u], idx[v]] = 1
    P = P / P.sum(1, keepdims=True)
    r = np.ones(N) / N
    for _ in range(100):
        r = d * P.T @ r + (1 - d) / N
    pos = nx.spring_layout(G, seed=5, k=1.2)
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    nx.draw_networkx_edges(G, pos, ax=ax, arrows=True, arrowsize=11, edge_color="#9AA1AB", width=1,
                           connectionstyle="arc3,rad=0.12", node_size=900)
    nx.draw_networkx_nodes(G, pos, ax=ax, node_size=[4000 * r[idx[n]] + 150 for n in nodes], node_color=r,
                           cmap="YlOrRd", edgecolors="#555")
    nx.draw_networkx_labels(G, pos, ax=ax, labels={n: f"{n}\n{r[idx[n]]:.0%}" for n in nodes}, font_size=7)
    ax.set_title("PageRank: trang C nhận nhiều liên kết nhất")
    ax.axis("off")
    save(fig, "pagerank")


# 11. Tìm ảnh tương tự -------------------------------------------------------------------
def imgsim():
    rng = np.random.default_rng(3)
    centers = [(0, 0), (4, 1), (1.5, 4), (5, 4.5)]
    X = np.vstack([rng.normal(c, 0.7, (40, 2)) for c in centers])
    q = np.array([3.6, 1.8])
    dist = np.linalg.norm(X - q, axis=1)
    top = np.argsort(dist)[:6]
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    ax.scatter(*X.T, s=18, color="#B8C2CC")
    for i in top:
        ax.plot([q[0], X[i, 0]], [q[1], X[i, 1]], color=ORANGE, lw=1)
    ax.scatter(*X[top].T, s=45, color=ORANGE, label="Top-6 gần nhất")
    ax.scatter(*q, s=190, marker="*", color=RED, label="Ảnh truy vấn", zorder=5)
    ax.set_xlabel("Chiều đặc trưng 1 (sau PCA)")
    ax.set_ylabel("Chiều đặc trưng 2")
    ax.set_title("Mỗi ảnh là một vectơ; tìm các vectơ gần nhất")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "imgsim")


# 12. Matrix Factorization ---------------------------------------------------------------
def matfac():
    rng = np.random.default_rng(6)
    m, n, k = 12, 10, 2
    U0, V0 = rng.random((m, k)), rng.random((n, k))
    R = 1 + 4 * (U0 @ V0.T) / (U0 @ V0.T).max()
    mask = rng.random((m, n)) < 0.4
    U, V = 0.1 * rng.standard_normal((m, k)), 0.1 * rng.standard_normal((n, k))
    for _ in range(4000):
        E = mask * (U @ V.T - R)
        U, V = U - 0.02 * (E @ V + 0.05 * U), V - 0.02 * (E.T @ U + 0.05 * V)
    Rh = np.clip(U @ V.T, 1, 5)
    fig, axs = plt.subplots(1, 2, figsize=(6.2, 3.3))
    show = np.where(mask, R, np.nan)
    cm = plt.get_cmap("YlGnBu").copy(); cm.set_bad("#EEEEEE")
    axs[0].imshow(show, cmap=cm, vmin=1, vmax=5)
    axs[0].set_title("R: ô xám = chưa đánh giá")
    axs[1].imshow(Rh, cmap=cm, vmin=1, vmax=5)
    axs[1].set_title("R ≈ UVᵀ: đã dự đoán đủ")
    for a in axs:
        a.set_xlabel("Sản phẩm"); a.set_ylabel("Người dùng"); a.set_xticks([]); a.set_yticks([])
    miss = ~mask
    rmse = np.sqrt(np.mean((Rh[miss] - R[miss]) ** 2))
    fig.text(0.5, 0.01, f"Sai số RMSE trên các ô bị giấu: {rmse:.2f} (thang 1-5)", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(OUT / "matfac.png", facecolor="white"); plt.close(fig); print("ok matfac")


# 13. Phát hiện cộng đồng bằng vectơ riêng ----------------------------------------------
def spectral():
    sizes = [18, 18, 18]
    pm = [[0.45, 0.03, 0.02], [0.03, 0.45, 0.03], [0.02, 0.03, 0.45]]
    G = nx.stochastic_block_model(sizes, pm, seed=12)
    A = nx.to_numpy_array(G)
    L = np.diag(A.sum(1)) - A
    w, v = np.linalg.eigh(L)
    emb = v[:, 1:3]
    lab = KMeans(3, n_init=10, random_state=0).fit_predict(emb)
    pos = nx.spring_layout(G, seed=2, k=0.5)
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 3.2))
    nx.draw_networkx_edges(G, pos, ax=axs[0], edge_color="#C9CED6", width=0.6)
    nx.draw_networkx_nodes(G, pos, ax=axs[0], node_color=[[TEAL, ORANGE, PURPLE][i] for i in lab], node_size=45)
    axs[0].set_title("Ba cộng đồng tìm được"); axs[0].axis("off")
    axs[1].scatter(*emb.T, c=[[TEAL, ORANGE, PURPLE][i] for i in lab], s=30)
    axs[1].set_xlabel("vectơ riêng thứ 2 của L"); axs[1].set_ylabel("vectơ riêng thứ 3 của L")
    axs[1].set_title("Mỗi node trong không gian riêng")
    save(fig, "spectral")


# 14. Boids ------------------------------------------------------------------------------
def boids():
    rng = np.random.default_rng(9)
    N = 140
    pos = rng.random((N, 2)) * 60 + 20
    vel = rng.normal(0, 1, (N, 2))
    hist = []
    for t in range(220):
        hist.append(pos.copy())
        D = np.linalg.norm(pos[:, None] - pos[None], axis=2)
        acc = np.zeros((N, 2))
        for i in range(N):
            nb = (D[i] < 14) & (D[i] > 0)
            if nb.any():
                acc[i] += 0.01 * (pos[nb].mean(0) - pos[i])           # cohesion
                acc[i] += 0.05 * (vel[nb].mean(0) - vel[i])            # alignment
            close = (D[i] < 3.5) & (D[i] > 0)
            if close.any():
                acc[i] += 0.08 * (pos[i] - pos[close]).sum(0)          # separation
        vel += acc + rng.normal(0, 0.05, (N, 2))
        sp = np.linalg.norm(vel, axis=1, keepdims=True)
        vel = np.where(sp > 1.6, vel / sp * 1.6, vel)
        pos += vel
        for ax_ in range(2):
            hit = (pos[:, ax_] < 0) | (pos[:, ax_] > 100)
            vel[hit, ax_] *= -1
            pos[:, ax_] = np.clip(pos[:, ax_], 0, 100)
    old = hist[-14]
    fig, ax = plt.subplots(figsize=(4.8, 4.6))
    for a, b in zip(old, pos):
        ax.plot([a[0], b[0]], [a[1], b[1]], color="#9FC3D3", lw=1)
    ax.scatter(*pos.T, s=14, color=TEAL)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.set_aspect("equal")
    ax.set_title("140 con chim, chỉ 3 quy tắc cục bộ")
    ax.set_xticks([]); ax.set_yticks([])
    save(fig, "boids")


# 15. Xếp hạng sản phẩm ----------------------------------------------------------------------
def ranking():
    rng = np.random.default_rng(14)
    n = 8
    cos, pop, ctr = rng.random(n) ** 0.7, rng.random(n), rng.random(n) * 0.8
    w = (0.5, 0.3, 0.2)
    comp = np.vstack([w[0] * cos, w[1] * pop, w[2] * ctr]).T
    order = np.argsort(comp.sum(1))
    comp = comp[order]
    fig, ax = plt.subplots(figsize=(5.2, 3.9))
    left = np.zeros(n)
    for j, (lab, col) in enumerate([("0,5 × Cosine", TEAL), ("0,3 × Độ phổ biến", ORANGE), ("0,2 × Xác suất click", PURPLE)]):
        ax.barh(range(n), comp[:, j], left=left, color=col, label=lab, height=0.65)
        left += comp[:, j]
    ax.set_yticks(range(n))
    ax.set_yticklabels([f"Hạng {n - i}" for i in range(n)])
    ax.set_xlabel("Điểm xếp hạng tổng hợp")
    ax.set_title("Top-K: kết hợp nhiều tín hiệu")
    ax.legend(frameon=False, loc="lower right", fontsize=8)
    save(fig, "ranking")


# 16. Bayesian Network --------------------------------------------------------------------------
def bayes():
    fig, ax = plt.subplots(figsize=(5.4, 4.0))
    ax.set_xlim(0, 10); ax.set_ylim(0, 8); ax.axis("off")
    nodes = {"src": (2, 6.6, "Nguồn tin\nđáng tin?"), "auth": (5, 6.6, "Tác giả từng\nđăng tin sai?"),
             "fake": (5, 3.6, "Tin giả?"), "text": (8.3, 6.6, "Nội dung có\ndấu hiệu lạ?"),
             "share": (5, 0.9, "Số lượt chia sẻ\nbất thường?")}
    colors = {"fake": RED}
    for k, (x, y, t) in nodes.items():
        ax.add_patch(Ellipse((x, y), 3.0, 1.5, facecolor=colors.get(k, "#E8F1F5"), edgecolor=colors.get(k, TEAL), lw=1.8,
                             alpha=0.9 if k == "fake" else 1))
        ax.text(x, y, t, ha="center", va="center", fontsize=8.5, color="white" if k == "fake" else "#222")
    def arrow(a, b, rad=0.0):
        (x1, y1, _), (x2, y2, _) = nodes[a], nodes[b]
        ax.add_patch(FancyArrowPatch((x1, y1 - 0.75), (x2, y2 + 0.75), arrowstyle="-|>", mutation_scale=14,
                                     color="#555", lw=1.4, connectionstyle=f"arc3,rad={rad}"))
    arrow("src", "fake", 0.1); arrow("auth", "fake"); arrow("text", "fake", -0.1)
    (x1, y1, _), (x2, y2, _) = nodes["fake"], nodes["share"]
    ax.add_patch(FancyArrowPatch((x1, y1 - 0.75), (x2, y2 + 0.75), arrowstyle="-|>", mutation_scale=14, color="#555", lw=1.4))
    ax.set_title("Mạng Bayes: nguyên nhân → tin giả → hệ quả")
    save(fig, "bayes")


# 17. Kho hàng (K-means) -----------------------------------------------------------------------
def warehouse():
    rng = np.random.default_rng(21)
    X = np.vstack([rng.normal((2, 2), 0.9, (60, 2)), rng.normal((7, 3), 1.1, (70, 2)),
                   rng.normal((4.5, 7), 1.0, (60, 2)), rng.uniform(0, 9, (20, 2))])
    km = KMeans(3, n_init=10, random_state=1).fit(X)
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    cols = [TEAL, ORANGE, PURPLE]
    for i, (p, l) in enumerate(zip(X, km.labels_)):
        c = km.cluster_centers_[l]
        ax.plot([p[0], c[0]], [p[1], c[1]], color=cols[l], lw=0.4, alpha=0.5)
    ax.scatter(*X.T, c=[cols[l] for l in km.labels_], s=12)
    ax.scatter(*km.cluster_centers_.T, s=260, marker="*", color=RED, edgecolors="black", zorder=5, label="Vị trí kho")
    tot = np.sqrt(((X - km.cluster_centers_[km.labels_]) ** 2).sum(1)).sum()
    ax.set_title(f"3 kho: tổng quãng đường ≈ {tot:.0f} đơn vị")
    ax.legend(frameon=False, loc="upper left")
    ax.set_xticks([]); ax.set_yticks([])
    save(fig, "warehouse")


# 18. Phân cụm khách hàng ------------------------------------------------------------------------
def customers():
    rng = np.random.default_rng(31)
    X = np.vstack([rng.normal((2, 20), (0.8, 6), (80, 2)), rng.normal((8, 30), (1.5, 8), (70, 2)),
                   rng.normal((14, 90), (2, 14), (40, 2)), rng.normal((5, 75), (1.2, 10), (35, 2))])
    Z = (X - X.mean(0)) / X.std(0)
    km = KMeans(4, n_init=10, random_state=0).fit(Z)
    cen = km.cluster_centers_ * X.std(0) + X.mean(0)
    cols = [TEAL, ORANGE, PURPLE, GREEN]
    fig, ax = plt.subplots(figsize=(5.2, 4.0))
    ax.scatter(*X.T, c=[cols[l] for l in km.labels_], s=16)
    ax.scatter(*cen.T, s=200, marker="X", color=RED, edgecolors="black", zorder=5, label="Tâm cụm")
    ax.set_xlabel("Số lần mua mỗi tháng")
    ax.set_ylabel("Chi tiêu mỗi lần (nghìn đồng)")
    ax.set_title("Bốn nhóm khách hàng")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "customers")


# 19. Phát hiện đạo văn -----------------------------------------------------------------------------
def plagiarism():
    docs = {
        "A": "học máy là việc dạy máy tính học từ dữ liệu thay vì lập trình từng quy tắc",
        "B": "học máy là việc dạy máy tính học từ dữ liệu thay vì viết từng quy tắc",
        "C": "thị trường chứng khoán hôm nay tăng điểm nhờ nhóm cổ phiếu ngân hàng",
        "D": "mô hình hồi quy tuyến tính dự đoán giá nhà từ diện tích và vị trí",
        "E": "máy tính học từ dữ liệu thay vì lập trình từng quy tắc là cốt lõi của học máy hiện đại",
    }
    def sh(t, k=3):
        w = t.split()
        return {" ".join(w[i:i + k]) for i in range(len(w) - k + 1)}
    S = {k: sh(v) for k, v in docs.items()}
    keys = list(docs)
    M = np.array([[len(S[a] & S[b]) / len(S[a] | S[b]) for b in keys] for a in keys])
    fig, ax = plt.subplots(figsize=(4.8, 4.2))
    im = ax.imshow(M, cmap="YlOrRd", vmin=0, vmax=1)
    ax.set_xticks(range(5)); ax.set_yticks(range(5))
    ax.set_xticklabels([f"Văn bản {k}" for k in keys], rotation=40, ha="right")
    ax.set_yticklabels([f"Văn bản {k}" for k in keys])
    for i in range(5):
        for j in range(5):
            ax.text(j, i, f"{M[i, j]:.2f}", ha="center", va="center", fontsize=9,
                    color="white" if M[i, j] > 0.6 else "#222")
    ax.set_title("Độ tương đồng Jaccard (cụm 3 từ)")
    fig.colorbar(im, ax=ax, fraction=0.046, pad=0.03)
    save(fig, "plagiarism")


if __name__ == "__main__":
    for f in (traffic, cascade, fraud, maze, bandit, pi_mc, queue, password, heatmap, pagerank, imgsim, matfac,
              spectral, boids, ranking, bayes, warehouse, customers, plagiarism):
        f()
