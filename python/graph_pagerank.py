import numpy as np

# ========== MÓDOSÍTANDÓ BEMENET ==========

E = [
    (0, 1), (0, 2),
    (1, 0), (1, 2),
    (2, 0), (2, 3),
    (3, 1), (3, 4),
    (4, 0)
]

n = 5  # Csúcsok száma

# Stacionárius eloszlásnál keresett csúcsok
targets = [0, 3]

# PageRank paraméterei
r0 = np.array([0.2, 0.2, 0.2, 0.2, 0.2])
v = np.array([0.3, 0.1, 0.25, 0.15, 0.2])

beta = 0.6
iterations = 1
target = 2

# =========================================

# 1. Szomszédsági mátrix
A = np.zeros((n, n))

for u, w in E:
    A[u, w] = 1

print("Szomszédsági mátrix:\n", A)

# 2. Fokszámok
in_degree = A.sum(axis=0)
out_degree = A.sum(axis=1)

print("Befokok:", in_degree)
print("Kifokok:", out_degree)

print("Irányítatlan gráf:", np.all(A == A.T))
print("3 -> 0 él létezik:", A[3, 0] == 1)
print("0 -> 3 él létezik:", A[0, 3] == 1)

# 3. Átmenet-valószínűségi mátrix
P = np.zeros_like(A)

for i in range(n):
    if out_degree[i] > 0:
        P[i] = A[i] / out_degree[i]
    else:
        # Kimenő él nélküli csúcs kezelése:
        # egyenletes eloszlás
        P[i] = 1 / n

print("Átmeneti mátrix:\n", P)

# 4. Stacionárius eloszlás
r = np.ones(n) / n

for step in range(10000):
    r_new = r @ P

    if np.linalg.norm(r_new - r, ord=1) < 1e-12:
        r = r_new
        break

    r = r_new
else:
    print("Figyelem: nem konvergált!")

print("Stacionárius eloszlás:", r)

print("Keresett csúcsok összvalószínűsége:",
      r[targets].sum())

# 5. Személyre szabott PageRank
r = r0.copy()

for step in range(iterations):
    r = beta * (r @ P) + (1 - beta) * v

    print(f"PageRank, {step+1}. iteráció:", r)

print("Keresett csúcs PageRank-értéke:",
      r[target])