import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
X = np.array([
    [ 2,  0, -1],
    [ 1, -2,  0],
    [-1,  1,  2],
    [ 0,  2, -1],
    [ 2, -1,  1],
    [-2,  0, -2]
])

i = 2  # Keresett sor Python szerinti indexe
# ==============================

# Redukált SVD-felbontás
U, S, Vt = np.linalg.svd(X, full_matrices=False)

# Keresett sor
row = U[i]

# Abszolút értékek összege
result = np.sum(np.abs(row))

print("U mátrix:\n", U)
print("Szinguláris értékek:", S)
print("Vt mátrix:\n", Vt)

print("Keresett sor:", row)
print("Abszolút értékek:", np.abs(row))
print("Eredmény:", result)
print(f"Kerekítve: {result:.2f}")