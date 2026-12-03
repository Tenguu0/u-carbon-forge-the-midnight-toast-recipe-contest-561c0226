#!/usr/bin/env python3
"""Midnight Toast Recipe Contest entry.

Writes the recipe to /output/entry.txt. Deterministic: same bytes every run.
Python 3, standard library only, no network, no secrets.
"""
import os

RECIPE = """MIDNIGHT CRÈME BRÛLÉE TOAST
Toast 1 thick slice of white bread until golden. Butter it edge to edge with 1 tbsp salted butter, then dust with 1 tbsp brown sugar, a pinch of cinnamon and 2 drops of vanilla. Slide under a hot grill for 60–90 seconds until the sugar bubbles into a crackling amber glass. Rest 30 seconds, then bite: shattering caramel, warm cinnamon butter pooling into the crumb, the toast still crisp beneath. Three minutes, one slice, and only the knife to wash.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
