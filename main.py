"""One-line pancake recipe entry for make.fun.

Writes the single recipe line to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt.
Deterministic: no randomness, no clock, no network, no model calls.
"""

import os

# The line is built from named segments so its recipe logic stays readable:
#   DRY            240g flour with 3 tsp baking powder (the leavening),
#                  plus sugar and salt for flavour.
#   WET            300ml buttermilk against that flour is the ratio that
#                  keeps the batter thick enough to hold its shape; yolks
#                  enrich it and the oil keeps the crumb tender.
#   REST_AND_TRICK A 10-minute rest hydrates the flour; the whites are
#                  whipped soft and folded in only after the rest, so the
#                  foam survives to lift the pancakes instead of dying in
#                  the bowl -- that ordering is the trick.
#   FRY_AND_FLIP   Medium-low heat, then the visual flip cue: bubbles
#                  popping on top with matte (set) edges. The second side
#                  needs just 30 seconds.
DRY = "Mix 240g flour, 3 tsp baking powder, 15g sugar, 1/2 tsp salt, "
WET = "300ml buttermilk, 2 yolks, 30ml oil; "
REST_AND_TRICK = "rest 10 min, fold in soft-whipped whites, "
FRY_AND_FLIP = "fry medium-low till bubbles pop, edges matte, flip 30 sec."

ENTRY = DRY + WET + REST_AND_TRICK + FRY_AND_FLIP

MAX_ENTRY_CHARS = 200


def validate_entry(entry: str) -> None:
    """Guard the bounty rules: exactly one line, at most 200 characters.

    Failing loudly here beats silently writing an entry the judges would
    reject for length or a stray newline.
    """
    if not entry or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single non-empty line")
    if len(entry) > MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the "
            f"{MAX_ENTRY_CHARS}-character limit"
        )


def main() -> None:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
