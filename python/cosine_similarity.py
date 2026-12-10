import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
X = np.array([
    [1, 2, 0, 1],
    [0, 1, 3, 2],
    [2, -1, 1, 0],
    [1, 0, 2, 2],
    [1, 2, 2, 1],
    [2, 1, 2, 2]
])

i = -2  # Utolsó előtti megfigyelés
j = -1  # Utolsó megfigyelés
# ==============================

x = X[i]
y = X[j]

dot = np.dot(x, y)

norm_x = np.linalg.norm(x)
norm_y = np.linalg.norm(y)

similarity = dot / (norm_x * norm_y)
distance = 1 - similarity

print("Első vektor:", x)
print("Második vektor:", y)
print("Skaláris szorzat:", dot)
print("Vektorok normája:", norm_x, norm_y)
print("Koszinusz-hasonlóság:", similarity)
print("Koszinusz-távolság:", distance)
print(f"Kerekítve: {similarity:.2f}")