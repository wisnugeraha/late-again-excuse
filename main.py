"""Late Again: Funniest One-Line Excuse — make.fun entry.

Writes a single original one-line excuse for being late to work
to /output/entry.txt (falling back to a local entry.txt).
Deadpan delivery: a lift breakdown, plus a waiver nobody asked for.
"""

ENTRY = "Sorry I'm late — the lift broke down between floors, and the engineer made me sign a waiver promising never to press all the buttons again."
MAX_CHARS = 159

assert 1 <= len(ENTRY) <= MAX_CHARS
assert ENTRY.strip() == ENTRY

try:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

print(ENTRY)
