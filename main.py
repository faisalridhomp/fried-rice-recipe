#!/usr/bin/env python3
"""Salted-Egg Brown-Butter Fried Rice (round 2 rebuild).

Writes the recipe text to /output/entry.txt (MAKEFUN_OUTPUT_DIR if set,
else OUTPUT_DIR, else /output). Stdlib only; deterministic.
"""

import os

ENTRY = (
    "Salted-Egg Brown-Butter Fried Rice, 3 cups day-old jasmine rice, 2 "
    "salted duck egg yolks, 40g butter, 10 curry leaves, 2 eggs, 100g "
    "prawns, 3 garlic cloves, 2 spring onions, 1 tsp chilli flakes, 1 tsp "
    "fish sauce, 1 lime. Sauce: mash the yolks with 1 tbsp hot water and "
    "the fish sauce into a golden paste. Melt butter on medium 2 min until "
    "nutty brown, fry curry leaves 20 s until crisp, lift out. Fry garlic "
    "30 s on high, add prawns 2 min until pink. Push aside, scramble the "
    "eggs 30 s. Add rice, press flat, fry 2 min undisturbed on high until "
    "crisp, toss 1 min. Off the heat, stir in the salted-egg paste, toss 1 "
    "min until every grain turns gold. Fold in curry leaves, spring onions, "
    "chilli flakes, squeeze lime over. Serve: rich, salty, fragrant, every "
    "grain coated gold. Variations: swap prawns for chicken or tofu; add "
    "sweetcorn for sweetness. Tips: day-old rice, cold from the fridge; "
    "brown the butter, never burn it; keep the wok very hot so the rice "
    "fries, never steams."
)


def verify(path: str) -> None:
    """Re-read the written file and assert it is byte-identical to ENTRY.

    Checks the exact byte length and rejects any trailing newline or
    whitespace, so a silent write truncation or an added newline is
    caught here instead of at grading time.
    """
    with open(path, "rb") as fh:
        data = fh.read()
    expected = ENTRY.encode("utf-8")
    if len(data) != len(expected):
        raise SystemExit(
            f"verification failed: {path} is {len(data)} bytes, "
            f"expected {len(expected)}"
        )
    if data != expected:
        raise SystemExit(f"verification failed: {path} differs from ENTRY")
    if data != data.rstrip() or data.endswith(b"\n"):
        raise SystemExit(
            f"verification failed: {path} has trailing whitespace/newline"
        )


def resolve_out_dir() -> str:
    """Resolve and validate the output directory.

    Errors clearly when no output env var is set, when the directory
    cannot be created, or when it is not writable — instead of failing
    later at the write with a confusing traceback.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR"
    )
    if not out_dir:
        raise SystemExit(
            "no output directory: set MAKEFUN_OUTPUT_DIR (or OUTPUT_DIR)"
        )
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        raise SystemExit(f"cannot create output dir {out_dir}: {exc}") from exc
    if not os.path.isdir(out_dir):
        raise SystemExit(f"output path is not a directory: {out_dir}")
    if not os.access(out_dir, os.W_OK):
        raise SystemExit(f"output dir is not writable: {out_dir}")
    return out_dir


def main() -> None:
    out_dir = resolve_out_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    verify(path)


if __name__ == "__main__":
    main()
