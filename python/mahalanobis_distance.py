import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
x = np.array([1, 2, 0])
y = np.array([3, 0, 1])

Sigma = np.array([
    [2.0, 0.3, 0.2],
    [0.3, 1.5, 0.1],
    [0.2, 0.1, 1.2]
])
# ==============================

# Különbségvektor
diff = x - y

# Kovarianciamátrix pszeudoinverze
Sigma_inv = np.linalg.pinv(Sigma)

# Mahalanobis-távolság
distance_squared = diff.T @ Sigma_inv @ diff
distance = np.sqrt(distance_squared)

print("Különbségvektor:", diff)
print("Pszeudoinverz:\n", Sigma_inv)
print("Négyzetes távolság:", distance_squared)
print("Mahalanobis-távolság:", distance)
print(f"Kerekítve: {distance:.2f}")