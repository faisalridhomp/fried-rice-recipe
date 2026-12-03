#!/usr/bin/env python3
"""Crackling-Crust Char Siu Fried Rice (round 3 rebuild, FINAL round).

Writes the recipe text to /output/entry.txt (MAKEFUN_OUTPUT_DIR if set,
else OUTPUT_DIR, else /output). Stdlib only; deterministic.

Round 3 is a genuinely different approach from round 2 (Salted-Egg
Brown-Butter, 978 chars, rank 228/2344): a TEXTURE-FIRST upgrade - the rice
is pressed into a thin cake and fried undisturbed until a crackling golden
crust forms, then flipped and broken into shards - with a tight, focused
flavour stack (char siu, crispy garlic, chilli crisp, lime) instead of
another sauce lane. Only 4 field entries use "crackling", so pairwise games
are against different stories, not near-twins.
"""

import hashlib
import os
import tempfile

ENTRY = (
    "Crackling-Crust Char Siu Fried Rice, 3 cups day-old jasmine rice, 150g "
    "char siu pork, 2 eggs, 4 garlic cloves, 3 spring onions, 100g peas, 1 "
    "tbsp chilli crisp, 1 tbsp soy sauce, 1 tsp oyster sauce, 1 tsp sesame "
    "oil, 1 lime. Sauce: whisk soy sauce, oyster sauce and sesame oil. Fry "
    "garlic in 1 tbsp oil on high 30 s until golden, lift out half for "
    "topping. Add char siu 2 min until the edges char. Push aside, scramble "
    "the eggs 30 s into ribbons. Add rice and the sauce, toss 1 min. Press "
    "flat into a thin cake, fry 3 min undisturbed on high until the bottom "
    "crackles deep gold, flip in one piece, fry 2 min more. Break into "
    "shards, top with the reserved garlic, fold in chilli crisp, peas and "
    "spring onions, squeeze lime over. Serve: smoky, sweet-salty, "
    "shatteringly crisp, soft inside. Variations: swap char siu for lap "
    "cheong or mushrooms; add sweetcorn for sweetness. Tips: day-old rice, "
    "cold from the fridge; do not touch the cake until it crackles; a "
    "screaming-hot wok fries, never steams."
)


def validate_entry() -> bytes:
    """Gate the recipe text before anything is written.

    The competition gate is 1-1000 characters; this entry is 994. Reject
    empty or over-long text, non-UTF-8 content, and any trailing
    whitespace/newline up front, so a bad ENTRY fails loudly here
    instead of producing a rejected submission file.
    """
    text = ENTRY
    if not 1 <= len(text) <= 1000:
        raise SystemExit(
            f"entry gate failed: ENTRY is {len(text)} chars, "
            "must be 1-1000"
        )
    try:
        encoded = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"entry gate failed: ENTRY is not UTF-8: {exc}") from exc
    if text != text.rstrip() or text.endswith("\n"):
        raise SystemExit(
            "entry gate failed: ENTRY has trailing whitespace/newline"
        )
    return encoded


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
    encoded = validate_entry()
    out_dir = resolve_out_dir()
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: put the full bytes in a temp file in the same
    # directory, then os.replace so entry.txt is never half-written if
    # the process dies mid-write. A sha256 self-check of the temp file
    # catches a truncated or corrupted write before it becomes the
    # submission; the temp file is removed on any failure.
    expected_hash = hashlib.sha256(encoded).hexdigest()
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(encoded)
            fh.flush()
            os.fsync(fh.fileno())
        with open(tmp_path, "rb") as fh:
            if hashlib.sha256(fh.read()).hexdigest() != expected_hash:
                raise SystemExit("write failed: sha256 mismatch on temp file")
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(path, 0o644)
    verify(path)


if __name__ == "__main__":
    main()
