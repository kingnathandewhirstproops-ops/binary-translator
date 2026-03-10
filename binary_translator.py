# binary_translator.py
# English text <-> binary (8-bit, space-separated)
# Supports interactive mode and file-based mode.

import argparse
from pathlib import Path


def text_to_binary(text: str) -> str:
    return " ".join(format(ord(ch), "08b") for ch in text)


def binary_to_text(binary_str: str) -> str:
    chars = []
    for chunk in binary_str.split():
        if not all(c in "01" for c in chunk):
            raise ValueError(f"Invalid binary chunk: {chunk}")
        if len(chunk) != 8:
            raise ValueError(f"Chunk must be 8 bits long, got {len(chunk)} bits: {chunk}")
        chars.append(chr(int(chunk, 2)))
    return "".join(chars)


def run_cli():
    print("Binary Translator Tool")
    print("1. Text to Binary")
    print("2. Binary to Text")
    choice = input("Choose (1 or 2): ").strip()

    if choice == "1":
        text = input("Enter English text: ")
        result = text_to_binary(text)
        print("Binary:", result)
    elif choice == "2":
        bin_str = input("Enter binary (8-bit bytes, space-separated): ")
        try:
            result = binary_to_text(bin_str)
            print("Text:", result)
        except ValueError as e:
            print("Error:", e)
    else:
        print("Invalid choice.")


def run_file_mode(args: argparse.Namespace):
    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    data = input_path.read_text(encoding="utf-8")

    if args.mode == "t2b":
        result = text_to_binary(data)
    else:  # b2t
        result = binary_to_text(data)

    output_path.write_text(result, encoding="utf-8")
    print(f"Written result to {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="English text <-> binary translator (8-bit ASCII style)."
    )
    parser.add_argument(
        "--mode",
        choices=["t2b", "b2t"],
        help="t2b = text to binary, b2t = binary to text (file mode only).",
    )
    parser.add_argument("--input", help="Input file path (file mode).")
    parser.add_argument("--output", help="Output file path (file mode).")

    args = parser.parse_args()

    if args.mode and args.input and args.output:
        run_file_mode(args)
    else:
        run_cli()


if __name__ == "__main__":
    main()
