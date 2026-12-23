import os

# One sentence only, in a real texting voice: the apology that
# got rewritten so many times it needed an apology of its own.
LINE = (
    "I wasn't ignoring you, I just kept rewriting 'sorry' until "
    "the reply itself needed an apology."
)
LIMIT = 240
OUTPUT_PATH = "/output/entry.txt"


def validate_line(line):
    # Exactly one sentence: a single full stop, at the very end.
    if "\n" in line or "\r" in line:
        raise ValueError("text must be one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"text must be 1-{LIMIT} chars")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("text must be one sentence")
    return line


def main():
    validate_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
