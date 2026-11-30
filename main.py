"""One Word Monday — make.fun entry.

Writes exactly one word summing up the entrant's Monday to
/output/entry.txt: "Snooze" — the alarm, the bed, the five more minutes.
"""

WORD = "Snooze"


def validate(text):
    """The gate: UTF-8 text of 1 to 16 characters, not only whitespace,
    and a single token — exactly one word, nothing else."""
    if not isinstance(text, str):
        raise TypeError("entry must be str")
    if not (1 <= len(text) <= 16):
        raise ValueError("entry must be 1 to 16 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text.split()) != 1:
        raise ValueError("entry must be a single word")
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        raise ValueError("entry must not contain control characters")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.isalpha():
        raise ValueError("entry must be a single word of letters")
    return text


def main():
    entry = validate(WORD)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
