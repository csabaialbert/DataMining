import numpy as np

# ========== MÓDOSÍTANDÓ BEMENET ==========

C = np.array([
    [1, 1, 0, 0, 1],
    [0, 1, 0, 1, 1],
    [1, 0, 1, 1, 0],
    [0, 0, 1, 0, 1],
    [1, 1, 1, 0, 0],
    [0, 1, 1, 1, 0],
    [1, 0, 0, 1, 1],
    [0, 1, 0, 0, 1]
])

pi = np.array([
    [3, 4, 2, 7, 6, 1, 5, 0],
    [0, 2, 7, 1, 4, 5, 3, 6],
    [5, 7, 2, 4, 1, 6, 3, 0],
    [7, 0, 4, 2, 3, 5, 6, 1],
    [7, 1, 5, 4, 0, 6, 3, 2]
])

i = 1  # 2. halmaz
j = 4  # 5. halmaz

n = 8  # Véletlen permutációk száma

# =========================================

# 1. Halmazok előállítása a mátrixból

A = set(np.where(C[:, i] == 1)[0])
B = set(np.where(C[:, j] == 1)[0])

# Jaccard-hasonlóság és távolság

similarity = len(A & B) / len(A | B)
distance = 1 - similarity

# 2. MinHash-lenyomatok
# Az órai vektorizált megoldás

m = np.where(
    C[None, :, :],
    pi[:, :, None],
    np.inf
)

m = np.min(m, axis=1)

# A két kiválasztott halmaz lenyomata

h_A = m[:, i]
h_B = m[:, j]

# Egyezések és különbségek száma

matches = np.sum(h_A == h_B)
mismatches = np.sum(h_A != h_B)

# 3. Várható értékek

expected_matches = n * similarity
expected_mismatches = n * distance

# Eredmények

print("A halmaz:", A)
print("B halmaz:", B)

print("Jaccard-hasonlóság:", similarity)
print("Jaccard-távolság:", distance)

print("MinHash-mátrix:\n", m)
print("A lenyomata:", h_A)
print("B lenyomata:", h_B)

print("Egyezések száma:", matches)
print("Különbségek száma:", mismatches)

print("Egyezések várható száma:", expected_matches)
print("Különbségek várható száma:", expected_mismatches)