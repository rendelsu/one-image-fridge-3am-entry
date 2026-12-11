import os
import shutil

os.umask(0o022)

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fridge.png")


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(SRC, "rb") as src:
        magic = src.read(8)
        if magic != b"\x89PNG\r\n\x1a\n":
            raise ValueError("fridge.png is not a valid PNG")
        src.seek(0)
        with open(dst, "wb") as out:
            shutil.copyfileobj(src, out)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
