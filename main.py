from pathlib import Path

LINE = "Sorry, I spent the month's API budget overnight. The typo is fixed. It was in a comment."

if __name__ == "__main__":
    # The bounty allows one nonblank line of 1–140 characters and at most 20 words.
    if not (1 <= len(LINE) <= 140 and 1 <= len(LINE.split()) <= 20):
        raise SystemExit(1)
    if LINE.splitlines() != [LINE]:
        raise SystemExit(1)

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(LINE.encode("utf-8"))
