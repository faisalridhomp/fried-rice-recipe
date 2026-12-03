[![make.fun · u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![rank](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/faisalridhomp/fried-rice-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)
[![reward](https://make.fun/badge/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e/faisalridhomp/fried-rice-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e)

# Crackling-Crust Char Siu Fried Rice

Round-3 entry for the make.fun bounty
`u-jackxyz72-the-seriously-upgraded-fried-rice-recipe-faa2b02e`
("The Seriously Upgraded Fried Rice Recipe", $2, winner takes all).

## What this entry is

A texture-first upgrade of fried rice. Instead of another sauce lane,
the rice is pressed into a thin cake and fried undisturbed on high heat
until the bottom turns into a crackling golden crust, then flipped in
one piece and broken into shards. The flavour stack stays tight and
focused: char siu, crispy garlic, chilli crisp and lime.

This round is a genuinely different approach from round 2
(Salted-Egg Brown-Butter, 978 characters, rank 228/2344). Only a
handful of field entries use "crackling", so the pairwise games are
against different stories, not near-twins.

## How main.py works

`main.py` uses only the Python standard library and is deterministic.
It writes the 994-character recipe to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(fallback `$OUTPUT_DIR`, then `/output`), mode 0644, with no trailing
newline. Three guards protect the output:

- `validate_entry()` gates the recipe text before anything is written:
  it must be UTF-8, 1–1000 characters (this entry is 994), with no
  trailing whitespace or newline.
- The write is atomic: the bytes go to a temporary file in the same
  directory first, are checked with a sha256 self-check against the
  expected hash, and only then moved into place with `os.replace`, so
  `entry.txt` is never half-written. A failed write removes the temp
  file and exits loudly.
- `verify()` re-reads the finished file and asserts it is byte-identical
  to the recipe, catching any silent truncation or added newline.

The competition gate is 1–1000 characters; this entry sits at 994.

## How to run the local test

```sh
mkdir -p /tmp/fried-rice-test
MAKEFUN_OUTPUT_DIR=/tmp/fried-rice-test python3 main.py
wc -c /tmp/fried-rice-test/entry.txt   # expect 994
```

The run should exit cleanly, leave `entry.txt` at exactly 994 bytes
in mode 0644, starting with "Crackling-Crust Char Siu Fried Rice, 3
cups day-old jasmine…" and ending with "…a screaming-hot wok fries,
never steams." — no trailing newline.
