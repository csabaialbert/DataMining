from collections import Counter
from itertools import combinations

# ===== MÓDOSÍTANDÓ BEMENET =====
T = [
    [1, 3, 5],
    [1, 2, 3, 5],
    [2, 3, 4],
    [1, 2, 3, 4],
    [1, 3, 5, 6]
]

min_support = 3
num_buckets = 5

def h(x, y):
    return (x + 2*y) % num_buckets
# ==============================

# 1. Egyedi termékek gyakorisága
item_counts = Counter(
    item for t in T for item in set(t)
)

# 2. Gyakori termékek kiválasztása
frequent_items = {
    item for item, count in item_counts.items()
    if count >= min_support
}

# 3. Tranzakciók szűrése és rendezése
T_filtered = [
    sorted(set(t) & frequent_items)
    for t in T
]

# 4. Bucketek inicializálása
buckets = [0] * num_buckets

# 5. Termékpárok hash-elése
pair_counts = Counter()

for t in T_filtered:
    for x, y in combinations(t, 2):
        bucket = h(x, y)
        buckets[bucket] += 1
        pair_counts[(x, y)] += 1

# 6. Bitvektor előállítása
bits = [
    int(count >= min_support)
    for count in buckets
]

# 7. Eredmények
print("Termékgyakoriságok:", item_counts)
print("Gyakori termékek:", frequent_items)
print("Szűrt tranzakciók:", T_filtered)
print("Párok gyakorisága:", pair_counts)
print("Bucketek gyakorisága:", buckets)
print("Bitvektor:", bits)

print("Válasz:", "".join(map(str, bits)))