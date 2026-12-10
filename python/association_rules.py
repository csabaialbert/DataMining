# ===== MÓDOSÍTANDÓ BEMENET =====
transactions = [
    {"milk", "bread"},
    {"milk", "bread"},
    {"milk", "bread"},
    {"milk", "eggs"},
    {"milk", "rice"},
    {"bread", "eggs"},
    {"eggs", "apples"},
    {"rice", "apples"},
    {"butter"},
    {"coffee"}
]

A = {"milk"}   # Szabály bal oldala
B = {"bread"}  # Szabály jobb oldala
# ==============================

N = len(transactions)

# Abszolút előfordulások száma
count_A = sum(A <= t for t in transactions)
count_B = sum(B <= t for t in transactions)
count_AB = sum((A | B) <= t for t in transactions)

# Relatív support
support_A = count_A / N
support_B = count_B / N
support_AB = count_AB / N

# Confidence (megbízhatóság)
confidence = support_AB / support_A

# Lift
lift = support_AB / (support_A * support_B)

# Várható együttes előfordulás
expected_count = N * support_A * support_B

# Leverage
leverage = support_AB - support_A * support_B

# Eredmények
print("Tranzakciók száma:", N)

print("A előfordulása:", count_A)
print("B előfordulása:", count_B)
print("A és B előfordulása:", count_AB)

print("Support A:", support_A)
print("Support B:", support_B)
print("Support A+B:", support_AB)

print("Confidence:", confidence)
print("Lift:", lift)
print("Várható előfordulás:", expected_count)
print("Leverage:", leverage)