"""Print a few read-only facts about one file."""
import argparse
import hashlib
from pathlib import Path

SIGNATURES = {
    b"\x89PNG\r\n\x1a\n": "PNG image",
    b"%PDF-": "PDF document",
    b"PK\x03\x04": "ZIP archive or related format",
    b"\xff\xd8\xff": "JPEG image",
}


def inspect_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as file:
        first_bytes = file.read(16)
        digest.update(first_bytes)
        for block in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(block)
    kind = next((name for signature, name in SIGNATURES.items()
                 if first_bytes.startswith(signature)), "Unknown signature")
    return path.stat().st_size, digest.hexdigest(), first_bytes.hex(" "), kind


def main():
    parser = argparse.ArgumentParser(description="Read-only first look at a file.")
    parser.add_argument("path", type=Path, help="file to inspect")
    args = parser.parse_args()
    if not args.path.is_file():
        parser.error("please give the path to a file that exists")
    size, digest, first_bytes, kind = inspect_file(args.path)
    print(f"File: {args.path}")
    print(f"Size: {size} bytes")
    print(f"SHA-256: {digest}")
    print(f"First bytes: {first_bytes or '(empty file)'}")
    print(f"Signature guess: {kind}")
    print("The input file was only read, not changed.")


if __name__ == "__main__":
    main()