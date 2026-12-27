import os

LINE = (
    "Whisk 200g flour, 300ml buttermilk, yolk, 30g brown butter, "
    "½tsp soda, 1T sugar, salt; rest 10 min, fold in soft-peak white, "
    "fry medium till bubbles pop/edges set, flip once—tall, nutty, "
    "cloud-tender."
)


def main():
    # Self-check against the sealed gate before writing anything:
    # UTF-8 text, 1-200 characters, one non-blank line, one sentence.
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(LINE)}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("entry must be one non-blank line")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be a single sentence")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write so the judged file is never seen half-written.
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
