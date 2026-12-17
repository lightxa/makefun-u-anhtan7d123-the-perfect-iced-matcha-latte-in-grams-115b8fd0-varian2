"""Iced matcha latte recipe entry, written to /output/entry.txt."""

from pathlib import Path

ENTRY = """Iced Matcha Latte (one glass)
1. Sift 5 g ceremonial matcha into a bowl. Add 15 g of 70 g water at 80°C and whisk to a smooth paste.
2. Pour in the rest of the water; whisk in quick W strokes for 20 seconds until lightly foamy.
3. Fill a glass with 120 g ice, then add 160 g cold milk and 12 g agave syrup.
4. Pour the matcha slowly over the ice so it floats as a green layer. Stir before sipping.
Tip: 5 g matcha to 230 g liquid keeps it vivid, never milky or bitter."""


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 500:
        raise ValueError(f"entry length {len(text)} outside 1..500")
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(text, encoding="utf-8")
    except OSError:
        Path(__file__).resolve().parent.joinpath("entry.txt").write_text(
            text, encoding="utf-8"
        )


if __name__ == "__main__":
    main()
