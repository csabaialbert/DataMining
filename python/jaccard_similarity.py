# ===== MÓDOSÍTANDÓ BEMENET =====
A = {0, 1, 2, 4}
B = {1, 2, 3, 4}
# ==============================

intersection = A & B
union = A | B

similarity = len(intersection) / len(union)
distance = 1 - similarity

print("Metszet:", intersection)
print("Unió:", union)
print(f"Jaccard-hasonlóság: {similarity:.2f}")
print(f"Jaccard-távolság: {distance:.2f}")