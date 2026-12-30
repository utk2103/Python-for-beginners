"""Caesar cipher encode/decode demo.

Learning exercise only: a Caesar cipher is not secure encryption.
"""

import argparse


def shift_text(text, shift):
    """Shift letters by `shift`, preserving case and other characters."""
    result = []
    for char in text:
        if "a" <= char <= "z":
            result.append(chr((ord(char) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= char <= "Z":
            result.append(chr((ord(char) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(char)
    return "".join(result)


def encode(text, shift):
    return shift_text(text, shift)


def decode(text, shift):
    return shift_text(text, -shift)


def main():
    parser = argparse.ArgumentParser(description="Encode or decode text with a Caesar cipher.")
    parser.add_argument("mode", choices=["encode", "decode"])
    parser.add_argument("text")
    parser.add_argument("--shift", type=int, default=3)
    parser.add_argument("--brute-force", action="store_true",
                        help="On decode, print all 25 candidate shifts.")
    args = parser.parse_args()

    if args.mode == "decode" and args.brute_force:
        for shift in range(1, 26):
            print(f"{shift:2}: {decode(args.text, shift)}")
    elif args.mode == "encode":
        print(encode(args.text, args.shift))
    else:
        print(decode(args.text, args.shift))


if __name__ == "__main__":
    sample = "Hello, World! 123"
    assert decode(encode(sample, 3), 3) == sample
    assert encode("hello world", 3) == "khoor zruog"
    main()
