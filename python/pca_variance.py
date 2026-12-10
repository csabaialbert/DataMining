import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
variances = np.array([12, 6, 3, 2])
k = 2  # Megtartott főkomponensek száma
# ==============================

# Csökkenő sorrendbe rendezés
variances = np.sort(variances)[::-1]

# Teljes variancia
total = np.sum(variances)

# Megtartott variancia
retained = np.sum(variances[:k])

# Megmagyarázott variancia aránya
ratio = retained / total

print("Teljes variancia:", total)
print("Megtartott variancia:", retained)
print("Megmagyarázott variancia:", ratio)
print(f"Megmagyarázott variancia: {ratio:.2%}")
print(f"Elveszített variancia: {1-ratio:.2%}")