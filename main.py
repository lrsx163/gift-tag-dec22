import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 120 characters.
# This tag is 116 characters, with no trailing newline.
ENTRY = (
    "To: Grandma \u2014 open alone. Hearing aids. "
    "We know you heard every word of Dad's Christmas toast. "
    "Love, us, pretending."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
