"""One-line pancake recipe entry for make.fun.

Writes the single recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no model calls.
"""

import os

ENTRY = (
    "Mix 240g flour, 3 tsp baking powder, 15g sugar, 1/2 tsp salt, "
    "300ml buttermilk, 2 yolks, 30ml oil; rest 10 min, fold in "
    "soft-whipped whites, fry medium-low till bubbles pop, edges matte, "
    "flip 30 sec."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
