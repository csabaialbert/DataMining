from collections import Counter

# ===== MÓDOSÍTANDÓ BEMENET =====
T = [
    [1, 3, 5],
    [1, 2, 3, 5],
    [2, 3, 4],
    [1, 2, 3, 4],
    [1, 3, 5, 6]
]

min_support = 3
target = 5  # Keresett termékazonosító
# ==============================

# 1. Globális termékgyakoriság
counts = Counter(
    item for t in T for item in set(t)
)

# 2. Gyakori termékek
frequent = {
    item for item, count in counts.items()
    if count >= min_support
}

# 3. Szűrés és rendezés
# Elsődleges: gyakoriság csökkenően
# Másodlagos: termékazonosító növekvően

T_sorted = [
    sorted(
        set(t) & frequent,
        key=lambda x: (-counts[x], x)
    )
    for t in T
]

# 4. FP-fa felépítése
root = {"count": 0, "children": {}}

for t in T_sorted:
    node = root

    for item in t:
        if item not in node["children"]:
            node["children"][item] = {
                "count": 0,
                "children": {}
            }

        node = node["children"][item]
        node["count"] += 1

# 5. Adott termékhez tartozó csúcsok száma
def count_nodes(node, target):
    total = 0

    for item, child in node["children"].items():
        if item == target:
            total += 1

        total += count_nodes(child, target)

    return total

# 6. Fa kiíratása
def print_tree(node, depth=0):
    for item, child in node["children"].items():
        print(
            "    " * depth
            + f"{item}: {child['count']}"
        )
        print_tree(child, depth + 1)

print("Globális gyakoriságok:", counts)
print("Rendezett tranzakciók:", T_sorted)

print("\nFP-fa:")
print("ROOT")
print_tree(root, 1)

print("\nKeresett csúcsok száma:",
      count_nodes(root, target))