from pathlib import Path

# A grandma text: she has escalated your absence to the church
# ladies, who now pray for you by name, out loud, every Wednesday.
LINE = (
    "I told the church ladies you're 'very busy' so now they pray "
    "for you by name, out loud, every Wednesday. Love, Grandma"
)


def main() -> None:
    if not 1 <= len(LINE) <= 120:
        raise ValueError("line must be 1 to 120 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "church ladies" not in LINE or "Wednesday" not in LINE:
        raise ValueError("the Wednesday escalation is the joke")
    if not LINE.endswith("Love, Grandma"):
        raise ValueError("grandma signs her texts")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
