from pathlib import Path

# A grandma text: sweet on the surface, guilt with a deadline
# underneath, signed like a letter.
LINE = (
    "Dear, I put your photo on the fridge so the leftovers "
    "know who they're waiting for. Come eat. Love, Grandma"
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "Grandma" not in LINE:
        raise ValueError("grandma signs her texts")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
