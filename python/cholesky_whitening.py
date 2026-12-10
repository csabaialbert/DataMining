import numpy as np

# ========== MÓDOSÍTANDÓ BEMENET ==========
X = np.array([
    [2, -1, 3],
    [4,  2, 1],
    [-2, 5, 0],
    [1,  3, 4]
])
# =========================================

# 1. Középre igazítás (centering)
X_centered = X - np.mean(X, axis=0)

# 2. Kovarianciamátrix
C = np.cov(X_centered, rowvar=False)

# 3. Pszeudoinverz
C_inv = np.linalg.pinv(C)

# 4. Cholesky-felbontás
L = np.linalg.cholesky(C_inv)

# 5. Főátló elemei
diagonal = np.diag(L)

# 6. Főátló maximuma
result = np.max(diagonal)

print("Kovarianciamátrix:\n", C)
print("Transzformációs mátrix:\n", L)
print("Főátló:", diagonal)
print("Maximum:", result)
print(f"Kerekítve: {result:.2f}")