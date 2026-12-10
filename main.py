"""Your Mom's Most Repeated Line - make.fun entry.

Writes the entry line to /output/entry.txt (stdlib only).
"""

import os

ENTRY = "I did not kill my mother, so you will not kill me."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
