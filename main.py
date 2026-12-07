import os

ENTRY = """On the morning train out of Yogyakarta, the stranger beside you will split her oranges and point out her village as it passes, and Indonesia will stop feeling like a place you visit."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        _probe = os.path.join(out_dir, ".probe")
        with open(_probe, "w", encoding="utf-8") as _pf:
            _pf.write("")
        os.remove(_probe)
    except OSError:
        out_dir = os.getcwd()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
