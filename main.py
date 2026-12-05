"""Indonesia in One Line — make.fun bounty entry.

Writes a single line promoting Indonesia to /output/entry.txt.
The line is built from three named parts — dawn scene, turning point,
and call to visit — and must stay within the 280-character gate.
"""

MAX_CHARS = 280

DAWN = (
    "At sunrise on Ijen, blue fire licks the crater while sulfur miners "
    "climb through the smoke"
)

TURN = (
    "then the lake turns turquoise and you understand why no photo "
    "ever does Indonesia justice."
)

CALL = "Come see it before the world does."

ENTRY = f"{DAWN} — {TURN} {CALL}"


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS, (
        f"entry must be 1-{MAX_CHARS} chars, got {len(ENTRY)}"
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
