"""Vẽ các hình minh họa cho bài 6 (Thuật toán trong khoa học dữ liệu) vào img/bai06/.

Chạy:  python tools/make_b6_figures.py
Số liệu trong hình lấy từ thuật toán chạy thật (hoặc từ tools/demos/out/*.txt).
"""
import re
import heapq
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.cbook as cbook
import matplotlib.image as mpimg
import numpy as np
import networkx as nx
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "img" / "bai06"
OUT.mkdir(parents=True, exist_ok=True)
DEMO_OUT = ROOT / "tools" / "demos" / "out"

TEAL, ORANGE, PURPLE = "#2A7291", "#D9822B", "#6D4AA8"
GREEN, RED, GRAY = "#3E8E5A", "#C0392B", "#8A8F98"
LTEAL, LORANGE, LGREEN, LGRAY = "#DCEBF2", "#FBE7D0", "#DDEFE3", "#EEF0F2"
DPI = 140
plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False


def save(fig, name):
    fig.savefig(OUT / name, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("OK", name)


def cell(ax, x, y, text, fc=LGRAY, ec=GRAY, w=1.0, h=1.0, fs=15, tc="#222", lw=1.6):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, str(text), ha="center", va="center", fontsize=fs, color=tc)


def box(ax, x, y, w, h, text, fc=LTEAL, ec=TEAL, fs=12, tc="#222", lw=1.8, round_=0.08):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.02,rounding_size={round_}",
                                fc=fc, ec=ec, lw=lw))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=tc)


def arrow(ax, p, q, color=GRAY, lw=1.6, style="-|>", ms=12, cs="arc3"):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                                 connectionstyle=cs))


# ---------------------------------------------------------------- 1. Big O
def fig_complexity():
    n = np.linspace(1, 30, 300)
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    ax.plot(n, np.ones_like(n), color=GREEN, lw=2.5, label="O(1)")
    ax.plot(n, np.log2(n), color=TEAL, lw=2.5, label="O(log n)")
    ax.plot(n, n, color=PURPLE, lw=2.5, label="O(n)")
    ax.plot(n, n * np.log2(n), color=ORANGE, lw=2.5, label="O(n log n)")
    ax.plot(n, n ** 2, color=RED, lw=2.5, label="O(n²)")
    ax.plot(n, 2.0 ** n, color="#222", lw=2.5, label="O(2ⁿ)")
    ax.set_ylim(0, 300)
    ax.set_xlim(1, 30)
    ax.set_xlabel("kích thước dữ liệu n", fontsize=13)
    ax.set_ylabel("số bước", fontsize=13)
    ax.legend(fontsize=12, frameon=False, loc="upper right")
    ax.grid(alpha=0.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "complexity.png")


# ---------------------------------------------------------------- 2. Linear
def fig_linear():
    arr = [3, 8, 2, 7, 5, 9]
    fig, ax = plt.subplots(figsize=(7.2, 4.0))
    ax.set_xlim(-1.6, 6.3)
    ax.set_ylim(-0.4, 4.6)
    ax.axis("off")
    for step in range(4):
        y = 3.5 - step * 1.15
        ax.text(-0.1, y + 0.5, f"Bước {step + 1}", ha="right", va="center", fontsize=12, color=GRAY)
        for i, v in enumerate(arr):
            if i < step:
                cell(ax, i, y, v, fc="white", ec="#CCC", tc="#AAA")
            elif i == step:
                ok = v == 7
                cell(ax, i, y, v, fc=LGREEN if ok else LORANGE, ec=GREEN if ok else ORANGE, lw=2.6)
            else:
                cell(ax, i, y, v)
        ax.text(6.15, y + 0.5, "= 7 ✓ tìm thấy" if arr[step] == 7 else f"{arr[step]} ≠ 7",
                va="center", fontsize=12, color=GREEN if arr[step] == 7 else ORANGE)
    save(fig, "linear.png")


# ---------------------------------------------------------------- 3. Binary
def fig_binary():
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72]
    target = 23
    fig, ax = plt.subplots(figsize=(7.4, 4.6))
    ax.set_xlim(-1.4, 9.9)
    ax.set_ylim(-0.3, 6.0)
    ax.axis("off")
    lo, hi = 0, len(arr) - 1
    step = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        y = 4.3 - step * 1.9
        ax.text(-0.15, y + 0.5, f"Bước {step + 1}", ha="right", va="center", fontsize=12, color=GRAY)
        for i, v in enumerate(arr):
            if i < lo or i > hi:
                cell(ax, i, y, v, fc="white", ec="#CCC", tc="#BBB")
            elif i == mid:
                found = v == target
                cell(ax, i, y, v, fc=LGREEN if found else LORANGE, ec=GREEN if found else ORANGE, lw=2.8)
            else:
                cell(ax, i, y, v, fc=LTEAL, ec=TEAL)
        if lo == hi:
            ax.text(lo + 0.5, y - 0.12, "thấp = cao", ha="center", va="top", fontsize=10, color=TEAL)
        else:
            ax.text(lo + 0.5, y - 0.12, "thấp", ha="center", va="top", fontsize=10, color=TEAL)
            ax.text(hi + 0.5, y - 0.12, "cao", ha="center", va="top", fontsize=10, color=TEAL)
        ax.text(mid + 0.5, y + 1.1, "giữa", ha="center", va="bottom", fontsize=10.5, color=ORANGE)
        if arr[mid] == target:
            ax.text(9.15, y + 0.5, "23 = 23 ✓", va="center", fontsize=11.5, color=GREEN)
            break
        if arr[mid] < target:
            ax.text(9.15, y + 0.5, f"{arr[mid]} < 23: bỏ nửa trái", va="center", fontsize=10.5, color=ORANGE)
            lo = mid + 1
        else:
            ax.text(9.15, y + 0.5, f"{arr[mid]} > 23: bỏ nửa phải", va="center", fontsize=10.5, color=ORANGE)
            hi = mid - 1
        step += 1
    save(fig, "binary.png")


# ---------------------------------------------------------------- 4. Bubble
def fig_bubble():
    states = [([5, 3, 8, 1], 0, "Ban đầu"), ([3, 5, 1, 8], 1, "Sau lượt 1: số lớn nhất (8) về cuối"),
              ([3, 1, 5, 8], 2, "Sau lượt 2"), ([1, 3, 5, 8], 3, "Sau lượt 3: đã sắp xếp")]
    fig, ax = plt.subplots(figsize=(7.0, 3.9))
    ax.set_xlim(-0.2, 10.4)
    ax.set_ylim(-0.3, 4.9)
    ax.axis("off")
    for r, (a, k, label) in enumerate(states):
        y = 3.7 - r * 1.2
        for i, v in enumerate(a):
            done = i >= len(a) - k
            cell(ax, i, y, v, fc=LGREEN if done else LTEAL, ec=GREEN if done else TEAL)
        ax.text(4.3, y + 0.5, label, va="center", fontsize=12, color="#333")
    save(fig, "bubble.png")


# ---------------------------------------------------------------- 5. Merge
def fig_merge():
    fig, ax = plt.subplots(figsize=(8.2, 4.3))
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 8.4)
    ax.axis("off")
    divide = [[[8, 3, 5, 1, 9, 2, 6, 4]], [[8, 3, 5, 1], [9, 2, 6, 4]],
              [[8, 3], [5, 1], [9, 2], [6, 4]]]
    merge = [[[3, 8], [1, 5], [2, 9], [4, 6]], [[1, 3, 5, 8], [2, 4, 6, 9]],
             [[1, 2, 3, 4, 5, 6, 8, 9]]]

    def draw_level(groups, y, fc, ec):
        m = len(groups)
        for gi, g in enumerate(groups):
            wtot = len(g) * 0.62
            cx = 16 * (gi + 0.5) / m
            x0 = cx - wtot / 2
            for i, v in enumerate(g):
                cell(ax, x0 + i * 0.62, y, v, w=0.62, h=0.7, fc=fc, ec=ec, fs=12, lw=1.3)

    ys_d = [7.3, 6.0, 4.7]
    for g, y in zip(divide, ys_d):
        draw_level(g, y, LTEAL, TEAL)
    ys_m = [3.1, 1.8, 0.5]
    for g, y in zip(merge, ys_m):
        draw_level(g, y, LGREEN, GREEN)
    ax.text(15.9, 0.65, "TRỘN", fontsize=11, color=GREEN, weight="bold", ha="right")
    ax.text(15.9, 7.65, "CHIA", fontsize=11, color=TEAL, weight="bold", ha="right")
    save(fig, "merge.png")


# ---------------------------------------------------------------- 6. Recursion
def fig_recursion():
    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    ax.set_xlim(0, 12.4)
    ax.set_ylim(-0.4, 5.6)
    ax.axis("off")
    calls = ["factorial(4)", "factorial(3)", "factorial(2)", "factorial(1)", "factorial(0)"]
    rets = ["24", "6", "2", "1", "1"]
    exprs = ["4 × 6", "3 × 2", "2 × 1", "1 × 1", "n = 0"]
    for i, c in enumerate(calls):
        y = 4.6 - i * 1.0
        base = i == 4
        box(ax, 0.2 + i * 0.35, y, 3.5, 0.7, c, fc=LORANGE if base else LTEAL,
            ec=ORANGE if base else TEAL, fs=12.5)
        ax.text(4.6 + i * 0.35, y + 0.35, "trả về " + rets[i], va="center", fontsize=12.5,
                color=GREEN, weight="bold")
        ax.text(7.6 + i * 0.35, y + 0.35, exprs[i] if not base else "trường hợp cơ sở", va="center",
                fontsize=11.5, color=GRAY)
        if i < 4:
            arrow(ax, (1.9 + i * 0.35, y), (2.25 + i * 0.35, y - 0.3), color=TEAL)
    save(fig, "recursion.png")


# ---------------------------------------------------------------- 7. Graph BFS/DFS
def fig_graph():
    g = nx.Graph([("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("C", "E"), ("D", "F"), ("E", "F")])
    pos = {"A": (0, 1), "B": (1, 1.7), "C": (1, 0.3), "D": (2, 1.7), "E": (2, 0.3), "F": (3, 1)}
    dist = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 2, "F": 3}
    order = {"A": 1, "B": 2, "D": 3, "C": 4, "E": 5, "F": 6}
    cols = [TEAL, GREEN, ORANGE, PURPLE]
    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.8))
    for ax, title in zip(axes, ("BFS: duyệt theo lớp (số cạnh từ A)", "DFS: đi sâu rồi quay lui (thứ tự thăm)")):
        ax.set_title(title, fontsize=13, color="#222")
        nx.draw_networkx_edges(g, pos, ax=ax, edge_color=GRAY, width=2)
        for v, (x, y) in pos.items():
            if ax is axes[0]:
                c = cols[dist[v]]
                lab = f"{v}\n{dist[v]}"
            else:
                c = cols[0] if order[v] == 1 else "#9BB9C8"
                lab = f"{v}\n#{order[v]}"
            ax.add_patch(Circle((x, y), 0.26, fc=c, ec="white", lw=2, zorder=3))
            ax.text(x, y, lab, color="white", ha="center", va="center", fontsize=11.5, weight="bold",
                    zorder=4, linespacing=0.95)
        ax.set_xlim(-0.5, 3.5)
        ax.set_ylim(-0.1, 2.1)
        ax.set_aspect("equal")
        ax.axis("off")
    save(fig, "graph.png")


# ---------------------------------------------------------------- 8. Fibonacci tree
def fig_fibtree():
    fig, ax = plt.subplots(figsize=(8.2, 4.2))
    ax.set_xlim(-0.2, 10.2)
    ax.set_ylim(-0.4, 5.4)
    ax.axis("off")
    # cây fib(5)
    nodes = {}
    counter = [0]

    def build(n, depth, x0, x1):
        x = (x0 + x1) / 2
        key = (n, depth, round(x, 3))
        nodes[key] = (x, 4.8 - depth * 1.0)
        kids = []
        if n >= 2:
            m = (x0 + x1) / 2
            kids = [build(n - 1, depth + 1, x0, m), build(n - 2, depth + 1, m, x1)]
        return key, n, kids

    root = build(5, 0, 0, 10)
    count = {}

    def tally(t):
        count[t[1]] = count.get(t[1], 0) + 1
        for k in t[2]:
            tally(k)
    tally(root)
    palette = {3: ORANGE, 2: RED}

    def draw(t):
        (_, _, _), n, kids = t
        x, y = nodes[t[0]]
        for k in kids:
            kx, ky = nodes[k[0]]
            ax.plot([x, kx], [y - 0.05, ky + 0.2], color="#BBB", lw=1.4, zorder=1)
            draw(k)
        c = palette.get(n, TEAL if n > 3 else GRAY)
        ax.add_patch(Circle((x, y), 0.3, fc=c if n in palette else "white", ec=c, lw=2, zorder=3))
        ax.text(x, y, f"F{n}", ha="center", va="center", fontsize=10.5, zorder=4,
                color="white" if n in palette else "#222")
    draw(root)
    ax.text(10.1, 5.2, f"F3 lặp {count[3]} lần,\nF2 lặp {count[2]} lần", ha="right", va="top",
            fontsize=11.5, color=RED)
    save(fig, "fibtree.png")


# ---------------------------------------------------------------- 9. Flowchart
def _oval(ax, cx, cy, text, w=3.6, h=0.9, fs=12):
    box(ax, cx - w / 2, cy - h / 2, w, h, text, fc=LGRAY, ec=GRAY, fs=fs, round_=0.42)


def _rect(ax, cx, cy, text, w=4.2, h=0.9, fs=12, fc=LTEAL, ec=TEAL):
    ax.add_patch(Rectangle((cx - w / 2, cy - h / 2), w, h, fc=fc, ec=ec, lw=1.8))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs)


def _para(ax, cx, cy, text, w=4.2, h=0.9, fs=12, sk=0.45):
    pts = [(cx - w / 2 + sk, cy + h / 2), (cx + w / 2 + sk, cy + h / 2), (cx + w / 2 - sk, cy - h / 2),
           (cx - w / 2 - sk, cy - h / 2)]
    ax.add_patch(plt.Polygon(pts, fc=LORANGE, ec=ORANGE, lw=1.8))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs)


def _diamond(ax, cx, cy, text, w=2.5, h=0.85, fs=11.5):
    ax.add_patch(plt.Polygon([(cx, cy + h), (cx + w, cy), (cx, cy - h), (cx - w, cy)], fc=LGREEN, ec=GREEN, lw=1.8))
    ax.text(cx, cy, text, ha="center", va="center", fontsize=fs)


def _line(ax, pts, color=GRAY, arrow=True, lw=1.7):
    xs, ys = zip(*pts)
    if arrow:
        ax.plot(xs[:-1], ys[:-1], color=color, lw=lw, solid_capstyle="round")
        arrow_ = FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=14, color=color, lw=lw)
        ax.add_patch(arrow_)
    else:
        ax.plot(xs, ys, color=color, lw=lw)


def fig_flow():
    fig, ax = plt.subplots(figsize=(5.8, 7.2))
    ax.set_xlim(-0.3, 12.0)
    ax.set_ylim(1.7, 11.6)
    ax.axis("off")
    X = 3.4
    R = 9.7
    _oval(ax, X, 11.1, "BẮT ĐẦU")
    _para(ax, X, 9.8, "Nhập mảng A")
    _rect(ax, X, 8.5, "max_value = A[0]")
    _diamond(ax, X, 6.8, "Còn phần tử x?")
    _diamond(ax, X, 4.5, "x > max_value?", w=2.5)
    _rect(ax, R, 4.5, "max_value = x", w=3.0)
    _para(ax, R, 7.9, "In max_value", w=2.8)
    _oval(ax, R, 9.6, "KẾT THÚC", w=3.0)
    _line(ax, [(X, 10.65), (X, 10.25)])
    _line(ax, [(X, 9.35), (X, 8.95)])
    _line(ax, [(X, 8.05), (X, 7.8)])
    _line(ax, [(X, 5.8), (X, 5.5)], color=GREEN)
    ax.text(X + 0.12, 5.62, "Có", fontsize=11, color=GREEN)
    _line(ax, [(X + 2.5, 4.5), (R - 1.5, 4.5)], color=GREEN)
    ax.text(X + 2.75, 4.7, "Đúng", fontsize=11, color=GREEN)
    # Sai: đi xuống rồi quay lại trước khối "Còn phần tử?"
    _line(ax, [(X, 3.5), (X, 2.4)], color=ORANGE, arrow=False)
    ax.text(X + 0.12, 3.0, "Sai", fontsize=11, color=ORANGE)
    _line(ax, [(R, 4.05), (R, 2.4), (X, 2.4)], arrow=False)
    _line(ax, [(X, 2.4), (0.4, 2.4), (0.4, 6.8), (X - 2.5, 6.8)])
    # Không: sang phải, lên khối in
    _line(ax, [(X + 2.5, 6.8), (R, 6.8), (R, 7.45)], color=ORANGE)
    ax.text(X + 2.75, 6.95, "Không", fontsize=11, color=ORANGE)
    _line(ax, [(R, 8.35), (R, 9.15)])
    save(fig, "flow.png")


def fig_flow_symbols():
    fig, ax = plt.subplots(figsize=(6.6, 5.0))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 10)
    ax.axis("off")
    rows = [("Bắt đầu / Kết thúc", "Hình bầu dục", "oval"), ("Xử lý, gán giá trị", "Hình chữ nhật", "rect"),
            ("Điều kiện đúng/sai", "Hình thoi", "dia"), ("Nhập / Xuất dữ liệu", "Hình bình hành", "para"),
            ("Hướng của luồng", "Mũi tên", "arrow")]
    for i, (name, shape, kind) in enumerate(rows):
        y = 8.7 - i * 2.0
        cx = 2.4
        if kind == "oval":
            _oval(ax, cx, y, "Bắt đầu", w=3.4, h=1.1, fs=11.5)
        elif kind == "rect":
            _rect(ax, cx, y, "x = x + 1", w=3.4, h=1.1, fs=11.5)
        elif kind == "dia":
            _diamond(ax, cx, y, "x > 0 ?", w=1.9, h=0.8, fs=11.5)
        elif kind == "para":
            _para(ax, cx, y, "Nhập n", w=3.0, h=1.1, fs=11.5, sk=0.4)
        else:
            _line(ax, [(0.9, y), (3.9, y)], color=GRAY)
        ax.text(5.2, y + 0.22, name, fontsize=13, weight="bold", va="center", color="#222")
        ax.text(5.2, y - 0.32, shape, fontsize=11.5, va="center", color=GRAY)
    save(fig, "flow-symbols.png")


# ---------------------------------------------------------------- 10. Hash table
def fig_hash():
    fig, ax = plt.subplots(figsize=(7.6, 4.5))
    ax.set_xlim(0, 12.5)
    ax.set_ylim(-0.3, 10.3)
    ax.axis("off")
    data = {2: [12, 22, 32], 3: [123], 5: [15], 6: [456], 7: [37]}
    ax.text(0.2, 9.9, "Xô", fontsize=11.5, color=GRAY)
    ax.text(2.2, 9.9, "Danh sách các khóa trong xô (chaining)", fontsize=11.5, color=GRAY)
    for b in range(10):
        y = 9.0 - b * 0.95
        cell(ax, 0.2, y, b, w=1.1, h=0.8, fc=LTEAL, ec=TEAL, fs=12)
        items = data.get(b, [])
        px = 1.3
        for j, k in enumerate(items):
            arrow(ax, (px, y + 0.4), (px + 0.9, y + 0.4), color=GRAY, lw=1.3, ms=9)
            col = LORANGE if len(items) > 1 else LGREEN
            ec = ORANGE if len(items) > 1 else GREEN
            cell(ax, px + 0.9, y, k, w=1.3, h=0.8, fc=col, ec=ec, fs=12)
            px += 2.2
    ax.text(8.0, 7.55, "h(12) = h(22) = h(32) = 2\n→ va chạm (collision)", fontsize=11.5, color=ORANGE,
            va="center")
    ax.text(8.0, 5.5, "h(k) = k mod 10", fontsize=12.5, color=TEAL, weight="bold")
    save(fig, "hash.png")


# ---------------------------------------------------------------- 11. MapReduce
def fig_mapreduce():
    fig, ax = plt.subplots(figsize=(8.8, 4.7))
    ax.set_xlim(0, 17.6)
    ax.set_ylim(0, 9.6)
    ax.axis("off")
    heads = [("INPUT SPLIT", 1.9), ("MAP", 6.4), ("SHUFFLE & SORT", 11.0), ("REDUCE", 15.7)]
    for t, x in heads:
        ax.text(x, 9.2, t, ha="center", fontsize=11, color=GRAY, weight="bold")
    lines = ["Data science\nis useful", "Data science uses\nalgorithms", "Algorithms\nprocess data"]
    maps = ["(data,1) (science,1)\n(is,1) (useful,1)", "(data,1) (science,1)\n(uses,1) (algorithms,1)",
            "(algorithms,1)\n(process,1) (data,1)"]
    for i in range(3):
        y = 6.6 - i * 2.9
        box(ax, 0.1, y, 3.5, 1.5, lines[i], fc=LGRAY, ec=GRAY, fs=10.5)
        box(ax, 4.2, y, 4.5, 1.5, maps[i], fc=LTEAL, ec=TEAL, fs=9.6)
        arrow(ax, (3.65, y + 0.75), (4.15, y + 0.75))
        ax.text(6.45, y - 0.4, f"Mapper {i + 1}", ha="center", fontsize=10, color=TEAL)
    ax.add_patch(Rectangle((9.4, 1.2), 3.2, 7.4, fc="white", ec=PURPLE, lw=1.6, ls="--"))
    groups = [("data → [1,1,1]", 7.2, 0.9), ("science → [1,1]", 6.0, 0.9), ("algorithms→[1,1]", 4.8, 0.9),
              ("is → [1]\nuseful → [1]\nuses → [1]\nprocess → [1]", 1.5, 3.0)]
    for t, y, h in groups:
        box(ax, 9.55, y, 2.9, h, t, fc="#EEE7F7", ec=PURPLE, fs=9.6)
    for i in range(3):
        arrow(ax, (8.75, 6.6 - i * 2.9 + 0.75), (9.35, 5.5 + (1 - i) * 1.0), color=GRAY, lw=1.1, ms=9)
    rd = [("data: 3", 7.2, 0.9), ("science: 2", 6.0, 0.9), ("algorithms: 2", 4.8, 0.9),
          ("is: 1  useful: 1\nuses: 1  process: 1", 1.5, 3.0)]
    for t, y, h in rd:
        box(ax, 14.0, y, 3.4, h, t, fc=LGREEN, ec=GREEN, fs=10)
        arrow(ax, (12.5, y + h / 2), (13.95, y + h / 2), color=GRAY, lw=1.1, ms=9)
    save(fig, "mapreduce.png")

# ---------------------------------------------------------------- 12. Huffman
def fig_huffman():
    tan_so = {"A": 45, "B": 25, "C": 15, "D": 10, "E": 5}
    heap = [[f, i, k, None, None] for i, (k, f) in enumerate(tan_so.items())]
    heapq.heapify(heap)
    c = len(heap)
    while len(heap) > 1:
        a, b = heapq.heappop(heap), heapq.heappop(heap)
        heapq.heappush(heap, [a[0] + b[0], c, None, a, b])
        c += 1
    root = heap[0]
    pos = {}
    leaf_x = [0]

    def layout(n, d):
        if n[2] is not None:
            x = leaf_x[0]
            leaf_x[0] += 1
        else:
            x = (layout(n[3], d + 1) + layout(n[4], d + 1)) / 2
        pos[id(n)] = (x, -d)
        return x
    layout(root, 0)
    fig, ax = plt.subplots(figsize=(8.2, 4.4))
    ax.axis("off")

    def draw(n, code=""):
        x, y = pos[id(n)]
        if n[2] is None:
            for bit, ch in (("0", n[3]), ("1", n[4])):
                cx, cy = pos[id(ch)]
                ax.plot([x, cx], [y - 0.14, cy + 0.14], color=GRAY, lw=1.6, zorder=1)
                ax.text((x + cx) / 2 + (-0.12 if bit == "0" else 0.12), (y + cy) / 2, bit, fontsize=12,
                        color=ORANGE, weight="bold", ha="center", va="center")
                draw(ch, code + bit)
            ax.add_patch(Circle((x, y), 0.2, fc=LTEAL, ec=TEAL, lw=1.8, zorder=3))
            ax.text(x, y, str(n[0]), ha="center", va="center", fontsize=10.5, zorder=4)
        else:
            ax.add_patch(Rectangle((x - 0.3, y - 0.25), 0.6, 0.5, fc=LGREEN, ec=GREEN, lw=1.8, zorder=3))
            ax.text(x, y, f"{n[2]}:{n[0]}", ha="center", va="center", fontsize=10.5, zorder=4)
            ax.text(x, y - 0.5, code, ha="center", va="center", fontsize=11, color=GREEN, weight="bold")
    draw(root)
    ax.set_xlim(-0.6, 4.6)
    ax.set_ylim(-4.8, 0.5)
    save(fig, "huffman.png")


# ---------------------------------------------------------------- 13. SVD
def fig_svd():
    from PIL import Image
    a = np.asarray(Image.open(ROOT / "img" / "lec04" / "shannon.jpg").convert("L"), dtype=float) / 255.0
    m, n = a.shape
    U, S, Vt = np.linalg.svd(a, full_matrices=False)
    fig, axes = plt.subplots(1, 4, figsize=(10.4, 4.3))
    items = [(None, f"Ảnh gốc: {m * n:,} số".replace(",", "."))]
    for k in (5, 20, 50):
        items.append((k, f"k = {k}: lưu {k * (m + n + 1) / (m * n):.1%}"))
    for ax, (k, t) in zip(axes, items):
        img = a if k is None else (U[:, :k] * S[:k]) @ Vt[:k]
        ax.imshow(np.clip(img, 0, 1), cmap="gray", vmin=0, vmax=1)
        ax.set_title(t, fontsize=12.5)
        ax.axis("off")
    fig.tight_layout()
    save(fig, "svd.png")


# ---------------------------------------------------------------- 14. Sampling
def fig_sampling():
    rng = np.random.default_rng(7)
    p = 0.62
    ns = [50, 100, 300, 1000, 3000, 10000]
    fig, ax = plt.subplots(figsize=(7.2, 4.1))
    for n in ns:
        est = rng.binomial(n, p, size=60) / n
        ax.scatter(np.full(60, n) * rng.uniform(0.93, 1.07, 60), est, s=14, color=TEAL, alpha=0.55)
    ax.axhline(p, color=ORANGE, lw=2, label="giá trị thật 62%")
    xs = np.array(ns)
    se = np.sqrt(p * (1 - p) / xs) * 1.96
    ax.plot(xs, p + se, color=GRAY, ls="--", lw=1.4, label="± 1,96·√(p(1−p)/n)")
    ax.plot(xs, p - se, color=GRAY, ls="--", lw=1.4)
    ax.set_xscale("log")
    ax.set_xlabel("cỡ mẫu n (60 lần lấy mẫu mỗi mức)", fontsize=12)
    ax.set_ylabel("tỉ lệ hài lòng ước lượng", fontsize=12)
    ax.legend(frameon=False, fontsize=11)
    ax.grid(alpha=0.25)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    save(fig, "sampling.png")


# ---------------------------------------------------------------- 15. KNN
def fig_knn():
    rng = np.random.default_rng(3)
    shoe = rng.normal([1.8, 1.7], 0.45, (30, 2))
    shirt = rng.normal([4.2, 1.8], 0.5, (30, 2))
    bag = rng.normal([3.0, 4.0], 0.5, (30, 2))
    q = np.array([2.4, 2.1])
    pts = np.vstack([shoe, shirt, bag])
    d = np.linalg.norm(pts - q, axis=1)
    idx = np.argsort(d)[:5]
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.3), gridspec_kw={"width_ratios": [1.35, 1]})
    ax = axes[0]
    for P, c, lab in ((shoe, TEAL, "giày"), (shirt, GREEN, "áo"), (bag, PURPLE, "túi")):
        ax.scatter(P[:, 0], P[:, 1], s=34, color=c, alpha=0.75, label=lab)
    ax.scatter(pts[idx, 0], pts[idx, 1], s=130, facecolors="none", edgecolors=ORANGE, lw=2.2)
    ax.scatter([q[0]], [q[1]], marker="*", s=360, color=RED, zorder=5, label="ảnh truy vấn")
    r = d[idx].max()
    ax.add_patch(Circle(q, r, fc="none", ec=ORANGE, ls="--", lw=1.6))
    ax.set_title("5 láng giềng gần nhất (K = 5)", fontsize=13)
    ax.set_aspect("equal")
    ax.legend(frameon=False, fontsize=10.5, loc="upper center", bbox_to_anchor=(0.5, -0.02), ncol=4, columnspacing=0.9, handletextpad=0.2)
    ax.set_xticks([])
    ax.set_yticks([])
    ax = axes[1]
    ax.set_xlim(-0.3, 3.6)
    ax.set_ylim(-0.3, 2.9)
    ax.set_aspect("equal")
    ax.axis("off")
    a_v = np.array([3.0, 0.6])
    b_v = np.array([2.1, 2.2])
    for v, c, t in ((a_v, TEAL, "A"), (b_v, ORANGE, "B")):
        arrow(ax, (0, 0), tuple(v), color=c, lw=2.6, ms=16)
        ax.text(v[0] + 0.08, v[1] + 0.08, t, fontsize=14, color=c, weight="bold")
    th = np.linspace(np.arctan2(0.6, 3.0), np.arctan2(2.2, 2.1), 30)
    ax.plot(0.9 * np.cos(th), 0.9 * np.sin(th), color=GRAY, lw=1.6)
    ax.text(1.0, 0.95, "θ", fontsize=15, color=GRAY)
    ax.set_title("cosine(A, B) = cos θ\n(góc nhỏ → giống nhau)", fontsize=12.5)
    fig.tight_layout()
    save(fig, "knn.png")


# ---------------------------------------------------------------- 16. PageRank
def fig_pagerank():
    g = nx.DiGraph([("A", "C"), ("B", "C"), ("C", "A"), ("D", "C"), ("E", "C"), ("E", "B"), ("F", "E"),
                    ("D", "E"), ("C", "F")])
    pr = nx.pagerank(g, alpha=0.85)
    pos = nx.spring_layout(g, seed=5, k=1.1)
    fig, ax = plt.subplots(figsize=(6.4, 4.2))
    sizes = [pr[v] * 5200 for v in g]
    nx.draw_networkx_edges(g, pos, ax=ax, edge_color=GRAY, width=1.7, arrows=True, arrowsize=16,
                           node_size=sizes, connectionstyle="arc3,rad=0.08")
    nx.draw_networkx_nodes(g, pos, ax=ax, node_size=sizes, node_color=TEAL, edgecolors="white", linewidths=2)
    nx.draw_networkx_labels(g, pos, ax=ax, font_color="white", font_size=12, font_weight="bold")
    for v, (x, y) in pos.items():
        r = np.sqrt(pr[v] * 5200 / np.pi) / 190
        ax.text(x, y - r - 0.09, f"{pr[v]:.2f}", ha="center", va="top", fontsize=10, color=ORANGE, weight="bold")
    ax.axis("off")
    save(fig, "pagerank.png")


# ---------------------------------------------------------------- 17. So sánh thời gian tìm kiếm
def fig_search_bars():
    txt = (DEMO_OUT / "b6_search.txt").read_text("utf-8")
    vals = [float(x) for x in re.findall(r":\s+([\d.]+) micro", txt)]
    labels = ["Tuần tự\nO(n)", "Nhị phân\nO(log n)", "Bảng băm\nO(1) trung bình"]
    fig, ax = plt.subplots(figsize=(6.6, 3.9))
    bars = ax.bar(labels, vals, color=[RED, TEAL, GREEN], width=0.55)
    ax.set_yscale("log")
    ax.set_ylabel("thời gian (micro giây, thang log)", fontsize=11)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v * 1.25, f"{v:,.1f}".replace(",", "."), ha="center", fontsize=12)
    ax.set_ylim(1, vals[0] * 8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.tick_params(axis="x", labelsize=11.5)
    save(fig, "search-bars.png")


if __name__ == "__main__":
    fig_complexity()
    fig_linear()
    fig_binary()
    fig_bubble()
    fig_merge()
    fig_recursion()
    fig_graph()
    fig_fibtree()
    fig_flow()
    fig_flow_symbols()
    fig_hash()
    fig_mapreduce()
    fig_huffman()
    fig_svd()
    fig_sampling()
    fig_knn()
    fig_pagerank()
    fig_search_bars()
