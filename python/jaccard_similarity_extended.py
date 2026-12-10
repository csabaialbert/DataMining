import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
A = {0, 2, 4}
X = [{0, 2}, {1, 3}, {0, 2, 4, 5}, {2, 5}]
# ==============================

def jaccard(a, b):
    return len(a & b) / len(a | b) if a | b else 1.0

# Hasonlóságok kiszámítása
similarities = np.array([jaccard(A, B) for B in X])

# Távolságok kiszámítása
distances = 1 - similarities

print("Hasonlóságok:", similarities)
print("Távolságok:", distances)

# Legkevésbé hasonló
print("Legtávolabbi index:", np.argmin(similarities))

# Leginkább hasonló
print("Legközelebbi index:", np.argmax(similarities))