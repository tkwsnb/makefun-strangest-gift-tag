from pathlib import Path

TAG_HEADER = "To: whoever hid my keys in 2019. From: the couch."
TAG_MESSAGE = "Merry Christmas; we are even now."
TEXT = " ".join((TAG_HEADER, TAG_MESSAGE))


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
