"""The Product Photo Prompt Formula — make.fun bounty entry.

Writes one reusable fill-in AI image prompt formula plus one filled
example to /output/entry.txt. Entry is under 120 words.
"""

import os

FORMULA = (
    'Formula: "Studio product photo of [product: type, material, colour] '
    "on [surface], [colour] seamless backdrop, "
    "[key light: softbox/window, direction, diffusion], "
    "[angle: 45° front/flat-lay/eye-level], [lens: 85mm, f/8], centred, "
    "fills [70%] of frame, sharp label, [soft/hard] shadow, "
    "[one prop or none], [minimal/luxury/playful] e-commerce style, "
    'square crop, no hands, text, reflections, clutter."'
)

EXAMPLE = (
    'Example: "Studio product photo of a matte-black ceramic mug on pale oak, '
    "warm-white seamless backdrop, diffused softbox from left, "
    "45° front angle, 85mm f/8, centred, fills 70% of frame, sharp logo, "
    "soft shadow, one linen napkin, minimal e-commerce style, "
    'square crop, no hands, text, reflections, clutter."'
)

ENTRY = FORMULA + "\n" + EXAMPLE

# Bounty gate: formula + example together must stay under 120 words.
assert len(ENTRY.split()) < 120, f"entry too long: {len(ENTRY.split())} words"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
