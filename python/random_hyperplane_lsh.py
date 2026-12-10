# ===== MÓDOSÍTANDÓ BEMENET =====
n = 18       # Sketch-hash vektor hossza
theta = 120  # Bezárt szög fokban
# ==============================

# Egyezés valószínűsége
p_match = 1 - theta / 180

# Különbözőség valószínűsége
p_diff = theta / 180

# Várható értékek
expected_matches = n * p_match
expected_differences = n * p_diff

print("Egyezés valószínűsége:", p_match)
print("Különbözőség valószínűsége:", p_diff)

print("Várható egyezések:", expected_matches)
print("Várható különbségek:", expected_differences)