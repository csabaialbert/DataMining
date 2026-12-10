# ===== MÓDOSÍTANDÓ BEMENET =====
d1, d2, p1, p2 = 0.40, 0.60, 0.70, 0.30

r = 3  # Hashfüggvények száma
# ==============================

# AND konstrukció
p1_and = p1 ** r
p2_and = p2 ** r

# OR konstrukció
p1_or = 1 - (1 - p1) ** r
p2_or = 1 - (1 - p2) ** r

print("AND konstrukció:")
print("P1:", p1_and)
print("P2:", p2_and)

print("OR konstrukció:")
print("P1:", p1_or)
print("P2:", p2_or)