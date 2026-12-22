import os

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
