"""
Command line interface for Text Encryption into Image.
Author / Portfolio Version: Hassan Abdulsalam Mohammed
"""

from __future__ import annotations

import argparse

from steganography import decode_text_from_image, encode_text_into_image


def main() -> None:
    parser = argparse.ArgumentParser(description="Hide encrypted text inside an image or extract it back.")
    sub = parser.add_subparsers(dest="command", required=True)

    enc = sub.add_parser("encode", help="Encrypt and hide text inside an image")
    enc.add_argument("--input", required=True, help="Input image path")
    enc.add_argument("--output", required=True, help="Output PNG path")
    enc.add_argument("--message", required=True, help="Text message to hide")
    enc.add_argument("--password", required=True, help="Password used for encryption")

    dec = sub.add_parser("decode", help="Extract and decrypt text from an image")
    dec.add_argument("--input", required=True, help="Encoded image path")
    dec.add_argument("--password", required=True, help="Password used for decryption")

    args = parser.parse_args()
    if args.command == "encode":
        path = encode_text_into_image(args.input, args.output, args.message, args.password)
        print(f"Message encoded into: {path}")
    elif args.command == "decode":
        print(decode_text_from_image(args.input, args.password))


if __name__ == "__main__":
    main()
