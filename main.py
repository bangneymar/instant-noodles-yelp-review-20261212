import os
from pathlib import Path

ENTRY = (
    '★★☆☆☆ Both stars are for my seasoning packet, torn open with his teeth '
    'at 2:04 a.m. while he whispered "last time" — reader, my siblings are '
    "still in that drawer."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
