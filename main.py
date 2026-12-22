"""One line spoken by the Christmas tree itself on Christmas morning."""

MAX_CHARS = 200

LINE = (
    "Since December 1st I've held your crooked star, forty baubles and the "
    "cat on an empty water bowl — so forgive me if at 6 a.m. I don't sparkle "
    "while you bury my skirt in wrapping paper."
)


def main() -> None:
    # The brief allows exactly one line of at most 200 characters.
    assert "\n" not in LINE, "complaint must be a single line"
    assert len(LINE) <= MAX_CHARS, f"complaint is {len(LINE)} chars, over {MAX_CHARS}"
    print(LINE)


if __name__ == "__main__":
    main()
