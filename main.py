#!/usr/bin/env python3
"""Fridge contingency entrypoint, cold-written in session."""
import os

LINE = (
    "At 12:13 a.m. I ate my sister's labeled dumplings, "
    "then left a five-star review on the empty container: would steal again, five stars."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
