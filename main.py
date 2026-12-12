import os

LINE = "TIP: The progress bar is not slow. It is waiting for your meeting to end so it can finish in four seconds."


def main():
    text = LINE.strip()
    if len(text) == 0 or len(text) > 160:
        raise ValueError("loading tip length is out of range")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
