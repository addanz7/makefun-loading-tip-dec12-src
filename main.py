import os

ENTRY = "Tip: Save often. Life has no autosave, but rent respawns monthly whether you're ready or not."


def main():
    assert "\n" not in ENTRY and len(ENTRY.split()) <= 25, "entry must be one line of at most 25 words"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
