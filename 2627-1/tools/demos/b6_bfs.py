from collections import deque

do_thi = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D", "E"],
          "D": ["B", "C", "F"], "E": ["C", "F"], "F": ["D", "E"]}

def bfs(g, nguon):
    khoang_cach = {nguon: 0}
    hang_doi = deque([nguon])
    while hang_doi:
        u = hang_doi.popleft()
        for v in g[u]:
            if v not in khoang_cach:
                khoang_cach[v] = khoang_cach[u] + 1
                hang_doi.append(v)
    return khoang_cach

def dfs(g, u, da_tham=None):
    da_tham = [] if da_tham is None else da_tham
    da_tham.append(u)
    for v in g[u]:
        if v not in da_tham:
            dfs(g, v, da_tham)
    return da_tham

print("BFS (số cạnh từ A):", bfs(do_thi, "A"))
print("DFS (thứ tự thăm) :", dfs(do_thi, "A"))