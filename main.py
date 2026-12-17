import os

TEXT = (
    "Libre-inspired kitchen perfume (100 g total)\n"
    "Ingredients: 78 g perfumer's alcohol, 6 g lavender oil, "
    "5 g orange blossom absolute, 4 g vanilla extract, 3 g bergamot oil, "
    "2 g cedarwood oil, 2 g distilled water.\n"
    "Method: Add oils and vanilla to alcohol in a clean glass bottle "
    "and swirl. Add water drop by drop, seal, and label with the date. "
    "Macerate 14 days in a dark cupboard, shaking gently daily. Chill "
    "24 hours, filter through a coffee filter into a spray bottle, then "
    "rest 48 hours before use.\n"
    "Safety: Patch-test on your inner elbow and wait 24 hours. Avoid "
    "broken skin, eyes, and flames; store cool and dark, and stop if "
    "irritation occurs. Inspired by, "
    "not affiliated with, the original."
)


def main():
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert 78 + 6 + 5 + 4 + 3 + 2 + 2 == 100
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    print(len(TEXT), oct(os.stat(path).st_mode & 0o777), path)
    print(TEXT)


if __name__ == "__main__":
    main()
