import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
X = np.array([
    [ 1, -2,  1],
    [ 2,  0, -1],
    [-1,  1,  0],
    [ 0,  2,  2],
    [-2, -1,  1],
    [ 1,  1, -2]
])

k = 2  # Megtartott főkomponensek száma
i = 4  # Keresett megfigyelés indexe
# ==============================

# 1. Centralizálás
X_centered = X - X.mean(axis=0)

# 2. Kovarianciamátrix
C = np.cov(X_centered, rowvar=False)

# 3. Sajátértékek és sajátvektorok
eigenvalues, eigenvectors = np.linalg.eigh(C)

# 4. Csökkenő sorrendbe rendezés
idx = np.argsort(eigenvalues)[::-1]

eigenvalues = eigenvalues[idx]
eigenvectors = eigenvectors[:, idx]

# 5. A k legfontosabb sajátvektor
W = eigenvectors[:, :k]

# 6. Vetítés a PCA-térbe
X_pca = X_centered @ W

# 7. Távolság az origótól
distance = np.linalg.norm(X_pca[i])

# Eredmények
print("Centralizált mátrix:\n", X_centered)
print("Kovarianciamátrix:\n", C)
print("Sajátértékek:", eigenvalues)
print("Sajátvektorok:\n", eigenvectors)
print("PCA-transzformált mátrix:\n", X_pca)

print("Keresett vektor:", X_pca[i])
print("Távolság:", distance)
print(f"Kerekítve: {distance:.2f}")

# Kiegészítés: megmagyarázott variancia
ratio = eigenvalues[:k].sum() / eigenvalues.sum()
print(f"Megmagyarázott variancia: {ratio:.2%}")