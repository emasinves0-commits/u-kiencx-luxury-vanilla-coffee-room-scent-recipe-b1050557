#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe — writes the recipe to /output/entry.txt.

Deterministic: the recipe is a fixed multi-line text; the program only
validates it against the RULES gate (1-800 UTF-8 characters, not only
white space) and writes it with no trailing newline.
"""
import os

ENTRY_LINES = [
    "Cracked-Bean Vanilla Jar, Two Ways (100g, room only)",
    "You need: 60g whole coffee beans; 24g vanilla sugar; 10g cocoa nibs; 4g dried orange peel; 2g flaky salt; 1 vanilla pod.",
    "1. Crack beans once (rolling pin): halves, never powder, so coffee perfumes slowly, never bitter. Split pod, scrape seeds into sugar, snip husk to 1cm.",
    "2. Layer all in a 250ml jar; seal 48 hours, shake 10 seconds daily. Open daily for soft dry scent; shake to refresh. Lasts 4 weeks.",
    "3. For guests: 20g blend + 500ml water, small pan, lowest heat 20 minutes — lazy steam, never a boil, never boil dry. Bedroom: half both, same timing.",
    "Scent: warm espresso softened by creamy vanilla, cocoa beneath, orange on top — tiramisu's first spoonful. Coffee:vanilla sugar locked 5:2; neither shouts. Never on skin.",
]

MAX_CHARS = 800


def build_entry():
    return "\n".join(ENTRY_LINES)


BLEND_GRAMS = {"coffee beans": 60, "vanilla sugar": 24, "cocoa nibs": 10,
               "orange peel": 4, "flaky salt": 2}


def validate_entry(text):
    assert 1 <= len(text) <= MAX_CHARS, f"entry length {len(text)} out of gate range"
    assert text.strip(), "entry is whitespace only"
    assert "vanilla" in text.lower() and "coffee" in text.lower()
    # The jar is sold as 100g with coffee:vanilla sugar locked at 5:2;
    # fail loudly if a future edit breaks either promise.
    assert sum(BLEND_GRAMS.values()) == 100
    assert BLEND_GRAMS["coffee beans"] * 2 == BLEND_GRAMS["vanilla sugar"] * 5


def main():
    text = build_entry()
    validate_entry(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
