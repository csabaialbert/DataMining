import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
X1 = np.array([
    [1, 2, 0],
    [3, 0, 2],
    [2, 1, 1],
    [2, 1, 1]
])

X2 = np.array([
    [4, 3, 2],
    [6, 1, 4],
    [5, 2, 3],
    [5, 2, 3]
])

i = 0  # Keresett koordináta indexe
# ==============================

# Teljes adathalmaz összeállítása
X = np.vstack([X1, X2])

# Osztályok középpontjai
mu1 = X1.mean(axis=0)
mu2 = X2.mean(axis=0)

# Teljes adathalmaz középpontja
mu = X.mean(axis=0)

# Középpontok euklideszi távolsága
distance = np.linalg.norm(mu1 - mu2)

print("Első osztály középpontja:", mu1)
print("Második osztály középpontja:", mu2)
print("Teljes adathalmaz középpontja:", mu)

print("Keresett koordináta:", mu[i])
print("Euklideszi távolság:", distance)