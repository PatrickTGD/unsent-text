import os

# One sentence only, in a real texting voice: the apology that
# got rewritten so many times it needed an apology of its own.
LINE = (
    "I wasn't ignoring you, I just kept rewriting 'sorry' until "
    "the reply itself needed an apology."
)
LIMIT = 240


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= LIMIT:
        raise ValueError(f"line must be 1-{LIMIT} chars, one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
