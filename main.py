import os

TEXT = (
    "Boss, I set five alarms; past-me labelled them "
    "'ignore, future-you is strong.' Future-me woke two "
    "hours late, betrayed, sprinting in now."
)


def check_gate(text):
    words = text.split()
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(words) > 25:
        raise ValueError("excuse must stay within 25 words")
    return text


def main():
    text = check_gate(TEXT)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
