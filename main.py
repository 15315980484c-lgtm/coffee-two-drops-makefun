"""Passive-aggressive coffee machine note entry for make.fun."""

import os

NOTE = (
    "Dearest colleague, thank you for leaving two whole drops of coffee. "
    "How generous! Next time, kindly brew a fresh pot so the rest of us "
    "may enjoy some too."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(NOTE)
    except OSError:
        # No beside-script fallback: /output/entry.txt is the only target.
        print(NOTE)


if __name__ == "__main__":
    main()
