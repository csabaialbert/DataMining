import numpy as np

# ========== MÓDOSÍTANDÓ BEMENET ==========

M = np.array([
    [47, 11, 9, 6],
    [10, 36, 11, 8],
    [13, 13, 54, 6]
], dtype=float)

# =========================================

# Együttes valószínűségi eloszlás
P = M / M.sum()

# Marginális eloszlások
px = P.sum(axis=1)  # Sorok (márkák)
py = P.sum(axis=0)  # Oszlopok (színek)

# Entrópia (a nulla valószínűségek kihagyásával)
def entropy(p):
    p = p[p > 0]
    return -np.sum(p * np.log2(p))

Hx = entropy(px)
Hy = entropy(py)
Hxy = entropy(P)

# Kölcsönös információ
MI = Hx + Hy - Hxy

# Eredmények
print("Sorok marginális eloszlása:")
print("; ".join(f"{p:.2f}" for p in px))

print("Oszlopok marginális eloszlása:")
print("; ".join(f"{p:.2f}" for p in py))

print(f"Sorok entrópiája: {Hx:.2f}")
print(f"Oszlopok entrópiája: {Hy:.2f}")
print(f"Együttes entrópia: {Hxy:.2f}")
print(f"Kölcsönös információ: {MI:.2f}")