import numpy as np

# ===== MÓDOSÍTANDÓ BEMENET =====
m = 10000       # Bloom-filter mérete bitben
n = 1000        # Beszúrt objektumok száma
threshold = 0.01  # Megengedett ráta (1%)
# ==============================

def false_positive_rate(m, n, k):
    return (1 - np.exp(-k * n / m)) ** k

# Legkisebb megfelelő hashfüggvényszám
for k in range(1, 1001):
    fpr = false_positive_rate(m, n, k)

    print(f"k = {k}, FPR = {fpr:.6f} ({fpr:.4%})")

    if fpr < threshold:
        print("Minimális hashfüggvényszám:", k)
        break
else:
    print("Nincs megfelelő érték a vizsgált tartományban.")