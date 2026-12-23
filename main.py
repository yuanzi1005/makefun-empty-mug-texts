"""A 3 PM text message from an empty desk mug.

The entry is written to /output/entry.txt when that directory is
available, and always echoed to stdout.
"""

import os

ENTRY = (
    "It's 3 PM, I'm bone-dry, and you're sipping water like we "
    "never had a thing. Refill me before I tell the desk plant "
    "your secrets."
)


def main() -> None:
    # One line, the mug's own voice, at most 160 characters.
    assert len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)  # stdout mirrors entry.txt exactly


if __name__ == "__main__":
    main()
