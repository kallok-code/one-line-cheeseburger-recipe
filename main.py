"""make.fun entry: one-line McDonald's-style cheeseburger recipe (<=160 chars)."""
import os
from pathlib import Path

RECIPE = (
    "Patty 2 mm onion dice pressed in, hard sear 2 min, flip, cheese, cover; "
    "bun heated 30 sec on griddle; ketchup, mustard, 2 pickles, no lettuce."
)


def dump(out_path: Path) -> int:
    out_path.write_text(RECIPE, encoding="utf-8")
    return len(RECIPE)


if __name__ == "__main__":
    base = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    base.mkdir(parents=True, exist_ok=True)
    n = dump(base / "entry.txt")
    assert 1 <= n <= 160 and "\n" not in RECIPE
    print(f"recipe written ({n} chars)")
