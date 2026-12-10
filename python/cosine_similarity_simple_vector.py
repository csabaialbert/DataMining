import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
x = np.array([0.2, -0.1, 0.3, 0.4])
y = np.array([-0.1, 0.2, 0.4, 0.1])
# ==============================

similarity = np.dot(x, y) / (
    np.linalg.norm(x) * np.linalg.norm(y)
)

print("Koszinusz-hasonlóság:", similarity)
print("Koszinusz-távolság:", 1 - similarity)
print(f"Kerekítve: {similarity:.2f}")