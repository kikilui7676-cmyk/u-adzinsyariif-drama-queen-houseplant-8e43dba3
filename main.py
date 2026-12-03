import os

ENTRY = "My last words, day 14: tell the spider I loved him, tell the cactus I forgive him, and tell my owner the watering can was RIGHT THERE."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
