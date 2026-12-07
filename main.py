"""One Perfect Dish: Ayam Goreng Lengkuas.

Writes one concrete Indonesian recipe to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic: the same bytes on every run.
"""
import os
import sys

RECIPE = (
    "AYAM GORENG LENGKUAS \u2014 galangal fried chicken with a crackling spice crumble. "
    "Serves 4, 45 minutes.\n"
    "Paste: 100 g galangal, 5 garlic cloves, 3 candlenuts, 1 tsp turmeric, "
    "1 tsp ground coriander, 1 stalk lemongrass, 1 tsp salt. "
    "Chicken: 800 g chicken pieces. Simmer: 300 ml coconut water, 2 lime leaves.\n"
    "1. Pound the paste smooth, rub into the chicken, rest 15 min.\n"
    "2. Simmer chicken, paste and coconut water on medium 25 min, turning once, "
    "till the liquid dries and the chicken is cooked through.\n"
    "3. Heat 500 ml oil to 170\u00b0C. Fry the chicken 4 min a side till deep golden "
    "and the skin crackles.\n"
    "4. Fry the leftover spice bits 1 min till crisp and golden; scatter over the chicken.\n"
    "Serve at once with warm rice and sambal: juicy chicken under a shower of salty, "
    "fragrant, crunchy lengkuas.\n"
    "Tip: dry the chicken well before frying, or the spice bits steam instead of crisping."
)


def main() -> int:
    # Gate self-check: /output/entry.txt must be UTF-8 text of 1-1000 chars,
    # not only whitespace.
    if not (1 <= len(RECIPE) <= 1000) or not RECIPE.strip():
        raise SystemExit(f"gate self-check failed: {len(RECIPE)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = RECIPE.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    # Read-back verification: what was written is exactly the recipe.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        raise SystemExit("read-back mismatch")
    # Brief self-check: amounts, timings, heat and doneness cues present.
    for needle in ("100 g galangal", "800 g chicken", "300 ml coconut water",
                   "25 min", "170\u00b0C", "4 min a side", "deep golden",
                   "skin crackles", "crisp and golden"):
        if needle not in RECIPE:
            raise SystemExit(f"brief self-check failed: missing {needle!r}")
    print(f"wrote {path}: {len(RECIPE)} chars, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
