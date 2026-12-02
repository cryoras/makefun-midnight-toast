"""Write the fixed winning Midnight Toast recipe for the make.fun harness."""

from pathlib import Path
import os


ENTRY = (
    "Firelight Brownie Toast. Toast 1 slice of sandwich bread until golden at the edges. "
    "Stir 1 tbsp peanut butter with 1 tsp cocoa powder until smooth, then spread it on "
    "the hot toast. Drizzle 1 tsp honey and finish with a tiny pinch of cayenne. The "
    "peanut turns fudgy and bittersweet; honey gleams over the top, while cayenne leaves "
    "a slow, playful glow. Ready in 3 minutes—eat while the edges still crackle."
)


def main() -> None:
    # Keep the harness destination as the default; OUTPUT_DIR supports local verification.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
