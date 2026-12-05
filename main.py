"""Indonesia in One Line — make.fun bounty entry.

Writes a single 218-character line promoting Indonesia to
/output/entry.txt.
"""

ENTRY = (
    "At sunrise on Ijen, blue fire licks the crater while sulfur miners "
    "climb through the smoke — then the lake turns turquoise and you "
    "understand why no photo ever does Indonesia justice. "
    "Come see it before the world does."
)

if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
