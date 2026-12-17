"""Kitchen Perfumery: An Inspired-by Libre Recipe (make.fun entry).

Writes one text (gate: 1-800 UTF-8 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

ENTRY = "Kitchen Libre (inspired-by, original blend) — one 30 g bottle. Top: lavender oil 0.9 g, mandarin oil 0.6 g, blackcurrant bud absolute 0.2 g, petitgrain oil 0.4 g. Heart: lavender oil 0.7 g, orange blossom absolute 0.4 g, jasmine absolute 0.3 g. Base: musk (galaxolide) 0.5 g, vanilla absolute 0.3 g, cedarwood oil 0.4 g, ambergris accord 0.2 g. Carrier: perfumer's alcohol 25.1 g. Mix: weigh the base into a clean glass bottle, add heart then top, swirl gently, top up with alcohol, cap and shake 10 seconds. Macerate 14 days in a dark cupboard, shaking daily; rest 2 more days, then decant into a spray bottle. Safety: patch-test one spray on the inner elbow and wait 24 hours before wearing; stop if it itches or reddens."
MAX_CHARS = 800
REQUIRED = ['lavender', 'mandarin', 'blackcurrant', 'petitgrain', 'orange blossom', 'jasmine', 'musk', 'vanilla', 'cedar', 'ambergris', 'Macerate', 'patch-test']


def validate(entry: str) -> None:
    """Check the gate and the brief before anything is written."""
    assert entry.strip(), "entry must not be blank"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    # Gram weights in the recipe sum to the stated 30 g bottle
    # (top 2.1 + heart 1.4 + base 1.4 + carrier 25.1 = 30.0).
    assert "one 30 g bottle" in entry and "25.1 g" in entry
    assert "\n" not in entry, "entry must be exactly one line"
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars > {MAX_CHARS}"
    for term in REQUIRED:
        assert term in entry, f"missing on-brief term: {term}"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back: the grader must see exactly the validated text, mode 0644.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY
    assert os.stat(path).st_mode & 0o777 == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
